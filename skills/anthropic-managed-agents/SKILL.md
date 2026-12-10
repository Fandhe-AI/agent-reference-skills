---
name: anthropic-managed-agents
description: >
  Claude Managed Agents (platform.claude.com) リファレンス。Agents / Sessions / Environments API, async tools,
  permission policies (auto, custom tools), workload authorization grants, Amazon Bedrock 版, SSE streaming,
  threads / budgets, multiagent, deployments (cron), dreams, vaults, memory stores, self-hosted sandboxes,
  self-hosted Managed Agents (Kubernetes / SSO / pause), webhooks, web 制限, MCP connector。
user-invocable: false
---

# anthropic-managed-agents

Claude Managed Agents (platform.claude.com/docs/en/managed-agents) — Anthropic 管理インフラ上で動く
非同期エージェントハーネス。agent 定義・environment（cloud / self-hosted sandbox）・
session ライフサイクル・SSE イベントストリーミング・deployment（cron スケジュール）・dreams（メモリ統合）・
vaults（credentials）・memory stores・webhooks・multiagent orchestration（subagents / dynamic workflows = workflow runs / advisor）・
session budgets・session threads・event deltas・async tools・permission policies（`auto`・custom tools）・workload authorization grants・
Amazon Bedrock 版・web tool のドメイン制限・secure deployment をカバーする公式リファレンス。
サービス全体を自前インフラで運用する self-hosted Claude Managed Agents（`self-hosted/`）は、
ワーカーのみ自前で動かす self-hosted sandboxes（`environments/self-hosted-sandboxes*.md`）とは別物。

対象: 2026-12-10 時点の公式ドキュメント（beta header `managed-agents-2026-04-01`、取得日 pin）。公式の curl 例は `anthropic-version: 2026-10-21` を送る（API version 2026-10-21 の移行ガイドあり）。本スキルの既存 curl 例（`scripts/` / `samples/` / 各ページ）は `2023-06-01` のまま未追従。

未追従（2026-12-10 の更新範囲外）: 既存ページの多くは取得日 2026-08〜11 の再構成版で、本文全体の逐語照合はしていない。今回はリリースノート（〜2026-12-09）起点で async tools・custom tool の permission policy・workload authorization grants・pause / stop / risk detection / email・Amazon Bedrock・fast mode（Opus 4.8）・dreams の対応モデル等を反映した。

Messages API 直接呼び出しは `anthropic-api-core`、自前ホストの Agent SDK は `anthropic-agent-sdk`、
tool use / Agent Skills / MCP の API 本体は `anthropic-api-tools-mcp`、Admin API は `anthropic-admin-platform`
を参照（本スキルは Claude Managed Agents の運用面を担当）。

## ディレクトリ構成

