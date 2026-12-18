#!/usr/bin/env python3
"""Offline provider/resolver regression checks; no credentials or network calls."""
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
CAP = ROOT / "capabilities/seo-data"
PROVIDERS = {"public", "dataforseo", "ahrefs", "semrush", "seranking",
             "dataforseo-key", "ahrefs-key", "semrush-key", "seranking-key",
             "serpstat", "serpstat-oauth", "search-console", "free-seo"}


def load(provider):
    return tomllib.loads((CAP / f"{provider}.toml").read_text())


class ProviderTests(unittest.TestCase):
    def test_public_default_brings_no_server_of_its_own(self):
        # A second `search` server would collide with any websearch provider but
        # duckduckgo; the agent's websearch and webfetch already cover the baseline.
        self.assertEqual((CAP / "default.toml").resolve(), CAP / "public.toml")
        self.assertIn('link "seo-data" "public.toml"',
                      (ROOT / "scripts/setup-symlinks.sh").read_text())
        public = load("public")
        self.assertNotIn("mcp", public)
        self.assertNotIn("roles", public)
        self.assertNotIn("deps", public)

    def test_each_provider_resolves_and_deduplicates_end_to_end(self):
        # Users pick a provider by overriding default.toml, so swap that link in a
        # temporary tap and run the actual CLI, leaving the repo untouched.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bin").mkdir()
            shutil.copy(ROOT / "bin/load", root / "bin/load")
            (root / "capabilities").mkdir()
            for cap in (ROOT / "capabilities").iterdir():
                if cap.name != "seo-data":
                    (root / "capabilities" / cap.name).symlink_to(cap, target_is_directory=True)
            seo = root / "capabilities/seo-data"
            seo.mkdir()
            for path in CAP.glob("*.toml"):
                if path.name != "default.toml":
                    (seo / path.name).symlink_to(path)
            (root / "agents/seo-test").mkdir(parents=True)
            (root / "agents/seo-test/default.toml").write_text(
                'capabilities = ["core", "websearch", "webfetch", "seo-data"]\n'
                '[[roles]]\nsystem = "fixture"\nwelcome = "fixture"\n')
            for provider in sorted(PROVIDERS):
                with self.subTest(provider=provider):
                    default = seo / "default.toml"
                    default.unlink(missing_ok=True)
                    default.symlink_to(f"{provider}.toml")
                    p = subprocess.run(["python3", str(root / "bin/load"), "seo-test"],
                                       capture_output=True, text=True, check=True)
                    merged = tomllib.loads(p.stdout)
                    refs = merged["roles"][0]["mcp"]["server_refs"]
                    for ref in load(provider).get("roles", {}).get("mcp", {}).get("server_refs", []):
                        self.assertIn(ref, refs)
                    names = [s["name"] for s in merged["mcp"]["servers"]]
                    self.assertEqual(len(names), len(set(names)))
                    for server in load(provider).get("mcp", {}).get("servers", []):
                        self.assertIn(server, merged["mcp"]["servers"])

    def test_default_resolution(self):
        resolver = runpy.run_path(str(ROOT / "bin/load"))["load_capability"]
        self.assertEqual(resolver("seo-data", str(ROOT))["server_refs"],
                         [])

    def test_hosted_oauth_and_key_contracts(self):
        specs = {
            "ahrefs": ("seo-data", "https://api.ahrefs.com/mcp/mcp", "Authorization",
                       "Bearer {{ENV:AHREFS_MCP_TOKEN}}", 120, ["*"]),
            "semrush": ("seo-data", "https://mcp.semrush.com/v2/mcp", "Authorization",
                        "Apikey {{ENV:SEMRUSH_API_KEY}}", 120, ["*"]),
            "seranking": ("seo-data", "https://api.seranking.com/mcp", "X-Api-Key",
                          "{{ENV:SERANKING_API_KEY}}", 120, ["*"]),
            "dataforseo": ("seo-data", "https://mcp.dataforseo.com/v3/mcp", "Authorization",
                          "Basic {{ENV:DATAFORSEO_AUTH}}", 300,
                          ["docs_index", "docs_list_sections", "docs_search", "api_request"]),
            "apollo": ("lead-enrichment", "https://mcp.apollo.io/mcp", "X-Api-Key",
                       "{{ENV:APOLLO_API_KEY}}", 300, ["*"]),
            "hunter": ("lead-enrichment", "https://mcp.hunter.io/mcp", "Authorization",
                       "Bearer {{ENV:HUNTER_API_KEY}}", 300, ["*"]),
            "instantly": ("email-sequencer", "https://mcp.instantly.ai", "Authorization",
                          "{{ENV:INSTANTLY_API_KEY}}", 300, ["list_*", "get_*"]),
        }
        for name, (capability, url, header, value, timeout, tools) in specs.items():
            oauth_provider, key_provider = ((f"{name}-oauth", name) if name == "instantly"
                                            else (name, f"{name}-key"))
            for provider in (oauth_provider, key_provider):
                with self.subTest(provider=provider):
                    path = ROOT / "capabilities" / capability / f"{provider}.toml"
                    data = tomllib.loads(path.read_text())
                    expected = {"name": name, "type": "http", "url": url,
                                "timeout_seconds": timeout, "tools": []}
                    if provider == key_provider:
                        expected["headers"] = {header: value}
                        if name == "instantly":
                            expected["url"] = "https://mcp.instantly.ai/mcp"
                    self.assertEqual(data["mcp"]["servers"], [expected])
                    self.assertEqual(data["roles"]["mcp"], {
                        "server_refs": [name],
                        "allowed_tools": [f"{name}:{tool}" for tool in tools],
                    })
                    self.assertNotIn("deps", data)

    def test_opt_in_hosted_providers_expose_only_documented_reads(self):
        specs = [
            ("email-sequencer", "smartlead", "https://mcp.smartlead.ai/mcp", 300,
             ["get_campaigns", "get_campaign_stats", "get_campaign_leads",
              "get_email_accounts", "get_email_warmup_stats"]),
            ("seo-data", "serpstat", "https://mcp.serpstat.com/mcp", 120,
             ["get_keywords_info", "get_keyword_suggestions", "get_domain_keywords",
              "get_domain_competitors", "get_backlinks_summary", "get_referring_domains",
              "get_credits_stats"]),
        ]
        for capability, name, url, timeout, tools in specs:
            with self.subTest(provider=name):
                directory = ROOT / "capabilities" / capability
                path = directory / f"{name}-oauth.toml"
                self.assertNotEqual((directory / "default.toml").resolve(), path)
                provider = tomllib.loads(path.read_text())
                self.assertNotIn("deps", provider)
                self.assertEqual(provider["mcp"]["servers"], [{
                    "name": name, "type": "http", "url": url,
                    "timeout_seconds": timeout, "tools": tools,
                }])
                self.assertEqual(provider["roles"]["mcp"], {
                    "server_refs": [name],
                    "allowed_tools": [f"{name}:{tool}" for tool in tools],
                })

    def test_defaults_keep_canonical_providers(self):
        setup = (ROOT / "scripts/setup-symlinks.sh").read_text()
        defaults = (("lead-enrichment", "apollo"), ("email-sequencer", "instantly"),
                    ("payments", "stripe"), ("task-management", "linear"))
        for capability, provider in defaults:
            with self.subTest(capability=capability):
                directory = ROOT / "capabilities" / capability
                self.assertTrue((directory / "default.toml").is_symlink())
                self.assertEqual((directory / "default.toml").resolve(), directory / f"{provider}.toml")
                self.assertIn(f'link "{capability}" "{provider}.toml"', setup)

    def test_canonical_keys_and_oauth_opt_ins(self):
        specs = [
            ("payments", "stripe", "stripe/stripe", "@stripe/mcp@0.3.3", "STRIPE_SECRET_KEY",
             "https://mcp.stripe.com", ["stripe_api_search", "stripe_api_details", "stripe_api_read"]),
            ("task-management", "linear", "linear-app/linear", "@tacticlaunch/mcp-linear@1.4.5",
             "LINEAR_API_KEY", "https://mcp.linear.app/mcp",
             ["list_issues", "get_issue", "save_issue", "list_projects", "get_project",
              "list_teams", "get_team"]),
        ]
        for capability, name, dep, package, key, url, tools in specs:
            with self.subTest(provider=name):
                directory = ROOT / "capabilities" / capability
                local = tomllib.loads((directory / f"{name}.toml").read_text())
                self.assertEqual(local["deps"], {"require": [dep]})
                self.assertEqual(local["roles"]["mcp"], {
                    "server_refs": [name], "allowed_tools": [f"{name}:*"],
                })
                self.assertEqual(local["mcp"]["servers"], [{
                    "name": name, "type": "stdio", "command": "npx", "args": ["-y", package],
                    "timeout_seconds": 60, "env": {key: f"{{{{ENV:{key}}}}}"}, "tools": [],
                }])
                oauth = tomllib.loads((directory / f"{name}-oauth.toml").read_text())
                self.assertNotIn("deps", oauth)
                self.assertEqual(oauth["roles"]["mcp"], {
                    "server_refs": [name], "allowed_tools": tools,
                })
                self.assertEqual(oauth["mcp"]["servers"], [{
                    "name": name, "type": "http", "url": url, "timeout_seconds": 60, "tools": [],
                }])
        for capability, name in (("payments", "stripe"), ("task-management", "linear"),
                                 ("email-sequencer", "instantly")):
            self.assertFalse((ROOT / "capabilities" / capability / f"{name}-key.toml").exists())

    def test_gitlab_oauth_exposes_only_reads(self):
        path = ROOT / "capabilities/versioning/gitlab-oauth.toml"
        provider = tomllib.loads(path.read_text())
        self.assertNotIn("deps", provider)
        self.assertEqual(provider["roles"]["mcp"], {
            "server_refs": ["gitlab"],
            "allowed_tools": ["list_projects", "get_project", "list_branches",
                              "get_repository_file"],
        })
        self.assertEqual(provider["mcp"]["servers"], [{
            "name": "gitlab", "type": "http", "url": "https://gitlab.com/api/v4/mcp",
            "timeout_seconds": 60, "tools": [],
        }])

    def test_upload_post_pairs_deduplicate_end_to_end(self):
        common = {"upload_video", "get_status", "get_job_status", "list_scheduled",
                  "edit_scheduled", "cancel_scheduled", "create_media_upload",
                  "complete_media_upload", "get_media_upload"}
        expected_tools = {
            "publish-tiktok": common | {"upload_photos", "retry_post", "unpublish_post"},
            "publish-youtube": common | {"list_users", "get_history", "get_post_analytics"},
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bin").mkdir()
            shutil.copy(ROOT / "bin/load", root / "bin/load")
            (root / "agents/publish-test").mkdir(parents=True)
            (root / "agents/publish-test/default.toml").write_text(
                'capabilities = ["publish-tiktok", "publish-youtube"]\n'
                '[[roles]]\nsystem = "fixture"\nwelcome = "fixture"\n')
            for hosted in (False, True):
                with self.subTest(hosted=hosted):
                    name = "upload-post-oauth" if hosted else "upload-post"
                    expected = {"name": name, "timeout_seconds": 600, "tools": []}
                    if hosted:
                        expected.update(type="http", url="https://mcp.upload-post.com/mcp")
                    else:
                        expected.update(type="stdio", command="npx",
                                        args=["-y", "@upload-post/mcp@0.11.4"],
                                        env={"UPLOAD_POST_API_KEY": "{{ENV:UPLOAD_POST_API_KEY}}"})
                    for capability, tools in expected_tools.items():
                        directory = root / "capabilities" / capability
                        directory.mkdir(parents=True, exist_ok=True)
                        source = ROOT / "capabilities" / capability / (
                            "upload-post-oauth.toml" if hosted else "default.toml")
                        provider = tomllib.loads(source.read_text())
                        self.assertEqual(provider["mcp"]["servers"], [expected])
                        self.assertEqual(set(provider["roles"]["mcp"]["allowed_tools"]), tools)
                        default = directory / "default.toml"
                        default.unlink(missing_ok=True)
                        default.symlink_to(source)
                    p = subprocess.run(["python3", str(root / "bin/load"), "publish-test"],
                                       capture_output=True, text=True, check=True)
                    merged = tomllib.loads(p.stdout)
                    self.assertEqual(merged["mcp"]["servers"], [expected])
                    self.assertEqual(merged["roles"][0]["mcp"]["server_refs"], [name])
                    self.assertEqual(set(merged["roles"][0]["mcp"]["allowed_tools"]),
                                     set.union(*expected_tools.values()))
                    if hosted:
                        self.assertNotIn("deps", merged)
                    else:
                        self.assertEqual(merged["deps"], {"require": ["upload-post/upload-post"]})

    def test_search_console_is_read_only(self):
        provider = load("search-console")
        server, = provider["mcp"]["servers"]
        expected = {"list_sites", "search_analytics", "enhanced_search_analytics",
                    "detect_quick_wins", "index_inspect", "list_sitemaps", "get_sitemap"}
        self.assertEqual(set(server["tools"]), expected)
        self.assertEqual(set(provider["roles"]["mcp"]["allowed_tools"]),
                         {"search-console:" + tool for tool in expected})
        self.assertEqual(server["env"], {
            "GOOGLE_APPLICATION_CREDENTIALS": "{{ENV:GOOGLE_APPLICATION_CREDENTIALS}}"})
        self.assertNotIn("submit_sitemap", server["tools"])

    def test_serpstat_excludes_mutation_categories(self):
        server, = load("serpstat")["mcp"]["servers"]
        self.assertEqual(server["env"]["SERPSTAT_API_TOKEN"], "{{ENV:SERPSTAT_API_TOKEN}}")
        self.assertEqual(server["env"]["SERPSTAT_ENABLED_CATEGORIES"],
                         "domain,keywords,backlinks,url,credits")
        self.assertNotIn("SERPSTAT_API_KEY", server["env"])

    def test_free_seo_is_pinned_restricted_and_opt_in(self):
        provider = load("free-seo")
        server, = provider["mcp"]["servers"]
        self.assertRegex(server["args"][3], r"^git\+https://\S+@[0-9a-f]{40}$")
        self.assertEqual(server["args"][:2], ["--python", "3.11"])
        self.assertEqual(set(server["tools"]), {"suggest", "trends_compare", "trends_related"})
        self.assertEqual(set(provider["roles"]["mcp"]["allowed_tools"]),
                         {"free-seo:" + tool for tool in server["tools"]})
        self.assertNotIn("env", server)
        self.assertNotEqual((CAP / "default.toml").resolve(), CAP / "free-seo.toml")

    def test_no_credential_arguments_and_deps_exist(self):
        for provider in PROVIDERS:
            data = load(provider)
            for dep in data.get("deps", {}).get("require", []):
                for ext in ("sh", "md"):
                    self.assertTrue((ROOT / f"deps/{dep}.{ext}").is_file())
            for server in data.get("mcp", {}).get("servers", []):
                self.assertNotRegex(" ".join(server.get("args", [])), r"\{\{(?:ENV|INPUT):")
                for value in server.get("env", {}).values():
                    if "{{" in value:
                        self.assertRegex(value, r"^\{\{ENV:[A-Z0-9_]+\}\}$")


if __name__ == "__main__":
    unittest.main(verbosity=2)
