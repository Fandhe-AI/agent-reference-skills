---
name: meta-muse-code
description: >
  Meta Muse Code (muse CLI、Muse Spark のターミナル / CI コーディングエージェント) の利用・拡張リファレンス。
  muse exec (headless / CI), permission profiles, approval modes, sandbox, settings.json, AGENTS.md,
  local memory, subagents, workflows, Agent Skills (muse), lifecycle hooks, MCP servers,
  /goal /loop /rewind, 3D asset 生成, 画像・動画生成, Azure / GCP, changelog 1.5.5。
  Claude Code・Codex・OpenCode・Meta Model API 本体とは別。
user-invocable: false
---

# meta-muse-code

Meta Muse Code — Muse Spark モデルを使うターミナル / CI 向けコーディングエージェント（CLI 名 `muse`、TUI と `muse exec` による headless 実行）の利用・設定・拡張リファレンス。
インストール・認証・課金、スラッシュコマンドとセッション操作、承認・サンドボックス・設定ファイル、サブエージェント・Agent Skills (muse)・hooks・MCP servers・CI 連携、changelog を収録する。

## 対象バージョン

- 出典: https://dev.meta.ai/docs/muse-code の Markdown twin（`.md`）。URL に版が無いため取得日 2026-12-24 で pin する（日付の違うページは各ページの Source 行）
- SDK の公式リポジトリは https://github.com/meta-models/muse-code-sdk （MIT、2026-12-24 確認）。SDK / session protocol の API は未収録で、起動コマンドだけを `scripts/sdk-and-protocol.md` に置く
- changelog の最新版は 1.5.5（1.5.1〜1.5.4 と 1.4.26 / 1.4.27 は公式 changelog に節なし）。各ページの挙動は取得日時点の公式ドキュメントに従い、版ごとの追加・変更は `references/changelog/` で引く
- バージョン固有のフラグ・設定キーは changelog の該当ページと突き合わせて確認する

## 対象外

- Meta Model API（`api.meta.ai` のモデル API 本体）は対象外。Muse Code 経由の利用は扱うが、API のエンドポイント・SDK 仕様は `meta-model-api` が担当する
- Cookbook（`dev.meta.ai/docs/cookbook/`）は「Building with Muse Code」のレシピと、Muse Ember・Muse Image 2 / Muse Video 2 の節のうち Muse Code で動かすレシピを `samples/` に収録。Meta Model API 主体のレシピ（Realtime Voice の `talk-to-your-coding-agent` を含む）は収録しない

## 他スキルとの使い分け

- `anthropic-claude-code` / `anthropic-claude-code-extend` / `anthropic-claude-code-admin` — Claude Code は別製品。Agent Skills (SKILL.md)・hooks・subagents・MCP の名前が同じでも、設定形式・置き場所・意味に互換性はない（muse は `AGENTS.md` / `CLAUDE.md` を読み込むが解釈は本スキルのページに従う）
- `meta-model-api` — Meta Model API（`api.meta.ai/v1`）をコードから直接呼ぶ要求（Chat Completions / Responses、画像・動画・音声の API）。`muse` CLI の中での画像・動画の生成は本スキル
- `openai-codex` — OpenAI Codex は別製品。`AGENTS.md` は共通して読まれるが、承認・サンドボックス・設定は各製品に従う
- `opencode-usage` — OpenCode は別製品。OpenCode skills / plugins / permissions は muse の設定と別物
- `hermes-agent` — Hermes Agent は別製品。エージェントの設定・ツール連携は互換しない
- MCP の仕様自体（プロトコル・メッセージ）は `mcp-spec` が担当。本スキルは muse から MCP servers へ接続する設定・運用のみを扱う

## ディレクトリ構成

