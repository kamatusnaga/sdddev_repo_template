#!/usr/bin/env python3
"""仕様からテストスケルトン生成スクリプト。

仕様ファイルから pytest テストのスケルトンを生成する。
既存のテストファイルは上書きしない。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from tests.spec_verification.spec_parser import SpecData, find_all_specs


def spec_id_to_test_path(spec_id: str) -> str:
    """spec_id からテストファイルパスを生成する。"""
    prefix, num = spec_id.split("-")
    type_map = {"FEAT": "unit", "API": "integration", "MODEL": "unit"}
    test_dir = type_map.get(prefix, "unit")
    return f"tests/{test_dir}/test_{spec_id.lower().replace('-', '_')}.py"


def generate_function_tests(spec: SpecData) -> str:
    """関数仕様からテストスケルトンを生成する。"""
    lines = []
    lines.append(f'"""テスト: {spec.title}')
    lines.append(f"")
    lines.append(f"# spec: {spec.spec_id}")
    lines.append(f'"""')
    lines.append(f"")
    lines.append(f"import pytest")
    lines.append(f"")
    lines.append(f"")

    for func in spec.functions:
        test_name = f"test_{func.name}"
        lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
        lines.append(f"def {test_name}():")
        lines.append(f'    """{func.description}のテスト。"""')
        lines.append(f"    # TODO: テストを実装する")
        lines.append(f"    pytest.skip('未実装')")
        lines.append(f"")
        lines.append(f"")

        # 異常系テストも生成
        lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
        lines.append(f"def {test_name}_invalid_input():")
        lines.append(f'    """{func.description}の異常系テスト。"""')
        lines.append(f"    # TODO: テストを実装する")
        lines.append(f"    pytest.skip('未実装')")
        lines.append(f"")
        lines.append(f"")

    return "\n".join(lines)


def generate_model_tests(spec: SpecData) -> str:
    """モデル仕様からテストスケルトンを生成する。"""
    lines = []
    lines.append(f'"""テスト: {spec.title}')
    lines.append(f"")
    lines.append(f"# spec: {spec.spec_id}")
    lines.append(f'"""')
    lines.append(f"")
    lines.append(f"import pytest")
    lines.append(f"")
    lines.append(f"")

    lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
    lines.append(f"def test_create_valid():")
    lines.append(f'    """有効なデータでモデルを作成できること。"""')
    lines.append(f"    # TODO: テストを実装する")
    lines.append(f"    pytest.skip('未実装')")
    lines.append(f"")
    lines.append(f"")

    for field in spec.fields:
        if field.required:
            lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
            lines.append(f"def test_{field.name}_required():")
            lines.append(f'    """{field.name} が必須であること。"""')
            lines.append(f"    # TODO: テストを実装する")
            lines.append(f"    pytest.skip('未実装')")
            lines.append(f"")
            lines.append(f"")

    lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
    lines.append(f"def test_validation():")
    lines.append(f'    """バリデーションルールが正しく適用されること。"""')
    lines.append(f"    # TODO: テストを実装する")
    lines.append(f"    pytest.skip('未実装')")
    lines.append(f"")

    return "\n".join(lines)


def generate_api_tests(spec: SpecData) -> str:
    """API仕様からテストスケルトンを生成する。"""
    lines = []
    lines.append(f'"""テスト: {spec.title}')
    lines.append(f"")
    lines.append(f"# spec: {spec.spec_id}")
    lines.append(f'"""')
    lines.append(f"")
    lines.append(f"import pytest")
    lines.append(f"")
    lines.append(f"")

    lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
    lines.append(f"def test_success(client):")
    lines.append(f'    """正常系レスポンスのテスト。"""')
    lines.append(f"    # TODO: テストを実装する")
    lines.append(f"    pytest.skip('未実装')")
    lines.append(f"")
    lines.append(f"")

    lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
    lines.append(f"def test_validation_error(client):")
    lines.append(f'    """バリデーションエラーのテスト。"""')
    lines.append(f"    # TODO: テストを実装する")
    lines.append(f"    pytest.skip('未実装')")
    lines.append(f"")
    lines.append(f"")

    lines.append(f'@pytest.mark.spec("{spec.spec_id}")')
    lines.append(f"def test_not_found(client):")
    lines.append(f'    """404エラーのテスト。"""')
    lines.append(f"    # TODO: テストを実装する")
    lines.append(f"    pytest.skip('未実装')")
    lines.append(f"")

    return "\n".join(lines)


def main() -> int:
    """メインエントリーポイント。"""
    project_root = Path(__file__).parent.parent
    specs_dir = project_root / "specs"

    specs = find_all_specs(specs_dir)

    if not specs:
        print("仕様ファイルが見つかりませんでした。")
        return 0

    generated = 0
    skipped = 0

    for spec in specs:
        test_path = project_root / spec_id_to_test_path(spec.spec_id)

        if test_path.exists():
            print(f"⏭️  {spec.spec_id}: {test_path.relative_to(project_root)} は既存、スキップ")
            skipped += 1
            continue

        if spec.spec_id.startswith("MODEL"):
            content = generate_model_tests(spec)
        elif spec.spec_id.startswith("API"):
            content = generate_api_tests(spec)
        else:
            content = generate_function_tests(spec)

        test_path.parent.mkdir(parents=True, exist_ok=True)
        test_path.write_text(content)
        print(f"✅ {spec.spec_id}: {test_path.relative_to(project_root)} を生成しました")
        generated += 1

    print(f"\n--- テスト生成結果 ---")
    print(f"生成: {generated}")
    print(f"スキップ: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
