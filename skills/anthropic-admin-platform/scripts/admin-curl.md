<!-- source: https://platform.claude.com/docs/en/manage-claude/admin-api, https://platform.claude.com/docs/en/api/organization/users, https://platform.claude.com/docs/en/api/organization/invites, https://platform.claude.com/docs/en/api/organization/workspaces, https://platform.claude.com/docs/en/api/organization/api_keys, https://platform.claude.com/docs/en/api/beta/organization/usage_report, https://platform.claude.com/docs/en/api/beta/organization/cost_report, https://platform.claude.com/docs/en/manage-claude/usage-cost-api, https://platform.claude.com/docs/en/manage-claude/spend-limits-api, https://platform.claude.com/docs/en/api/beta/organization/spend_limits/list, https://platform.claude.com/docs/en/manage-claude/plugins-api, https://platform.claude.com/docs/en/manage-claude/opentelemetry/api, https://platform.claude.com/docs/en/api/organization/telemetry_destinations, https://platform.claude.com/docs/en/manage-claude/organization-webhooks, https://platform.claude.com/docs/en/api/beta/organization/webhooks, https://platform.claude.com/docs/en/manage-claude/claude-tag-api, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/credentials, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/domains, https://platform.claude.com/docs/en/manage-claude/project-tags, https://platform.claude.com/docs/en/manage-claude/academy-enrollments, https://platform.claude.com/docs/en/manage-claude/ip-allowlist-api, https://platform.claude.com/docs/en/manage-claude/user-profiles, https://platform.claude.com/docs/en/api/beta/user_profiles, https://platform.claude.com/docs/en/api/beta/organization/analytics/connectors/list / last verified: 2026-12-23 -->

# admin-curl

Copy-pasteable `curl` calls for the Admin API (`/v1/organizations/*`). All examples authenticate with an **Admin API key** (`sk-ant-admin...`) in the `x-api-key` header, exported as `ANTHROPIC_ADMIN_KEY`. Every request sends `anthropic-version: 2026-10-21`, following the official examples.

```bash
export ANTHROPIC_ADMIN_KEY="sk-ant-admin01-..."
```

Admin API keys are created in Claude Console → Settings → Admin keys, by an organization admin/owner. New API keys (regular `sk-ant-api03-...` keys) cannot be created through the Admin API — only through Console.

Spend Limits API は主に Claude Enterprise 向け。List Spend Limits（beta ヘッダー `spend-limit-reads-2026-09-26`）と Set Spend Limit は、Claude Console 組織でも早期アクセス preview として使える（Anthropic のアカウントチームへ申請）。Plugins API は Claude Enterprise 専用。いずれもスコープ付き Admin API key（`read:spend_limits` / `write:spend_limits` / `read:plugins` / `write:plugins`）が必要。project tags（beta）と Claude Academy enrollments は Enterprise Admin API key が必要で、公式例の `$ANTHROPIC_API_KEY` を `$ANTHROPIC_ADMIN_KEY` に置き換えている。公式ガイドの例は環境変数名に `ANTHROPIC_API_KEY` を使うが、本ファイルでは `ANTHROPIC_ADMIN_KEY` に統一している。2026-12 追記分の Webhooks / Claude Tag も、公式 API リファレンスの `Authorization: Bearer $ANTHROPIC_API_KEY` を `x-api-key: $ANTHROPIC_ADMIN_KEY` に置き換えている（Claude Tag は Enterprise Admin API key が必要で Console のキーは使えない。Analytics connectors は Enterprise の Analytics API key 専用で `ANTHROPIC_ANALYTICS_KEY` を使う）（`anthropic-version: 2026-10-21` と beta ヘッダーは公式例のまま）。IP allowlist と User profiles は公式例の認証ヘッダーをそのまま使う。

## 組織情報の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/me" \
    --header "anthropic-version: 2026-10-21" \
    --header "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Users 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/users" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

`email` / `limit` / `after_id` / `before_id` クエリパラメータでフィルタ・ページネーションできる。

## User の role 更新

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/users/$USER_ID" \
    -H "Content-Type: application/json" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{"role": "developer"}'
