"""Keep the localized profile presentation usable in GitHub's mobile Markdown viewer."""

import unittest
from pathlib import Path

PROJECTS = (
    "adr-guard",
    "Dapper-FluentMap",
    "ReliableWebhooks",
    "dotnet-observability-lab",
    "complexity-analyzers",
)
BOARD_URL = "https://github.com/users/rodri-oliveira-dev/projects/1/views/1"


class ProfileReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = {
            "pt": Path("README.pt.md").read_text(encoding="utf-8"),
            "en": Path("README.md").read_text(encoding="utf-8"),
            "es": Path("README.es.md").read_text(encoding="utf-8"),
        }

    def test_localized_versions_use_a_single_column_project_layout(self):
        for language, content in self.documents.items():
            with self.subTest(language=language):
                self.assertNotIn("| --- |", content)
                self.assertEqual(content.count("### ["), len(PROJECTS))
                self.assertNotIn("github-stats-extended.vercel.app", content)
                self.assertNotIn(BOARD_URL, content)
                self.assertIn('src="assets/brand/ro-architect-mark.light.svg"', content)

    def test_project_highlights_are_present_and_consistently_ordered(self):
        for language, content in self.documents.items():
            with self.subTest(language=language):
                positions = [
                    content.index(f"https://github.com/rodri-oliveira-dev/{project})")
                    for project in PROJECTS
                ]
                self.assertEqual(positions, sorted(positions))
                self.assertLess(content.index("## Engenharia .NET"), positions[0])
                self.assertNotIn("repo2c4", content.lower())
                self.assertIn("Henk Mollema", content)

    def test_each_language_links_to_an_available_contributions_catalog(self):
        self.assertIn("(docs/open-source-contributions.md)", self.documents["pt"])
        self.assertIn("(docs/open-source-contributions.en.md)", self.documents["en"])
        self.assertIn("(docs/open-source-contributions.es.md)", self.documents["es"])
        self.assertIn("[English](README.md)", self.documents["pt"])
        self.assertIn("[English](README.md)", self.documents["es"])
        self.assertIn("[Português](README.pt.md)", self.documents["en"])
        self.assertIn("[Português](README.pt.md)", self.documents["es"])
        self.assertTrue(self.documents["en"].startswith("**English**"))

    def test_spanish_readme_links_to_spanish_case_studies(self):
        for slug in ("engenharia-dotnet", "adr-guard", "dapper-fluentmap", "reliable-webhooks", "dotnet-observability-lab"):
            self.assertIn(
                f"https://rodrioliveira.com/es/case-studies/{slug}/",
                self.documents["es"],
            )

    def test_professional_links_and_governance_remain_available(self):
        common = (
            "https://www.linkedin.com/in/rodri-oliveira-dev",
            "https://www.nuget.org/profiles/rodri-oliveira-dev",
            "https://github.com/rodri-oliveira-dev/.github",
        )
        for language, content in self.documents.items():
            with self.subTest(language=language):
                locale = "" if language == "pt" else f"{language}/"
                self.assertIn(f"https://rodrioliveira.com/{locale})", content)
                for url in common:
                    self.assertIn(url, content)
        self.assertIn("Café com código", self.documents["pt"])
        self.assertIn("https://dev.to/rodri-oliveira-dev", self.documents["en"])


if __name__ == "__main__":
    unittest.main()
