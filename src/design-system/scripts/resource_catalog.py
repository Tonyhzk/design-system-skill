#!/usr/bin/env python3
"""只读检索本地资源元数据，不联网、不执行资源、不写文件。"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from textwrap import dedent
from typing import Iterable, Sequence


EXIT_OK = 0
EXIT_USAGE = 2
KIND_DIRS = {
    "design-system": "design-systems",
    "skill": "skills",
    "template": "templates",
    "image": "image-prompts",
    "video": "video-prompts",
}
KINDS = tuple(KIND_DIRS)
EXTERNAL_STATUS = "external-reference"
BUNDLED_STATUS = "bundled-reference"
DEFAULT_LIMIT = 5
MAX_LIMIT = 50
_EXTERNAL_MARKER_RE = re.compile(
    r"This\s+catalogue\s+entry\s+advertises\s+the\s+skill\s+in\s+Open\s+Design",
    re.IGNORECASE,
)
# 仅扩展已有元数据中的少量常见词，不进行语义推断。
ALIASES = {
    "设计系统": ("design system",),
    "配色": ("color", "palette"),
    "颜色": ("color", "palette"),
    "字体": ("typography", "font"),
    "排版": ("typography", "layout"),
    "幻灯片": ("deck", "slides", "presentation"),
    "演示文稿": ("deck", "slides", "presentation"),
    "演示": ("deck", "slides", "presentation"),
    "落地页": ("landing page", "landing"),
    "仪表盘": ("dashboard",),
    "后台": ("dashboard", "admin"),
    "海报": ("poster",),
    "插画": ("illustration",),
    "小红书": ("xiaohongshu", "xhs"),
    "品牌": ("brand", "brandkit", "identity"),
    "视频": ("video",),
    "图片": ("image",),
    "图像": ("image",),
    "模板": ("template",),
    "技能": ("skill",),
    "审查": ("review", "audit"),
    "设计评审": ("design review", "visual audit"),
    "简历": ("resume", "cv"),
    "文档": ("doc", "document"),
    "博客": ("blog", "article"),
    "电商": ("ecommerce", "e-commerce"),
    "移动端": ("mobile", "app"),
    "网页": ("web", "website"),
    "无障碍": ("accessibility", "a11y"),
}


class CatalogError(Exception):
    def __init__(self, message: str, path: Path | None = None) -> None:
        self.path = Path(path) if path is not None else None
        super().__init__(f"{message}: {self.path}" if self.path is not None else message)


@dataclass(frozen=True)
class CatalogEntry:
    kind: str
    id: str
    name: str
    description: str
    path: str
    status: str
    category: str = ""
    tags: tuple[str, ...] = ()
    triggers: tuple[str, ...] = ()
    alt_names: tuple[str, ...] = ()
    alt_descriptions: tuple[str, ...] = ()
    search_extra: tuple[str, ...] = ()

    def as_result(self) -> dict[str, object]:
        return {
            "kind": self.kind, "id": self.id, "name": self.name,
            "description": self.description, "path": self.path, "status": self.status,
            "category": self.category, "tags": list(self.tags),
            "triggers": list(self.triggers),
        }


def default_skill_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _text(*values: object) -> str:
    for value in values:
        if isinstance(value, str) and value.strip():
            return " ".join(value.split())
    return ""


def _texts(*values: object) -> tuple[str, ...]:
    items = []
    for value in values:
        items.extend(value if isinstance(value, (list, tuple)) else (value,))
    return tuple(dict.fromkeys(text for item in items if (text := _text(item))))


def _mapping(data: dict, key: str) -> dict:
    value = data.get(key)
    return value if isinstance(value, dict) else {}


def _fold(value: str) -> str:
    text = unicodedata.normalize("NFKC", value).casefold().replace("_", " ")
    return " ".join(re.sub(r"[^\w]+", " ", text).split())


def _unquote(value: str) -> str:
    text = value.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    return text


def _inline_list(value: str) -> list[str]:
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError:
        parsed = None
    if isinstance(parsed, list):
        return list(_texts(parsed))
    parts = re.findall(r'''"(?:\\.|[^"\\])*"|'[^']*'|[^,]+''', value.strip("[]"))
    return [_unquote(part) for part in parts if part.strip()]


def _frontmatter_fields(block: str, nested: bool = False) -> dict:
    # 仅提取检索所需的标量、块描述、列表及 od 第一层字段，不是完整 YAML 解析器。
    fields = list(re.finditer(r"(?m)^([\w-]+):[ \t]*(.*)$", block))
    data = {}
    for index, field in enumerate(fields):
        key, value = field.group(1), field.group(2).strip()
        end = fields[index + 1].start() if index + 1 < len(fields) else len(block)
        children = block[field.end():end].strip("\n")
        if key == "od" and not nested:
            data[key] = _frontmatter_fields(dedent(children), nested=True)
        elif value in {"|", "|-", "|+", ">", ">-", ">+"}:
            data[key] = _text(dedent(children))
        elif value.startswith("["):
            data[key] = _inline_list(value)
        elif value:
            data[key] = _unquote(value)
        else:
            data[key] = [_unquote(item) for item in re.findall(r"(?m)^\s+-\s+(.+)$", children)]
    return data


def _markdown(text: str) -> tuple[dict, dict]:
    text = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    front = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", text, re.S)
    metadata = _frontmatter_fields(front[1]) if front else {}
    body = text[front.end():] if front else text
    heading = re.search(r"(?m)^#[ \t]+(.+)$", body)
    title = re.sub(r"[*_`]+", "", heading[1]).strip() if heading else ""
    title = re.sub(r"^Design System (?:Inspired by|for)\s+", "", title, flags=re.I)
    category = re.search(r"(?im)^>[ \t]*Category:[ \t]*(.+)$", body)
    paragraph = []
    summary = []
    for line in body[heading.end() if heading else 0:].splitlines():
        line = line.strip()
        if re.match(r"^#{1,6}\s+", line) or (not line and paragraph):
            break
        if line.startswith(">"):
            quote = line.lstrip(">").strip()
            if not re.match(r"(?i)^(category|surface):", quote):
                summary.append(quote)
        elif line and line not in {"---", "***", "___"}:
            paragraph.append(line)
    return metadata, {
        "name": title, "category": _text(category[1]) if category else "",
        "description": _text(" ".join(paragraph), " ".join(summary))[:600],
    }


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        raise CatalogError(f"无法读取 UTF-8 文件（{error}）", path) from error


def _read_json(path: Path) -> dict:
    try:
        data = json.loads(_read_text(path))
    except json.JSONDecodeError as error:
        raise CatalogError(f"JSON 解析失败（第 {error.lineno} 行）", path) from error
    if not isinstance(data, dict):
        raise CatalogError("JSON 顶层必须是对象", path)
    return data


class Catalog:
    def __init__(self, root: str | Path | None = None) -> None:
        try:
            self.root = Path(root).resolve() if root is not None else default_skill_root()
        except (OSError, RuntimeError) as error:
            raise CatalogError("无法解析 Skill 根目录", root) from error
        self._cache: dict[str, list[CatalogEntry]] = {}

    def entries(self, kinds: Iterable[str] | None = None) -> list[CatalogEntry]:
        selected = KINDS if kinds is None else tuple(kinds)
        for kind in selected:
            if kind not in KINDS:
                raise CatalogError(f"未知资源类型: {kind}")
            if kind not in self._cache:
                self._cache[kind] = self._load(kind)
        return [entry for kind in KINDS if kind in selected for entry in self._cache[kind]]

    def stats(self) -> dict[str, object]:
        entries = self.entries()
        counts = {kind: sum(entry.kind == kind for entry in entries) for kind in KINDS}
        external = sum(entry.status == EXTERNAL_STATUS for entry in entries)
        total = len(entries)
        counts.update({EXTERNAL_STATUS: external, BUNDLED_STATUS: total - external, "total": total})
        return {
            "counts": counts,
            "external_reference_ratio": round(external / total, 4) if total else 0.0,
            "external_reference_ratio_basis": "total",
        }

    def search(
        self, query: str, kind: str | None = None, limit: int = DEFAULT_LIMIT,
    ) -> list[CatalogEntry]:
        query = _fold(query)
        if not query:
            raise CatalogError("查询不能为空")
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= MAX_LIMIT:
            raise CatalogError(f"limit 必须在 1 到 {MAX_LIMIT} 之间")
        variants = (query, *(_fold(term) for term in ALIASES.get(query, ())))
        matches = []
        for entry in self.entries((kind,) if kind is not None else None):
            names = tuple(_fold(value) for value in (entry.id, entry.name, *entry.alt_names))
            keywords = (*names, *(_fold(value) for value in (*entry.triggers, *entry.tags)))
            corpus = " ".join((*keywords, *(_fold(value) for value in (
                entry.description, *entry.alt_descriptions, entry.category,
                entry.kind, entry.path, *entry.search_extra,
            ))))
            aliases = [term for word, terms in ALIASES.items() if word in corpus for term in terms]
            corpus += " " + " ".join(_fold(term) for term in aliases)
            if not any(all(token in corpus for token in variant.split()) for variant in variants):
                continue
            rank = (
                _fold(entry.id) != query,
                not any(variant in keywords for variant in variants),
                not any(variant in name for variant in variants for name in names),
                KINDS.index(entry.kind), _fold(entry.id), entry.name.casefold(), entry.path,
            )
            matches.append((rank, entry))
        return [entry for _, entry in sorted(matches, key=lambda item: item[0])[:limit]]

    def _is_inside(self, path: Path, base: Path | None = None) -> bool:
        try:
            resolved = path.resolve(strict=True)
            resolved.relative_to(self.root)
            if base is not None:
                resolved.relative_to(base.resolve(strict=True))
        except (OSError, RuntimeError, ValueError):
            # 不同 Python 版本将软链接环路报告为 OSError 或 RuntimeError。
            return False
        return True

    def _safe_file(self, path: Path) -> bool:
        return self._is_inside(path) and path.is_file()

    def _optional_json(self, path: Path) -> dict:
        return _read_json(path) if self._safe_file(path) else {}

    def _load(self, kind: str) -> list[CatalogEntry]:
        base = self.root / "references" / "library" / KIND_DIRS[kind]
        if not self._is_inside(base) or not base.is_dir():
            raise CatalogError("资源目录缺失或路径不安全", base)
        try:
            children = sorted(base.iterdir(), key=lambda path: (path.name.casefold(), path.name))
        except OSError as error:
            raise CatalogError("无法读取资源目录", base) from error
        entries = []
        for child in children:
            if child.name.startswith((".", "_")) or not self._is_inside(child):
                continue
            entry = None
            if kind in {"image", "video"}:
                if child.suffix.casefold() == ".json" and child.is_file():
                    entry = self._prompt_entry(child, kind)
            elif child.is_dir():
                entry = self._design_entry(child) if kind == "design-system" else self._skill_entry(child, kind)
            if entry is not None:
                entries.append(entry)
        return entries

    def _design_path(self, folder: Path, manifest: dict) -> Path:
        relative = _text(_mapping(manifest, "files").get("design")).replace("\\", "/")
        parts = relative.split("/")
        if relative and not Path(relative).is_absolute() and not any(part in {"", ".", ".."} for part in parts):
            candidate = folder / relative
            if self._is_inside(candidate, folder) and candidate.is_file():
                return candidate
        return folder / "DESIGN.md"

    def _design_entry(self, folder: Path) -> CatalogEntry | None:
        manifest = self._optional_json(folder / "manifest.json")
        path = self._design_path(folder, manifest)
        if not self._safe_file(path):
            return None
        metadata, body = _markdown(_read_text(path))
        fallback = {key: _text(metadata.get(key), body[key]) for key in body}
        craft = _mapping(manifest, "craft")
        return CatalogEntry(
            kind="design-system", id=folder.name,
            name=_text(manifest.get("name"), fallback["name"], folder.name),
            description=_text(fallback["description"], manifest.get("description")),
            path=path.relative_to(self.root).as_posix(), status=BUNDLED_STATUS,
            category=_text(manifest.get("category"), fallback["category"]),
            alt_names=_texts(fallback["name"], manifest.get("id"), folder.name),
            alt_descriptions=_texts(fallback["description"], fallback["category"]),
            search_extra=_texts(*(craft.get(key) for key in ("applies", "suggested", "exemptions"))),
        )

    def _skill_entry(self, folder: Path, kind: str) -> CatalogEntry | None:
        path = folder / "SKILL.md"
        if not self._safe_file(path):
            return None
        text = _read_text(path)
        metadata, body = _markdown(text)
        template = self._optional_json(folder / "template.json") if kind == "template" else {}
        od = _mapping(metadata, "od")
        extra = [od.get(key) for key in ("mode", "surface", "platform", "scenario", "category")]
        if kind == "template":
            extra.extend(template.get(key) for key in (
                "mood", "occasion", "tone", "best_for", "avoid_for", "scheme", "formality", "density",
            ))
        else:
            extra.extend(metadata.get(key) for key in (
                "scenario", "aspect_hint", "example_name", "example_tagline", "example_desc", "en_name",
            ))
        return CatalogEntry(
            kind=kind, id=folder.name,
            name=_text(template.get("name"), metadata.get("name"), body["name"], folder.name),
            description=_text(metadata.get("description"), template.get("tagline"), body["description"]),
            path=path.relative_to(self.root).as_posix(),
            status=EXTERNAL_STATUS if _EXTERNAL_MARKER_RE.search(text) else BUNDLED_STATUS,
            category=_text(metadata.get("category"), od.get("category"), template.get("scheme"), od.get("mode"), od.get("scenario")),
            tags=_texts(metadata.get("tags")), triggers=_texts(metadata.get("triggers")),
            alt_names=_texts(template.get("name"), metadata.get("name"), metadata.get("zh_name"), body["name"], folder.name),
            alt_descriptions=_texts(metadata.get("zh_description"), template.get("tagline"), body["description"], template.get("best_for")),
            search_extra=_texts(*extra),
        )

    def _prompt_entry(self, path: Path, kind: str) -> CatalogEntry:
        data = _read_json(path)
        entry_id = _text(data.get("id"), path.stem)
        return CatalogEntry(
            kind=kind, id=entry_id, name=_text(data.get("title"), entry_id),
            description=_text(data.get("summary")),
            path=path.relative_to(self.root).as_posix(), status=BUNDLED_STATUS,
            category=_text(data.get("category"), data.get("surface"), kind),
            tags=_texts(data.get("tags")), alt_names=(path.stem,),
            search_extra=_texts(*(data.get(key) for key in ("surface", "model", "aspect", "category"))),
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="resource_catalog.py", description="只读检索设计系统 Skill 的本地资源元数据。",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="检索资源名称、描述、triggers、tags、category 或 ID。")
    search.add_argument("query", help="检索词；英文、中文均可。")
    search.add_argument("--kind", choices=KINDS, help="只检索指定资源类型。")
    search.add_argument(
        "--limit", type=int, default=DEFAULT_LIMIT,
        help=f"返回数量上限，1 到 {MAX_LIMIT}，默认 {DEFAULT_LIMIT}。",
    )
    stats = commands.add_parser("stats", help="统计有效资源数量与目录桩比例。")
    for command in (search, stats):
        command.add_argument("--json", dest="json_output", action="store_true", help="输出 JSON。")
    return parser


def _print_search_results(results: Sequence[CatalogEntry]) -> None:
    if not results:
        print("未找到匹配资源。")
    for entry in results:
        print(f"{entry.kind}  {entry.id}  [{entry.status}]  {entry.path}")
        print(f"  名称: {entry.name}")
        if entry.category:
            print(f"  分类: {entry.category}")
        if entry.description:
            description = _text(entry.description)
            if len(description) > 160:
                description = description[:159] + "…"
            print(f"  说明: {description}")


def _print_stats(stats: dict) -> None:
    counts = stats["counts"]
    for kind in KINDS:
        print(f"{kind:<16} {counts[kind]}")
    print(f"{EXTERNAL_STATUS:<16} {counts[EXTERNAL_STATUS]}/{counts['total']}")
    print(f"{'total':<16} {counts['total']}")
    print(f"目录桩比例: {stats['external_reference_ratio']:.1%}")


def main(argv: Sequence[str] | None = None, root: str | Path | None = None) -> int:
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as error:
        return error.code
    try:
        catalog = Catalog(root)
        if args.command == "search":
            results = catalog.search(args.query, kind=args.kind, limit=args.limit)
            payload = {
                "query": args.query, "kind": args.kind, "limit": args.limit,
                "count": len(results), "results": [entry.as_result() for entry in results],
            }
            if not args.json_output:
                _print_search_results(results)
        else:
            payload = catalog.stats()
            if not args.json_output:
                _print_stats(payload)
        if args.json_output:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        return EXIT_OK
    except CatalogError as error:
        print(f"resource_catalog: {error}", file=sys.stderr)
        return EXIT_USAGE
    except BrokenPipeError:
        return 1


if __name__ == "__main__":
    raise SystemExit(main())