```

`role` は Console/API org では `user` / `developer` / `billing` / `claude_code_user`（`admin` は API 経由で付与不可）。

## User の削除

> **警告**: 削除は組織からのメンバー除外であり取り消せない。admin role を持つメンバーは API 経由で削除できない。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/users/$USER_ID" \
    -X DELETE \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Invite の作成

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/invites" \
    -H "Content-Type: application/json" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{
          "email": "user@emaildomain.com",
          "role": "user"
        }'
```

Organization invite は作成から 21 日で失効し、期限は変更できない。

## Invite 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/invites?limit=10" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Invite の削除

> **警告**: 削除は取り消せない。`pending` 状態の Invite に対して行う想定操作。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/invites/$INVITE_ID" \
    -X DELETE \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Workspace 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/workspaces" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

`include_archived=true` でアーカイブ済みも含める。

## Workspace の作成

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/workspaces" \
    -H "Content-Type: application/json" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{"name": "x"}'
```

## Workspace の更新

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/workspaces/$WORKSPACE_ID" \
    -H "Content-Type: application/json" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{"name": "renamed-workspace"}'
```

## Workspace のアーカイブ

> **警告**: アーカイブ後は多くのサブリソース操作が 400 を返す。不可逆性・復元手段は公式ドキュメントに明記がないため、復元できない前提で実施すること。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/workspaces/$WORKSPACE_ID/archive" \
    -X POST \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Workspace Member の追加

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/workspaces/$WORKSPACE_ID/members" \
    -H "Content-Type: application/json" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{"user_id": "'"$USER_ID"'", "workspace_role": "workspace_developer"}'
```

`workspace_role` は `workspace_admin` / `workspace_developer` / `workspace_restricted_developer` / `workspace_user`（`workspace_billing` は create/update で指定不可）。

## API Keys 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/api_keys" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

`status`（`active` / `archived` / `expired` / `inactive`）・`workspace_id`・`created_by_user_id` でフィルタできる。API キーのシークレット値はどのレスポンスにも含まれない。

## API Key のステータス更新

> **警告**: `status` の変更は API キーの利用可否に影響する破壊的操作。挙動の詳細は公式ドキュメントに明記がないため、対象キーを確認してから実施すること。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/api_keys/$API_KEY_ID" \
    -H "Content-Type: application/json" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{"status": "archived"}'
```

## Usage Report の取得（Messages API）

```bash
curl "https://api.anthropic.com/v1/organizations/usage_report/messages?\
starting_at=2025-01-08T00:00:00Z&\
ending_at=2025-01-15T00:00:00Z&\
bucket_width=1d" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

`bucket_width` は `1m` / `1h` / `1d`。`group_by[]` に `model` / `workspace_id` / `service_tier` / `context_window` / `inference_geo` / `speed`（beta、`anthropic-beta: fast-mode-2026-02-01` 必須）を指定できる。

## Usage Report の取得（Claude Code）

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/usage_report/claude_code?starting_at=2025-08-01" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

`starting_at` は `YYYY-MM-DD` の単日指定。

## Cost Report の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/cost_report?starting_at=2025-08-01T00:00:00Z" \
    -H "anthropic-version: 2026-10-21" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

`group_by[]` に `description` / `workspace_id` を指定できる。granularity は `1d` のみ。Priority Tier のコストはこのエンドポイントに含まれない（usage エンドポイントの `service_tier: priority` で追跡する）。

## Spend Limits: spend limit 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl https://api.anthropic.com/v1/organizations/spend_limits \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: spend-limit-reads-2026-09-26' \
    -H "X-Api-Key: $ANTHROPIC_ADMIN_KEY"
```

List Spend Limits は beta ヘッダー `anthropic-beta: spend-limit-reads-2026-09-26` が必須。Claude Enterprise 向けで、Claude Console 組織は早期アクセス preview（Anthropic のアカウントチームへ申請）。公式 API リファレンスの例は環境変数名に `ANTHROPIC_API_KEY` を使うが、本ファイルでは `ANTHROPIC_ADMIN_KEY` に統一している。`scope_type[]` / `limit`（1〜1000）/ `page` で絞り込める。以降の Spend Limits 節は公式ガイドの例で、`anthropic-beta` ヘッダーを付けていない。

## Spend Limits: 各メンバーの effective spend limit 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/spend_limits/effective?limit=20" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

`read:spend_limits` スコープが必要。Claude Enterprise 専用（Claude Console 組織は対象外）。金額は課金通貨の minor unit（USD ならセント）の文字列で、`amount` が `null` なら unlimited。

