---
name: anthropic-admin-platform
description: >
  Claude API(platform.claude.com)の組織管理・Admin API(sk-ant-admin)。users,invites,workspaces,API keys,service accounts,RBAC,Workload Identity Federation(WIF),
  Usage & Cost API,rate/spend limits,Analytics API,Compliance API,Security posture,CMEK,ZDR,Enterprise Frontier Safeguards(EFS),
  data residency,inference hooks,Plugins API,Claude Tag API,organization webhooks,
  IP allowlist,User profiles,OpenTelemetry
user-invocable: false
---

# anthropic-admin-platform

Claude API (platform.claude.com) — 組織の管理・認証・利用統計・コンプライアンスをカバーする Admin 系公式リファレンス。
Admin API（sk-ant-admin キー）による users / invites / workspaces / API keys / service accounts / RBAC 管理、
Workload Identity Federation (WIF) による長期キー不要の認証、Usage & Cost API・rate limits・spend limits・Analytics API
での利用統計取得、Compliance API・CMEK・zero data retention・data residency・inference hooks によるセキュリティ／コンプライアンス統制を扱う。

出典は platform.claude.com の Markdown twin（URL 末尾 `.md`）、取得日 2026-12-23（旧 2026-12-10。Admin API リファレンスの URL は
`/api/admin/**` から `/api/organization/**`・`/api/beta/organization/**` に移動済み）。
2026-12-23 の追従で、差分のあった内容を反映（Plugins API と OpenTelemetry の GA、Claude Tag API の再構成、project tags、Claude Academy、
プロジェクト別の usage / cost、Sign in with Claude、顧客向け EFS、Compliance API の削除・タグ・鍵の扱い、`anthropic-version: 2026-10-21` で返らない項目等）。
再確認していないページと、ページ内で触れていない節は取得日が旧 pin のまま。

未収録・未追従:

- OAuth apps の Linked billing（`linked-billing*`・`linked-cloud-accounts*`）・button・connections・`sign-in-from-your-connector*`
- `user-profiles` のサブページ、`microsoft-foundry-data-handling`、`compliance-security-posture/attestation-retention`
- EFS の `setup-*`・`external-storage*`・`flagged-cases`・`safety-case-files`・`platforms-*` の詳細
- 未収録エンドポイント: connectors / connector_requests / connector_request_blocks（11）、external_storage（3）、providers/google の data_controls（2）。`claude_code/managed_settings`（8）は `anthropic-claude-code-admin` の担当
- curl 例が `anthropic-version: 2023-06-01` のまま（公式の現行例は `2026-10-21`）のエンドポイントページ（users / invites / workspaces / service-accounts / federation-* / external-keys / mcp-tunnels / organizations / cost-report / usage-report / spend-limits / compliance-settings 等）
- 差分が小さく未追従: wif-*、azure 以外の cmek-* の詳細、ip-allowlist*、organization-webhooks、spend-limits-api、usage-cost-api、user-profiles-verification-portal、data-residency

Messages API 本体は `anthropic-api-core`、Managed Agents は `anthropic-managed-agents`、Claude Code の組織管理
（permissions / enterprise setup）は `anthropic-claude-code-admin`、OpenAI 側の WIF / Administration API は
`openai-platform-ops` を参照（本スキルは Claude API の組織管理・Admin 系エンドポイントを担当）。

棲み分け: Plugins API（Claude Enterprise 組織の plugin inventory 管理）は Claude Code の plugins 作成・配布
（`anthropic-claude-code-extend`）とは別。`observability` の OpenTelemetry は Claude API / SDK のトレースで、
Claude Code の monitoring（`anthropic-claude-code`）・Agent SDK の observability（`anthropic-agent-sdk`）とは別。

## ディレクトリ構成

