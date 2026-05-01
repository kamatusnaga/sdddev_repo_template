"""Markdown仕様パーサー。

仕様ファイルのYAMLフロントマターとMarkdownテーブルをパースし、
SpecData オブジェクトに変換する。
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import frontmatter


@dataclass
class FunctionSpec:
    """関数仕様。"""

    name: str
    args: str
    return_type: str
    description: str


@dataclass
class FieldSpec:
    """フィールド仕様。"""

    name: str
    type: str
    required: bool
    default: str
    description: str


@dataclass
class SpecData:
    """パース済み仕様データ。"""

    spec_id: str
    title: str
    status: str
    author: str
    created: str
    updated: str
    module: str = ""
    body: str = ""
    functions: list[FunctionSpec] = field(default_factory=list)
    fields: list[FieldSpec] = field(default_factory=list)
    raw_metadata: dict = field(default_factory=dict)


def parse_markdown_table(text: str, header_pattern: str) -> list[dict[str, str]]:
    """Markdownテーブルをパースして辞書のリストを返す。

    Args:
        text: Markdownテキスト全体
        header_pattern: テーブルを探すセクションヘッダーのパターン

    Returns:
        各行を辞書にしたリスト
    """
    lines = text.split("\n")
    rows: list[dict[str, str]] = []
    in_section = False
    headers: list[str] = []
    separator_seen = False

    for line in lines:
        stripped = line.strip()

        if re.match(rf"^#{1,3}\s+.*{header_pattern}", stripped, re.IGNORECASE):
            in_section = True
            headers = []
            separator_seen = False
            continue

        if in_section and stripped.startswith("#"):
            break

        if not in_section:
            continue

        if not stripped.startswith("|"):
            if separator_seen and not stripped:
                break
            continue

        cells = [c.strip() for c in stripped.strip("|").split("|")]

        if not headers:
            headers = cells
            continue

        if all(re.match(r"^[-:]+$", c) for c in cells):
            separator_seen = True
            continue

        if separator_seen and len(cells) == len(headers):
            rows.append(dict(zip(headers, cells)))

    return rows


def parse_spec_file(path: Path) -> SpecData:
    """仕様ファイルをパースしてSpecDataを返す。

    Args:
        path: 仕様ファイルのパス

    Returns:
        パース済みのSpecDataオブジェクト
    """
    post = frontmatter.load(str(path))
    metadata = dict(post.metadata)

    spec = SpecData(
        spec_id=metadata.get("spec_id", ""),
        title=metadata.get("title", ""),
        status=metadata.get("status", "draft"),
        author=metadata.get("author", ""),
        created=metadata.get("created", ""),
        updated=metadata.get("updated", ""),
        module=metadata.get("module", ""),
        body=post.content,
        raw_metadata=metadata,
    )

    func_rows = parse_markdown_table(post.content, "関数シグネチャ")
    for row in func_rows:
        spec.functions.append(
            FunctionSpec(
                name=row.get("関数名", "").strip("`"),
                args=row.get("引数", "").strip("`"),
                return_type=row.get("戻り値", "").strip("`"),
                description=row.get("説明", ""),
            )
        )

    field_rows = parse_markdown_table(post.content, "フィールド")
    for row in field_rows:
        spec.fields.append(
            FieldSpec(
                name=row.get("フィールド名", "").strip("`"),
                type=row.get("型", "").strip("`"),
                required=row.get("必須", "").lower() in ("yes", "true", "はい"),
                default=row.get("デフォルト", ""),
                description=row.get("説明", ""),
            )
        )

    return spec


def find_all_specs(specs_dir: Path) -> list[SpecData]:
    """specs/ ディレクトリ内のすべての仕様をパースして返す。

    Args:
        specs_dir: specs ディレクトリのパス

    Returns:
        SpecData のリスト
    """
    specs: list[SpecData] = []
    for md_file in sorted(specs_dir.rglob("*.md")):
        if md_file.parent.name == "templates":
            continue
        if md_file.name == "README.md":
            continue
        try:
            spec = parse_spec_file(md_file)
            if spec.spec_id:
                specs.append(spec)
        except Exception:
            continue
    return specs
