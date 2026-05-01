#!/usr/bin/env python3
"""仕様⇔コード⇔テスト追跡性検証スクリプト。

仕様からコード・テストへの追跡性マトリクスを生成し、
カバレッジのギャップを検出する。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from tests.spec_verification.spec_parser import find_all_specs

SPEC_REF_PATTERN = re.compile(r"#\s*spec:\s*((?:FEAT|API|MODEL)-\d+)")
TEST_MARKER_PATTERN = re.compile(r'@pytest\.mark\.spec\(["\'](.+?)["\']\)')


def find_code_references(src_dir: Path) -> dict[str, list[str]]:
    """ソースコード内の spec 参照を収集する。"""
    refs: dict[str, list[str]] = {}
    for py_file in src_dir.rglob("*.py"):
        content = py_file.read_text()
        for match in SPEC_REF_PATTERN.finditer(content):
            spec_id = match.group(1)
            relative = str(py_file.relative_to(src_dir.parent))
            refs.setdefault(spec_id, []).append(relative)
    return refs


def find_test_references(tests_dir: Path) -> dict[str, list[str]]:
    """テストコード内の spec マーカーを収集する。"""
    refs: dict[str, list[str]] = {}
    for py_file in tests_dir.rglob("*.py"):
        content = py_file.read_text()
        for match in TEST_MARKER_PATTERN.finditer(content):
            spec_id = match.group(1)
            relative = str(py_file.relative_to(tests_dir.parent))
            refs.setdefault(spec_id, []).append(relative)
    return refs


def main() -> int:
    """メインエントリーポイント。"""
    project_root = Path(__file__).parent.parent
    specs_dir = project_root / "specs"
    src_dir = project_root / "src"
    tests_dir = project_root / "tests"

    specs = find_all_specs(specs_dir)
    code_refs = find_code_references(src_dir)
    test_refs = find_test_references(tests_dir)

    if not specs:
        print("仕様ファイルが見つかりませんでした。")
        return 0

    all_spec_ids = {s.spec_id for s in specs}
    has_gap = False

    print("=" * 70)
    print("追跡性マトリクス")
    print("=" * 70)
    print(f"{'Spec ID':<15} {'Status':<12} {'Code':^6} {'Test':^6} {'結果'}")
    print("-" * 70)

    for spec in sorted(specs, key=lambda s: s.spec_id):
        has_code = spec.spec_id in code_refs
        has_test = spec.spec_id in test_refs

        if has_code and has_test:
            result = "OK"
        elif has_code:
            result = "テスト不足"
            has_gap = True
        elif has_test:
            result = "コード不足"
            has_gap = True
        else:
            result = "未実装"
            has_gap = True

        code_mark = "✅" if has_code else "❌"
        test_mark = "✅" if has_test else "❌"
        print(f"{spec.spec_id:<15} {spec.status:<12} {code_mark:^6} {test_mark:^6} {result}")

    # 孤立した参照のチェック
    orphan_code = set(code_refs.keys()) - all_spec_ids
    orphan_test = set(test_refs.keys()) - all_spec_ids

    if orphan_code or orphan_test:
        print(f"\n{'=' * 70}")
        print("孤立した参照（仕様が存在しない）")
        print("=" * 70)
        for spec_id in sorted(orphan_code):
            print(f"  コード: {spec_id} → {', '.join(code_refs[spec_id])}")
        for spec_id in sorted(orphan_test):
            print(f"  テスト: {spec_id} → {', '.join(test_refs[spec_id])}")
        has_gap = True

    print(f"\n--- 結果 ---")
    print(f"仕様数: {len(specs)}")
    print(f"コード参照あり: {sum(1 for s in specs if s.spec_id in code_refs)}")
    print(f"テスト参照あり: {sum(1 for s in specs if s.spec_id in test_refs)}")

    if has_gap:
        print("\n⚠️  追跡性にギャップがあります")
        return 1
    else:
        print("\n✅ すべての仕様にコードとテストの参照があります")
        return 0


if __name__ == "__main__":
    sys.exit(main())
