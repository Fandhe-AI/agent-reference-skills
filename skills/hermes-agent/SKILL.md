---
name: hermes-agent
description: >
  Hermes Agent v1.0 (Nous Research の AI CLI エージェント)。Hermes Desktop/Webapp/Agent
  Screen/hermes cloud (Backup & Transfer)、インストール、CLI
  (chat/model/gateway/config/cron/webhook/mcp/skills/profile)、Config (Terminal
  Backends/Memory/TTS/STT/Auxiliary Models/Local Models
  llama.cpp)、Tools/Skills/Hooks/Delegation/Kanban/Voice Mode/Personality、Messaging
  Gateway (Platform Support/Connectors)、Security、Nous Portal。
user-invocable: false
---

# Hermes Agent リファレンス

Hermes Agent — Nous Research が開発したオープンソース AI CLI エージェント。
マルチ LLM プロバイダー対応、メッセージングプラットフォーム統合、MCP 連携、音声モード、スキルシステムを備える。
CLI 操作・設定カスタマイズ・機能活用・デプロイ時に参照する。

対象: Hermes Agent v1.0.8（2026-12-20、GitHub タグ v1.0.8 の `apps/docs/content/en/`、取得 2026-12-23〜24）。ただし全ページを照合したのは v1.0.3（2026-12-12、取得 2026-12-13）で、v1.0.8 は v1.0.3 からの差分だけを反映した（下の「v1.0.8 への追従は差分ベース」を参照。v1.0.0 までの取得元は `website/docs/`）。公式サイトは `hermesagent.com` へ移り、旧ドメイン `hermes-agent.nousresearch.com` は転送のみ（`Source:` は `https://hermesagent.com/docs/...`。ドメインの扱いは `references/getting-started/official-domains.md` を参照）。v1.0.0（2026-12-08）から追従済み。旧版（v1.0.2 / v1.0.0 / v0.23.1 / v0.22.2）の記述は各ページ Notes の `Migration (v0.22 -> v0.23)` や `v1.0.3: ...`・`v1.0.2: ...`・`v0.23.1 said ...` の履歴言及としてのみ残す。

**未追従 / 据え置き**（v1.0.8 の差分を反映したページは `Source:` に v1.0.8 を記す。以下は v1.0.3 追従時の記録）: v1.0.3 で全ページを公式と照合し、`Source:` を v1.0.3 の pin（取得 2026-12-13）に揃えた（v1.0.2 → v1.0.3 で公式に差分のあるページを引く 53 ファイルの更新は #2874、差分の無いページの pin 更新は #2873。どちらも main にマージ済み。`grep -rn "v1.0.3, retrieved 2026-12-13" references samples scripts` で確認できる）。v1.0.2 への追従は #2680〜#2682。`guides/mcp-guide.md`・`guides/voice-mode-guide.md` の出典は公式 `guides/use-mcp-with-hermes`・`guides/use-voice-mode-with-hermes`（v1.0.3 → v1.0.8 で差分なし）、`reference/skills-hub.md` の件数は v1.0.8 のカタログの行数。feishu / wecom / weixin / wecom-callback / dingtalk / qqbot は v1.0.0 で plugin へ移った案内ページで、本文の設定詳細は v0.23.1 の core docs 由来のまま。`scripts/` の一部と `samples/docker-terminal.md` に v0.22.2 時点の注記が残る（コマンド・設定に影響しないことのみ確認、未再取得）。v1.0.2・v1.0.3 で公式の新規・削除ページは無い（v1.0.2 は `.md` → `.mdx` の改名 7 件のみで URL は不変、v1.0.3 は google-workspace のカタログページが `user-guide/skills/bundled/` から `optional/` へ移っただけ。google-workspace スキルは v1.0.3 で optional になった）。v1.0.0 の新設ページ: `user-guide/backup-and-transfer.md`（`hermes cloud` / Hermes Cloud）、`features/webapp-auth.md`、`features/execution-on-this-computer.md`、`integrations/nemo-relay.md`、`architecture/gateway-ssh-clients.md`。`features/web-dashboard.md` は非推奨で Webapp / Hermes Desktop に置き換え。Packaging & Releases 系 developer-guide ページ（contributing / stable-releases / shared-bundle-builds 等）と、スキルごとのカタログページ（`user-guide/skills/bundled/**`・`optional/**`）は未収録。

