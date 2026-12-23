<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-content-data, https://platform.claude.com/docs/en/manage-claude/compliance-api, https://platform.claude.com/docs/en/manage-claude/compliance-api-access, https://platform.claude.com/docs/en/api/compliance/activities/list, https://platform.claude.com/docs/en/api/compliance/apps/chats/list, https://platform.claude.com/docs/en/api/compliance/apps/chats/delete, https://platform.claude.com/docs/en/api/compliance/apps/projects/list, https://platform.claude.com/docs/en/api/compliance/apps/projects/delete, https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/list, https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/delete, https://platform.claude.com/docs/en/api/compliance/organizations/list, https://platform.claude.com/docs/en/api/compliance/groups/list, https://platform.claude.com/docs/en/api/compliance/apps/sessions/local/list, https://platform.claude.com/docs/en/api/compliance/apps/sessions/remote/list, https://platform.claude.com/docs/en/api/compliance/organizations/settings/retrieve, https://platform.claude.com/docs/en/api/compliance/organizations/users/list, https://platform.claude.com/docs/en/api/compliance/organizations/roles/list, https://platform.claude.com/docs/en/api/compliance/organizations/security_posture/retrieve, https://platform.claude.com/docs/en/api/compliance/organizations/user_preferences/list, https://platform.claude.com/docs/en/api/compliance/apps/chats/files/retrieve, https://platform.claude.com/docs/en/api/compliance/apps/projects/attachments/list, https://platform.claude.com/docs/en/api/compliance/apps/projects/collaborators/list, https://platform.claude.com/docs/en/api/compliance/apps/artifacts/retrieve, https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/download / last verified: 2026-12-23 -->

# compliance-curl

Copy-pasteable `curl` calls for the Compliance API (`/v1/compliance/*` on `https://api.anthropic.com`). All examples authenticate with a **Compliance Access Key** (`sk-ant-api01-...`, created in claude.ai → Organization settings → API) in the `x-api-key` header. An Admin API key also works, but only for the Activity Feed (`/v1/compliance/activities`).

```bash
export ANTHROPIC_COMPLIANCE_ACCESS_KEY="sk-ant-api01-..."
```

現行の公式 API リファレンスの例は `anthropic-version: 2026-10-21` と `Authorization: Bearer $ANTHROPIC_COMPLIANCE_API_KEY` を使っている。本ファイルでは `x-api-key` に `ANTHROPIC_COMPLIANCE_ACCESS_KEY` を渡す形にそろえている（両ヘッダー形式の差異は公式ドキュメントに説明がない）。公式ガイドの指示に従い、全例で `anthropic-version` を送る（省略すると、エンドポイントにより version `2023-06-01` として処理されるか 400 になる。security posture は必須）。

## Activity Feed の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/activities?limit=10&order=desc&organization_ids=$ORG_UUID" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

`activity_types[]` / `exclude_activity_types[]`（併用不可）、`actor_ids[]`、`created_at.gt/gte/lt/lte`、`after_id`/`before_id` でフィルタ・ページネーションできる。漏洩キーの監査には `activity_types[]=compliance_api_accessed` で `actor.api_key_id` を確認する。

## Organizations 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

サブリソース（roles / settings / users / chats / projects の `organization_ids` フィルタ）を呼ぶ前に、まずここで `org_uuid` を列挙する。

## Organization settings の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations/${ORGANIZATION_ID}/settings" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Organization users 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations/${ORG_UUID}/users" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Organization roles 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations/${ORG_UUID}/roles" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Groups 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/groups" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

`read:compliance_org_data` スコープが必要（メンバー一覧 `/v1/compliance/groups/{group_id}/members` のみ `read:compliance_user_data`）。

## Chats 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/chats" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

`organization_ids[]` / `user_ids[]`（最大 10 件）/ `created_at.gt/gte/lt/lte` / `updated_at.*`（組織全体の照会では `order_by=updated_at` が必要）/ `limit`（既定 100、最大 1000）/ `after_id` / `before_id` でフィルタ・ページネーションできる。

## Chat メッセージ履歴の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/chats/$CLAUDE_CHAT_ID/messages" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Chat の削除

> **警告**: 破壊的かつ不可逆な操作。チャットと関連する全メッセージ・ファイルをハード削除する（ファイル単体の削除は `apps/chats/files/{claude_file_id}`。new projects experience の添付にも使える）。`delete:compliance_user_data` スコープが必要。

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/chats/$CLAUDE_CHAT_ID" \
  -X DELETE \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Projects 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/projects" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Project の削除

> **警告**: 破壊的かつ不可逆な操作。プロジェクト配下のドキュメント・ロール・ナレッジベース・同期ソースを全てハード削除する。classic project は chats が残っていると 409 を返す（先に apps/chats/delete で削除する）。new projects experience の project（`chan_`）は、remote sessions・添付・memory ごと削除され、実行中の session は停止する。削除できない session があると 409、組織のコンプライアンス設定により 403、503 は一部だけ削除された可能性がある（`x-should-retry: false` なら再実行しない）。先に sessions と添付を export する。

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/projects/$PROJECT_ID" \
  -X DELETE \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Code Artifacts 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/code/artifacts" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