## Spend Limits: 単一 spend limit の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/spend_limits/spl_01AbCdEfGhIjKlMnOpQrSt" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Spend Limits: per-user override の設定

> **警告**: `(scope, period)` をキーとする upsert。同じユーザー・期間の既存 spend limit は上書きされる。`write:spend_limits` スコープが必要。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/spend_limits" \
    -H "content-type: application/json" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -d '{"scope": {"type": "user", "user_id": "user_01AbCdEfGh"}, "amount": "75000"}'
```

Claude Enterprise 組織が指定できる `scope.type` は `user` のみ（seat tier・group・organization のデフォルトは claude.ai の設定画面で変更する）。Claude Console 組織は早期アクセスで `organization` / `workspace` を指定でき、それ以外の組み合わせは 400 になる。

## Spend Limits: per-user override の削除

> **警告**: メンバーは継承された seat tier / group / organization のデフォルトに戻る（なければ unlimited）。`write:spend_limits` スコープが必要。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X DELETE "https://api.anthropic.com/v1/organizations/spend_limits/spl_01RsTuVwXyZaBcDeFgHiJk" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Spend Limits: increase request 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -g "https://api.anthropic.com/v1/organizations/spend_limit_increase_requests?status[]=pending&limit=50" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

`-g` は `status[]` のブラケットを curl の glob 展開から守る。`status[]` は `pending` / `approved` / `denied`。

## Spend Limits: increase request の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/spend_limit_increase_requests/slir_01AbCdEfGhIjKlMnOpQrSt" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Spend Limits: increase request の承認

> **警告**: 承認すると申請者の per-user spend limit が `amount` で書き込まれ、request は `approved`（終端状態）になる。`suppress_notification: true` を付けないとメンバーへ通知メールが送られる。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/spend_limit_increase_requests/slir_01AbCdEfGhIjKlMnOpQrSt/approve" \
    -H "content-type: application/json" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -d '{"amount": "75000", "suppress_notification": true}'
```

## Spend Limits: increase request の却下

> **警告**: request は `denied`（終端状態）になる。承認済みの request の却下は拒否される。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/spend_limit_increase_requests/slir_01AbCdEfGhIjKlMnOpQrSt/deny" \
    -H "content-type: application/json" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -d '{"suppress_notification": true}'
```

## Plugins: プラグイン一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugins?owner_type=organization&limit=20" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

Plugins API は Claude Enterprise 専用。beta ヘッダーは不要（`ce-plugins-2026-09-01` は省略できる。送る場合と送らない場合で一部の値の形式が異なる。詳細は `../references/admin-api/plugins-api.md`）。

## Plugins: プラグインのアップロード

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/plugins" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -F "files[]=@dist/sales-toolkit.zip" \
    -F "release_notes=First release"
```

`write:plugins` スコープが必要。body は `multipart/form-data`。アップロード要件は公式ガイドの Upload requirements を参照。

## Plugins: プラグインの取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugins: served version の変更

> **警告**: プラグインが pin される。pin 済みプラグインは現時点で unpin できず（API・claude.ai とも）、以降のアップロードは自動配信されなくなる。変更は返却前にメンバーへ反映される。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL" \
    -H "content-type: application/json" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -d '{"served_version_id": "pluginver_01Jd5sK2nQ8wE4rT6yU1iO3p"}'
```

## Plugins: プラグインの削除

> **警告**: プラグインと全 version を完全に削除し、取り消せない（version 単位の削除はない）。`write:plugins` スコープが必要。organization-owned プラグインを可逆的に止めるには、次の 2 点を行う。(1) 組織全体の installation setting を `not_available` にする。(2) `GET /v1/organizations/plugins/{plugin_id}/installation_settings` が返すグループ設定をすべて削除するか `not_available` にする（グループ設定はそのメンバーに対して組織全体の値を上書きするため）。これらの書き込みは並列にせず 1 件ずつ送る。member-owned プラグインは、この API では manual marketplace での削除以外に止める方法がない。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X DELETE "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugins: version 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL/versions?limit=50" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugins: version の作成

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL/versions" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -F "files[]=@dist/sales-toolkit.zip" \
    -F "release_notes=Adds the call-prep command."
```

manual marketplace の organization-owned プラグインのみ対象。アップロードする manifest の `name` はプラグインの `name` と一致する必要がある。

