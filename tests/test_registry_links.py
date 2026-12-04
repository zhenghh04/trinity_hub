"""Offline tests for the live registry-link checker (network calls are mocked)."""
from __future__ import annotations

import importlib.util
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_registry_links", ROOT / "scripts" / "check_registry_links.py"
)
assert SPEC is not None and SPEC.loader is not None
links = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = links
SPEC.loader.exec_module(links)


class FakeResponse:
    def __init__(self, status: int = 200, content_type: str = "text/markdown") -> None:
        self.status = status
        self.headers = {"Content-Type": content_type}
        self.read_limit = None

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def getcode(self) -> int:
        return self.status

    def read(self, limit: int) -> bytes:
        self.read_limit = limit
        return b""


class RegistryLinkTests(unittest.TestCase):
    def test_public_targets_include_github_and_markdown_source(self):
        targets, skipped = links.entry_targets(
            "skills",
            {
                "id": "ptychohub-knowledge",
                "maintainers": [{"github": "contributor"}],
                "source": {"url": "https://example.com/skill"},
            },
            "registry/skills/example.yaml",
        )
        self.assertEqual(skipped, [])
        self.assertEqual(
            [target.url for target in targets],
            ["https://github.com/contributor", "https://example.com/skill"],
        )
        self.assertFalse(targets[0].require_markdown)
        self.assertTrue(targets[1].require_markdown)

    def test_private_source_and_templates_are_skipped(self):
        private_targets, private_skips = links.entry_targets(
            "skills",
            {
                "maintainers": [{"github": "<HOST>"}],
                "source": {
                    "visibility": "private",
                    "repo": "https://github.com/example/private",
                },
            },
            "registry/skills/private.yaml",
        )
        self.assertEqual(private_targets, [])
        self.assertEqual(len(private_skips), 2)
        self.assertIn("private source", [reason for _, reason in private_skips])

        template_targets, template_skips = links.entry_targets(
            "skills",
            {"source": {"url": "https://<HOST>/skill"}},
            "registry/skills/template.yaml",
        )
        self.assertEqual(template_targets, [])
        self.assertEqual(template_skips[0][1], "malformed or template URL")

    def test_404_is_dead_and_not_retried(self):
        target = links.Target("example", "https://example.com/missing")
        error = HTTPError(target.url, 404, "Not Found", {}, io.BytesIO())
        sleep = Mock()
        with patch.object(links, "urlopen", side_effect=error) as opener:
            result = links.check_url(target, retries=3, sleep=sleep)
        self.assertEqual(result.status, "dead")
        self.assertEqual(opener.call_count, 1)
        sleep.assert_not_called()

    def test_503_retries_with_retry_after_and_reads_bounded_markdown(self):
        target = links.Target("example", "https://example.com/skill", True)
        unavailable = HTTPError(
            target.url, 503, "Unavailable", {"Retry-After": "2"}, io.BytesIO()
        )
        response = FakeResponse(content_type="text/markdown; charset=utf-8")
        sleep = Mock()
        with patch.object(links, "urlopen", side_effect=[unavailable, response]) as opener:
            result = links.check_url(target, timeout=4, retries=1, sleep=sleep)
        self.assertEqual(result.status, "ok")
        self.assertEqual(opener.call_count, 2)
        self.assertEqual(opener.call_args_list[0].args[0].get_method(), "GET")
        self.assertEqual(opener.call_args_list[0].kwargs["timeout"], 4)
        self.assertEqual(response.read_limit, links.MAX_BYTES)
        sleep.assert_called_once_with(2.0)

    def test_markdown_content_type_is_enforced_without_retry(self):
        target = links.Target("example", "https://example.com/skill", True)
        with patch.object(links, "urlopen", return_value=FakeResponse(content_type="text/plain")) as opener:
            result = links.check_url(target, retries=3, sleep=Mock())
        self.assertEqual(result.status, "error")
        self.assertIn("expected text/markdown", result.detail)
        self.assertEqual(opener.call_count, 1)


if __name__ == "__main__":
    unittest.main()