チャット内 Artifact（`apps/artifacts`）とは別リソース。作成時刻ではなく識別子順にソートされる。

## Code Artifact の削除

> **警告**: 破壊的かつ不可逆な操作。Code Artifact とその全バージョンを永久に削除する。200 は削除開始を意味し、コンテンツ除去は非同期に完了する。

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/code/artifacts/$ARTIFACT_ID" \
  -X DELETE \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Chats の更新分の取得（`order_by=updated_at`）

組織全体の照会（`user_ids[]` なし）で `order_by=updated_at` と `updated_at.gte` を指定する。remote sessions の同じ指定は下の Remote sessions 節を参照。

```bash
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/apps/chats" \
  -H "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  -H "anthropic-version: 2026-10-21" \
  --data-urlencode "order_by=updated_at" \
  --data-urlencode "updated_at.gte=2025-06-01T00:00:00Z" \
  --data-urlencode "limit=100"
```

## Local sessions 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/sessions/local" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

`created_at` 降順・forward-only のページネーション（`next_page` を `page` に渡す）。`created_at.gt/gte/lt/lte` と `updated_at.gte`（RFC 3339、UTC オフセット必須）、`limit`（既定 100、最大 500）で絞り込める。

## Remote sessions 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/sessions/remote" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

メタデータのみを新しい順に返す。`organization_ids[]`（最大 500）/ `user_ids[]`（最大 10）/ `project_ids[]`（最大 10。`is_coordinated` が true のプロジェクトのみ、組織 1 件指定が必須、`user_ids[]` と併用不可）/ `created_at.*` / `limit`（既定 100、最大 500）/ `page` で絞り込める。`order_by=updated_at` は `updated_at.gte` または `updated_at.gt` を毎ページ要求し（初回は直近 30 日以内）、他のフィルターは `organization_ids[]` のみ併用できる。

Adapted (not in the official docs): `order_by=updated_at` と `updated_at.gte` のクエリ例（公式の curl 例はクエリなし。パラメーターは公式リファレンスの記述に従う）。

```bash
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/apps/sessions/remote" \
  --data-urlencode "order_by=updated_at" \
  --data-urlencode "updated_at.gte=2026-12-01T00:00:00Z" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

組織のコンプライアンス設定で remote sessions の取得が許可されていない場合は 403（`error.details.error_code` = `organization_compliance_restricted`）を返す。

## Organization security posture の取得

`anthropic-version` ヘッダー必須。クエリパラメーターは付けられない（付けると 400）。

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations/${ORGANIZATION_ID}/security_posture" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

`controls[]` は評価時点の全コントロール（ページネーションなし）。エントリが無いコントロールは合格を意味しない。503 `posture_evaluation_failed` は `Retry-After` を待って再試行、504 は再試行可。

## Organization user preferences の取得（beta）

メンバーの "Instructions for Claude" と Cowork の "Global instructions" を返す。`user_ids[]`（最大 10）で絞り込み、`include_unset=true` で未設定メンバーも列挙、`next_page` が null になるまでページを辿る。

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/organizations/${ORG_UUID}/user_preferences" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Chat ファイルのメタデータ取得

`purview_sensitivity_labels`（Microsoft Purview の機密ラベル）を含む。本体のダウンロードは同じパスの末尾に `/content`。

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/chats/files/$CLAUDE_FILE_ID" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Project の attachments / collaborators 一覧の取得

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/projects/$PROJECT_ID/attachments" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"

curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/projects/$PROJECT_ID/collaborators" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## チャット内 Artifact バージョンのメタデータ取得

`md5` / `size_bytes` は `/content` の UTF-8 本文に対して計算された値で、DLP 側が本文を取得せずに突き合わせできる。

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/artifacts/$ARTIFACT_VERSION_ID" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Code Artifact の内容ダウンロード

最新バージョンの内容をストリームで返す。Claude Doc（`claude_docs`）と Claude Sheet（`claude_sheets`）は `multi_file_format=zip` が必須（Doc は text tab ごとの Word ファイルの ZIP、Sheet は .xlsx 1 つの ZIP）。

Adapted (not in the official docs): `?multi_file_format=zip` を付け、ZIP を `--output` で保存する（Doc / Sheet は必須、それ以外の複数ファイルの Artifact でも ZIP で返る）。

```bash
curl --fail-with-body -sS --output artifact.zip \
  "https://api.anthropic.com/v1/compliance/apps/code/artifacts/${ARTIFACT_ID}/content?multi_file_format=zip" \
  --header "anthropic-version: 2026-10-21" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```
