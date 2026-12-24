"""Isolated course-contract regressions; never modify repository course files."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import quote

from verify_learning_path import validate_links, validate_manifest


class LearningPathContractTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.root = self.base / "repo"
        self.course = self.root / "docs/learning"
        self.course.mkdir(parents=True)
        (self.root / "evidence").mkdir()
        self.write(self.root / "evidence/concepts.json", json.dumps({
            "concepts": [{"id": "memory-boundary"}, {"id": "provenance"}]
        }))
        self.write(self.root / "docs/repository-upgrade-plan.md", "# Plan\n")
        self.write(self.root / "docs/agent-memory-survey.md", "# Survey\n")
        self.data = {
            "run_mode": "synthetic_mechanism",
            "concept_registry": "../../evidence/concepts.json",
            "lessons": [],
        }
        for number in range(15):
            ident = f"{number:02}"
            chapter = f"{ident}-lesson.md"
            self.write(self.course / chapter, f"# Unit {ident}\n")
            self.data["lessons"].append({
                "id": ident,
                "path": chapter,
                "prerequisites": [f"{number - 1:02}"] if number else [],
                "concepts": ["memory-boundary"],
                "lab": ident if number else None,
                "optional": number in (13, 14),
            })
        self.source = self.course / "01-lesson.md"

    @staticmethod
    def write(path, body):
        path.write_text(body, encoding="utf-8")

    def manifest_errors(self, data=None):
        return "\n".join(validate_manifest(self.data if data is None else data, self.root))

    def link_errors(self):
        errors, _ = validate_links(self.root)
        return "\n".join(errors)

    def make_symlink(self, link, target):
        try:
            link.symlink_to(target)
        except (OSError, NotImplementedError) as error:
            self.skipTest(f"symlinks unavailable on this platform: {error}")

    def test_valid_curriculum(self):
        self.assertEqual(self.manifest_errors(), "")

    def test_prerequisite_cycles(self):
        for dependencies in (["00"], ["02"]):
            with self.subTest(dependencies=dependencies):
                data = copy.deepcopy(self.data)
                data["lessons"][0]["prerequisites"] = dependencies
                self.assertIn("cyclic prerequisites", self.manifest_errors(data))

    def test_unknown_prerequisite(self):
        self.data["lessons"][2]["prerequisites"] = ["missing"]
        self.assertIn("unresolved prerequisite", self.manifest_errors())

    def test_missing_or_empty_concept(self):
        for concepts in (["not-in-registry"], []):
            with self.subTest(concepts=concepts):
                self.data["lessons"][1]["concepts"] = concepts
                self.assertIn("unresolved concept", self.manifest_errors())

    def test_missing_chapter_file(self):
        (self.course / "02-lesson.md").unlink()
        self.assertIn("02: invalid chapter path", self.manifest_errors())

    def test_missing_concept_registry(self):
        self.data["concept_registry"] = "../../evidence/missing.json"
        self.assertTrue(self.manifest_errors())

    def test_duplicate_lesson_id(self):
        self.data["lessons"].append(copy.deepcopy(self.data["lessons"][1]))
        self.assertIn("duplicate lesson id", self.manifest_errors())

    def test_duplicate_chapter_path(self):
        self.data["lessons"][2]["path"] = "01-lesson.md"
        self.assertIn("duplicate path", self.manifest_errors())

    def test_chapter_path_must_stay_in_course(self):
        outside_course = self.root / "docs/other.md"
        outside_repo = self.base / "outside.md"
        self.write(outside_course, "# Other\n")
        self.write(outside_repo, "# Outside\n")
        for chapter in ("../other.md", "../../../outside.md", str(outside_repo)):
            with self.subTest(chapter=chapter):
                self.data["lessons"][2]["path"] = chapter
                self.assertIn("invalid chapter path", self.manifest_errors())

    def test_chapter_symlink_cannot_escape_course(self):
        outside = self.base / "outside.md"
        self.write(outside, "# Outside\n")
        self.make_symlink(self.course / "linked.md", outside)
        self.data["lessons"][2]["path"] = "linked.md"
        self.assertIn("invalid chapter path", self.manifest_errors())

    def test_concept_registry_cannot_escape_repository(self):
        outside = self.base / "outside-concepts.json"
        self.write(outside, json.dumps({"concepts": [{"id": "memory-boundary"}]}))
        self.data["concept_registry"] = "../../../outside-concepts.json"
        self.assertIn("registry escapes repository", self.manifest_errors())

    def test_valid_fragments_duplicate_headings_and_encoded_paths(self):
        target = self.course / "target chapter.md"
        self.write(target, "# Topic\n## Repeat\n## Repeat\n## 数据与时间\n"
                   '<a id="stable-anchor"></a>\n')
        self.write(self.source, "# Unit 01\n"
                   "[same page](#unit-01)\n"
                   "[duplicate](target%20chapter.md#repeat-1)\n"
                   f"[unicode](target%20chapter.md#{quote('数据与时间')})\n"
                   "[explicit](target%20chapter.md#stable-anchor)\n"
                   "[remote](https://example.test/not-a-local-file#missing)\n")
        errors, checked = validate_links(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(checked, 4)

    def test_valid_parent_link_stays_inside_repository(self):
        self.write(self.root / "evidence/README.md", "# Evidence\n")
        self.write(self.source, "[evidence](../../evidence/README.md#evidence)\n")
        self.assertEqual(self.link_errors(), "")

    def test_missing_link_target(self):
        self.write(self.source, "[missing](no-such-chapter.md)\n")
        self.assertIn("missing no-such-chapter.md", self.link_errors())

    def test_missing_fragment(self):
        self.write(self.source, "[missing](02-lesson.md#not-a-heading)\n")
        self.assertIn("missing fragment", self.link_errors())

    def test_fenced_code_headings_are_not_fragments(self):
        target = self.course / "target.md"
        self.write(self.source, "[not rendered](target.md#phantom-heading)\n")
        for fence in ("```", "~~~"):
            with self.subTest(fence=fence):
                self.write(target, f"# Published\n{fence}text\n# Phantom heading\n{fence}\n")
                self.assertIn("missing fragment", self.link_errors())

    def test_html_anchor_inside_code_is_not_a_fragment(self):
        self.write(self.course / "target.md", '# Published\n```html\n<a id="phantom"></a>\n```\n')
        self.write(self.source, "[not rendered](target.md#phantom)\n")
        self.assertIn("missing fragment", self.link_errors())

    def test_existing_links_cannot_escape_repository(self):
        outside = self.base / "outside.md"
        self.write(outside, "# Outside\n")
        for target in ("../../../outside.md#outside", str(outside) + "#outside"):
            with self.subTest(target=target):
                self.write(self.source, f"[outside]({target})\n")
                self.assertTrue(self.link_errors(), "Existing external files must not pass local-link validation")

    def test_link_symlink_cannot_escape_repository(self):
        outside = self.base / "outside.md"
        self.write(outside, "# Outside\n")
        self.make_symlink(self.course / "linked.md", outside)
        self.write(self.source, "[outside](linked.md#outside)\n")
        self.assertTrue(self.link_errors(), "A local symlink must not allow an external target")


if __name__ == "__main__":
    unittest.main()
