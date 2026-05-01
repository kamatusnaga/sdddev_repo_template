#!/usr/bin/env python3
"""仕様からスタブコード生成スクリプト。

仕様ファイルのインターフェーステーブルをパースし、
NotImplementedError 付きの型付きPythonスタブを生成する。
実装済みファイルは上書きしない。
"""

from __future__ import annotations

import sys
from pathlib import Path

# プロジェクトルートをパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent))

from tests.spec_verification.spec_parser import SpecData, find_all_specs


def generate_function_stub(name: str, args: str, return_type: str, description: str, spec_id: str) -> str:
    """関数スタブを生成する。"""
    lines = []
    lines.append(f"def {name}({args}) -> {return_type}:")
    lines.append(f'    """{description}')
    lines.append(f"")
    lines.append(f"    # spec: {spec_id}")
    lines.append(f'    """')
    lines.append(f"    # STUB: 仕様に基づいて実装する")
    lines.append(f'    raise NotImplementedError("{name} is not implemented yet")')
    lines.append(f"")
    return "\n".join(lines)


def generate_model_stub(spec: SpecData) -> str:
    """モデルスタブを生成する。"""
    lines = []
    lines.append(f'"""# spec: {spec.spec_id}"""')
    lines.append(f"")
    lines.append(f"from src.models.base import SddBaseModel")
    lines.append(f"")
    lines.append(f"")

    class_name = spec.title.replace(" ", "")
    lines.append(f"class {class_name}(SddBaseModel):")
    lines.append(f'    """{spec.title}。')
    lines.append(f"")
    lines.append(f"    # spec: {spec.spec_id}")
    lines.append(f'    """')
    lines.append(f"")

    for field in spec.fields:
        optional = "" if field.required else " | None"
        default = ""
        if not field.required:
            default = " = None"
        elif field.default and field.default != "-":
            default = f"  # default: {field.default}"
        lines.append(f"    {field.name}: {field.type}{optional}{default}")

    if not spec.fields:
        lines.append(f"    # STUB: フィールドを追加する")
        lines.append(f"    pass")

    lines.append(f"")
    return "\n".join(lines)


def generate_stub_file(spec: SpecData) -> str:
    """仕様からスタブファイルの内容を生成する。"""
    lines = []
    lines.append(f'"""{spec.title}。')
    lines.append(f"")
    lines.append(f"# spec: {spec.spec_id}")
    lines.append(f'"""')
    lines.append(f"")

    if spec.spec_id.startswith("MODEL"):
        return generate_model_stub(spec)

    if spec.functions:
        for func in spec.functions:
            lines.append(
                generate_function_stub(
                    func.name, func.args, func.return_type, func.description, spec.spec_id
                )
            )
            lines.append("")
    else:
        lines.append("# STUB: 仕様に基づいて実装する")
        lines.append(f"")

    return "\n".join(lines)


def is_stub_file(path: Path) -> bool:
    """ファイルがスタブ（未実装）かどうかを判定する。"""
    if not path.exists():
        return True
    content = path.read_text()
    return "# STUB" in content or "NotImplementedError" in content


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
        if not spec.module:
            print(f"⚠️  {spec.spec_id}: module が指定されていません、スキップ")
            skipped += 1
            continue

        target = project_root / spec.module
        if target.exists() and not is_stub_file(target):
            print(f"⏭️  {spec.spec_id}: {spec.module} は実装済み、スキップ")
            skipped += 1
            continue

        target.parent.mkdir(parents=True, exist_ok=True)
        content = generate_stub_file(spec)
        target.write_text(content)
        print(f"✅ {spec.spec_id}: {spec.module} を生成しました")
        generated += 1

    print(f"\n--- スタブ生成結果 ---")
    print(f"生成: {generated}")
    print(f"スキップ: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