## Plugins: version の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL/versions/latest" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugins: version のファイルのダウンロード

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL/versions/pluginver_01Km7tL4pR9xF5sU2zV3jP6q/content" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -o plugin_01Hq3vX8kZcN2mB7pR4tY9wL_pluginver_01Km7tL4pR9xF5sU2zV3jP6q.zip
```

URL の `versions/` 直後には version ID を指定する（`latest` は不可）。member-owned プラグインのダウンロードは Compliance API の Activity Feed に `claude_plugin_archive_accessed` として記録される。

## Plugins: installation settings 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL/installation_settings" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugins: installation setting の設定

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL/installation_settings/rbac_group_01F3xQqQzXyWvUtSrQpOnMlK" \
    -H "content-type: application/json" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -d '{"installation_preference": "available"}'
```

`installation_preference` は `required` / `auto_install` / `available` / `not_available`。URL 末尾の対象には `organization` または `rbac_group_...` の ID を指定する。同一プラグインへの書き込みは並列にせず 1 件ずつ送る（並列時は `503` + `x-should-retry: true` が返りうる）。

## Plugins: installation setting の削除

> **警告**: `organization` target を削除するとプラグインは marketplace のデフォルトを再び継承する。group target を削除するとその group のメンバーは組織全体の値などへフォールバックする。

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X DELETE "https://api.anthropic.com/v1/organizations/plugins/plugin_01Hq3vX8kZcN2mB7pR4tY9wL/installation_settings/rbac_group_01F3xQqQzXyWvUtSrQpOnMlK" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugins: shares 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugins/plugin_01Mr2wP7sU3aJ8vX5cY6nS9t/shares" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugin Marketplaces: 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugin_marketplaces?owner_type=organization" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugin Marketplaces: 取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/plugin_marketplaces/marketplace_01Lp8uM5qS1yG6tV3aW4kQ7r" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21"
```

## Plugin Marketplaces: デフォルト installation setting の設定

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/plugin_marketplaces/marketplace_01Lp8uM5qS1yG6tV3aW4kQ7r" \
    -H "content-type: application/json" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -d '{"default_installation_preference": "available"}'
```

marketplace の作成・リポジトリ接続・削除は claude.ai 側で行い、この API にはない。

## Plugin Marketplaces: リポジトリ内容の検証

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/plugin_marketplaces/validate_repository" \
    -H "content-type: application/json" \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -H "anthropic-version: 2026-10-21" \
    -d '{"repository_url": "https://github.com/example-org/claude-plugins", "ref": "release-candidate"}'
```

`validate_archive`（アーカイブのアップロード検証）の curl は公式ガイドの Validate marketplace content を参照。

## Telemetry Destinations: destination の作成

> **警告**: 作成すると組織の Claude Platform アクティビティのトレースが、指定した外部 OTLP/HTTP エンドポイントへ送信され、送信後のデータは送信先サービスの保持・アクセス制御下に置かれる。Content mode が Full content の場合はプロンプト・応答を含みうるため、例は `metadata_only` を使う。

Adapted (not in the official docs): 2026-12-09 以降 Console の API キー（Admin API key を含む）ではこの操作がエラーになるため、公式例の `x-api-key` を `org:admin` の bearer token（`ANTHROPIC_ORG_ADMIN_TOKEN`、`ant auth login --profile admin --scope "org:admin"` または service account の federated token）に置き換えた。`ANTHROPIC_API_KEY` は未設定にする。

```bash
curl --fail-with-body -sS "https://api.anthropic.com/v1/organizations/telemetry_destinations" \
    -H "Authorization: Bearer $ANTHROPIC_ORG_ADMIN_TOKEN" \
    -H "anthropic-version: 2026-10-21" \
    -H "content-type: application/json" \
    -d '{
      "endpoint_url": "https://gateway.example.com/otlp",
      "headers": {"authorization": "Bearer YOUR_OBSERVABILITY_API_KEY"},
      "traces": {"content_mode": "metadata_only"},
      "workspaces": {"type": "all"}
    }'
