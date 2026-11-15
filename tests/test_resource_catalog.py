"""验证只读资源检索的参数、解析、排序与路径边界。"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOT = PROJECT_ROOT / "src" / "design-system"
SCRIPT_PATH = SKILL_ROOT / "scripts" / "resource_catalog.py"
LIBRARY_ROOT = SKILL_ROOT / "references" / "library"
TEMP_ROOT = PROJECT_ROOT / ".temp" / "tests"

EXTERNAL_MARKER = "This catalogue entry advertises the skill in Open Design"


def _load_catalog_module():
    spec = importlib.util.spec_from_file_location(
        "resource_catalog_under_test", SCRIPT_PATH
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load resource_catalog module")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


catalog = _load_catalog_module()


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, data: object) -> None:
    write_text(path, json.dumps(data, ensure_ascii=False, indent=2))


def invoke(argv, root):
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = catalog.main(argv, root=root)
    return code, stdout.getvalue(), stderr.getvalue()


def make_library_root():
    root = Path(tempfile.mkdtemp(prefix="catalog_fixture_", dir=str(TEMP_ROOT)))
    library = root / "references" / "library"
    for directory in (
        "design-systems",
        "skills",
        "templates",
        "image-prompts",
        "video-prompts",
        "craft",
    ):
        (library / directory).mkdir(parents=True, exist_ok=True)
    return root


def build_fixture_root():
    TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    root = make_library_root()
    library = root / "references" / "library"

    write_json(
        library / "design-systems" / "alpha" / "manifest.json",
        {
            "schemaVersion": "od-design-system-project/v1",
            "id": "alpha",
            "name": "Alpha",
            "category": "Product",
            "description": "Alpha product design system.",
            "files": {"design": "DESIGN.md", "tokens": "tokens.css"},
        },
    )
    write_text(
        library / "design-systems" / "alpha" / "DESIGN.md",
        "# Design System Inspired by Alpha\n\n"
        "> Category: Product\n"
        "> Alpha product system.\n\n"
        "Alpha uses a strict grid and restrained color.\n",
    )
    write_text(
        library / "design-systems" / "beta" / "DESIGN.md",
        "# Beta Editorial\n\n"
        "> Category: Media\n\n"
        "Beta is a warm editorial system for long-form reading.\n",
    )
    write_text(
        library / "design-systems" / "_schema" / "AGENTS.md",
        "# Schema\n\nNot a design system.\n",
    )
    write_text(library / "design-systems" / "README.md", "# Design systems\n")

    outside_design = root.parent / f"{root.name}_outside_design"
    write_text(outside_design / "DESIGN.md", "# Outside Leak\n\nShould not appear.\n")
    os.symlink(outside_design, library / "design-systems" / "outside")

    write_text(
        library / "skills" / "internal-skill" / "SKILL.md",
        "---\n"
        "name: internal-skill\n"
        "description: |\n"
        "  Handles internal layout work.\n"
        "  Use for fixture searches.\n"
        "triggers:\n"
        '  - "internal layout"\n'
        '  - "内部布局"\n'
        'tags: ["layout", "内部"]\n'
        "od:\n"
        "  mode: prototype\n"
        "  category: internal\n"
        "  scenario: fixture\n"
        "---\n\n"
        "# Internal Skill\n\n"
        "Internal workflow body.\n",
    )
    write_text(
        library / "skills" / "external-skill" / "SKILL.md",
        "---\n"
        "name: external-skill\n"
        "description: An advertised external workflow.\n"
        "triggers:\n"
        '  - "external workflow"\n'
        "od:\n"
        "  mode: design-system\n"
        "  category: external\n"
        "---\n\n"
        "# external-skill\n\n"
        "This catalogue entry advertises the skill in Open Design so the agent\n"
        "discovers it during planning.\n",
    )
    write_text(
        library / "skills" / "cn-card" / "SKILL.md",
        "---\n"
        "name: cn-card\n"
        "zh_name: 中文卡片\n"
        "zh_description: 中文卡片说明\n"
        "description: Chinese card fixture.\n"
        "triggers:\n"
        '  - "小红书"\n'
        'tags: ["中文"]\n'
        "od:\n"
        "  mode: image\n"
        "---\n\n"
        "# 中文卡片\n\n"
        "中文卡片正文。\n",
    )
    outside_skill = root.parent / f"{root.name}_outside_skill"
    write_text(
        outside_skill / "SKILL.md",
        "---\nname: outside-skill\ndescription: Outside skill.\n---\n",
    )
    os.symlink(outside_skill, library / "skills" / "outside-skill")
    leak_skill = library / "skills" / "leak-file"
    leak_skill.mkdir(parents=True, exist_ok=True)
    os.symlink(outside_skill / "SKILL.md", leak_skill / "SKILL.md")

    write_text(
        library / "templates" / "template-one" / "SKILL.md",
        "---\n"
        "name: template-one\n"
        "description: |\n"
        "  Fixture template for editorial pages.\n"
        "triggers:\n"
        '  - "fixture template"\n'
        "od:\n"
        "  mode: deck\n"
        "  scenario: marketing\n"
        "---\n\n"
        "# Template One\n\n"
        "Template body.\n",
    )
    write_json(
        library / "templates" / "template-one" / "template.json",
        {
            "slug": "template-one",
            "name": "Template One Display",
            "tagline": "A bright fixture deck.",
            "mood": ["bright"],
            "tone": ["clear"],
            "occasion": ["demo"],
            "scheme": "light",
            "best_for": "Fixture demos.",
        },
    )
    write_json(
        library / "image-prompts" / "image-one.json",
        {
            "id": "image-one",
            "title": "Image One",
            "summary": "A poster concept for a Chinese 海报 fixture.",
            "category": "Poster",
            "tags": ["poster", "海报"],
            "surface": "image",
        },
    )
    write_text(library / "image-prompts" / "image-one.preview.png", "not an image")
    write_json(
        library / "video-prompts" / "video-two.json",
        {
            "id": "video-two",
            "title": "Video Two",
            "summary": "A lego animation fixture.",
            "category": "Animation",
            "tags": ["lego"],
            "surface": "video",
        },
    )
    write_text(library / "craft" / "README.md", "# Craft\n")
    return root


def build_broken_root():
    TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    root = make_library_root()
    library = root / "references" / "library"
    write_text(
        library / "design-systems" / "broken" / "DESIGN.md",
        "# Broken\n\n> Category: Test\n\nBroken manifest fixture.\n",
    )
    write_text(
        library / "design-systems" / "broken" / "manifest.json",
        '{"schemaVersion": "od-design-system-project/v1", "id": ',
    )
    return root


def build_empty_root():
    TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    return Path(tempfile.mkdtemp(prefix="catalog_empty_", dir=str(TEMP_ROOT)))


def real_library_counts():
    design_systems = 0
    for directory in (LIBRARY_ROOT / "design-systems").iterdir():
        if directory.name.startswith((".", "_")) or not directory.is_dir():
            continue
        if (directory / "DESIGN.md").is_file():
            design_systems += 1

    skills = 0
    external = 0
    for directory in (LIBRARY_ROOT / "skills").iterdir():
        if directory.name.startswith((".", "_")) or not directory.is_dir():
            continue
        skill_file = directory / "SKILL.md"
        if not skill_file.is_file():
            continue
        skills += 1
        if EXTERNAL_MARKER in skill_file.read_text(encoding="utf-8"):
            external += 1

    templates = 0
    for directory in (LIBRARY_ROOT / "templates").iterdir():
        if directory.name.startswith((".", "_")) or not directory.is_dir():
            continue
        template_file = directory / "SKILL.md"
        if not template_file.is_file():
            continue
        templates += 1
        if EXTERNAL_MARKER in template_file.read_text(encoding="utf-8"):
            external += 1

    def json_count(directory_name):
        return sum(
            1
            for path in (LIBRARY_ROOT / directory_name).iterdir()
            if path.is_file()
            and path.suffix.casefold() == ".json"
            and not path.name.startswith((".", "_"))
        )

    return {
        "design-system": design_systems,
        "skill": skills,
        "template": templates,
        "image": json_count("image-prompts"),
        "video": json_count("video-prompts"),
        "external-reference": external,
    }


class FixtureCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = build_fixture_root()
        cls.instance = catalog.Catalog(cls.root)

    def test_stats_counts_valid_fixture_resources(self):
        stats = self.instance.stats()
        counts = stats["counts"]
        self.assertEqual(counts["design-system"], 2)
        self.assertEqual(counts["skill"], 3)
        self.assertEqual(counts["template"], 1)
        self.assertEqual(counts["image"], 1)
        self.assertEqual(counts["video"], 1)
        self.assertEqual(counts["external-reference"], 1)
        self.assertEqual(counts["total"], 8)
        self.assertAlmostEqual(stats["external_reference_ratio"], 1 / 8, places=4)
        self.assertEqual(stats["external_reference_ratio_basis"], "total")

    def test_external_template_ratio_without_skills(self):
        root = make_library_root()
        template = root / "references/library/templates/external/SKILL.md"
        write_text(template, "# External\n\n" + EXTERNAL_MARKER + "\n")
        stats = catalog.Catalog(root).stats()
        self.assertEqual(stats["counts"]["skill"], 0)
        self.assertEqual(stats["counts"]["template"], 1)
        self.assertEqual(stats["external_reference_ratio"], 1.0)
        self.assertEqual(stats["external_reference_ratio_basis"], "total")

    def test_empty_library_ratio(self):
        stats = catalog.Catalog(make_library_root()).stats()
        self.assertEqual(stats["counts"]["total"], 0)
        self.assertEqual(stats["external_reference_ratio"], 0.0)

    def test_symlink_cycles_are_skipped(self):
        root = build_fixture_root()
        skills = root / "references/library/skills"
        loop = skills / "directory-loop"
        loop.symlink_to(loop, target_is_directory=True)
        file_loop = skills / "file-loop" / "SKILL.md"
        file_loop.parent.mkdir()
        file_loop.symlink_to(file_loop)
        code, stdout, stderr = invoke(["stats", "--json"], root=root)
        self.assertEqual(code, 0, stderr)
        self.assertEqual(json.loads(stdout)["counts"]["skill"], 3)

    def test_manifest_path_cannot_read_another_resource(self):
        root = build_fixture_root()
        brand = root / "references/library/design-systems/alpha"
        write_json(brand / "manifest.json", {
            "name": "Alpha", "files": {"design": "../../skills/external-skill/SKILL.md"},
        })
        entry = catalog.Catalog(root).search("alpha", kind="design-system")[0]
        self.assertEqual((root / entry.path).resolve(), (brand / "DESIGN.md").resolve())

    def test_design_summary_is_extracted_from_leading_quote(self):
        root = make_library_root()
        brand = root / "references/library/design-systems/quote"
        description = "清晰的产品层级和紧凑布局。"
        write_text(brand / "DESIGN.md", "# Quote\n\n> Category: Product\n> " + description + "\n\n## Color\n")
        write_json(brand / "manifest.json", {"description": "资源包说明"})
        entry = catalog.Catalog(root).search("quote", kind="design-system")[0]
        self.assertEqual(entry.description, description)
        self.assertEqual(entry.category, "Product")

    def test_missing_manifest_design_system_uses_markdown(self):
        results = self.instance.search("beta", kind="design-system")
        self.assertEqual(results[0].id, "beta")
        self.assertEqual(results[0].name, "Beta Editorial")
        self.assertEqual(results[0].category, "Media")
        self.assertTrue(results[0].description)
        self.assertEqual(results[0].status, "bundled-reference")
        self.assertTrue((self.root / results[0].path).is_file())

    def test_frontmatter_description_triggers_and_tags(self):
        results = self.instance.search("internal-skill", kind="skill")
        entry = results[0]
        self.assertTrue(entry.description)
        self.assertEqual(entry.triggers, ("internal layout", "内部布局"))
        self.assertEqual(entry.tags, ("layout", "内部"))

    def test_external_directory_stub_is_classified(self):
        results = self.instance.search("external workflow", kind="skill")
        self.assertEqual(results[0].id, "external-skill")
        self.assertEqual(results[0].status, "external-reference")
        self.assertTrue((self.root / results[0].path).is_file())

    def test_chinese_query_matches_existing_metadata(self):
        ids = [entry.id for entry in self.instance.search("小红书", limit=20)]
        self.assertIn("cn-card", ids)

    def test_exact_id_ranks_first(self):
        results = self.instance.search("template-one", kind="template")
        self.assertEqual(results[0].id, "template-one")
        self.assertEqual(results[0].name, "Template One Display")

    def test_limit_restricts_results(self):
        results = self.instance.search("fixture", limit=1)
        self.assertEqual(len(results), 1)

    def test_unknown_query_returns_empty_result(self):
        self.assertEqual(self.instance.search("no-such-resource-xyz"), [])

    def test_blank_query_and_invalid_limit_are_rejected(self):
        with self.assertRaises(catalog.CatalogError):
            self.instance.search("   ")
        with self.assertRaises(catalog.CatalogError):
            self.instance.search("fixture", limit=0)
        with self.assertRaises(catalog.CatalogError):
            self.instance.search("fixture", limit=51)

    def test_external_symlinks_are_not_followed(self):
        self.assertEqual(self.instance.search("outside"), [])
        self.assertEqual(self.instance.search("leak"), [])
        for entry in self.instance.entries():
            self.assertFalse(Path(entry.path).is_absolute())
            self.assertNotIn("..", Path(entry.path).parts)
            resolved = (self.root / entry.path).resolve()
            self.assertTrue(resolved.is_file())
            resolved.relative_to(self.root.resolve())

    def test_cli_json_protocol(self):
        code, stdout, stderr = invoke(
            ["search", "beta", "--kind", "design-system", "--json"],
            root=self.root,
        )
        self.assertEqual(code, 0, stderr)
        payload = json.loads(stdout)
        self.assertIn("results", payload)
        self.assertEqual(payload["count"], 1)
        result = payload["results"][0]
        for field in (
            "kind",
            "id",
            "name",
            "description",
            "path",
            "status",
            "category",
            "tags",
            "triggers",
        ):
            self.assertIn(field, result)
        self.assertTrue((self.root / result["path"]).is_file())

    def test_cli_stats_json_protocol(self):
        code, stdout, stderr = invoke(["stats", "--json"], root=self.root)
        self.assertEqual(code, 0, stderr)
        payload = json.loads(stdout)
        self.assertIn("counts", payload)
        self.assertEqual(payload["counts"]["skill"], 3)

    def test_cli_unknown_query_exits_normally(self):
        code, stdout, stderr = invoke(
            ["search", "no-such-resource-xyz", "--json"], root=self.root
        )
        self.assertEqual(code, 0, stderr)
        payload = json.loads(stdout)
        self.assertEqual(payload["results"], [])

    def test_cli_rejects_blank_query_and_limit(self):
        code, _, stderr = invoke(["search", "   "], root=self.root)
        self.assertEqual(code, 2)
        self.assertTrue(stderr)

        code, _, stderr = invoke(
            ["search", "fixture", "--limit", "0"], root=self.root
        )
        self.assertEqual(code, 2)
        self.assertTrue(stderr)

        code, _, stderr = invoke(
            ["search", "fixture", "--limit", "51"], root=self.root
        )
        self.assertEqual(code, 2)
        self.assertTrue(stderr)

    def test_cli_has_no_user_directory_parameter(self):
        code, _, stderr = invoke(
            ["search", "alpha", "--root", str(self.root)], root=self.root
        )
        self.assertEqual(code, 2)
        self.assertTrue(stderr)

    def test_cli_reports_malformed_json_with_nonzero_exit(self):
        broken = build_broken_root()
        with self.assertRaises(catalog.CatalogError) as raised:
            catalog.Catalog(broken).stats()
        self.assertIsNotNone(raised.exception.path)
        self.assertEqual(raised.exception.path.name, "manifest.json")
        code, _, stderr = invoke(["stats"], root=broken)
        self.assertEqual(code, 2)
        self.assertTrue(stderr)

    def test_missing_library_is_reported(self):
        empty = build_empty_root()
        with self.assertRaises(catalog.CatalogError):
            catalog.Catalog(empty).stats()


@unittest.skipUnless(LIBRARY_ROOT.is_dir(), "resource library is not available")
class RealCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.instance = catalog.Catalog()

    def test_real_design_system_search(self):
        results = self.instance.search("linear", kind="design-system")
        self.assertTrue(results)
        self.assertEqual(results[0].id, "linear-app")
        self.assertEqual(results[0].status, "bundled-reference")
        self.assertTrue((SKILL_ROOT / results[0].path).is_file())

    def test_real_external_skill_search(self):
        results = self.instance.search("design review", kind="skill")
        self.assertTrue(results)
        first = results[0]
        self.assertEqual(first.id, "design-review")
        self.assertEqual(first.status, "external-reference")
        self.assertTrue((SKILL_ROOT / first.path).is_file())

    def test_real_template_search(self):
        results = self.instance.search("blog", kind="template")
        self.assertTrue(results)
        self.assertIn("blog-post", [entry.id for entry in results])
        self.assertTrue((SKILL_ROOT / results[0].path).is_file())

    def test_real_image_search(self):
        results = self.instance.search("infographic", kind="image")
        self.assertTrue(results)
        self.assertEqual(results[0].kind, "image")
        self.assertTrue((SKILL_ROOT / results[0].path).is_file())

    def test_real_video_search(self):
        results = self.instance.search("lego", kind="video")
        self.assertTrue(results)
        self.assertEqual(results[0].id, "3d-animated-boy-building-lego")
        self.assertTrue((SKILL_ROOT / results[0].path).is_file())

    def test_real_exact_id_priority(self):
        design_systems = self.instance.search("linear-app", kind="design-system")
        self.assertEqual(design_systems[0].id, "linear-app")
        skills = self.instance.search("design-review", kind="skill")
        self.assertEqual(skills[0].id, "design-review")

    def test_real_chinese_query(self):
        ids = [
            entry.id
            for entry in self.instance.search("小红书", limit=20)
        ]
        self.assertIn("card-xiaohongshu", ids)
        self.assertTrue(self.instance.search("幻灯片"))

    def test_real_unknown_query(self):
        self.assertEqual(self.instance.search("zzzz-no-such-resource-zzzz"), [])

    def test_real_limit(self):
        self.assertEqual(len(self.instance.search("design", limit=1)), 1)
        self.assertLessEqual(len(self.instance.search("design", limit=50)), 50)

    def test_real_stats_matches_direct_counts(self):
        expected = real_library_counts()
        counts = self.instance.stats()["counts"]
        for kind, value in expected.items():
            self.assertEqual(counts[kind], value, kind)
        self.assertGreater(counts["external-reference"], 0)
        self.assertLess(counts["external-reference"], counts["skill"])

    def test_real_paths_are_relative_and_exist(self):
        for entry in self.instance.entries():
            path = Path(entry.path)
            self.assertFalse(path.is_absolute())
            self.assertNotIn("..", path.parts)
            self.assertTrue((SKILL_ROOT / path).is_file())
            (SKILL_ROOT / path).resolve().relative_to(SKILL_ROOT.resolve())

    def test_real_cli_from_different_cwd(self):
        completed = subprocess.run(
            [
                sys.executable,
                str(SCRIPT_PATH),
                "search",
                "linear",
                "--kind",
                "design-system",
                "--json",
            ],
            cwd=str(TEMP_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertTrue(payload["results"])
        self.assertTrue(
            (SKILL_ROOT / payload["results"][0]["path"]).is_file()
        )


if __name__ == "__main__":
    unittest.main()
