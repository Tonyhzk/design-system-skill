"""检查 Skill 路由结构和本地引用，不断言提示词文案。"""

from __future__ import annotations

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1] / "src" / "design-system"
SCENARIOS = ROOT / "scenarios"
REFERENCES = ROOT / "references"
SKILLS = REFERENCES / "library" / "skills"


def documents():
    return [
        ROOT / "SKILL.md",
        REFERENCES / "resource-index.md",
        SKILLS / "README.md",
        *sorted(SCENARIOS.rglob("*.md")),
        *sorted((REFERENCES / "foundations").glob("*.md")),
        *sorted((REFERENCES / "upstream").glob("*.md")),
    ]


def prose(path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    return re.sub(r"^(`{3,}|~{3,}).*?^\1\s*$", "", text, flags=re.M | re.S)


def local_links(path):
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", prose(path)):
        parts = urlsplit(target)
        if parts.scheme or parts.netloc:
            continue
        destination = (path.parent / unquote(parts.path)).resolve() if parts.path else path
        yield destination, unquote(parts.fragment)


def heading_ids(path):
    used = {}
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", prose(path), re.M):
        slug = re.sub(r"[^\w\-\s]", "", heading.lower()).replace(" ", "-")
        index = used.get(slug, 0)
        used[slug] = index + 1
        yield f"{slug}-{index}" if index else slug


class SkillStructureTests(unittest.TestCase):
    def test_entry_metadata_is_present(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        self.assertIsNotNone(match)
        metadata = dict(re.findall(r"^(\w+):\s*(.+)$", match.group(1), re.M))
        self.assertEqual(metadata.get("name"), ROOT.name)
        self.assertTrue(metadata.get("description"))

    def test_every_scene_is_registered_in_entry(self):
        indexes = {path.resolve() for path in SCENARIOS.glob("*/INDEX.md")}
        registered = {
            path for path, _ in local_links(ROOT / "SKILL.md")
            if path.name == "INDEX.md" and path.parent.parent == SCENARIOS
        }
        self.assertTrue(indexes)
        self.assertEqual(registered, indexes)
        self.assertEqual(
            {path.parent for path in indexes},
            {path.resolve() for path in SCENARIOS.iterdir() if path.is_dir()},
        )

    def test_scene_guides_are_reachable_from_their_index(self):
        for index in SCENARIOS.glob("*/INDEX.md"):
            expected = {path.resolve() for path in index.parent.glob("*.md")}
            pending = [index.resolve()]
            visited = set()
            while pending:
                current = pending.pop()
                if current in visited:
                    continue
                visited.add(current)
                pending.extend(
                    path for path, _ in local_links(current)
                    if path.parent == index.parent and path.suffix == ".md"
                    and path.is_file() and path not in visited
                )
            with self.subTest(scene=index.parent.name):
                self.assertEqual(visited, expected)

    def test_skill_catalog_covers_each_entry_with_a_description(self):
        expected = {
            path.parent.name: path.resolve()
            for path in SKILLS.glob("*/SKILL.md")
            if not path.parent.name.startswith((".", "_"))
        }
        listed = []
        for line in (SKILLS / "README.md").read_text(encoding="utf-8").splitlines():
            if not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            entry = re.fullmatch(r"\[([^\]]+)\]\(([^)]+/SKILL\.md)\)", cells[0])
            if entry is None:
                continue
            with self.subTest(skill=entry[1]):
                self.assertEqual(len(cells), 3)
                self.assertTrue(cells[1])
                self.assertTrue(cells[2])
            listed.append((entry[1], (SKILLS / entry[2]).resolve()))
        self.assertEqual(len(listed), len(dict(listed)))
        self.assertEqual(dict(listed), expected)

    def test_local_links_exist_and_stay_inside_skill(self):
        for document in documents():
            for destination, fragment in local_links(document):
                with self.subTest(document=str(document), destination=str(destination)):
                    self.assertTrue(destination.exists())
                    destination.relative_to(ROOT)
                    if fragment and destination.suffix == ".md":
                        self.assertIn(fragment, set(heading_ids(destination)))

    def test_markdown_structure(self):
        for document in documents():
            with self.subTest(document=str(document)):
                self.assertEqual(len(re.findall(r"^#\s+", prose(document), re.M)), 1)
                fence = None
                for line in document.read_text(encoding="utf-8").splitlines():
                    match = re.match(r"^\s*(`{3,}|~{3,})", line)
                    if not match:
                        continue
                    marker = match.group(1)
                    if fence is None:
                        fence = marker
                    elif marker[0] == fence[0] and len(marker) >= len(fence):
                        fence = None
                self.assertIsNone(fence)


if __name__ == "__main__":
    unittest.main()