```text
skills/anthropic-managed-agents/
  SKILL.md
  references/
    getting-started/
      README.md
      agent-setup.md
      amazon-bedrock.md
      define-outcomes.md
      migration.md
      onboarding.md
      overview.md
      quickstart.md
    sessions/
      README.md
      async-tools.md
      async-tools-errors.md
      async-tools-features.md
      async-tools-manage.md
      async-tools-rules.md
      async-tools-run.md
      async-tools-safety.md
      async-tools-tutorial.md
      files.md
      github.md
      memory.md
      mcp-connector.md
      permission-policies.md
      reference.md
      session-observability.md
      session-operations.md
      sessions.md
      skills.md
      tools.md
      tools-web-restrictions.md
      budgets.md
    environments/
      README.md
      choosing-an-environment.md
      cloud-sandboxes-reference.md
      environments.md
      self-hosted-sandboxes.md
      self-hosted-sandboxes-custom-tools.md
      self-hosted-sandboxes-memory.md
      self-hosted-sandboxes-operations.md
      self-hosted-sandboxes-per-session.md
      self-hosted-sandboxes-reference.md
      self-hosted-sandboxes-security.md
      self-hosted-sandboxes-workers.md
      vaults.md
      workload-authorization-grants.md
      accept-workload-authorization-grants.md
    orchestration/
      README.md
      dreams.md
      event-deltas.md
      events-and-streaming.md
      multiagent-orchestration.md
      scheduled-deployments.md
      session-threads.md
      webhooks.md
      workflow-runs.md
    self-hosted/
      README.md
      agent-identity.md
      call-the-api.md
      configuration-reference.md
      console.md
      data-and-access.md
      differences.md
      inference-provider.md
      kubernetes.md
      overview.md
      quickstart.md
      single-sign-on.md
      upgrade.md
      workload-authorization-grants.md
      accept-workload-authorization-grants.md
      accept-workload-authorization-grants-keycloak.md
      pause-an-agent.md
      stop-a-sandbox.md
      keep-a-pause-through-a-database-restore.md
      email.md
      risk-detection.md
      risk-detection-setup.md
      risk-detection-settings-and-limits.md
      risk-detection-investigate-a-flagged-agent.md
      risk-detection-pricing.md
      risk-detection-troubleshooting.md
    security/
      README.md
      secure-deployment.md
      secure-deployment-monitoring.md
      secure-deployment-risks.md
    endpoints/
      README.md
      agents.md
      deployments.md
      dreams.md
      environments.md
      memory-stores.md
      sessions.md
      user-profiles.md
      vaults.md
      webhooks.md
  samples/
    README.md
    create-agent-session.md
    event-streaming.md
    custom-tool-and-permission-events.md
    session-files.md
    scheduled-deployment.md
    multiagent.md
    self-hosted-worker.md
    session-budget.md
    vault-credentials.md
    workflow-runs.md
  scripts/
    README.md
    curl-lifecycle.md
    curl-resources.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（`samples/` `scripts/` は直下の README.md）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. `endpoints` はエンドポイント個別ページではなく**リソース単位の集約ページ**（1 リソース 1 ファイルに全エンドポイントを表で網羅、beta ヘッダー値も各ページ Notes に記載）なので、リソース名（Agents / Sessions / Environments / Deployments / Dreams / Vaults / Memory Stores / User Profiles / Webhooks）から直接ページを引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Amazon Bedrock 上の Managed Agents・agent 定義（model / system prompt / tools / skills / MCP servers）・outcome 設計・Messages API/Agent SDK からの移行・Console でのプロトタイピングを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| session の作成・操作（取得・一覧・更新・archive・削除）・files・GitHub 連携・memory・MCP connector・permission policies・tools・web tool（web search / fetch）のドメイン制限・session budgets（予算）・async tools（agent が tool 実行中も動き続ける）・usage の確認（observability）を知りたい | sessions | [references/sessions/README.md](references/sessions/README.md) |
| environment の選び方（choosing an environment）・cloud sandbox の構成とプリインストール内容・self-hosted sandbox の worker デプロイ / custom tools / memory / 運用 / リファレンス / security model・vaults 認証・workload authorization grants（agent が OAuth 保護 MCP サーバーを自身の identity で呼ぶ）・sandbox を session ごとに起動する構成を知りたい | environments | [references/environments/README.md](references/environments/README.md) |
| SSE streaming・event deltas（応答テキストのプレビュー）・deployment の cron スケジュール・dreams によるメモリ統合・multiagent orchestration（subagents / dynamic workflows / advisor）・session threads・workflow runs・webhooks 購読を知りたい | orchestration | [references/orchestration/README.md](references/orchestration/README.md) |
| self-hosted Claude Managed Agents（サービス全体の自前運用: Docker Compose / Kubernetes へのデプロイ・設定リファレンス・API 呼び出し・agent identity・SSO・inference provider（Bedrock / Google Cloud / Foundry / gateway）・upgrade / backup / rollback・data and access・hosted との差分・console・agent の pause / sandbox の stop・risk detection / email・workload authorization grants）を知りたい（ワーカーのみ自前の self_hosted sandbox は environments） | self-hosted | [references/self-hosted/README.md](references/self-hosted/README.md) |
| デプロイのセキュリティ強化（ネットワーク制限・vaults・web ドメイン制限・承認・最小 tools・信頼できない入力・limits と停止経路）・session のレビューと監視・リスクと sandbox 境界を知りたい | security | [references/security/README.md](references/security/README.md) |
| Agents / Sessions / Environments / Deployments / Dreams / Vaults / Memory Stores / User Profiles / Webhooks の各リソースのエンドポイント仕様（リクエスト・レスポンス表）を確認したい | endpoints | [references/endpoints/README.md](references/endpoints/README.md) |
| 典型的な使い方を知りたい（agent 作成〜session 起動, event streaming, custom tool/permission, session files, scheduled deployment, multiagent, self-hosted worker, workflow runs, session budget, vault credentials） | samples | [samples/README.md](samples/README.md) |
| curl でのライフサイクル操作・environments/vaults/memory stores/deployments の代表的な curl コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
