---
spec_id: "API-XXX"
title: "APIタイトル"
status: draft
author: ""
created: "YYYY-MM-DD"
updated: "YYYY-MM-DD"
module: "src/api/routes.py"
---

# API-XXX: APIタイトル

## 概要

このAPIの目的と背景を簡潔に記述する。

## エンドポイント

### `METHOD /path`

**説明**: エンドポイントの説明

#### リクエスト

| パラメータ | 型 | 必須 | 説明 |
|---|---|---|---|
| `param1` | `string` | Yes | パラメータの説明 |

**リクエストボディ例**:
```json
{
  "param1": "value"
}
```

#### レスポンス

**成功 (200)**:
```json
{
  "id": 1,
  "param1": "value"
}
```

**エラーレスポンス**:

| ステータス | 説明 | レスポンス例 |
|---|---|---|
| 400 | バリデーションエラー | `{"detail": "Invalid input"}` |
| 404 | リソース未検出 | `{"detail": "Not found"}` |
| 500 | サーバーエラー | `{"detail": "Internal server error"}` |

## 認証

認証要件を記述する（不要なら「認証不要」と記載）。

## レート制限

レート制限の要件を記述する（不要なら「制限なし」と記載）。

## 受入条件

- [ ] エンドポイントが仕様通りに動作すること
- [ ] エラーレスポンスが仕様通りであること
- [ ] 統合テストがパスすること