**v1.1.1 の新ページ**（2026-12-26）: Python plugin SDK（`developer-guide/python-sdk-*.md`、beta、Hermes Agent v1.1.0 以降が必要）と `skill-catalog-provider.md` を v1.1.1 の公式ページから追加した。SDK reference は自動生成ページのため要約収録（signature と各宣言の説明 1 文）。公式の Provider interfaces ページ（`sdk/providers`、各 provider の基底クラス一覧）だけは未収録（公式サイトを参照。`ProviderProfile` は `python-sdk-provider-profile.md`、terminal provider は `python-sdk-terminal.md` にある）。developer-guide / architecture / guides / integrations / messaging の収録ページは、公式の v1.0.8 → v1.1.1 の差分を要点で反映した（該当ページの `Source:` に記す。全ページの再照合はしていない）。他のページの基準は v1.0.8 のまま。

**v1.0.8 への追従は差分ベース**（2026-12-23）: 公式ドキュメントの v1.0.3 → v1.0.8 の差分を、収録ページが出典にしている公式ページへ反映した（v1.0.8 新設の mobile / advanced-settings / memory-explained / first-week / desktop-rig は追加）。差分の無い記述は v1.0.3 での照合のままで、全ページを v1.0.8 と照合し直してはいない。反映は要点で、全文の転記ではない（詳細は各ページの `Source:` の公式ページで確認する）。2026-12-24 に relay の connector contract / shared metrics、billing lifecycle、Chronos の cron contract を `references/architecture/` へ追加し、廃止された記述を直した。任意・同梱スキルは名前・説明・導入コマンドの一覧（`references/reference/` の 2 カタログ）のみで、個別ページの内容は未収録。ほかに未収録は、開発運用向けの developer-guide の一部（codebase-ownership・contributing・macos-bundle-updates・pm-audit-status・shared-bundle-builds・source-update-completion・stable-releases・worktree-ui-dev）。これらはリポジトリ内部の開発・配布・リリース運用だけのページで、拡張や連携の作成には不要なため対象外とした。機械照合で差が残っていた 94 ページは、2026-12-24 に差分を 1 か所ずつ読み比べ、反映または意図的に省く判断を済ませた（該当ページの `Source:` に `differences reviewed 2026-12-24` と記す）。

## ディレクトリ構成

