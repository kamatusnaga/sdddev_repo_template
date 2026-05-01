# SDD (仕様駆動開発) プロジェクトガイド

## ワークフロー

このプロジェクトは仕様駆動開発(SDD)に従う。コード変更の前に必ず仕様を確認・更新すること。

### SDDサイクル
1. **仕様作成** → `specs/` にMarkdown仕様を作成
2. **スタブ生成** → `make stubs` でNotImplementedError付きスタブを生成
3. **テスト生成** → `make generate-tests` でテストスケルトンを生成
4. **実装** → スタブを実装コードに置換
5. **検証** → `make verify` + `make test`
6. **状況確認** → `make sdd-status`

## Spec ID 規約

| プレフィックス | 種別 | 例 |
|---|---|---|
| `FEAT-XXX` | 機能仕様 | `FEAT-001` |
| `API-XXX` | API仕様 | `API-001` |
| `MODEL-XXX` | データモデル仕様 | `MODEL-001` |

## コード内参照ルール

### Docstring
```python
def calculate_total(items: list[Item]) -> Decimal:
    """合計金額を計算する。

    # spec: FEAT-001
    """
```

### テスト
```python
@pytest.mark.spec("FEAT-001")
def test_calculate_total():
    ...
```

## Make コマンド

| コマンド | 説明 |
|---|---|
| `make spec-validate` | 仕様フォーマット検証 |
| `make stubs` | 仕様からスタブ生成 |
| `make generate-tests` | 仕様からテストスケルトン生成 |
| `make test` | テスト実行 |
| `make verify` | 仕様⇔コード追跡性検証 |
| `make sdd-status` | SDD進捗ダッシュボード |
| `make docker-dev` | Docker開発環境起動 |
| `make docker-test` | Dockerテスト実行 |
| `make lint` | リンター実行 |

## ルール

- 新機能の実装前に必ず `specs/` に仕様を作成する
- `# STUB` マーカーが残っているコードはレビューを通さない
- すべての公開関数に spec ID への参照を含める
- テストには必ず `@pytest.mark.spec()` マーカーを付与する
- 仕様変更時はコードとテストも同時に更新する
