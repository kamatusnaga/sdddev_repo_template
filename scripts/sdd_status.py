#!/usr/bin/env python3
"""SDD進捗ダッシュボードスクリプト。

全仕様のカバレッジと進捗状況をダッシュボード表示する。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from tests.spec_verification.spec_parser import find_all_specs

SPEC_REF_PATTERN = re.compile(r"#\s*spec:\s*((?:FEAT|API|MODEL)-\d+)")
TEST_MARKER_PATTERN = re.compile(r'@pytest\.mark\.spec\(["\'](.+?)["\']\)')
STUB_PATTERN = re.compile(r"#\s*STUB")


def scan_source(src_dir: Path) -> tuple[dict[str, list[str]], set[str]]:
    """ソースコードをスキャンして spec 参照とスタブを検出する。"""
    refs: dict[str, list[str]] = {}
    stubs: set[str] = set()

    for py_file in src_dir.rglob("*.py"):
        content = py_file.read_text()
        relative = str(py_file.relative_to(src_dir.parent))

        for match in SPEC_REF_PATTERN.finditer(content):
            spec_id = match.group(1)
            refs.setdefault(spec_id, []).append(relative)

        if STUB_PATTERN.search(content):
            for match in SPEC_REF_PATTERN.finditer(content):
                stubs.add(match.group(1))

    return refs, stubs


def scan_tests(tests_dir: Path) -> dict[str, list[str]]:
    """テストコードをスキャンして spec マーカーを検出する。"""
    refs: dict[str, list[str]] = {}
    for py_file in tests_dir.rglob("*.py"):
        content = py_file.read_text()
        relative = str(py_file.relative_to(tests_dir.parent))
        for match in TEST_MARKER_PATTERN.finditer(content):
            spec_id = match.group(1)
            refs.setdefault(spec_id, []).append(relative)
    return refs


def main() -> int:
    """メインエントリーポイント。"""
    project_root = Path(__file__).parent.parent
    specs_dir = project_root / "specs"
    src_dir = project_root / "src"
    tests_dir = project_root / "tests"

    specs = find_all_specs(specs_dir)
    code_refs, stub_specs = scan_source(src_dir)
    test_refs = scan_tests(tests_dir)

    print("=" * 70)
    print("  SDD 進捗ダッシュボード")
    print("=" * 70)

    if not specs:
        print("\n  仕様ファイルが見つかりませんでした。")
        print("  specs/ ディレクトリに仕様を作成してください。")
        print("=" * 70)
        return 0

    # ステータス別集計
    status_counts: dict[str, int] = {}
    for spec in specs:
        status_counts[spec.status] = status_counts.get(spec.status, 0) + 1

    print(f"\n📊 仕様ステータス")
    print("-" * 40)
    for status, count in sorted(status_counts.items()):
        bar = "█" * count
        print(f"  {status:<15} {count:>3} {bar}")

    # 実装進捗
    total = len(specs)
    has_code = sum(1 for s in specs if s.spec_id in code_refs)
    has_test = sum(1 for s in specs if s.spec_id in test_refs)
    stub_count = len(stub_specs)
    implemented = has_code - stub_count

    print(f"\n📈 実装進捗")
    print("-" * 40)
    print(f"  仕様総数:       {total}")
    print(f"  コード参照あり: {has_code} ({has_code * 100 // max(total, 1)}%)")
    print(f"  うちスタブ:     {stub_count}")
    print(f"  実装済み:       {implemented} ({implemented * 100 // max(total, 1)}%)")
    print(f"  テストあり:     {has_test} ({has_test * 100 // max(total, 1)}%)")

    # 詳細一覧
    print(f"\n📋 仕様詳細")
    print("-" * 70)
    print(f"  {'ID':<15} {'Title':<25} {'Status':<12} {'Impl':^6} {'Test':^6}")
    print(f"  {'-'*15} {'-'*25} {'-'*12} {'-'*6} {'-'*6}")

    for spec in sorted(specs, key=lambda s: s.spec_id):
        in_code = spec.spec_id in code_refs
        is_stub = spec.spec_id in stub_specs
        in_test = spec.spec_id in test_refs

        if in_code and not is_stub:
            impl = "✅"
        elif is_stub:
            impl = "🔧"
        else:
            impl = "❌"

        test = "✅" if in_test else "❌"
        title = spec.title[:25]
        print(f"  {spec.spec_id:<15} {title:<25} {spec.status:<12} {impl:^6} {test:^6}")

    print(f"\n{'=' * 70}")
    print(f"  凡例: ✅=完了  🔧=スタブ  ❌=未着手")
    print(f"{'=' * 70}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