```

beta ヘッダーは不要。2026-12-09 以降、Console の API キー（Admin API key を含む）で呼べるのは参照系（List / Retrieve / List Workspaces / Test）のみで、Create / Update / Delete / Add・Remove Workspace は Console、admin サインインの `ant` CLI、または service account の `org:admin` token が必要（上の例は bearer token 版）。`traces.content_mode` は `"metadata_only"`（既定。識別子・タイミング・ステータス・トークン数等のメタデータのみ）と `"content"`（Full content。メッセージ・ツール内容を含む）の 2 値。HIPAA 等のデータ取り扱い制限がある組織は `"content"` を選べず、メタデータのみが送信される。

## Telemetry Destinations: 一覧の取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/telemetry_destinations" \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_ADMIN_KEY"
```

## Telemetry Destinations: 取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/telemetry_destinations/${DESTINATION_ID}" \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_ADMIN_KEY"
```

## Telemetry Destinations: テストスパンの送信

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/telemetry_destinations/${DESTINATION_ID}/test" \
    -X POST \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_ADMIN_KEY"
```

`anthropic.test` スパンが送信先の observability platform に届くことを確認する。

## Telemetry Destinations: 対象 workspace の一覧取得

Adapted (not in the official docs): 公式ガイドの例または API リファレンスの記載をもとに、環境変数名・ID・値・ヘッダーを本ファイルの形式にした例。

```bash
curl "https://api.anthropic.com/v1/organizations/telemetry_destinations/${DESTINATION_ID}/workspaces" \
    -H 'anthropic-version: 2026-10-21' \
    -H "X-Api-Key: $ANTHROPIC_ADMIN_KEY"
```

## Telemetry Destinations: workspace の追加

Adapted (not in the official docs): 2026-12-09 以降 Console の API キー（Admin API key を含む）ではこの操作がエラーになるため、公式例の `x-api-key` を `org:admin` の bearer token（`ANTHROPIC_ORG_ADMIN_TOKEN`、`ant auth login --profile admin --scope "org:admin"` または service account の federated token）に置き換えた。`ANTHROPIC_API_KEY` は未設定にする。

```bash
curl "https://api.anthropic.com/v1/organizations/telemetry_destinations/${DESTINATION_ID}/workspaces/${WORKSPACE_ID}" \
    -X POST \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_ORG_ADMIN_TOKEN"
```

OpenTelemetry ガイドでは、個別 workspace の追加・削除は Workspaces が Selected の destination に対する操作として説明されている。

## Telemetry Destinations: workspace の削除

Adapted (not in the official docs): 2026-12-09 以降 Console の API キー（Admin API key を含む）ではこの操作がエラーになるため、公式例の `x-api-key` を `org:admin` の bearer token（`ANTHROPIC_ORG_ADMIN_TOKEN`、`ant auth login --profile admin --scope "org:admin"` または service account の federated token）に置き換えた。`ANTHROPIC_API_KEY` は未設定にする。

```bash
curl "https://api.anthropic.com/v1/organizations/telemetry_destinations/${DESTINATION_ID}/workspaces/${WORKSPACE_ID}" \
    -X DELETE \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_ORG_ADMIN_TOKEN"
```

## Telemetry Destinations: destination の削除

> **警告**: destination を削除するとスパンの送信が止まる。取り消せるかは公式ドキュメントに明記がないため、再作成が必要になる前提で実施すること。

Adapted (not in the official docs): 2026-12-09 以降 Console の API キー（Admin API key を含む）ではこの操作がエラーになるため、公式例の `x-api-key` を `org:admin` の bearer token（`ANTHROPIC_ORG_ADMIN_TOKEN`、`ant auth login --profile admin --scope "org:admin"` または service account の federated token）に置き換えた。`ANTHROPIC_API_KEY` は未設定にする。

```bash
curl "https://api.anthropic.com/v1/organizations/telemetry_destinations/${DESTINATION_ID}" \
    -X DELETE \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_ORG_ADMIN_TOKEN"
```

destination の更新（`POST /v1/organizations/telemetry_destinations/{id}`）の curl は、公式 API リファレンスの例が空 body のため本ファイルには収録しない。

## Webhooks: endpoint 一覧の取得

beta ヘッダー `anthropic-beta: webhooks-2026-10-07` が全リクエストで必要（無いと 404。組織で機能が有効になるまでも 404。HIPAA readiness 有効の組織では利用不可）。Admin API key、`org:admin` スコープの OAuth bearer token、または組織スコープの個人・サービスアカウントキーで呼ぶ。

