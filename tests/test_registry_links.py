"""Offline tests for the live registry-link checker (network calls are mocked)."""
from __future__ import annotations

import importlib.util
import io
import socket
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch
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
    def setUp(self):
        dns_patcher = patch.object(
            links.socket,
            "getaddrinfo",
            return_value=[
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 443))
            ],
        )
        self.dns = dns_patcher.start()
        self.addCleanup(dns_patcher.stop)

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
        with patch.object(links, "_open_public", side_effect=error) as opener:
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
        with patch.object(links, "_open_public", side_effect=[unavailable, response]) as opener:
            result = links.check_url(target, timeout=4, retries=1, sleep=sleep)
        self.assertEqual(result.status, "ok")
        self.assertEqual(opener.call_count, 2)
        self.assertEqual(opener.call_args_list[0].args[0].get_method(), "GET")
        self.assertEqual(opener.call_args_list[0].kwargs["timeout"], 4)
        self.assertEqual(
            opener.call_args_list[0].args[0]._public_addresses,
            ("93.184.216.34",),
        )
        self.assertEqual(response.read_limit, links.MAX_BYTES)
        sleep.assert_called_once_with(2.0)

    def test_markdown_content_type_is_enforced_without_retry(self):
        target = links.Target("example", "https://example.com/skill", True)
        with patch.object(links, "_open_public", return_value=FakeResponse(content_type="text/plain")) as opener:
            result = links.check_url(target, retries=3, sleep=Mock())
        self.assertEqual(result.status, "error")
        self.assertIn("expected text/markdown", result.detail)
        self.assertEqual(opener.call_count, 1)

    def test_non_global_resolution_is_denied_before_opening(self):
        self.dns.return_value = [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 443)),
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", 443)),
        ]
        with patch.object(links, "_open_public") as opener:
            result = links.check_url(links.Target("loopback", "https://example.com/"))
        self.assertEqual(result.status, "error")
        self.assertIn("non-public destination address", result.detail)
        opener.assert_not_called()

    def test_redirect_requires_https_and_public_addresses(self):
        handler = links._PublicHTTPSRedirectHandler()
        request = links.Request("https://example.com/start")
        with self.assertRaisesRegex(ValueError, "HTTPS"):
            handler.redirect_request(
                request, None, 302, "Found", {}, "http://example.com/next"
            )
        self.dns.return_value = [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("10.0.0.8", 443))
        ]
        with self.assertRaisesRegex(ValueError, "non-public destination"):
            handler.redirect_request(
                request, None, 302, "Found", {}, "https://intranet.example/next"
            )

    def test_public_https_redirect_remains_supported(self):
        handler = links._PublicHTTPSRedirectHandler()
        request = links.Request("https://example.com/start")
        redirected = handler.redirect_request(
            request, None, 302, "Found", {}, "https://example.org/next"
        )
        self.assertEqual(redirected.full_url, "https://example.org/next")
        self.assertEqual(redirected.get_method(), "GET")
        self.assertEqual(redirected._public_addresses, ("93.184.216.34",))

    def test_connection_uses_validated_ip_and_original_tls_hostname(self):
        raw_socket = Mock()
        tls_socket = Mock()
        context = Mock()
        context.wrap_socket.return_value = tls_socket
        with patch.object(
            links.socket, "create_connection", return_value=raw_socket
        ) as create_connection:
            connection = links._PinnedHTTPSConnection(
                "docs.example", ("93.184.216.34",), timeout=4, context=context
            )
            connection.connect()
        create_connection.assert_called_once_with(("93.184.216.34", 443), 4, None)
        self.dns.assert_not_called()
        self.assertEqual(connection.host, "docs.example")
        context.wrap_socket.assert_called_once_with(
            raw_socket, server_hostname="docs.example"
        )
        self.assertIs(connection.sock, tls_socket)

    def test_connection_falls_back_only_within_validated_addresses(self):
        raw_socket = Mock()
        tls_socket = Mock()
        context = Mock()
        context.wrap_socket.return_value = tls_socket
        with patch.object(
            links.socket,
            "create_connection",
            side_effect=[OSError("first address unreachable"), raw_socket],
        ) as create_connection:
            connection = links._PinnedHTTPSConnection(
                "docs.example",
                ("2001:4860:4860::8888", "93.184.216.34"),
                timeout=4,
                context=context,
            )
            connection.connect()
        self.assertEqual(
            create_connection.call_args_list,
            [
                call(("2001:4860:4860::8888", 443), 2, None),
                call(("93.184.216.34", 443), 2, None),
            ],
        )
        self.dns.assert_not_called()
        self.assertIs(connection.sock, tls_socket)

    def test_dns_failures_retry_as_network_errors_not_policy_denials(self):
        self.dns.side_effect = socket.gaierror("resolver unavailable")
        sleep = Mock()
        with patch.object(links, "_open_public") as opener:
            result = links.check_url(
                links.Target("dns", "https://example.com/"), retries=2, sleep=sleep
            )
        self.assertEqual(result.status, "error")
        self.assertIn("DNS resolution failed", result.detail)
        self.assertIn("after 3 attempts", result.detail)
        self.assertNotIn("unsafe destination", result.detail)
        self.assertEqual(self.dns.call_count, 3)
        self.assertEqual(sleep.call_args_list, [call(1.0), call(2.0)])
        opener.assert_not_called()


if __name__ == "__main__":
    unittest.main()