```text
skills/anthropic-admin-platform/
  SKILL.md
  references/
    auth-access/
      README.md
      authentication.md
      workload-identity-federation.md
      wif-admin-api.md
      wif-reference.md
      wif-aws.md
      wif-azure.md
      wif-gcp.md
      wif-github-actions.md
      wif-kubernetes.md
      wif-spiffe.md
      wif-okta.md
      sign-in-with-claude.md
    admin-api/
      README.md
      admin-api.md
      admin-api-keys.md
      plugins-api.md
      user-management.md
      workspaces.md
      analytics-api.md
      claude-code-analytics-api.md
      inference-hooks.md
      inference-hooks-configuration.md
      inference-hooks-endpoint.md
      claude-tag-api.md
      claude-tag-bundles.md
      project-tags.md
      academy-enrollments.md
      organization-webhooks.md
      ip-allowlist.md
      user-profiles.md
      user-profiles-verification-portal.md
      enterprise-admin-api-key-scopes.md
      ip-allowlist-api.md
      inference-hooks-file-checks.md
    compliance-security/
      README.md
      compliance-api.md
      compliance-api-access.md
      compliance-activity-feed.md
      compliance-content-data.md
      compliance-org-data.md
      compliance-errors.md
      compliance-faq.md
      compliance-integration-patterns.md
      compliance-sessions.md
      cmek.md
      cmek-aws-kms.md
      cmek-azure-key-vault.md
      cmek-google-cloud-kms.md
      data-residency.md
      access-transparency.md
      access-transparency-log.md
      app-attest.md
      api-and-data-retention.md
      cmek-admin-api.md
      cmek-how-it-works.md
      cmek-data-retention.md
      cmek-coverage-claude-enterprise.md
      cmek-coverage-claude-platform.md
      cmek-key-lifecycle.md
      cmek-troubleshooting.md
      cmek-claude-platform-on-aws.md
      cmek-aws-kms-workspaces.md
      security-posture.md
      security-posture-detect-changes.md
      security-posture-send-events.md
      security-posture-check-events-against-results.md
      security-posture-events-reference.md
      security-posture-results-reference.md
      security-posture-ocsf-mapping.md
      security-posture-roles.md
      security-posture-refused-saves.md
      efs-overview.md
      efs-platforms.md
      efs-customer-owned-storage.md
      efs-customer-managed-keys.md
      efs-safety-cases-api.md
      efs-human-review-access-transparency.md
    usage-cost/
      README.md
      usage-cost-api.md
      rate-limits-api.md
      spend-limits-api.md
      usage-cost-analytics-api.md
      usage-cost-by-project.md
    endpoints-admin/
      README.md
      users.md
      invites.md
      workspaces.md
      api-keys.md
      cost-report.md
      organizations.md
      rate-limits.md
      external-keys.md
      federation-issuers.md
      federation-rules.md
      mcp-tunnels.md
      rbac-groups.md
      rbac-roles.md
      service-accounts.md
      spend-limits.md
      usage-report.md
      analytics.md
      compliance-settings.md
      plugins.md
      plugin-marketplaces.md
      telemetry-destinations.md
      claude-tag.md
      webhooks.md
      user-profiles.md
    endpoints-compliance/
      README.md
      activities.md
      apps-artifacts.md
      code.md
      groups.md
      organizations.md
      apps-chats.md
      apps-projects.md
      apps-sessions.md
    observability/
      README.md
      opentelemetry.md
      opentelemetry-api.md
      opentelemetry-sdk.md
      spans.md
  scripts/
    README.md
    admin-curl.md
    compliance-curl.md
    wif-setup.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（`scripts/` は直下の README.md）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. `endpoints-admin`（収録 173 EP・sk-ant-admin キー必須）と `endpoints-compliance`（収録 39 EP・Compliance Access Key 必須）は
   エンドポイント個別ページではなく**リソース単位の集約ページ**（1 リソース 1 ファイルに全エンドポイントを表で網羅）なので、
   リソース名（Users / Invites / Workspaces / API Keys / Service Accounts / RBAC Groups・Roles / Federation Issuers・Rules /
   Compliance Settings / Plugins / Plugin Marketplaces / Telemetry Destinations /
   Activities / Organizations（security_posture・user_preferences を含む）/ Groups / Sessions 等）から直接ページを引く。
   transparency log の 6 EP は API リファレンスページが無いため `compliance-security/access-transparency-log.md` に収録

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| API キー / WIF / App Attest による認証方式・WIF の AWS・Azure・GCP・GitHub Actions・Kubernetes・Okta・SPIFFE 連携、Sign in with Claude（beta。自社アプリのログイン手段）を知りたい | auth-access | [references/auth-access/README.md](references/auth-access/README.md) |
| Admin API（sk-ant-admin キー）でのユーザー・ワークスペース・招待管理、Analytics API・Claude Code Analytics API、inference hooks の概要・設定・実装、Plugins API（Claude Enterprise の plugin inventory）、Claude Tag API と Bundle・project tags・Claude Academy enrollments・organization webhooks・IP allowlist（設定 UI と Admin API）・User profiles（エンドカスタマー帰属・Verification Portal）、inference hooks の file checks、Enterprise Admin API key の scope を知りたい | admin-api | [references/admin-api/README.md](references/admin-api/README.md) |
| Compliance API（Activity Feed・chats/files/projects の取得削除・組織データ一覧）、CMEK（AWS KMS / Azure Key Vault / Google Cloud KMS、Admin API 登録・仕組み・カバレッジ・キーライフサイクル・トラブルシュート・Claude Platform on AWS）、Security posture（GA。検知・SIEM 送信・突合・OCSF・roles・refused saves）、Enterprise Frontier Safeguards (EFS。概要・顧客向け提供・顧客所有ストレージ・顧客管理鍵・Safety Cases API・Human Review)、zero data retention・data residency・access transparency（transparency log）、session transcripts（Cowork / Claude Code の local・remote）を知りたい | compliance-security | [references/compliance-security/README.md](references/compliance-security/README.md) |
| Usage and Cost API（legacy）・Usage and Cost Analytics API・Rate Limits API・Spend Limits API で組織の利用量・コスト・支出限度額、プロジェクト / タグ別の usage・cost を取得したい | usage-cost | [references/usage-cost/README.md](references/usage-cost/README.md) |
| Users / Invites / Workspaces / API Keys / Service Accounts / RBAC Groups・Roles / Federation Issuers・Rules / Rate Limits / Spend Limits / Cost Report / Usage Report / Analytics / External Keys（CMEK）/ Organizations / Compliance Settings / Plugins / Plugin Marketplaces / Telemetry Destinations / Claude Tag / Webhooks / User Profiles の各 Admin API エンドポイント仕様を確認したい | endpoints-admin | [references/endpoints-admin/README.md](references/endpoints-admin/README.md) |
| Activities / Organizations / Groups / Apps Chats / Apps Projects / Apps Artifacts / Apps Sessions / Code Artifacts の各 Compliance API エンドポイント仕様を確認したい | endpoints-compliance | [references/endpoints-compliance/README.md](references/endpoints-compliance/README.md) |
| Claude API / SDK の OpenTelemetry トレース（telemetry destinations・span 属性）を設定したい | observability | [references/observability/README.md](references/observability/README.md) |
| Admin API・Compliance API の curl コマンド例（session transcript・plugins・spend limits 一覧を含む）、WIF のサービスアカウント・issuer・rule 作成とトークン交換手順を知りたい | scripts | [scripts/README.md](scripts/README.md) |
