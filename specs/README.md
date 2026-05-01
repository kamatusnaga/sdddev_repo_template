# 仕様書ガイド

## 仕様の書き方

1. `specs/templates/` から適切なテンプレートをコピーする
2. YAMLフロントマターの各フィールドを埋める
3. セクションに従って仕様を記述する
4. `make spec-validate` で構造を検証する

## ファイル命名規約

```
{SPEC_ID}-{短い説明}.md
```

例:
- `FEAT-001-user-authentication.md`
- `API-001-users-endpoint.md`
- `MODEL-001-user.md`

## ディレクトリ

| ディレクトリ | 内容 | プレフィックス |
|---|---|---|
| `features/` | 機能仕様 | `FEAT-XXX` |
| `api/` | API仕様 | `API-XXX` |
| `models/` | データモデル仕様 | `MODEL-XXX` |

## フロントマター必須フィールド

すべての仕様に以下のYAMLフロントマターが必要:

```yaml
---
spec_id: "FEAT-001"
title: "仕様タイトル"
status: draft | review | approved | implemented
author: "著者名"
created: "YYYY-MM-DD"
updated: "YYYY-MM-DD"
---
```