```text
skills/hermes-agent/
  SKILL.md
  references/
    getting-started/
      README.md
      memory-explained.md
      first-week.md
      installation.md
      quickstart.md
      learning-path.md
      platform-support.md
      nix-setup.md
      official-domains.md
      termux.md
      updating.md
    cli/
      README.md
      commands.md
      interface.md
      slash-commands.md
      profile-commands.md
      cli-symbols.md
      tui.md
    configuration/
      README.md
      configuration.md
      configuring-models.md
      managed-scope.md
      remote-config.md
    user-guide/
      README.md
      mobile.md
      desktop.md
      multi-connection-desktop.md
      bot-mode.md
      profiles.md
      profile-distributions.md
      multi-profile-gateways.md
      sessions.md
      session-storage-recovery.md
      checkpoints-and-rollback.md
      docker.md
      git-worktrees.md
      local-models.md
      import-from-other-agents.md
      backup-and-transfer.md
      switching-to-source.md
      which-file-does-what.md
      windows-native.md
      windows-wsl-quickstart.md
    features/
      README.md
      overview.md
      tools.md
      tool-search.md
      tool-gateway.md
      skills.md
      mcp.md
      memory.md
      memory-providers.md
      voice-mode.md
      tts.md
      wake-word.md
      personality.md
      skins.md
      pets.md
      context-files.md
      context-references.md
      plugins.md
      plugin-catalog.md
      built-in-plugins.md
      browser.md
      computer-use.md
      vision.md
      image-generation.md
      web-search.md
      x-search.md
      spotify.md
      document-extraction.md
      credential-vault.md
      curator.md
      deliverable-mode.md
      lsp.md
      mixture-of-agents.md
      language-packs.md
      codex-app-server-runtime.md
      subscription-proxy.md
      bot-screen.md
      execution-on-this-computer.md
      webapp-auth.md
      web-dashboard.md
      extending-the-dashboard.md
    automation/
      README.md
      cron.md
      delegation.md
      kanban.md
      kanban-tutorial.md
      kanban-multi-gateway.md
      kanban-worker-lanes.md
      goals.md
      hooks.md
      loops.md
      heartbeat.md
      batch-processing.md
      code-execution.md
    messaging/
      README.md
      messaging.md
      telegram.md
      discord.md
      slack.md
      whatsapp.md
      whatsapp-cloud.md
      signal.md
      email.md
      sms.md
      matrix.md
      mattermost.md
      homeassistant.md
      webhooks.md
      a2a.md
      bluebubbles.md
      buzz.md
      dingtalk.md
      feishu.md
      google_chat.md
      irc.md
      line.md
      msgraph-webhook.md
      ntfy.md
      open-webui.md
      photon.md
      qqbot.md
      raft.md
      relay.md
      simplex.md
      teams.md
      teams-meetings.md
      wecom.md
      wecom-callback.md
      weixin.md
      yuanbao.md
    security/
      README.md
      security.md
      egress.md
      egress-iron-proxy.md
      egress-network-isolation.md
      secrets.md
      secrets-bitwarden.md
      secrets-command.md
      secrets-onepassword.md
    integrations/
      README.md
      overview.md
      providers.md
      provider-routing.md
      fallback-providers.md
      credential-pools.md
      nous-portal.md
      acp.md
      api-server.md
      honcho.md
      buzz.md
      nemo-relay.md
    guides/
      README.md
      mcp-guide.md
      voice-mode-guide.md
      run-nemotron-3-ultra-free.md
      tips.md
      local-llm-on-mac.md
      local-ollama-setup.md
      daily-briefing-bot.md
      team-telegram-assistant.md
      python-library.md
      use-soul-with-hermes.md
      automate-with-cron.md
      cron-script-only.md
      cron-troubleshooting.md
      work-with-skills.md
      delegation-patterns.md
      github-pr-review-agent.md
      webhook-github-pr-review.md
      agent-email-address.md
      automation-blueprints.md
      aws-bedrock.md
      azure-foundry.md
      google-gemini.md
      google-vertex.md
      desktop-native-signin.md
      manage-hermes-cloud-with-mcp.md
      microsoft-graph-app-registration.md
      migrate-from-openclaw.md
      minimax-oauth.md
      oauth-over-ssh.md
      operate-teams-meeting-pipeline.md
      pipe-script-output.md
      run-hermes-with-nous-portal.md
      secure-hermes-on-a-work-machine.md
      troubleshooting-agent-quality.md
      xai-grok-oauth.md
    architecture/
      README.md
      architecture.md
      agent-loop.md
      config-backend.md
      gateway-local-sessions.md
      gateway-classic-cli.md
      gateway-ssh-clients.md
      gateway-command-parity.md
      prompt-assembly.md
      context-compression-and-caching.md
      micro-compaction.md
      gateway-internals.md
      gateway-session-lifecycle.md
      gateway-monitoring.md
      billing-lifecycle.md
      chronos-managed-cron-contract.md
      relay-connector-contract.md
      relay-shared-metrics.md
      multiplexing-gateway.md
      session-storage.md
      state-db-recovery.md
      provider-runtime.md
      tools-runtime.md
      middleware.md
      cli-internals.md
      cron-internals.md
      acp-internals.md
      browser-supervisor.md
      egress-internals.md
      streaming-tts.md
      completion-backlog-delivery.md
      trajectory-format.md
    developer-guide/
      README.md
      desktop-rig.md
      plugins.md
      plugins-application-declarations.md
      plugins-catalog-submission.md
      adding-tools.md
      adding-providers.md
      adding-platform-adapters.md
      browser-vault-plugin.md
      delegation-provider-plugin.md
      hosted-profile-owners.md
      plugins-public-api.md
      python-sdk-guide.md
      python-sdk-plugin.md
      python-sdk-services.md
      python-sdk-models.md
      python-sdk-hooks.md
      python-sdk-hook-types-1.md
      python-sdk-hook-types-2.md
      python-sdk-commands.md
      python-sdk-gemini.md
      python-sdk-context.md
      python-sdk-memory.md
      python-sdk-terminal.md
      python-sdk-middleware.md
      python-sdk-platform.md
      python-sdk-provider-profile.md
      python-sdk-surface.md
      python-sdk-testing.md
      skill-catalog-provider.md
      creating-skills.md
      extending-the-cli.md
      programmatic-integration.md
      subagent-lifecycle-api.md
      observer-hooks.md
      plugin-llm-access.md
      desktop-plugin-sdk.md
      model-provider-plugin.md
      memory-provider-plugin.md
      context-engine-plugin.md
      browser-provider-plugin.md
      image-gen-provider-plugin.md
      video-gen-provider-plugin.md
      web-search-provider-plugin.md
      terminal-environment-plugin.md
      secret-source-plugin.md
    reference/
      README.md
      advanced-settings.md
      faq.md
      skills-hub.md
      environment-variables.md
      tools-reference.md
      toolsets-reference.md
      mcp-config-reference.md
      model-catalog.md
      skills-catalog.md
      optional-skills-catalog.md
      automation-blueprints-catalog.md
      package-management.md
  samples/
    README.md
    basic-chat.md
    mcp-server-setup.md
    messaging-gateway.md
    skills-install.md
    memory-management.md
    voice-mode.md
    docker-terminal.md
    cron-scheduling.md
    cron-script-only.md
    pipe-script-output.md
    webhook-github-pr-review.md
    python-library.md
    import-from-other-agents.md
  scripts/
    README.md
    install.md
    cli.md
    setup.md
    gateway.md
    skills.md
    mcp.md
    sessions.md
    auth.md
    cron.md
    plugins.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| インストール、クイックスタート、学習パス、Nix / Termux、更新、サポート対象プラットフォーム階層、公式ドメイン・フィッシング対策、初週の使い方、メモリーの平易な解説 | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| CLI 起動オプション、TUI、スラッシュコマンド、profile コマンド、全 CLI コマンドリファレンス | cli | [references/cli/README.md](references/cli/README.md) |
| config.yaml 設定、Terminal Backend (Docker/SSH/Modal 等)、モデル設定、managed scope、Remote Config、TTS/STT、Compression | configuration | [references/configuration/README.md](references/configuration/README.md) |
| Hermes Desktop / Webapp、Backup & Transfer（`hermes cloud` / Hermes Cloud）、Bot Mode、Profiles、Sessions、Docker、Git worktrees、Local Models、Windows、OpenClaw / Claude Code / Codex / Cursor からの移行 (agent-importers, import-agent)、Hermes Mobile | user-guide | [references/user-guide/README.md](references/user-guide/README.md) |
| Tools & Toolsets、Memory、Skills、MCP、Voice Mode、Plugin Catalog、Browser、Computer Use、Agent Screen、Execution on This Computer、Webapp Authentication、Web Dashboard（非推奨）、Personality | features | [references/features/README.md](references/features/README.md) |
| Cron、Delegation、Kanban、Goals、Hooks、Loops、Heartbeat、Batch、Code Execution | automation | [references/automation/README.md](references/automation/README.md) |
| Messaging Gateway、各プラットフォーム個別ページ (Telegram / Discord / Slack / WhatsApp / Teams / IRC 等)、サービス管理 | messaging | [references/messaging/README.md](references/messaging/README.md) |
| セキュリティモデル、Dangerous Command Approval、egress proxy、secrets (Bitwarden / 1Password)、Container Isolation | security | [references/security/README.md](references/security/README.md) |
| MCP 実践ガイド、Voice Mode、Bedrock / Azure / Gemini / Vertex、OAuth、cron 運用、Tips | guides | [references/guides/README.md](references/guides/README.md) |
| agent loop、prompt assembly、compression、gateway / session storage / provider runtime、Config Backend、gateway local sessions / classic CLI / command parity / SSH clients 内部 | architecture | [references/architecture/README.md](references/architecture/README.md) |
| plugin 開発、provider / tool / platform adapter 追加、Desktop Plugin SDK、Subagent Lifecycle API、Public Plugin API、browser vault / delegation provider プラグイン、Python plugin SDK (`hermes_sdk`、beta)、plugin 提供の skill catalog、skill 作成、Desktop Rig | developer-guide | [references/developer-guide/README.md](references/developer-guide/README.md) |
| FAQ、env vars、tools / toolsets、MCP config、model catalog、skills catalog、package management、advanced settings（既定値一覧） | reference | [references/reference/README.md](references/reference/README.md) |
| Nous Portal、プロバイダー、provider routing、fallback、credential pools、ACP、API server、NeMo Relay（トレース出力） | integrations | [references/integrations/README.md](references/integrations/README.md) |
| 典型的な使い方を知りたい（チャット、MCP、音声、Docker、cron、webhook、Python library、移行等） | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンド・ゲートウェイ起動・認証・Cron 等を実行したい | scripts | [scripts/README.md](scripts/README.md) |
