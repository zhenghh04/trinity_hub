"""Regression checks for the December 2026 documentation audit (#31–#47)."""
from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CAMPAIGN_PAGES = tuple(
    page for page in sorted(DOCS.glob("campaigns/*/*.md"))
    if page.name != "index.md"
)


def text(relative: str) -> str:
    return (ROOT / relative).read_text()


def load_campaign_builder():
    path = ROOT / "scripts" / "build_campaign_index.py"
    spec = importlib.util.spec_from_file_location("build_campaign_index", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def load_registry_builder():
    path = ROOT / "scripts" / "build_registry_page.py"
    spec = importlib.util.spec_from_file_location("build_registry_page", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def load_index_builder():
    path = ROOT / "scripts" / "build_index.py"
    spec = importlib.util.spec_from_file_location("build_index", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class GeneratedDataTests(unittest.TestCase):
    def test_home_fallback_statistics_match_committed_json(self):
        home = text("docs/index.md")
        software = json.loads(text("docs/software/software.json"))
        campaigns = json.loads(text("docs/campaigns/campaigns.json"))["campaigns"]
        expected = {
            "apps": str(len(software["apps"])),
            "systems": str(len(software["systems"])),
            "recipes": str(sum(len(app.get("systems", {})) for app in software["apps"])),
            "smoke": (
                f"{sum(row.get('state') == 'pass' for row in software['smokes'])}"
                f"/{len(software['smokes'])}"
            ),
            "campaigns": str(len(campaigns)),
        }
        for key, value in expected.items():
            with self.subTest(stat=key):
                match = re.search(rf'data-stat="{key}"[^>]*>([^<]+)<', home)
                self.assertIsNotNone(match)
                self.assertEqual(match.group(1), value)
        self.assertIn("software-card entries", home)
        self.assertNotIn("verified recipes", home)

    def test_dashboard_is_refreshed_and_obeys_two_repository_boundary(self):
        software = json.loads(text("docs/software/software.json"))
        dashboard = text("docs/software/index.md")
        self.assertNotEqual(software["generated"], "2026-09-08T09:00:42Z")
        self.assertNotIn("run `scripts/build_software_dashboard.py`", dashboard)
        self.assertIn("Systems represented in this software-card snapshot", dashboard)
        self.assertIn("heterogeneous", dashboard.lower())
        self.assertIn("not a blanket physical-validation claim", dashboard)
        self.assertNotIn("produces a physically sensible result", dashboard)

    def test_historical_smoke_snapshot_is_distinguished_from_dashboard(self):
        page = text("docs/campaigns/science-campaigns/smoke-tests.md")
        card = text("docs/campaigns/science-campaigns/index.md")
        for content in (page, card):
            self.assertIn("historical", content.lower())
        self.assertIn("heterogeneous", page.lower())
        self.assertNotIn("produce a physically sensible result", page)
        self.assertIn("31 July 2026", page)
        self.assertIn("71 of 71", page)

    def test_campaign_parser_retains_identifiers_and_reads_beyond_twelve_lines(self):
        builder = load_campaign_builder()
        self.assertEqual(
            builder._clean("**BEM_2D** and `some_long_name`"),
            "BEM_2D and some_long_name",
        )
        self.assertEqual(builder._clean("`__init__`"), "__init__")
        self.assertEqual(builder._clean("`a*b*c`"), "a*b*c")
        self.assertEqual(builder._clean("5*3*2"), "5*3*2")
        self.assertEqual(builder._clean("*emphasis*"), "emphasis")
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "engineering" / "late-metadata.md"
            page.parent.mkdir()
            page.write_text(
                "---\ndescription: A parser fixture.\n---\n"
                + "\n" * 20
                + "# BEM_2D regression\n\n"
                + "**System:** Local · **Optimization:** Native SYCL · **Outcome:** Completed\n"
                + "## Details\n"
            )
            entry = builder._parse(page)
        self.assertIsNotNone(entry)
        self.assertEqual(entry["title"], "BEM_2D regression")
        self.assertEqual(entry["systems"], ["Local"])
        self.assertEqual(entry["kind"], "Native SYCL")

    def test_campaign_json_preserves_all_facets_and_titles(self):
        entries = json.loads(text("docs/campaigns/campaigns.json"))["campaigns"]
        by_path = {entry["path"]: entry for entry in entries}
        self.assertEqual(len(entries), len(CAMPAIGN_PAGES))
        self.assertEqual(by_path["papers/vo2-mit/"]["systems"], ["Local"])
        self.assertEqual(by_path["trinity-runs/xanes-tio2/"]["systems"], ["Local"])
        self.assertIn("BEM_2D", by_path["engineering/bem2d-cuda-port/"]["title"])
        self.assertIn("BEM_3D", by_path["engineering/bem3d-cuda-port/"]["title"])
        for path in (
            "engineering/geoseries-pvc/",
            "engineering/hacc-build/",
            "engineering/aurora-pytorch-triton/",
            "engineering/lammps-pvnrt/",
        ):
            self.assertTrue(by_path[path]["kind"], path)
        for entry in entries:
            with self.subTest(campaign=entry["path"]):
                self.assertTrue(entry["systems"])
                self.assertTrue(entry["kind"])


class FactualContentTests(unittest.TestCase):
    def test_system_lists_distinguish_general_and_specialized_access(self):
        jobs = text("docs/using-trinity/running-jobs.md")
        home = text("docs/index.md")
        for system in (
            "Polaris", "Aurora", "Crux", "Sophia", "Perlmutter", "Frontier",
            "Sirius", "Sunspot", "Tara", "Groq", "JLSE", "Odo",
        ):
            self.assertIn(system, jobs)
        self.assertIn("access-dependent", jobs.lower())
        self.assertIn("access-dependent", home.lower())
        self.assertIn("using-trinity/running-jobs.md#supported-systems", home)
        self.assertIn("General-purpose production targets", jobs)
        self.assertIn("[available systems](running-jobs.md#supported-systems)", text("docs/using-trinity/credentials.md"))
        self.assertIn("supported systems", text("docs/using-trinity/faq.md").lower())

    def test_campaign_numbers_match_the_published_records(self):
        mlperf = text("docs/campaigns/trinity-runs/mlperf-vectordb-aurora.md")
        self.assertNotIn("7–23×", mlperf)
        self.assertNotIn("10–30x", mlperf)
        self.assertIn("7.40×", mlperf)
        self.assertIn("8.61×", mlperf)
        block2 = text("docs/campaigns/science-campaigns/c12-block2-n2.md")
        self.assertIn("1.1×10⁻⁹", block2)
        self.assertIn("1.5×10⁻⁹", block2)
        smoke = text("docs/campaigns/science-campaigns/smoke-tests.md")
        self.assertIn("H4/STO-3G", smoke)
        self.assertIn("different from the C12 N2 campaign", smoke)
        overview = text("docs/campaigns/index.md")
        self.assertIn("Thirteen science campaign write-ups", overview)
        self.assertIn("C9–C11 were scaffolded", overview)

    def test_engineering_baselines_and_labels_are_qualifiable(self):
        bem2 = text("docs/campaigns/engineering/bem2d-cuda-port.md")
        self.assertIn("AMD EPYC Milan 7543P", bem2)
        self.assertIn("N=2,000", bem2)
        self.assertIn("48.40", bem2)
        self.assertIn("0.0465", bem2)
        self.assertNotIn("bit-identical", bem2)
        self.assertNotIn("bit-identical", text("docs/campaigns/engineering/index.md"))
        geo = text("docs/campaigns/engineering/geoseries-pvc.md")
        for phrase in ("n=4096", "nGeo=1000", "Intel Data Center GPU Max 1550", "Ponte Vecchio"):
            self.assertIn(phrase, geo)
        self.assertIn("wall-time pair is not included", geo)
        bem3 = text("docs/campaigns/engineering/bem3d-cuda-port.md")
        self.assertIn("do not provide a consistent problem-size and wall-time baseline", bem3)
        self.assertNotIn("reported 502× speedup", bem3)
        nav = text("mkdocs.yml")
        self.assertIn("BEM_3D CUDA port (about 2 TB-equivalent matrix-free)", nav)
        self.assertNotIn("1.93 TB-equivalent", nav)
        self.assertNotIn('"GeoSeries PVC (7,638x)"', nav)
        self.assertNotIn('"BEM_3D CUDA port (502x)"', nav)

    def test_scientific_claims_state_their_evidence_limits(self):
        trp = text("docs/campaigns/science-campaigns/c3-gromacs-trp-cage.md")
        self.assertIn("atom selection", trp)
        self.assertIn("PBC treatment", trp)
        self.assertIn("interpretation remains unverified", trp)
        self.assertNotIn("expected trend", trp)
        berkeley = text("docs/campaigns/science-campaigns/c8-berkeleygw-g0w0.md")
        self.assertIn("Si-EPM", berkeley)
        self.assertIn("model-specific reference", berkeley)
        self.assertNotIn("working as expected", berkeley)
        index = text("docs/campaigns/science-campaigns/index.md")
        self.assertIn("65 iterations", index)
        self.assertIn("49 self-corrections", index)
        self.assertNotIn("49 of 65 recorded iteration failures", index)
        self.assertIn("C1–C7", index)
        self.assertNotIn("within 1% of experiment", index)
        self.assertNotIn("to nine decimal places", index)
        self.assertNotIn("Verifying HPC applications actually run", index)
        self.assertIn("Recording HPC application smoke checks", index)
        self.assertIn("| C6b HACC | Perlmutter | 9 | 0 | 6", index)
        self.assertNotIn("agentic_workflows/blob", index)
        self.assertIn("Partial — runs completed; scientific interpretation unverified", trp)
        self.assertIn("Partial — Si-EPM run completed; model-specific validation unavailable", berkeley)
        sic = text("docs/campaigns/science-campaigns/t3-4-sic-phonons.md")
        self.assertIn("about 1.1% below", sic)
        self.assertNotIn("below of", sic)
        self.assertNotIn("within 1%", sic)
        smoke = text("docs/campaigns/science-campaigns/smoke-tests.md")
        self.assertIn("recorded model-specific output", smoke)
        self.assertNotIn("matching expected physics", smoke)
        capabilities = text("docs/using-trinity/capabilities.md")
        self.assertNotIn("Compute G0W0 corrections to silicon", capabilities)
        c12 = text("docs/campaigns/science-campaigns/c12-block2-n2.md")
        self.assertIn("DMRG agrees with the exact reference at equilibrium", c12)
        self.assertNotIn("stays exact at dissociation", c12)

    def test_api_guidance_matches_the_actual_routes_and_envelopes(self):
        page = text("docs/using-trinity/api-access.md")
        readme = text("README.md")
        self.assertIn("https://a2a-protocol.org/latest/specification/", page)
        self.assertIn("https://github.com/a2aproject/A2A", readme)
        self.assertNotIn("google.github.io/A2A", page)
        for phrase in (
            "A2A-inspired", "does not accept standard A2A JSON-RPC", "/auth/login",
            '"token"', "private Trinity implementation repository", "token/revoke",
            "full `jti`", "/api/chat/replay/", "starts a new turn", "168 hours",
            "24 hours", "1–720 hours", '"cost_usd"', '"input_tokens"',
            "getpass.getpass", '"result_text":""', "no supported SSO-to-CLI token-copy",
            "non-sensitive contact-request issue",
            'TRINITY_SESSION_JWT="$(python3 -', "export TRINITY_SESSION_JWT",
            "only the JWT goes to captured stdout", "unset TRINITY_SESSION_JWT",
            "Login failed; no session JWT was set.", "Run the following in\n**Bash**",
        ):
            self.assertIn(phrase, page)
        self.assertNotIn("your-password", page)
        self.assertNotIn("Agent Access-only", page)
        self.assertNotIn("python - <<", page)

    def test_password_login_snippet_executes_with_mocked_endpoint(self):
        page = text("docs/using-trinity/api-access.md")
        match = re.search(
            r"TRINITY_SESSION_JWT=\"\$\(python3 -c '\n(.*?)\n'\)\"; then",
            page,
            re.S,
        )
        self.assertIsNotNone(match)
        script = match.group(1)
        self.assertNotIn("input(", script)
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "sitecustomize.py").write_text(
                "import getpass, io, json, urllib.request\n"
                "getpass.getpass = lambda prompt: 'test-password'\n"
                "class Response(io.BytesIO):\n"
                "    def __enter__(self): return self\n"
                "    def __exit__(self, *args): self.close()\n"
                "def fake_urlopen(request, timeout):\n"
                "    assert request.full_url == 'https://trinityscience.org/auth/login'\n"
                "    assert timeout == 60\n"
                "    assert json.loads(request.data) == {'username': 'alice', 'password': 'test-password'}\n"
                "    return Response(b'{\"token\": \"test-jwt\"}')\n"
                "urllib.request.urlopen = fake_urlopen\n"
            )
            env = dict(os.environ, PYTHONPATH=tmp, PYTHONDONTWRITEBYTECODE="1")
            result = subprocess.run(
                [sys.executable, "-c", script],
                input="alice\n",
                text=True,
                capture_output=True,
                env=env,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "test-jwt\n")
        self.assertEqual(result.stderr, "Username: ")

    def test_github_tokens_are_least_privilege_and_codrive_scope_is_explicit(self):
        token = text("docs/using-trinity/github-token.md")
        codrive = text("docs/collaborate/co-drive.md")
        faq = text("docs/using-trinity/faq.md")
        self.assertIn("Prefer a fine-grained", token)
        self.assertIn("selected repositories", token)
        self.assertIn("Contents: read", token)
        self.assertIn("Pull requests: write", token)
        self.assertNotIn("fine-grained tokens **do not work reliably**", token)
        self.assertIn("GITHUB_TOKEN", codrive)
        self.assertIn("GH_TOKEN", codrive)
        self.assertIn("GITHUB_TOKEN", faq)
        self.assertNotIn("almost every case", token)

    def test_security_policy_is_precise_and_does_not_invent_a_private_channel(self):
        page = text("docs/security.md")
        self.assertIn("non-underscore YAML files", page)
        self.assertIn("GitHub secret scanning", page)
        self.assertIn("JSON Schema enforces", page)
        self.assertIn("does not test the endpoint’s live TLS configuration", page)
        self.assertIn("non-sensitive", page)
        self.assertIn("no monitored private reporting channel", page)

    def test_fixed_and_open_issue_notes_are_not_conflated(self):
        files = text("docs/using-trinity/files-and-projects.md")
        jobs = text("docs/using-trinity/running-jobs.md")
        chat = text("docs/using-trinity/chat.md")
        self.assertIn("pull/1018", files)
        self.assertIn("issues/12", files)
        self.assertIn("issues/16", files)
        self.assertIn("issues/19", files)
        self.assertIn("issues/15", chat)
        self.assertIn("pull/1964", jobs)
        self.assertIn("pull/1983", jobs)
        self.assertIn("deployment and reporter verification", jobs)
        self.assertNotIn("issues/22)),", jobs)
        template = ROOT / ".github" / "ISSUE_TEMPLATE" / "bug_report.yml"
        self.assertTrue(template.is_file())
        form = template.read_text()
        for field in ("observed_at", "browser", "deployment_version", "facility", "steps", "expected", "actual", "secrets_check"):
            self.assertIn(field, form)
        self.assertIn("Never paste a token", form)
        self.assertIn("https://github.com/zhenghh04/trinity_hub/blob/main/docs/security.md", form)


class ContributorAndRegistryTests(unittest.TestCase):
    def test_contributor_quickstarts_stage_generated_files_and_new_entries(self):
        files = (
            "README.md", "CONTRIBUTING.md", "docs/register-an-agent.md",
            "docs/contribute-a-skill.md", ".github/PULL_REQUEST_TEMPLATE.md",
        )
        for relative in files:
            content = text(relative)
            with self.subTest(file=relative):
                self.assertNotIn("git commit -am", content)
                self.assertNotIn("pip install pyyaml jsonschema", content)
                if relative != ".github/PULL_REQUEST_TEMPLATE.md":
                    self.assertIn("build_registry_page.py", content)
        self.assertIn("127.0.0.1:8010", text("CONTRIBUTING.md"))
        self.assertIn("dev_addr: 127.0.0.1:8010", text("mkdocs.yml"))
        self.assertNotIn("-a localhost:$(PORT)", text("Makefile"))
        spec = text("docs/agent-card-spec.md")
        self.assertIn("either `repo` or `url`", spec)
        self.assertIn("at least one of `github` or `contact`", spec)

    def test_registry_entries_describe_reachable_or_private_sources_honestly(self):
        super_ray = text("registry/agents/super-ray.yaml")
        xanes = text("registry/skills/xanes-analysis.yaml")
        ptycho = text("registry/skills/ptychohub-knowledge.yaml")
        self.assertNotIn("aps-xray", super_ray)
        self.assertIn("contact: https://www.aps.anl.gov", super_ray)
        self.assertIn("visibility: private", xanes)
        self.assertIn("status: active", ptycho)
        self.assertNotIn("returns 404", ptycho)
        self.assertIn("https://www.aps.anl.gov", text("registry/INDEX.md").split("super-ray", 1)[1].splitlines()[0])
        catalog = text("docs/registry/index.md")
        self.assertNotIn("github.com/aps-xray", catalog)
        self.assertNotIn('href="https://github.com/zhenghh04/trinity"', catalog)
        self.assertIn("private source", catalog)
        self.assertIn("Marked active for its entry type (agent or skill)", catalog)
        self.assertNotIn("usable in Trinity rooms today", catalog)
        self.assertIn("not redacted", text("docs/contribute-a-skill.md"))
        self.assertTrue((ROOT / "scripts" / "check_registry_links.py").is_file())
        workflow = ROOT / ".github" / "workflows" / "registry-links.yml"
        self.assertTrue(workflow.is_file())
        schedule = workflow.read_text()
        self.assertIn("schedule:", schedule)
        self.assertIn("workflow_dispatch:", schedule)
        self.assertNotIn("pull_request:", schedule)

    def test_registry_cards_suppress_empty_and_duplicate_homepages(self):
        builder = load_registry_builder()
        without_homepage = builder._agent_card({
            "id": "example",
            "name": "Example",
            "maintainers": [{"github": "octocat"}],
        })
        self.assertNotIn(">homepage<", without_homepage)
        with_duplicate_homepage = builder._agent_card({
            "id": "example",
            "name": "Example",
            "maintainers": [{"contact": "https://example.org"}],
            "homepage": "https://example.org",
        })
        self.assertEqual(with_duplicate_homepage.count('href="https://example.org"'), 1)
        with_email_contact = builder._agent_card({
            "id": "example",
            "name": "Example",
            "maintainers": [{"contact": "team@example.org"}],
        })
        self.assertIn("team@example.org", with_email_contact)
        self.assertNotIn('<a href="team@example.org"', with_email_contact)

    def test_index_escapes_maintainers_for_markdown_tables(self):
        builder = load_index_builder()
        self.assertEqual(
            builder._maint({"maintainers": [{"contact": "APS | X-ray"}]}),
            "APS \\| X-ray",
        )
        self.assertEqual(builder._cell("Agent | Skill"), "Agent \\| Skill")
        self.assertEqual(builder._cell("x-ray | materials"), "x-ray \\| materials")
        self.assertEqual(builder._cell("https://example.org/a|b"), "https://example.org/a\\|b")
        self.assertEqual(builder._cell("First\nSecond\tThird"), "First Second Third")
        self.assertEqual(builder._cell(r"A \| B"), r"A \\\| B")


class PresentationAndMetadataTests(unittest.TestCase):
    def test_screenshot_context_and_lightbox(self):
        tour = text("docs/using-trinity/index.md")
        usage = text("docs/using-trinity/usage-and-costs.md")
        settings = text("docs/using-trinity/settings.md")
        api = text("docs/using-trinity/api-access.md")
        share = text("docs/collaborate/share-links.md")
        getting_started = text("docs/using-trinity/getting-started.md")
        self.assertIn("chat_welcome.png", tour)
        self.assertIn("navigation rail", tour)
        self.assertIn("empty 30-day state", usage)
        self.assertIn("No administrator cap", usage)
        self.assertIn("isolated demo", settings)
        self.assertIn("isolated test server", api)
        self.assertNotIn("share_dialog_crop.png", share)
        self.assertNotIn('{ width="420" }', getting_started)
        self.assertIn("glightbox", text("mkdocs.yml"))

    def test_user_guide_uses_consistent_names_and_time_estimate(self):
        collaborators = text("docs/collaborate/collaborators.md")
        codrive = text("docs/collaborate/co-drive.md")
        glossary = text("docs/using-trinity/glossary.md")
        getting_started = text("docs/using-trinity/getting-started.md")
        self.assertTrue(collaborators.startswith("---\n"))
        self.assertIn("# Collaborators\n", collaborators)
        self.assertIn("not the same as the platform **viewer** role", codrive)
        self.assertIn("scientist-review", glossary)
        self.assertIn("Review mode", glossary)
        self.assertIn("once your account is approved", getting_started)
        usage = text("docs/using-trinity/usage-and-costs.md")
        settings = text("docs/using-trinity/settings.md")
        self.assertNotIn("Cost caps", usage)
        self.assertNotIn("Usage & cost caps", usage)
        self.assertNotIn("Usage & cost caps", settings)
        self.assertIn("Usage & limits", text("docs/whats-new.md"))

    def test_campaign_images_do_not_duplicate_their_captions(self):
        image_count = 0
        for page in CAMPAIGN_PAGES:
            content = page.read_text()
            self.assertIn("glightbox: false", content.split("---", 2)[1], page)
            alts = re.findall(r"!\[([^\]]*)\]\([^)]+\)", content)
            captions = re.findall(r"<figcaption>(.*?)</figcaption>", content, re.S)
            self.assertTrue(alts, page)
            self.assertTrue(all(alt == "" for alt in alts), page)
            self.assertEqual(len(alts), len(captions), page)
            for caption in captions:
                with self.subTest(page=page.name, caption=caption):
                    self.assertTrue(" ".join(caption.split()))
                image_count += 1
        self.assertGreater(image_count, 0)
        css = text("docs/stylesheets/extra.css")
        primary = css.split(".md-typeset .md-button--primary", 1)[1].split("/*", 1)[0]
        self.assertNotIn("var(--tx-iris) 0%", primary)
        self.assertNotIn("#8b7bf8", primary)
        self.assertGreaterEqual(primary.count("#6d59f0"), 2)
        self.assertIn("#4f3bb5", primary)

    def test_page_metadata_robots_sitemap_and_redirect(self):
        moved = DOCS / "using-trinity" / "agents-and-rooms.md"
        self.assertFalse(moved.exists())
        missing = []
        for page in sorted(DOCS.rglob("*.md")):
            content = page.read_text()
            if not content.startswith("---\n") or not re.search(
                r"^description:\s*\S", content.split("---", 2)[1], re.M
            ):
                missing.append(str(page.relative_to(ROOT)))
        self.assertEqual(missing, [])
        robots = text("docs/robots.txt")
        self.assertIn("User-agent: *", robots)
        self.assertIn("Sitemap: https://docs.trinityscience.org/sitemap.xml", robots)
        sitemap = text("overrides/sitemap.xml")
        self.assertIn("urlset", sitemap)
        self.assertNotIn("lastmod", sitemap)
        config = text("mkdocs.yml")
        self.assertIn("redirects:", config)
        self.assertIn("using-trinity/agents-and-rooms.md: using-trinity/hubs.md", config)

    def test_paper_metadata_has_visible_field_separators(self):
        for page in DOCS.glob("campaigns/papers/*.md"):
            if page.name == "index.md":
                continue
            self.assertIn(
                " ·\n**Type:** Paper reproduction ·\n**System:**",
                page.read_text(),
                page,
            )

    def test_documentation_dependencies_and_material_eol_plan(self):
        requirements = [
            line.strip() for line in text("requirements.txt").splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        ]
        for requirement in requirements:
            self.assertIn("==", requirement)
        workflows = text(".github/workflows/validate.yml") + text(".github/workflows/pr-comment.yml")
        self.assertNotIn("pip install pyyaml jsonschema", workflows)
        operator = text("docs/operator.md")
        self.assertIn("Repository maintainers must review", operator)
        self.assertIn("no automatic issue", operator)
        self.assertIn("2027-05-05", operator)
        self.assertIn("Zensical", operator)
        self.assertIn("before 2027-04-15", operator)


if __name__ == "__main__":
    unittest.main()
