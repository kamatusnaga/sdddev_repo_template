# SDD (仕様駆動開発) ワークフロー詳細

## 概要

仕様駆動開発(SDD)は、仕様書をSource of Truthとして開発を進める手法。

## ワークフロー

### Phase 1: 仕様作成

1. `specs/templates/` から適切なテンプレートをコピー
2. YAMLフロントマターを記入
3. 仕様本文を記述
4. `make spec-validate` で検証

### Phase 2: スタブ生成

```bash
make stubs
```

- 仕様のインターフェーステーブルから型付きPythonスタブを生成
- `NotImplementedError` を含むプレースホルダーコード
- `# STUB` センチネルで未実装を識別
- 実装済みファイルは上書きしない

### Phase 3: テスト生成

```bash
make generate-tests
```

- 仕様からテストスケルトンを生成
- `@pytest.mark.spec("FEAT-001")` マーカー付き
- 正常系・異常系の両方を生成

### Phase 4: 実装

- `# STUB` マーカーを実装コードに置換
- `# spec: FEAT-001` 参照を維持
- docstringに仕様IDを含める

### Phase 5: 検証

```bash
make verify     # 追跡性チェック
make test       # テスト実行
make sdd-status # ダッシュボード
```

## Spec ID 規約

| プレフィックス | 対象 | ディレクトリ |
|---|---|---|
| `FEAT-XXX` | 機能仕様 | `specs/features/` |
| `API-XXX` | API仕様 | `specs/api/` |
| `MODEL-XXX` | データモデル仕様 | `specs/models/` |

## 追跡性

仕様→コード→テストの三点を常にリンクする:

```
specs/features/FEAT-001-xxx.md
  ↓ # spec: FEAT-001
src/services/xxx.py
  ↓ @pytest.mark.spec("FEAT-001")
tests/unit/test_feat_001.py
```

`make verify` でこの追跡性を自動検証する。