Adapted (not in the official docs): 認証ヘッダーを公式例の `Authorization: Bearer $ANTHROPIC_API_KEY` から `x-api-key: $ANTHROPIC_ADMIN_KEY` に置き換えた。

```bash
curl https://api.anthropic.com/v1/organizations/webhooks \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: webhooks-2026-10-07' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Webhooks: endpoint の作成

Adapted (not in the official docs): 認証ヘッダーを公式例の `Authorization: Bearer $ANTHROPIC_API_KEY` から `x-api-key: $ANTHROPIC_ADMIN_KEY` に置き換えた。

```bash
curl https://api.anthropic.com/v1/organizations/webhooks \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: webhooks-2026-10-07' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{
          "enabled_events": [
            "user_profile.enforcement_action_opened",
            "user_profile.enforcement_action_resolved"
          ],
          "url": "https://example.com/anthropic-webhooks",
          "name": "Enforcement actions"
        }'
```

## Webhooks: endpoint の取得

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/organizations/webhooks/${WEBHOOK_ENDPOINT_ID}" \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: webhooks-2026-10-07' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Webhooks: signing secret の再生成

> **警告**: 古い secret は直ちに使えなくなり、新しい secret はこのレスポンスでしか返らない。受信側の secret を更新する手順を用意してから実施すること。

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/organizations/webhooks/${WEBHOOK_ENDPOINT_ID}/regenerate_signing_secret" \
    -X POST \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: webhooks-2026-10-07' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Webhooks: endpoint の削除

> **警告**: endpoint を削除するとそのエンドポイントへの配信が止まる。`$WEBHOOK_ENDPOINT_ID` は一覧で確認した対象のみを指定する。

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/organizations/webhooks/${WEBHOOK_ENDPOINT_ID}" \
    -X DELETE \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: webhooks-2026-10-07' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

endpoint の更新（`POST /v1/organizations/webhooks/{id}`）の curl は、公式 API リファレンスの例が空 body（`-d '{}'`）のため収録しない。

## Claude Tag: Slack workspace 一覧の取得

Enterprise Admin API key が必要（`GET` は `read:claude_tag`、`POST` / `DELETE` は `write:claude_tag` スコープ。Claude Console で作成したキーは使えない）。beta ヘッダー `anthropic-beta: experimental-claude-tag-2026-10-21` が必要。

Adapted (not in the official docs): 認証ヘッダーを公式例の `Authorization: Bearer $ANTHROPIC_API_KEY` から `x-api-key: $ANTHROPIC_ADMIN_KEY` に置き換えた。

```bash
curl https://api.anthropic.com/v1/organizations/claude_tag/slack_workspaces \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Claude Tag: workspace 設定の更新

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/organizations/claude_tag/slack_workspaces/${ID}" \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{
          "settings": {
            "enabled": true,
            "instructions": "Keep replies short."
          }
        }'
```

## Claude Tag: Slack channel 一覧の取得

`slack_workspace_id`（Slack 自身の workspace ID）が必須。

Adapted (not in the official docs): 認証ヘッダーを公式例の `Authorization: Bearer $ANTHROPIC_API_KEY` から `x-api-key: $ANTHROPIC_ADMIN_KEY` に置き換えた。

```bash
curl -G https://api.anthropic.com/v1/organizations/claude_tag/slack_channels \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d 'slack_workspace_id=slack_workspace_id'
```

## Claude Tag: Slack channel のセットアップ

Adapted (not in the official docs): 認証ヘッダーを公式例の `Authorization: Bearer $ANTHROPIC_API_KEY` から `x-api-key: $ANTHROPIC_ADMIN_KEY` に置き換えた。

```bash
curl https://api.anthropic.com/v1/organizations/claude_tag/slack_channels \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{
          "slack": {
            "channel_id": "C0456EFGH",
            "workspace_id": "T0123ABCD"
          },
          "settings": {
            "enabled": true,
            "instructions": "Keep replies short."
          }
        }'
