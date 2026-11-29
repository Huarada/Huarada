"""Rode com: python -m unittest discover -s scripts"""

import unittest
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

    def test_streaks(self):
        self.assertEqual(bp.streaks([1, 2, 0, 1, 1, 3, 0]), (5, 3))
        self.assertEqual(bp.streaks([]), (0, 0))

    def test_pr_types_read_conventional_prefixes(self):
        titles = ["feat(x): a", "Fix: b", "fix!: c", "docs(y)!: d", "Update e", "ci: f"]
        self.assertEqual(bp.pr_types(titles), [1, 2, 0, 0, 1])

    def test_private_repositories_are_never_counted(self):
        def entry(name, private):
            return {"repository": {"name": name, "isPrivate": private}, "contributions": {"totalCount": 3}}

        self.assertEqual(bp.public_counts([entry("a", False), entry("b", True)]), {"a": 3})

    def test_grade_matches_github_readme_stats(self):
        self.assertEqual(bp.grade(0, 0, 0, 0, 0, 0), ("C", 100))
        self.assertEqual(bp.grade(250, 50, 25, 2, 50, 10), ("B+", 50))
        self.assertEqual(bp.grade(10**5, 10**5, 10**5, 10**5, 10**6, 10**6)[0], "S")

    def test_language_shares_group_the_rest(self):
        def repo(*sizes):
            return {"languages": {"edges": [{"size": s, "node": {"name": n}} for n, s in sizes]}}

        repos = {name: repo() for name in bp.PROJECTS}
        self.assertEqual(bp.language_shares(repos), [])
        repos["FLAMSA"] = repo(("A", 50), ("B", 20), ("C", 10), ("D", 8), ("E", 7), ("F", 3), ("G", 2))
        self.assertEqual(bp.language_shares(repos)[0], ("A", 50))
        self.assertEqual(bp.language_shares(repos)[-1], (None, 5))

    def test_svgs_are_valid_xml_even_without_activity(self):
        for c in bp.THEMES.values():
            for t in bp.TEXT.values():
                ET.fromstring(bp.hero_svg(c, t))
                ET.fromstring(bp.stats_svg(c, t, [0] * 5, "C", 100))
                ET.fromstring(bp.languages_svg(c, t, [("C & <C++>", 90), (None, 10)]))
                ET.fromstring(bp.overview_svg(c, t, [], [], 0, 0, []))
                ET.fromstring(bp.overview_svg(c, t, [("r", 2)], [1], 1, 1, ["feat: a"]))
                for count in (0, 1, 250):
                    ET.fromstring(bp.activity_svg(c, t, [("2026-01-04", count)], count, 0))


if __name__ == "__main__":
    unittest.main()
