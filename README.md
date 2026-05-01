# SDD (仕様駆動開発) テンプレートプロジェクト

仕様書(Markdown) → スタブ生成 → 実装 → テスト → 検証 の一貫したワークフローを提供するテンプレートプロジェクト。

## セットアップ

### ローカル開発

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Docker開発

```bash
make docker-dev
```

## SDDワークフロー

```
specs/ に仕様作成 → make stubs → make generate-tests → 実装 → make verify → make test
```

### 1. 仕様を作成する

`specs/templates/` のテンプレートを使い、`specs/features/`, `specs/api/`, `specs/models/` に仕様を作成する。

```bash
cp specs/templates/feature-spec.md specs/features/FEAT-001-my-feature.md
# 仕様を記述
make spec-validate
```

### 2. スタブを生成する

```bash
make stubs
```

仕様から `NotImplementedError` 付きのPythonスタブが `src/` に生成される。

### 3. テストスケルトンを生成する

```bash
make generate-tests
```

### 4. 実装する

生成されたスタブ (`# STUB` マーカー) を実装コードに置換する。

### 5. 検証する

```bash
make verify    # 仕様⇔コード追跡性チェック
make test      # テスト実行
make sdd-status # 進捗ダッシュボード
```

## ディレクトリ構成

```
specs/       仕様書 (Source of Truth)
src/         実装コード
tests/       テスト
scripts/     SDD自動化スクリプト
docs/        ドキュメント
```

## Spec ID 規約

- `FEAT-XXX` — 機能仕様
- `API-XXX` — API仕様
- `MODEL-XXX` — データモデル仕様