```text
skills/meta-muse-code/
  SKILL.md
  references/
    getting-started/
      README.md
      overview.md
      install.md
      authentication.md
      billing.md
      subscriptions.md
      contributor-mode.md
      cloud-providers.md
      cloud-providers-azure.md
      cloud-providers-gcp.md
    usage/
      README.md
      slash-commands.md
      session-management.md
      context-control.md
      goals-and-loops.md
      background-tasks.md
      clarifying-questions.md
      voice-input.md
      images-and-reasoning.md
      image-generation.md
      video-generation.md
      video-editing-recovery.md
      session-model.md
      workflows-run.md
      workflows-saved.md
      rewind.md
      session-messaging.md
      session-messaging-trust.md
      3d-asset-creation.md
      3d-asset-limits-recovery.md
    configuration/
      README.md
      settings-file.md
      data-sent-to-meta.md
      project-instructions-agents-md.md
      model-and-reasoning-effort.md
      launch-flags.md
      local-memory.md
      permissions-overview.md
      permission-profiles.md
      approval-modes.md
      shell-stage-review.md
      trust-scopes.md
      sandbox.md
      run-without-guardrails.md
    extending/
      README.md
      overview.md
      subagents.md
      skills.md
      hooks.md
      mcp-servers.md
      mcp-oauth-login.md
      headless-and-ci.md
      custom-agents-model-request.md
      agent-definitions.md
      replace-default-subagent.md
      agent-definition-files.md
    changelog/
      README.md
      overview.md
      v1-5-0-to-1-5-5.md
      v1-4-26-to-1-4-28.md
      v1-4-21-to-1-4-25.md
      v1-4-16-to-1-4-20.md
      v1-4-13-to-1-4-15.md
      v1-4-9-to-1-4-12.md
      v1-4-5-to-1-4-8.md
      v1-4-2-to-1-4-4.md
      v1-4-0-to-1-4-1.md
      v0-1-to-1-2.md
  samples/
    README.md
    headless-ci-exec.md
    custom-agents-json.md
    replace-default-subagent.md
    agent-definition-file.md
    workflow-requests.md
    save-reusable-workflow.md
    mcp-server-setup.md
    permission-profile-and-approval.md
    session-messaging-peers.md
    skills-management.md
    audit-agent-sessions.md
    deterministic-replay.md
    staged-approvals.md
    contained-execution.md
    immutable-guardrails.md
    subagent-fanout.md
    goal-tracking.md
    bundled-skills.md
    loop-and-cron.md
    side-chats.md
    organize-photos-with-subagents.md
    port-python-to-rust.md
    image-video-site.md
  scripts/
    README.md
    install.md
    auth.md
    headless-ci.md
    launch-flags.md
    permissions.md
    config.md
    agents.md
    skills-and-mcp.md
    workflows.md
    session-commands.md
    sdk-and-protocol.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 動く例は `samples/README.md`、実行コマンドは `scripts/README.md` から引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Muse Code の概要・インストール・サインイン・API キーを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| 従量課金・サブスクリプションプラン・使用量上限・Contributor mode を確認したい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Azure / Google Cloud 上の Muse モデルを Muse Code から使いたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| スラッシュコマンド・実行中ターンの操作（steering）を知りたい | usage | [references/usage/README.md](references/usage/README.md) |
| セッションの再開・fork・rewind・compact・export・メッセージ送信をしたい | usage | [references/usage/README.md](references/usage/README.md) |
| /goal・/loop・バックグラウンドタスク・マルチエージェント workflows を使いたい | usage | [references/usage/README.md](references/usage/README.md) |
| 音声入力・画像添付・確認質問と /plan・3D アセット生成・画像の生成と編集・動画の生成を使いたい | usage | [references/usage/README.md](references/usage/README.md) |
| settings.json・起動フラグ・モデルと reasoning effort・AGENTS.md・メモリを設定したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| permission profiles・approval modes・trust scopes・sandbox を設計したい、ガードレールを外したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| Meta に送信されるデータ（web search / telemetry / feedback）を制御したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| サブエージェント・カスタムエージェント定義（--agents / Markdown ファイル）を作りたい | extending | [references/extending/README.md](references/extending/README.md) |
| Agent Skills (muse)・hooks・MCP servers（OAuth ログイン含む）を設定したい | extending | [references/extending/README.md](references/extending/README.md) |
| muse exec による headless / CI 実行・終了コード・セッション再開を知りたい | extending | [references/extending/README.md](references/extending/README.md) |
| 版ごとの追加・変更・設定キーの導入版・破壊的変更を確認したい | changelog | [references/changelog/README.md](references/changelog/README.md) |
| 典型的な使い方・設定例（CI 実行・エージェント定義・workflow・MCP・承認・監査 / 再開・sandbox・subagent fanout・goal・loop / cron）を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・認証・CLI コマンド・SDK / protocol コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
