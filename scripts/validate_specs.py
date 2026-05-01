#!/usr/bin/env python3
"""仕様フォーマット検証スクリプト。

specs/ ディレクトリ内の仕様ファイルが正しいフォーマットに従っているか検証する。
"""

from __future__ import annotations

import sys
from pathlib import Path

import frontmatter

REQUIRED_FIELDS = {"spec_id", "title", "status", "author", "created", "updated"}
VALID_STATUSES = {"draft", "review", "approved", "implemented"}
VALID_PREFIXES = {"FEAT", "API", "MODEL"}


def validate_spec(path: Path) -> list[str]:
    """仕様ファイルを検証しエラーリストを返す。"""
    errors: list[str] = []

    try:
        post = frontmatter.load(str(path))
    except Exception as e:
        return [f"パースエラー: {e}"]

    metadata = post.metadata

    # フロントマター必須フィールド
    missing = REQUIRED_FIELDS - set(metadata.keys())
    if missing:
        errors.append(f"必須フィールドが不足: {', '.join(sorted(missing))}")

    # spec_id フォーマット
    spec_id = metadata.get("spec_id", "")
    if spec_id:
        parts = spec_id.split("-")
        if len(parts) != 2 or parts[0] not in VALID_PREFIXES:
            errors.append(f"無効な spec_id フォーマット: {spec_id} (FEAT-XXX, API-XXX, MODEL-XXX)")
        elif not parts[1].isdigit():
            errors.append(f"spec_id の番号部分が数値ではない: {spec_id}")
    else:
        errors.append("spec_id が空です")

    # ステータス
    status = metadata.get("status", "")
    if status and status not in VALID_STATUSES:
        errors.append(f"無効なステータス: {status} (有効値: {', '.join(VALID_STATUSES)})")

    # タイトル
    if not metadata.get("title"):
        errors.append("title が空です")

    # 本文チェック
    if not post.content.strip():
        errors.append("本文が空です")

    return errors


def main() -> int:
    """メインエントリーポイント。"""
    specs_dir = Path(__file__).parent.parent / "specs"
    total_errors = 0
    files_checked = 0

    for md_file in sorted(specs_dir.rglob("*.md")):
        if md_file.parent.name == "templates":
            continue
        if md_file.name == "README.md":
            continue

        # フロントマターがないファイルはスキップ
        content = md_file.read_text()
        if not content.startswith("---"):
            continue

        files_checked += 1
        relative = md_file.relative_to(specs_dir)
        errors = validate_spec(md_file)

        if errors:
            print(f"\n❌ {relative}")
            for err in errors:
                print(f"   - {err}")
            total_errors += len(errors)
        else:
            print(f"✅ {relative}")

    print(f"\n--- 検証結果 ---")
    print(f"ファイル数: {files_checked}")
    print(f"エラー数: {total_errors}")

    return 1 if total_errors > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
