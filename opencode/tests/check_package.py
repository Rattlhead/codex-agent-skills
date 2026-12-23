#!/usr/bin/env python3
"""Offline package invariants. Does not call OpenCode or a model."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "project/.opencode/skills/deepseek-orchestration"
CONFIG = json.loads((ROOT / "project/opencode.json").read_text(encoding="utf-8"))
PROFILES = {
    "deepseek-manager": ("deepseek-flash", "high"),
    "deepseek-flash-low-worker": ("deepseek-flash", "low"),
    "deepseek-flash-worker": ("deepseek-flash", "high"),
    "deepseek-flash-max-worker": ("deepseek-flash", "max"),
    "deepseek-pro-worker": ("deepseek-v4-pro", "high"),
    "deepseek-reviewer": ("deepseek-flash", "high"),
    "deepseek-decision": ("deepseek-flash", "high"),
}


def rule(action, resource, effect):
    return dict(action=action, resource=resource, effect=effect)


class PackageTest(unittest.TestCase):
    def test_single_native_skill_and_relative_markdown_links(self):
        self.assertEqual(list(SKILL.parent.glob("*/SKILL.md")), [SKILL / "SKILL.md"])
        self.assertIn("name: deepseek-orchestration", (SKILL / "SKILL.md").read_text())
        sources = [ROOT / "README.md", ROOT / "tests/README.md", *SKILL.rglob("*.md")]
        for path in sources:
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" in link:
                    continue
                relative, _, anchor = link.partition("#")
                dest = (path.parent / relative).resolve() if relative else path
                with self.subTest(path=path.name, link=link):
                    self.assertTrue(dest.exists(), str(dest))
                    if anchor and dest.suffix == ".md":
                        headings = re.findall(r"^#+ (.+)$", dest.read_text(), re.M)
                        slug = lambda heading: re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
                        self.assertIn(anchor, map(slug, headings))

    def test_exact_agent_profiles_and_native_variant_fields(self):
        self.assertEqual(CONFIG["default_agent"], "deepseek-manager")
        self.assertEqual(CONFIG["model"], "deepseek/deepseek-flash")
        self.assertEqual(set(CONFIG["agents"]), set(PROFILES))
        for name, (model, effort) in PROFILES.items():
            with self.subTest(agent=name):
                profile = CONFIG["agents"][name]
                self.assertEqual(profile["mode"], "primary" if name == CONFIG["default_agent"] else "subagent")
                self.assertEqual(profile["model"], f"deepseek/{model}#ds-{effort}")
                self.assertNotIn("request", profile)
                variants = CONFIG["providers"]["deepseek"]["models"][model]["variants"]
                self.assertEqual(len({v["id"] for v in variants}), len(variants))
                variant = next(v for v in variants if v["id"] == f"ds-{effort}")
                self.assertEqual(variant["body"], dict(thinking=dict(type="enabled"), reasoning_effort=effort))

    def test_permission_rules_keep_native_roles_and_order(self):
        self.assertEqual(CONFIG["permissions"], [
            rule("shell", "*", "ask"), rule("external_directory", "*", "ask"),
        ])
        profiles = CONFIG["agents"]
        manager_rules = profiles[CONFIG["default_agent"]]["permissions"]
        self.assertEqual(manager_rules[0], rule("subagent", "*", "deny"))
        expected_workers = set(PROFILES) - {CONFIG["default_agent"]}
        self.assertCountEqual(manager_rules[1:], [rule("subagent", n, "allow") for n in expected_workers])
        for name in expected_workers:
            with self.subTest(agent=name):
                permissions = profiles[name]["permissions"]
                if name in {"deepseek-reviewer", "deepseek-decision"}:
                    self.assertEqual(permissions, [
                        rule("*", "*", "deny"), rule("read", "*", "allow"),
                        rule("external_directory", "*", "deny"),
                        rule("read", "**/.env*", "deny"), rule("read", ".env*", "deny"),
                    ])
                else:
                    self.assertEqual(permissions, [rule("subagent", "*", "deny")])

    def test_package_does_not_enable_efficiency_hooks_or_plugins(self):
        self.assertFalse({"plugins", "plugin", "experimental"} & CONFIG.keys())
        self.assertFalse(list((ROOT / "project/.opencode").glob("plugins/*")))

    def test_direct_api_rate_book_is_not_a_model_config(self):
        rows = re.findall(
            r"^\| `(deepseek-[\w-]+)` \|[^|]+\|[^|]+\|[^|]+\|[^|]+\|([^|]+)\|([^|]+)\|$",
            (SKILL / "references/rates.md").read_text(), re.M,
        )
        self.assertEqual(len(rows), 2)
        self.assertEqual({r[0] for r in rows}, {v[0] for v in PROFILES.values()})
        for _, raw_off_peak, raw_peak in rows:
            off_peak = tuple(map(float, raw_off_peak.split("/")))
            peak = tuple(map(float, raw_peak.split("/")))
            self.assertEqual(len(off_peak), 3)
            self.assertEqual(peak, tuple(2 * v for v in off_peak))



if __name__ == "__main__":
    unittest.main(verbosity=2)