```

## Claude Tag: Slack channel の削除

> **警告**: 取り消せない。channel の保存済み設定と Bundle Target を削除し、続けてバックグラウンドで channel のセッションとトランスクリプト・メモリ・routines・公開済み artifact も削除する（Slack 側の channel とメッセージは変わらない）。`enabled` が true に解決される channel は 400 `slack_channel_enabled` で拒否されるため、先に `enabled` を false にする。`$ID` は取得で確認した対象のみを指定する。

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/organizations/claude_tag/slack_channels/${ID}" \
    -X DELETE \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Claude Tag: bundle の取得と target の追加

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl https://api.anthropic.com/v1/organizations/claude_tag/bundles \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"

curl "https://api.anthropic.com/v1/organizations/claude_tag/bundles/${BUNDLE_ID}/targets" \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
    -d '{
          "slack_channel_id": "slch_01SvpyRQK3nN6eH9uhRA7n1q",
          "type": "slack_channel"
        }'
```

## Claude Tag: bundle の target 削除

> **警告**: Bundle を Slack channel または workspace から外す（再実行は 404）。`$BUNDLE_ID` と `$TARGET_ID` の両方を一覧で確認してから指定する。

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/organizations/claude_tag/bundles/${BUNDLE_ID}/targets/${TARGET_ID}" \
    -X DELETE \
    -H 'anthropic-version: 2026-10-21' \
    -H 'anthropic-beta: experimental-claude-tag-2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Claude Tag: bundle への credential の追加

Enterprise Admin API key（`write:claude_tag`）と beta ヘッダーが必要。秘密値は環境変数から渡し、コマンド履歴やログに残さない。Bundle が付いた場所で Claude と作業できる人は credential を使わせられる。

Adapted (not in the official docs): 認証の環境変数名を `ANTHROPIC_ADMIN_KEY` にし、対象 ID を変数にした。本文は、export 済みの `BILLING_API_KEY` から `jq` で組み立てて JSON エスケープする。

```bash
jq -n '{
  display_name: "Billing API",
  allowed_hosts: ["billing.example.com"],
  auth: {
    type: "bearer",
    headers: [
      {name: "Authorization", value: ("Bearer " + env.BILLING_API_KEY)}
    ]
  }
}' | curl -X POST "https://api.anthropic.com/v1/organizations/claude_tag/bundles/${BUNDLE_ID}/credentials" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21" \
  -d @-
```

## Claude Tag: bundle への domain の追加

`action` は `allow` または `block`。

Adapted (not in the official docs): 認証の環境変数名を `ANTHROPIC_ADMIN_KEY` にし、対象 ID を変数にした。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/claude_tag/bundles/${BUNDLE_ID}/domains" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21" \
  -d '{
    "match": {"hosts": ["status.example.com"]},
    "action": {"type": "allow"}
  }'
```

## Project tags: tag key 一覧の取得

Claude Enterprise・beta。`read:project_tags` が必要。

Adapted (not in the official docs): 認証の環境変数名を `ANTHROPIC_ADMIN_KEY` にした。

```bash
curl "https://api.anthropic.com/v1/organizations/apps/project_tag_keys" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: ce-project-tags-2026-10-09"
```

## Project tags: 値の追加

`write:project_tags` が必要。値は組織内の全員に見える。

Adapted (not in the official docs): 認証の環境変数名を `ANTHROPIC_ADMIN_KEY` にし、対象 ID を変数にした。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/apps/project_tag_keys/${PROJECT_TAG_KEY_ID}/values" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: ce-project-tags-2026-10-09" \
  -d '{"value": "CC-4410"}'
```

## Project tags: プロジェクトのタグの設定

指定した key だけが変わる。値に `null` を指定するとそのタグを外すため、対象の `PROJECT_ID` を確認してから実行する。

Adapted (not in the official docs): 認証の環境変数名を `ANTHROPIC_ADMIN_KEY` にし、対象 ID を変数にした。

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/apps/projects/${PROJECT_ID}/tags" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: ce-project-tags-2026-10-09" \
  -d '{"tags": {"cost_code": "CC-4410", "team": "research"}}'
```

## Claude Academy: enrollment 一覧の取得

Claude Enterprise のみ（HIPAA readiness 有効の組織は不可）。`read:academy` が必要。応答にはメンバーのメールアドレスが含まれる。

Adapted (not in the official docs): 認証の環境変数名を `ANTHROPIC_ADMIN_KEY` にした。

```bash
# Returns one page. For the next page, send the same request with `page` set to the response's `next_page`. On the last page, `next_page` is `null`.
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/organizations/academy/enrollments" \
  -d "order_by=updated_at" \
  -d "order=asc" \
  -d "limit=1000" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## IP allowlist: 現在のリストの取得

