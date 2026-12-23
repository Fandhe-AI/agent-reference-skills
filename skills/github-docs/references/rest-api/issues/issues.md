# Issues API

Issue の CRUD 操作を行うエンドポイント。PR も Issue として扱われるため、`pull_request` キーの有無で判別する。

## エンドポイント

| メソッド | パス | 説明 |
|---|---|---|
| GET | `/issues` | 認証ユーザーに割り当てられた Issue の一覧取得 |
| GET | `/orgs/{org}/issues` | Organization の Issue 一覧取得 |
| GET | `/repos/{owner}/{repo}/issues` | リポジトリの Issue 一覧取得 |
| GET | `/repos/{owner}/{repo}/issues/{issue_number}` | 単一 Issue の取得 |
| POST | `/repos/{owner}/{repo}/issues` | Issue の作成 |
| PATCH | `/repos/{owner}/{repo}/issues/{issue_number}` | Issue の更新 |
| PUT | `/repos/{owner}/{repo}/issues/{issue_number}/lock` | Issue のロック |
| DELETE | `/repos/{owner}/{repo}/issues/{issue_number}/lock` | Issue のアンロック |

## パラメータ

### 作成・更新の status（public preview）

| パラメータ | 型 | 説明 |
|---|---|---|
| `status` | string | 作成時: `Draft`, `Backlog`, `Todo`, `In progress`, `In review`（省略時は `Backlog`。権限が無い場合は無視されて `Backlog`）。更新時は `Done`, `Not planned`, `Duplicate` も指定でき、必要に応じて `state` / `state_reason` も更新される（同時に渡す場合は status と矛盾しない値にする）。issue status が使えないリポジトリでは無視される |
| `duplicate_issue_id` | integer | 重複元 Issue の ID。`status: Duplicate` への変更では必須。`state_reason: duplicate` でも使う |
| `issue_field_values` | array | 作成時に issue field の値を設定（`field_id` と `value`。multi-select は option 名の配列）。issue field が無効な場合は黙って破棄される |

一覧の `issue_field_values` クエリは `field_slug:value` のカンマ区切り（例: `priority:Urgent,severity:High`）で、すべてに一致する Issue を返す。個人所有と Organization 所有の両方のリポジトリに対応する。

### 一覧取得パラメータ

| パラメータ | 型 | 説明 |
|---|---|---|
| `state` | string | 状態フィルタ（`open`, `closed`, `all`）。デフォルト: `open` |
| `labels` | string | カンマ区切りのラベル名でフィルタ |
| `sort` | string | ソート基準（`created`, `updated`, `comments`）。デフォルト: `created` |
| `direction` | string | ソート方向（`asc`, `desc`）。デフォルト: `desc` |
| `since` | string | ISO 8601 形式の日時。この日時以降に更新された Issue のみ返す |
| `assignee` | string | アサイニーでフィルタ。`none` で未割当、`*` で割当済み |
| `milestone` | string | マイルストーン番号でフィルタ。`none` で未設定、`*` で設定済み |
| `filter` | string | フィルタ種別（`assigned`, `created`, `mentioned`, `subscribed`, `repos`, `all`） |

### 作成・更新パラメータ

| パラメータ | 型 | 説明 |
|---|---|---|
| `title` | string | Issue のタイトル（作成時は必須） |
| `body` | string | Issue の本文 |
| `assignees` | array of string | アサイニーのユーザー名。更新時は追加ではなく全置換（`[]` で全消去） |
| `labels` | array of string | ラベル名。更新時は追加ではなく全置換（`[]` で全消去） |
| `milestone` | integer | マイルストーン番号 |
| `state` | string | 状態（`open`, `closed`）。更新時のみ |

## 注意事項

- PR も Issue として返される。レスポンスに `pull_request` キーが存在する場合はプルリクエストである
- ロック時に `lock_reason` パラメータで理由を指定可能（`off-topic`, `too heated`, `resolved`, `spam`）

## Notes

- 出典（2026-12-24 に追記・変更した項目）: https://docs.github.com/en/rest/issues/issues （取得 2026-12-24）
