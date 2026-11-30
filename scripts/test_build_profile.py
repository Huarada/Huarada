"""Rode com: python -m unittest discover -s scripts"""

import unittest
import shutil
import tempfile
from pathlib import Path
from unittest.mock import patch
import xml.etree.ElementTree as ET

import build_profile as bp


class BuildProfileTest(unittest.TestCase):
    def test_latest_adr_uses_the_number_not_the_position(self):
        text = "## ADR-009 — Old\n### ADR-0190 - Publish: finite pulses\n### ADR-0155 - Late\n"
        self.assertEqual(
            bp.latest_adr(text),
            ("0190", "Publish: finite pulses", "adr-0190---publish-finite-pulses"),
        )
        with self.assertRaises(ValueError):
            bp.latest_adr("### ADR-XXXX — <short title>")

    def test_external_titles_cannot_inject_markup(self):
        self.assertEqual(bp.md("<img> [x](y) | a_b"), r"&lt;img&gt; \[x\](y) \| a\_b")

    def test_replace_section_keeps_the_rest_and_requires_markers(self):
        readme = "a\n<!-- x:start -->\nold\n<!-- x:end -->\nb"
        self.assertEqual(
            bp.replace_section(readme, "x", r"\1 new"),
            "a\n<!-- x:start -->\n\\1 new\n<!-- x:end -->\nb",
        )
        with self.assertRaises(ValueError):
            bp.replace_section("no markers", "x", "new")

    def test_medium_list_keeps_only_medium_links(self):
        feed = (
            "<rss><channel><item><title>A [b]</title><link>https://medium.com/@u/a?source=rss</link></item>"
            "<item><title>C</title><link>https://example.com/medium.com/c</link></item></channel></rss>"
        )
        self.assertEqual(bp.medium_list(feed), r"- [A \[b\]](https://medium.com/@u/a)")
        with self.assertRaises(ValueError):
            bp.medium_list("<rss/>")

    def test_dates_follow_the_language_and_sao_paulo_time(self):
        iso = "2026-11-28T01:32:41Z"
        self.assertEqual(bp.day(iso, bp.TEXT["en"]), "Nov 27, 2026")
        self.assertEqual(bp.day(iso, bp.TEXT["pt"]), "27/11/2026")

    def test_both_languages_have_the_same_texts(self):
        en, pt = bp.TEXT["en"], bp.TEXT["pt"]
        self.assertEqual(en.keys(), pt.keys())
        for key, value in en.items():
            if isinstance(value, list):
                self.assertEqual(len(value), len(pt[key]), key)

    def test_private_repositories_are_never_counted(self):
        def entry(name, private):
            return {"repository": {"name": name, "isPrivate": private}, "contributions": {"totalCount": 3}}

        self.assertEqual(bp.public_counts([entry("a", False), entry("b", True)]), {"a": 3})

    def test_pr_topics_keep_unknown_titles_in_the_denominator(self):
        titles = ["feat(api): new", "FIX!: bug", "test: check", "refactor(core)!: simplify", "docs: guide", "ci: build", "Update README"]
        self.assertEqual(bp.pr_types(titles), [1, 1, 1, 1, 1])
        svg = bp.pr_focus_svg(bp.THEMES["dark"], bp.TEXT["en"], titles)
        root = ET.fromstring(svg)
        self.assertIn("Other: 29%", svg)
        self.assertIn("Sample of 7", svg)
        self.assertIn("Features: 1 (14.3%)", root.find("{http://www.w3.org/2000/svg}desc").text)

    def test_svgs_are_valid_xml_even_without_activity(self):
        for c in bp.THEMES.values():
            for t in bp.TEXT.values():
                for mobile in (False, True):
                    svg = bp.hero_svg(c, t, mobile)
                    ET.fromstring(svg)
                    self.assertNotIn("<text", svg)
                    self.assertIn("hero-desc", svg)
                ET.fromstring(bp.stats_svg(c, t, [0] * 4))
                ET.fromstring(bp.pr_focus_svg(c, t, []))
                ET.fromstring(bp.pr_focus_svg(c, t, ["feat: a", "fix: b", "ci: c"]))
                for count in (0, 1, 250):
                    ET.fromstring(bp.activity_svg(c, t, [("2026-01-04", count)], count, 0))


    def test_daily_update_preserves_editorial_content_and_builds_all_variants(self):
        data = {
            "user": {
                "contributionsCollection": {
                    "commits": [],
                    "contributionCalendar": {
                        "totalContributions": 0,
                        "weeks": [{"contributionDays": [{"date": "2026-11-30", "contributionCount": 0}]}],
                    },
                },
                "prs": {"byRepo": []},
            },
            "merged": {"issueCount": 0, "nodes": []},
            "opened": {"issueCount": 0},
        }
        def fetch(url):
            if "medium.com" in url:
                raise OSError("offline feed")
            return "## ADR-001 — A documented decision"

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(bp.ROOT / "scripts/banners", root / "scripts/banners")
            original = {}
            for t in bp.TEXT.values():
                original[t["readme"]] = (bp.ROOT / t["readme"]).read_text(encoding="utf-8")
                (root / t["readme"]).write_text(original[t["readme"]], encoding="utf-8")
            with patch.object(bp, "ROOT", root), patch.object(bp, "fetch_github", return_value=data), patch.object(bp, "fetch", side_effect=fetch), patch.dict(bp.os.environ, {"GITHUB_TOKEN": "test"}):
                bp.main()
                for t in bp.TEXT.values():
                    updated = (root / t["readme"]).read_text(encoding="utf-8")
                    # Everything outside dynamic markers is editorial and must survive.
                    strip = lambda s: bp.re.sub(r"<!-- (\w+):start -->.*?<!-- \1:end -->", "", s, flags=bp.re.S)
                    self.assertEqual(strip(updated), strip(original[t["readme"]]))
                    self.assertEqual(updated.count("### ProfessorVGC"), 1)
                    self.assertNotIn("PLACEHOLDER", updated)
                    self.assertIn("e98f6bcafec8", updated)  # Medium failure preserves the article.
                for lang in bp.TEXT:
                    for theme in bp.THEMES:
                        for variant in ("hero", "hero-mobile", "stats", "activity", "pr-focus"):
                            name = f"hero-{lang}-mobile" if variant == "hero-mobile" else f"{variant}-{lang}"
                            ET.parse(root / f"assets/{name}-{theme}.svg")


if __name__ == "__main__":
    unittest.main()