beta ヘッダー `anthropic-beta: admin-ip-allowlist-2026-10-22` が必要。公式例は `org:admin` スコープの access token を `Authorization: Bearer` で送る（Enterprise Admin API key などのキーは `authorization` の代わりに `x-api-key` で送る）。書き込む前に必ず読み、返ってくる `ip_ranges_version` を控える。

```bash
curl "https://api.anthropic.com/v1/organizations/ip_allowlist" \
  -H "authorization: Bearer $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: admin-ip-allowlist-2026-10-22"
```

## IP allowlist: リストの置き換え

> **警告**: 書き込みはリスト全体を置き換える。リストを広げすぎる（全 IPv4 を許可）ことも、自分のアクセス元を含めず閉め出すことも可能。allowlist が有効な間は、リストに載っているアドレスから送信する。IPv4 と IPv6 は別々の range が必要。直前に取得した `ip_ranges_version` を渡し、使用中の range を入れ替える場合は公式の手順に従う。

```bash
curl "https://api.anthropic.com/v1/organizations/ip_allowlist" \
  -H "authorization: Bearer $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: admin-ip-allowlist-2026-10-22" \
  -H "content-type: application/json" \
  -d '{
    "ip_ranges": ["198.51.100.0/24", "203.0.113.0/24", "2001:db8::/48"],
    "ip_ranges_version": "09b7842f4c2732d8848f1d4c2fa72b037903aaa8568c48d3db55a3c7bed395a8"
  }'
```

## User profiles: 作成と取得

公式の API リファレンス例の認証ヘッダー（`Authorization: Bearer $ANTHROPIC_API_KEY`）のまま。作成した user profile の不透明 ID をエンドユーザーごとのリクエストに付ける。

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl https://api.anthropic.com/v1/user_profiles \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d '{
          "external_user_details": {
            "account_status": "active",
            "country": "US",
            "entity_type": "business",
            "onboarded_at": "2024-11-02T08:15:00Z",
            "reference_id": "user_12345"
          },
          "metadata": {},
          "name": "Example User"
        }'

curl "https://api.anthropic.com/v1/user_profiles/${USER_PROFILE_ID}" \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## User profiles: 更新

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/user_profiles/${USER_PROFILE_ID}" \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d '{
          "external_user_details": {
            "account_status": "suspended"
          }
        }'
```

## User profiles: enrollment link の作成 (Action URL)

Claude API 向け。`POST /v1/user_profiles/{id}/action_urls` に `action.type=enroll_end_user` を渡す。`/enrollment_url`（`anthropic-beta: user-profiles-2026-08-18`、本文なし）は Claude Platform on AWS 用で、`api.anthropic.com` には使わない。

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/user_profiles/${USER_PROFILE_ID}/action_urls" \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d '{
          "action": {
            "type": "enroll_end_user"
          }
        }'
```

## User profiles: 削除

> **警告**: 先にそのプロファイル ID の送信を止めること（削除後の挙動は公式の User profiles ガイドの Delete a profile を参照）。`$USER_PROFILE_ID` は取得で確認した対象のみを指定する。

Adapted (not in the official docs): URL を変数展開前提でダブルクォートし、変数を `${VAR}` 形式にした。

```bash
curl "https://api.anthropic.com/v1/user_profiles/${USER_PROFILE_ID}" \
    -X DELETE \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## Analytics: connectors 一覧の取得

Claude Enterprise Analytics API のエンドポイントで、`read:analytics` スコープを持つ Analytics API key（claude.ai の Organization settings > API でプライマリオーナーが作成）が必要。Console の Admin API key（`sk-ant-admin01...`、`ANTHROPIC_ADMIN_KEY`）とは交換できない（`references/admin-api/analytics-api.md` 参照）。専用の環境変数 `ANTHROPIC_ANALYTICS_KEY` に設定する。

Adapted (not in the official docs): 公式例の `$ANTHROPIC_API_KEY` を、Console の Admin API key と取り違えないよう専用変数 `ANTHROPIC_ANALYTICS_KEY` にし、`Authorization: Bearer` を `x-api-key` に置き換えた。

```bash
curl https://api.anthropic.com/v1/organizations/analytics/connectors \
    -H 'anthropic-version: 2026-10-21' \
    -H "x-api-key: $ANTHROPIC_ANALYTICS_KEY"
```
