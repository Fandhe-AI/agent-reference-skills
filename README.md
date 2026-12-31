# Agent Reference Skills

Claude Code / Codex / OpenCode / Hermes Agent / Gemini CLI / Muse Code 用のスキル（リファレンスドキュメント）とエージェント定義のコレクション。

公式ドキュメントから抽出・構造化した markdown を [Agent Skills](https://agentskills.io) 形式（`SKILL.md`）のスキルとして提供する。コーディングエージェントがコード作成・レビュー時に自動でライブラリの API リファレンスを参照できるようになる。

[vercel-labs/skills](https://github.com/vercel-labs/skills) CLI を使用してインストールする。

## 使い方

### スキルの追加

```bash
# すべてのスキルを一覧表示
npx skills add Fandhe-AI/agent-reference-skills --list

# 特定のスキルを追加（例: vitest）
npx skills add Fandhe-AI/agent-reference-skills --skill vitest

# 複数のスキルを追加
npx skills add Fandhe-AI/agent-reference-skills --skill vitest --skill zod --skill biome

# すべてのスキルを、対応する全エージェントへ追加（--skill '*' --agent '*' -y の短縮形。各エージェント固有のディレクトリも作られる）
npx skills add Fandhe-AI/agent-reference-skills --all
```

### 導入先エージェントの指定（Claude Code / Codex / OpenCode / Hermes Agent / Gemini CLI / Muse Code）

`-a`（`--agent`）で導入先を指定する。省略すると対話で選択する（`-y` 付きで省略した場合、実測では `.agents/skills/` と `.claude/skills/` の symlink が作られた）。

```bash
# Claude Code + Codex + OpenCode に導入（Gemini CLI・Hermes Agent・Muse Code は下の節）
npx skills add Fandhe-AI/agent-reference-skills --skill vitest -a claude-code -a codex -a opencode

# Codex と OpenCode のみ
npx skills add Fandhe-AI/agent-reference-skills --skill vitest -a codex -a opencode
```

| 指定 | 配置 |
| --- | --- |
| `-a codex` / `-a opencode` | 実体を `.agents/skills/<name>/` に配置（両ツール共通で読む） |
| 上記と `-a claude-code` を併用 | 実体は `.agents/skills/<name>/`、`.claude/skills/<name>` はそこへのシンボリックリンク |
| `-a claude-code` のみ | `.claude/skills/<name>/` に配置 |

`--copy` フラグでシンボリックリンクの代わりにファイルコピーにできる。OpenCode は `.claude/skills/` も互換パスとして読むが、Codex は `.agents/skills/` のみを読む。

#### Hermes Agent・Gemini CLI・Muse Code に入れる

`-a codex` で `.agents/skills/` に入れれば、Codex・OpenCode に加えて Gemini CLI・Hermes Agent・Muse Code も同じ場所から読む。

```bash
# 1 回で Codex・OpenCode・Gemini CLI・Hermes Agent・Muse Code に導入（project の .agents/skills）
npx skills add Fandhe-AI/agent-reference-skills --skill vitest -a codex -y
```

| ツール | 導入後に必要なこと | 根拠 |
| --- | --- | --- |
| Gemini CLI | フォルダを trust する（未 trust だと project のスキルは 0 件）。AGENTS.md を読ませるなら設定の `context.fileName` に `["AGENTS.md","GEMINI.md"]` を置く。`gemini skills list` で確認する | trust と一覧は実測（0.41.2）。`context.fileName` は docs |
| Hermes Agent | `hermes skills trust` を実行する（実行前は 0 件）。`-a hermes-agent`（`.hermes/skills/`）と同じリポで併用しない。同名が両方にあると警告なしで両方とも一覧から消える | 実測（v1.0.3） |
| Muse Code | skills CLI に agent ID が無いので `-a codex` で入れる。project のスキルは workspace を trust したときだけ読まれる。`.claude/skills/` も走査するため同名を両方に置くと重複し得る。`muse skills list` で確認する | docs のみ（未導入・未実測） |

- Claude Code だけは `-a claude-code`（`.claude/skills/`）で入れる。上の表のとおり併用もできる。
- `-g` で global に入れるとき、`-a codex -g` の `~/.agents/skills/` は Codex・Gemini CLI・Muse Code が読む（実測ではなく skills CLI と各ツールの docs による）。Hermes Agent は `-a hermes-agent -g`（`~/.hermes/skills/`）で入れる。

### 必要なスキルだけを入れる

Codex はスキル一覧の description を導入数に応じて切り詰める（一覧の予算はコンテキストの 2%、不明時 8,000 字）。実測（codex-cli 0.164.0、Codex 組み込み 4 スキルを含む）では 1 件あたりの表示がおよそ 10 件導入で約 270 字、20 件で約 200 字、50 件で約 160 字まで縮んだ（値はモデルのコンテキスト長と他の導入済みスキルで変わる）ため、プロジェクトで使うライブラリのスキルだけを `--skill` で選んで入れる。多く入れる場合は Codex の `~/.codex/config.toml` で `skills.max_context_tokens`（最大 10,000 トークン）を引き上げる。

### グローバルインストール

`-g` フラグでユーザーレベル（Codex / OpenCode は `~/.agents/skills/`、Claude Code は `~/.claude/skills/` からの symlink。`CLAUDE_CONFIG_DIR` 設定時はその配下）にインストールすると、すべてのプロジェクトで利用できる。

```bash
npx skills add Fandhe-AI/agent-reference-skills --skill react-router -g
```

### スキル名の変更

| 旧名 | 新名 | 理由 |
| --- | --- | --- |
| `kicad_10` | `kicad` | Agent Skills 標準の名前規則（小文字英数字とハイフンのみ）に合わせた |
| `opencode` | `opencode-usage` | OpenCode 組み込みの `opencode` スキルと ID が衝突し、上書きしてしまうため |

旧名で導入済みの場合は `npx skills remove <旧名>` の後、新名で `npx skills add` し直す。

## リポジトリ構成

詳細なディレクトリ構成（`.claude/` の Agent・Rule・ワークフロースキル、`skills/` のスキル構造）は [CLAUDE.md](CLAUDE.md) の「Repository Structure」を参照。

## スキル一覧（全 240 スキル）

`aws-*` と `gcp-*` は下の表に載せていない。全スキルの名前は [docs/skills-list.md](docs/skills-list.md) を参照。

### Apple プラットフォーム

| スキル | 説明 |
| -------- | ------ |
| [apple-swift](skills/apple-swift/) | Swift — 標準ライブラリ, 並行処理 (async/await, actor, Task), プロトコル & ジェネリクス, Observation |
| [apple-swiftui](skills/apple-swiftui/) | SwiftUI — View, レイアウト, 状態管理 (@State / @Binding), ナビゲーション, モディファイア, アニメーション |
| [apple-data](skills/apple-data/) | SwiftData / Core Data / Foundation / Combine — 永続化, データフロー, ネットワーク |
| [apple-app-services](skills/apple-app-services/) | StoreKit / CloudKit / WidgetKit / Notifications / MapKit / HealthKit / Sign in with Apple / Declared Age Range / PermissionKit |
| [apple-uikit](skills/apple-uikit/) | UIKit — UIViewController, ビュー/コントロール, UICollectionView / UITableView, Auto Layout |
| [apple-appkit](skills/apple-appkit/) | AppKit — NSApplication, NSWindow, ビュー/コントロール, NSTableView / NSCollectionView |
| [apple-graphics](skills/apple-graphics/) | Metal / Core Animation / Core Graphics / Core Image / SpriteKit / SceneKit |
| [apple-silicon](skills/apple-silicon/) | Apple Silicon GPU コンピュート — Metal Shading Language, compute dispatch / unified memory, MPS / MPSGraph, MLX |
| [apple-spatial](skills/apple-spatial/) | RealityKit / ARKit / visionOS — 空間コンピューティング |
| [apple-media](skills/apple-media/) | AVFoundation 再生 / キャプチャ / オーディオ / PhotoKit |
| [apple-ml](skills/apple-ml/) | Core ML / Create ML / Vision / Natural Language / Speech — オンデバイス機械学習 |
| [apple-distribution](skills/apple-distribution/) | App Store Connect API / TestFlight / In-App Purchase / App Replacement |
| [apple-intelligence](skills/apple-intelligence/) | Apple Intelligence — Foundation Models (LanguageModelSession, Generable, Tool), Private Cloud Compute, Evaluations, Image Playground, apple-fm-sdk (Python) |
| [apple-app-intents](skills/apple-app-intents/) | App Intents — AppIntent, AppEntity, EntityQuery, App Shortcuts, App Schemas, Spotlight (IndexedEntity), Visual Intelligence, SiriKit 移行, Siri Evaluations |

### Android プラットフォーム

Jetpack Compose 系の 3 スキル（`android-compose-*`）は `androidx.compose.*`、`android-wear` は `androidx.wear.compose.*`、`android-platform-core` の Glance は `androidx.glance.*` と、同名で別 API のため統合していない。

| スキル | 説明 |
| -------- | ------ |
| [android-compose-ui](skills/android-compose-ui/) | Jetpack Compose UI 基盤 — Composable, Modifier, remember / State, Column / Row / Box / LazyColumn, テキスト, ジェスチャ, セマンティクス |
| [android-compose-components](skills/android-compose-components/) | Material3 コンポーネント — Button, TextField, Card, Scaffold, Dialog, BottomSheet, NavigationBar, MaterialTheme |
| [android-compose-graphics-animation](skills/android-compose-graphics-animation/) | Compose アニメーション・描画 — AnimatedVisibility, animate*AsState, Animatable, Canvas, DrawScope, Brush |
| [android-architecture](skills/android-architecture/) | 推奨アーキテクチャ — UI / Domain / Data レイヤー, UDF, ViewModel, Lifecycle, Hilt DI, Paging 3 |
| [android-navigation](skills/android-navigation/) | 画面遷移 — Navigation 3 (NavDisplay), Navigation Compose, 型安全ルート, ディープリンク / App Links, 予測型戻る |
| [android-data](skills/android-data/) | データ層 — Room, DataStore, MediaStore, スコープ付きストレージ, Retrofit / OkHttp |
| [android-background-work](skills/android-background-work/) | バックグラウンド処理 — WorkManager, Service, AlarmManager, BroadcastReceiver, コルーチン / Flow |
| [android-platform-core](skills/android-platform-core/) | プラットフォーム基盤 — Activity, Intent, AndroidManifest, ランタイム権限, 通知, WindowInsets, Glance ウィジェット |
| [android-media-camera](skills/android-media-camera/) | Media3 / CameraX — ExoPlayer, MediaSession, DRM, ImageCapture, ImageAnalysis, VideoCapture |
| [android-testing](skills/android-testing/) | テスト — JUnit4, Espresso, Robolectric, MockK / Mockito, UiAutomator, Compose UI テスト |
| [android-build-gradle](skills/android-build-gradle/) | Gradle ビルド — AGP, Kotlin DSL, version catalog, KSP, R8/ProGuard, App Bundle |
| [android-wear](skills/android-wear/) | Wear OS — Wear Compose, Tiles / ProtoLayout, Complications, Health Services, Watch Face Format |

### Windows プラットフォーム

対象は Windows アプリ開発のみ（IT Pro / Windows Server / IoT / ドライバー / Windows 365 は対象外）。WinUI 3 (`Microsoft.UI.Xaml`) と WPF (`System.Windows`) / WinForms (`System.Windows.Forms`) は同名 API を持つため、後者は `windows-interop-modernize` が担当し統合していない。

| スキル | 説明 |
| -------- | ------ |
| [windows-winui-controls](skills/windows-winui-controls/) | WinUI 3 コントロール — Button, TextBox, ListView, ItemsView, NavigationView, TabView, ContentDialog, CommandBar, InfoBar, WebView2 |
| [windows-winui-ui](skills/windows-winui-ui/) | XAML UI 基盤 — Grid / StackPanel / Canvas, XAML マークアップ, Style / ControlTemplate / VisualState, x:Bind / Binding, Storyboard / Composition |
| [windows-app-sdk](skills/windows-app-sdk/) | Windows App SDK — AppInstance / アクティベーション, AppWindow / タイトルバー, AppNotification, MRT Core, ウィジェット, 配置とリリースチャネル |
| [windows-design](skills/windows-design/) | Fluent Design ガイドライン — レイアウト / 角丸 / 影, カラー / Mica / Acrylic, タイポグラフィ / アイコン, モーション, ナビゲーション / コマンド, アクセシビリティ |
| [windows-data-storage](skills/windows-data-storage/) | ファイル・設定・データ — Windows.Storage, ApplicationData, FileOpenPicker / FolderPicker, JSON / XML, SQLite |
| [windows-platform-integration](skills/windows-platform-integration/) | OS 統合 — デバイス / センサー, ネットワーク, 入力 / ポインター / インク, グローバリゼーション, 資格情報 / Windows Hello, クリップボード / 共有 / ジャンプリスト, MXC (Microsoft Execution Containers) |
| [windows-graphics-media](skills/windows-graphics-media/) | グラフィックス・メディア — Direct2D / DirectWrite, Direct3D 11/12 / DXGI, Composition / Visual, MediaCapture / 画面キャプチャ, MediaPlayer / AudioGraph |
| [windows-ai](skills/windows-ai/) | Windows AI — Windows AI Foundry (Phi Silica, OCR, Imaging), Windows ML / ONNX Runtime, Foundry Local, MCP / App Actions, DirectML |
| [windows-packaging-publish](skills/windows-packaging-publish/) | パッケージング・公開 — MSIX, パッケージ ID, App Installer / 配置, SignTool / Azure Artifact Signing (旧 Trusted Signing), Microsoft Store / Partner Center |
| [windows-interop-modernize](skills/windows-interop-modernize/) | 相互運用・近代化 — Win32 / COM, C++/WinRT, C#/WinRT, XAML Islands, WPF / WinForms 連携, UWP からの移行 |
| [windows-testing-performance](skills/windows-testing-performance/) | 品質 — 単体テスト / WinAppDriver / WACK, 起動時間 / 仮想化 / プロファイリング, UI オートメーション, DispatcherQueue / スレッド |

### Anthropic プラットフォーム

Claude Code 系 6 スキルは code.claude.com、Claude API 系 6 スキルは platform.claude.com が出典。「Skills」「MCP」「Agent (SDK)」は各スキルで別概念のため統合していない。

| スキル | 説明 |
| -------- | ------ |
| [anthropic-claude-code](skills/anthropic-claude-code/) | Claude Code CLI — 基礎, settings.json, CLAUDE.md / メモリ, 環境変数, トラブルシューティング |
| [anthropic-claude-code-surfaces](skills/anthropic-claude-code-surfaces/) | Claude Code サーフェス — Desktop (Mac / Windows / Linux), VS Code / JetBrains 拡張, web / mobile |
| [anthropic-claude-code-extend](skills/anthropic-claude-code-extend/) | Claude Code 拡張 — Agent Skills (SKILL.md), subagents, hooks, MCP, plugins, routines |
| [anthropic-claude-code-admin](skills/anthropic-claude-code-admin/) | Claude Code 管理 — permissions, sandboxing, enterprise 設定, analytics / OpenTelemetry |
| [anthropic-claude-code-deploy](skills/anthropic-claude-code-deploy/) | Claude Code デプロイ — Bedrock / Vertex / Foundry 経由, apps gateway, LLM gateway, GitHub Actions / GitLab CI/CD, headless / devcontainer, Claude Ship (PR Steward / Claude Approvals) |
| [anthropic-agent-sdk](skills/anthropic-agent-sdk/) | Claude Agent SDK — TypeScript / Python, query, カスタムツール, MCP, subagents, sessions |
| [anthropic-api-core](skills/anthropic-api-core/) | Claude API — Messages API, streaming, batches, files, structured outputs, prompt caching |
| [anthropic-api-tools-mcp](skills/anthropic-api-tools-mcp/) | Claude API ツール — tool use, server tools (web search / code execution / computer use), Skills API, MCP connector |
| [anthropic-managed-agents](skills/anthropic-managed-agents/) | Claude Managed Agents (beta) — agents / sessions, environments / vaults, deployments / webhooks / dreams |
| [anthropic-admin-platform](skills/anthropic-admin-platform/) | Claude API 管理 — Admin API, Compliance API, organization / workspace / API キー管理 |
| [anthropic-prompt-eval](skills/anthropic-prompt-eval/) | Claude プロンプト・評価 — prompt engineering, モデル別プロンプティング, evals / grading, guardrails, ユースケース |
| [anthropic-models-sdks](skills/anthropic-models-sdks/) | Claude モデル・SDK — モデル選択 / model ID, pricing / deprecation, SDK 8 言語 (Rust は beta), Claude API 用 CLI (ant) |

### OpenAI プラットフォーム

openai-agents は MCP を消費する側、openai-apps-sdk は MCP サーバーを ChatGPT アプリとして公開する側で棲み分け。

| スキル | 説明 |
| -------- | ------ |
| [openai-api-core](skills/openai-api-core/) | OpenAI API — Responses API / Decisions API / structured outputs / streaming / webhooks / 公式 SDK |
| [openai-agents](skills/openai-agents/) | OpenAI Agents SDK — built-in tools / MCP / handoffs / guardrails / tracing |
| [openai-realtime-audio](skills/openai-realtime-audio/) | OpenAI Realtime API — WebRTC / WebSocket / SIP, STT / TTS |
| [openai-images-video](skills/openai-images-video/) | OpenAI 画像生成 — gpt-image / vision（Sora は 2026-09-24 終了、履歴のみ） |
| [openai-evals-tuning](skills/openai-evals-tuning/) | OpenAI Evals・Fine-tuning — Evals / graders / SFT・DPO・RFT（Evals は 2026-11-30、セルフサービス fine-tuning は 2026-12-15 に停止、履歴参照） |
| [openai-platform-ops](skills/openai-platform-ops/) | OpenAI 運用・管理 — Administration API / RBAC / WIF / Terraform / production ガイド |
| [openai-codex](skills/openai-codex/) | OpenAI Codex — CLI / IDE / cloud / AGENTS.md / sandbox / administration / Codex Security |
| [openai-apps-sdk](skills/openai-apps-sdk/) | OpenAI Apps SDK — ChatGPT plugins / window.openai / registerAppTool / ui:// リソース / MCP 公開側 |

### OpenCode

opencode-usage は OpenCode 本体の利用（設定・権限・セッション・CLI）、opencode-build は拡張・組み込み開発（プラグイン・クライアント / SDK・サーバー HTTP API）、opencode-console は OpenCode Console（モデルゲートウェイ・OpenCode Go サブスク・ワークスペース管理）を担当。Claude Code / Codex / Hermes 本体の設定は各スキルが担当。

| スキル | 説明 |
| -------- | ------ |
| [opencode-usage](skills/opencode-usage/) | OpenCode v2 — opencode.jsonc 設定, AGENTS.md instructions, permissions / policies, snapshots / compaction, V1 移行 |
| [opencode-build](skills/opencode-build/) | OpenCode v2 拡張開発 — server plugin hooks / transforms / ctx API / RPC, @opencode/client, @opencode/sdk (workerd), TUI / GUI plugin (Desktop), Effect 版, server HTTP API (openapi.json / session / PTY), V1 プラグイン移行 |
| [opencode-console](skills/opencode-console/) | OpenCode Console — Inference / Providers API, API keys・service accounts, OpenCode Go, workspace (SSO / SCIM / budgets / billing), harnesses |

### Google プラットフォーム

| スキル | 説明 |
| -------- | ------ |
| [google-gemini-api](skills/google-gemini-api/) | Google Gemini API (aistudio.google.com/docs) — Interactions API, generateContent, Google GenAI SDK, Live API, Managed Agents, function calling / grounding, Veo / Nano Banana, Batch API |
| [google-gemini-cli](skills/google-gemini-cli/) | Google Gemini CLI v0.74.1 — gemini コマンド, settings.json, GEMINI.md, extensions, Agent Skills, MCP, hooks, headless, ACP, sandbox, policy engine |
| [google-antigravity](skills/google-antigravity/) | Google Antigravity (Gemini CLI の後継) — agy CLI, Antigravity App, Antigravity Apps, Python SDK (google-antigravity), IDE 拡張, rules / skills / subagents / hooks / MCP / plugins, Gemini CLI からの移行 |
| [firebase-auth-ai](skills/firebase-auth-ai/) | Firebase Authentication / App Check / AI Logic / Extensions — Web JS SDK / Admin Node.js SDK, signInWithPopup, onAuthStateChanged, verifyIdToken, custom claims, session cookie, blocking functions, TOTP MFA, getAI |
| [firebase-data](skills/firebase-data/) | Firebase データ系 — Cloud Firestore / Realtime Database / Cloud Storage / SQL Connect / Security Rules（Web modular / Admin Node.js / REST / CLI）, onSnapshot, runTransaction, onValue, uploadBytes, Security Rules テスト |
| [firebase-hosting-functions](skills/firebase-hosting-functions/) | Cloud Functions for Firebase (2nd gen, Node.js) / Hosting / App Hosting / Emulator Suite / Firebase CLI — onCall, onDocumentCreated, onObjectFinalized, defineSecret, httpsCallable, firebase.json, firebase deploy, プロジェクト管理, 1st gen からの移行 |
| [firebase-engage](skills/firebase-engage/) | Firebase の通知・設定・分析・品質（Web / Node.js / REST） — Cloud Messaging (FCM), Remote Config, Crashlytics, Analytics, Performance Monitoring, App Distribution, A/B Testing, In-App Messaging, Test Lab |

### xAI / Meta プラットフォーム

xai-grok-api はモデル推論 API（api.x.ai）、xai-grok-build は grok コマンドの AI コーディングエージェント（TUI / Agents Window / Cloud Agents）、meta-muse-code は Meta のコーディングエージェント muse CLI、meta-model-api は Meta のモデル推論 API（api.meta.ai）を担当。Claude Code / Codex / OpenCode 本体の設定は各スキルが担当。

| スキル | 説明 |
| -------- | ------ |
| [xai-grok-api](skills/xai-grok-api/) | xAI Grok API — Responses API, grok-4.7, tools, files / collections, @grok/sdk, image / video / voice, REST リファレンス |
| [xai-grok-build](skills/xai-grok-build/) | xAI Grok Build — grok CLI (TUI / headless / ACP), Agents Window, Cloud Agents API, self-hosted worker, Bugbot, Origin, Agent SDK (@grok/agent-sdk), Grok Build SDK |
| [meta-muse-code](skills/meta-muse-code/) | Meta Muse Code — muse CLI, headless / CI, agents / subagents, workflows, MCP, permissions / sandbox, skills, image / video generation, Azure / Google Cloud, changelog |
| [meta-model-api](skills/meta-model-api/) | Meta Model API (api.meta.ai/v1) — OpenAI SDK の Chat Completions / Responses, Muse Spark / Image / Video / Voice, SAM 3.1, tool calling, 構造化出力, 文字起こし, リアルタイム音声 |

### Cloudflare プラットフォーム

cloudflare-workers はランタイム API、cloudflare-wrangler は Wrangler CLI・設定ファイル・テスト、cloudflare-cli は cf コマンド、製品別スキル（storage / stateful / pages / ai / sandbox-containers / agents）は各製品の API と概念を担当。Upstash・Supabase・Vercel・Docker 本体は各スキルが担当。

| スキル | 説明 |
| -------- | ------ |
| [cloudflare-workers](skills/cloudflare-workers/) | Cloudflare Workers ランタイム — fetch / scheduled / tail handler, waitUntil, WorkerEntrypoint RPC, service bindings, compatibility flags, static assets, framework guides |
| [cloudflare-wrangler](skills/cloudflare-wrangler/) | Wrangler CLI v4 — dev / deploy / versions / tail / secret / types, wrangler.jsonc, @cloudflare/vite-plugin, @cloudflare/vitest-plugin, Miniflare, gradual deployments, Workers Builds |
| [cloudflare-cli](skills/cloudflare-cli/) | Cloudflare CLI (cf 1.x) — cf init / dev / build / deploy, cf auth login, cf migrate（Wrangler からの移行）, cloudflare.config.ts, zones / dns records |
| [cloudflare-storage](skills/cloudflare-storage/) | Workers KV / D1 / R2 / Hyperdrive — KVNamespace, D1Database, read replication, R2Bucket multipart, S3 互換 API, 接続プール |
| [cloudflare-stateful](skills/cloudflare-stateful/) | Durable Objects / Queues / Workflows — ctx.storage SQL, alarms, WebSocket hibernation, DLQ, WorkflowEntrypoint, step.do |
| [cloudflare-pages](skills/cloudflare-pages/) | Cloudflare Pages — Pages Functions, `_routes.json`, `_headers` / `_redirects`, preview deployments, Direct Upload（新規は Workers 推奨） |
| [cloudflare-ai](skills/cloudflare-ai/) | Workers AI / AI Gateway / Vectorize / AI Search — env.AI.run, モデルカタログ, caching / fallbacks / BYOK, VectorizeIndex query |
| [cloudflare-sandbox-containers](skills/cloudflare-sandbox-containers/) | Sandbox SDK 1.0 / Containers — exec / files / preview URLs / code interpreter, ctx.container (旧 Container class), instance types, 0.x → 1.0 移行 |
| [cloudflare-agents](skills/cloudflare-agents/) | Cloudflare Agents SDK — Agent class, state / setState, @callable RPC, useAgent, AIChatAgent, McpAgent, MCPClientManager |

### Slack プラットフォーム

| スキル | 説明 |
| -------- | ------ |
| [slack-web-api](skills/slack-web-api/) | Slack Web API の仕様 — `chat.postMessage` / `conversations.*` / `users.*` / `files.*` / `views.*` / `admin.*`, Events API, Socket Mode, OAuth scope, rate limit, cursor pagination, エラーコード, interaction payload |
| [slack-platform](skills/slack-platform/) | Slack アプリの設計 — OAuth v2 / 署名検証, メッセージ, Block Kit, modal / App Home / slash command, AI agent / Slack MCP server, app manifest / Marketplace, Enterprise (SCIM / Audit Logs) |
| [slack-bolt](skills/slack-bolt/) | Slack の SDK とツール — Bolt for JavaScript / Python / Java, Node / Python / Deno Slack SDK, Slack CLI, slack-github-action |

### AI / LLM 横断

mcp-spec はプロトコル仕様そのもの、mcp-sdk は MCP 公式 SDK、ホスト側の MCP 設定・各社 SDK は `anthropic-*` / `openai-*` の各スキルが担当。vercel-ai-sdk はプロバイダー API のアダプター層で、生 API は各プロバイダーのスキルが担当。cursor-pstack は Cursor の pstack プラグインの原文を commit 固定で収録し、Claude Code / Codex / OpenCode 本体の仕様は各スキルが担当。

| スキル | 説明 |
| -------- | ------ |
| [cursor-pstack](skills/cursor-pstack/) | Cursor の pstack プラグイン原典 (commit 6e5454d・v0.15.51) — poteto-mode, playbook 22 本, principle 24 件, swarm / arena / interrogate 等 34 スキル, pstack guide, poteto-agent / comment-sicko, README, Claude Code adapter |
| [mcp-spec](skills/mcp-spec/) | Model Context Protocol 仕様 (2026-07-28) — JSON-RPC, tools / resources / prompts, Streamable HTTP, authorization, MCP Apps (ui://), MCP Registry |
| [mcp-sdk](skills/mcp-sdk/) | MCP 公式 SDK v2（TypeScript / Python） — @modelcontextprotocol/server / client, McpServer, Python mcp の MCPServer (旧 FastMCP), registerTool / registerResource / registerPrompt, serveStdio, createMcpHandler |
| [vercel-ai-sdk](skills/vercel-ai-sdk/) | Vercel AI SDK v7 — generateText / streamText, ToolLoopAgent, createMCPClient, useChat, embed, AI Gateway, `@ai-sdk/*` プロバイダー |

### フレームワーク / ライブラリ

| スキル | 説明 |
| -------- | ------ |
| [react](skills/react/) | React 19.3 — Hooks (useState / useEffect / useActionState / useOptimistic), Suspense, Server Components / Server Functions, react-dom, React Compiler |
| [nextjs-app](skills/nextjs-app/) | Next.js App Router — Server Components, Server Actions, ルーティング, キャッシュ, Metadata |
| [react-router](skills/react-router/) | React Router v8 (RR8) の Framework / Data / Declarative Mode — loader, action, middleware, routes.ts, hooks, SSR/SPA, type-safe routing |
| [tanstack-router](skills/tanstack-router/) | TanStack Router — 型安全 React ルーター, createFileRoute, loader / beforeLoad, validateSearch, file-based routing, tsr CLI |
| [tanstack-start](skills/tanstack-start/) | TanStack Start — TanStack Router ベースのフルスタック React, createServerFn, createMiddleware, server routes, SSR / SPA / prerender |
| [tanstack-query](skills/tanstack-query/) | TanStack Query (React Query) v5 — useQuery, useMutation, useInfiniteQuery, QueryClient, invalidateQueries, SSR / hydration |
| [tanstack-table](skills/tanstack-table/) | TanStack Table (React Table) v9 — ヘッドレステーブル, useTable, tableFeatures, sorting / filtering / pagination, v8 移行 |
| [tanstack-virtual](skills/tanstack-virtual/) | TanStack Virtual — React 仮想スクロール, useVirtualizer, useWindowVirtualizer, 動的計測, infinite scroll |
| [tanstack-form](skills/tanstack-form/) | TanStack Form v1 — ヘッドレス型安全フォーム, useForm, form.Field, validators, useAppForm / createFormHook, Standard Schema, SSR |
| [react-hook-form](skills/react-hook-form/) | React Hook Form v7 — useForm, register, Controller, バリデーション |
| [react-flow](skills/react-flow/) | React Flow — ノード, エッジ, カスタムノード, レイアウト |
| [chakra-ui](skills/chakra-ui/) | Chakra UI v3 — コンポーネント, テーマ, レシピ, スタイルプロップ, hooks |
| [ark-ui](skills/ark-ui/) | Ark UI — headless / unstyled コンポーネント (Chakra v3 の Zag.js 基盤), asChild, RootProvider, collections |
| [tailwindcss](skills/tailwindcss/) | Tailwind CSS v4 — @theme / @utility / @custom-variant, CSS-first 設定, @tailwindcss/vite / postcss / cli, variants, v3 移行 |
| [shadcn-ui](skills/shadcn-ui/) | shadcn/ui — コピー配布型 React コンポーネント (Base UI / Radix + Tailwind CSS), shadcn CLI, components.json, registry, AI Elements |
| [fandhe-frontend](skills/fandhe-frontend/) | fandhe-frontend — Rust 製フロントエンドフレームワーク, SSR/SPA/SSG/View Transitions, hydration, Primitives (headless) / Themes (styled), fw CLI |
| [fandhe-db](skills/fandhe-db/) | fandhe-db — Rust 製ローカルファースト vector 特化クエリ DB (PostgreSQL wire protocol v3 互換), fandhe-db-engine / fandhe-db-wire-server, USING PLAN / USING OPERATION_ID, precision・recall モード, HNSW / BM25 転置索引 / RRF hybrid / rerank, NoSQL HTTP 表層, redb 永続化, tenant・RLS, SIMD / wgpu カーネル, wire_code エラー契約 |
| [storybook](skills/storybook/) | Storybook — CSF, args, decorators, play function, autodocs |
| [better-auth](skills/better-auth/) | Better Auth — 認証, OAuth, passkey, twoFactor, プラグイン |
| [supabase](skills/supabase/) | Supabase — database, auth, storage, edge-functions, realtime, RLS |
| [driverjs](skills/driverjs/) | Driver.js — プロダクトツアー, 要素ハイライト, ポップオーバー |
| [hermes-agent](skills/hermes-agent/) | Hermes Agent — AI CLI エージェント, MCP, Voice Mode, Messaging Gateway |
| [hono](skills/hono/) | Hono — 軽量 Web フレームワーク, Middleware, Helpers, マルチランタイム |
| [fastify](skills/fastify/) | Fastify v5 — Node.js 高速 HTTP サーバー, fastify.register / encapsulation / fastify-plugin, decorators, ライフサイクルフック, JSON Schema + Ajv, Type Providers, fastify.inject, fastify-cli |
| [go-echo](skills/go-echo/) | Echo — Go 製高性能 Web フレームワーク, Routing, Middleware, Binding, Validation |
| [fandhe-backend](skills/fandhe-backend/) | fandhe-backend — Rust 製バックエンド HTTP サーバーフレームワーク, Server / Router / Handler, Middleware / UpgradeHandler / RequestGate, sans-IO HTTP/1.1, プラグイン |
| [fandhe-ai](skills/fandhe-ai/) | fandhe-ai — Rust 製 AI/ML ライブラリ, Tensor / dynamic-tape autodiff / kernel fusion, CPU・CUDA・Metal バックエンド, ONNX / safetensors, guardrail / self-repair CLI |
| [nuqs](skills/nuqs/) | nuqs — URL search params state manager |
| [inngest](skills/inngest/) | Inngest — イベント駆動 Durable Execution, createFunction, step, フロー制御 |

### モバイル / デスクトップ

react-native / expo / flutter / kotlin-multiplatform のネイティブ側 API は `android-*` / `apple-*` が担当。tauri と electron は別フレームワーク。

| スキル | 説明 |
| -------- | ------ |
| [react-native](skills/react-native/) | React Native 0.87〜0.89 — View / Text / FlatList / Pressable, Animated, New Architecture (Fabric / TurboModules / Codegen), Hermes, Metro |
| [expo](skills/expo/) | Expo SDK 58 / EAS — Expo Router, app.json / config plugins, Expo Modules API, `expo-*` SDK, EAS Build / Update / Submit, CNG / prebuild |
| [flutter](skills/flutter/) | Flutter 3.50 — Widget / BuildContext, Sliver, Material / Cupertino, flutter CLI, pubspec.yaml, platform channels / dart:ffi, Flutter Web |
| [kotlin-multiplatform](skills/kotlin-multiplatform/) | Kotlin Multiplatform / Compose Multiplatform — expect/actual, source set, Compose Resources, Compose for iOS / Desktop / Web, iOS 統合 |
| [tauri](skills/tauri/) | Tauri v2 — Rust + WebView, tauri.conf.json, command / invoke, capabilities / permissions, @tauri-apps/api, 公式プラグイン, 署名・配布 |
| [electron](skills/electron/) | Electron v45 — main / renderer / preload, ipcMain / contextBridge, BrowserWindow / WebContentsView, Electron Forge, autoUpdater, code signing |

### ビルド / テスト / 品質

| スキル | 説明 |
| -------- | ------ |
| [playwright](skills/playwright/) | Playwright — E2E テスト, page, locator, fixtures, trace, auth |
| [vite](skills/vite/) | Vite v8 (Rolldown) — vite.config, dev server / HMR, build / library mode, import.meta.env / glob, Plugin API, Environment API, SSR |
| [vitest](skills/vitest/) | Vitest — test, expect, vi.fn, vi.mock, coverage, snapshot |
| [biome](skills/biome/) | Biome — formatter/linter, ルール設定, ESLint/Prettier 移行 |
| [turborepo](skills/turborepo/) | Turborepo — turbo.json, キャッシュ, タスク依存, workspaces |
| [knip](skills/knip/) | Knip — 未使用コード検出, auto-fix, monorepos |
| [commitlint](skills/commitlint/) | commitlint — コミットメッセージ検証, Conventional Commits |
| [lefthook](skills/lefthook/) | Lefthook — Git hooks マネージャー, pre-commit, pre-push |
| [editorconfig](skills/editorconfig/) | EditorConfig — .editorconfig ファイルフォーマット |
| [syncpack](skills/syncpack/) | Syncpack — モノレポ依存関係管理, versionGroups, semverGroups |
| [make](skills/make/) | GNU Make / Makefile — ルール・変数・.PHONY・並列/再帰, Rust / Node / CI 連携設計, 補助 CLI |
| [uv](skills/uv/) | uv — Astral 製 Python パッケージ / プロジェクトマネージャー, pyproject.toml / uv.lock, uv add / sync / run, uvx, uv python, PEP 723 |

### コード生成 / ドキュメント

| スキル | 説明 |
| -------- | ------ |
| [kubb](skills/kubb/) | Kubb — OpenAPI コードジェネレーター, TypeScript / Zod / TanStack Query 生成 |
| [typedoc](skills/typedoc/) | TypeDoc — TypeScript ドキュメントジェネレーター |
| [tsdoc](skills/tsdoc/) | TSDoc — コメント記述ガイドライン, TypeDoc 互換タグ |

### 3D / グラフィックス / アニメーション / デザイン

| スキル | 説明 |
| -------- | ------ |
| [threejs](skills/threejs/) | Three.js — WebGL / WebGPU 3D グラフィックス, Scene, Mesh, Material, Loader |
| [react-three-fiber](skills/react-three-fiber/) | React Three Fiber (R3F) v9 — three.js 用 React レンダラー, Canvas, useFrame / useThree / useLoader, extend, pointer イベント |
| [react-three-drei](skills/react-three-drei/) | Drei (@react-three/drei v10) — React Three Fiber 用ヘルパー集, CameraControls, ScrollControls, PivotControls, Text / Text3D, useAnimations |
| [blender](skills/blender/) | Blender — Python API (bpy / bmesh), モデリング, レンダリング, add-on, MCP Server |
| [cadquery](skills/cadquery/) | CadQuery — Python 製 3D CAD スクリプティング, Workplane, Sketch, Assemblies |
| [motion](skills/motion/) | Motion (旧 Framer Motion) — animate, scroll, gestures, layout, hooks |
| [rive](skills/rive/) | Rive — アニメーションランタイム, State Machine, Data Binding, useRive |
| [theatrejs](skills/theatrejs/) | Theatre.js — アニメーションツールキット, Sheet, Sequence, R3F 統合, studio |
| [figma](skills/figma/) | Figma — REST API / Plugin API / Widget API / Code Connect / MCP Server |

### ハードウェア / EDA

| スキル | 説明 |
| -------- | ------ |
| [kicad](skills/kicad/) | KiCad 10.0 — EDA スイート, 回路図設計, 基板設計, kicad-cli, ガーバー出力 |
| [ergogen](skills/ergogen/) | Ergogen — 自作キーボード設計, YAML 設定, points / outlines / cases / pcbs |
| [zmk](skills/zmk/) | ZMK Firmware — キーボードファームウェア, keymap, behaviors, bluetooth, split |
| [dgx-spark](skills/dgx-spark/) | DGX Spark — GB10 Grace Blackwell, セットアップ, ConnectX-7 クラスタ, ローカル LLM, プレイブック |
| [nvidia-cuda](skills/nvidia-cuda/) | NVIDIA CUDA — CUDA C++/Python, kernel, nvcc, PTX ISA, Blackwell チューニング, CUTLASS / CuTe GEMM |
| [nvidia-sync](skills/nvidia-sync/) | NVIDIA Sync — DGX Spark / DGX Station リモート接続, Cluster Assistant, ConnectX-7, Tailscale, アプリ起動 |
| [amd-rocm](skills/amd-rocm/) | AMD ROCm / HIP — HIP プログラミングモデル, ランタイム API, hipify, rocBLAS / MIOpen / RCCL, CDNA / RDNA アーキテクチャ |

### 言語

| スキル | 説明 |
| -------- | ------ |
| [rust](skills/rust/) | Rust — 所有権, ライフタイム, トレイト, async/await, Cargo, 標準ライブラリ |
| [typescript](skills/typescript/) | TypeScript 6.0 / 7.0 / 7.1 (Go 製 tsc) — tsconfig.json, strict, moduleResolution, project references, generics / conditional / mapped types, utility types |
| [kotlin](skills/kotlin/) | Kotlin 2.5 — null safety, data / sealed class, 拡張関数, スコープ関数, kotlinx.coroutines (Flow), kotlinx.serialization, KGP / KSP |

### ユーティリティ / インフラ

| スキル | 説明 |
| -------- | ------ |
| [zod](skills/zod/) | Zod — TypeScript スキーマバリデーション |
| [dayjs](skills/dayjs/) | Day.js — 軽量日付ライブラリ |
| [pino](skills/pino/) | Pino — JSON ロガー, transport, redaction |
| [bullmq](skills/bullmq/) | BullMQ — Redis ジョブキュー, Worker, FlowProducer |
| [drizzle](skills/drizzle/) | Drizzle ORM (drizzle-orm / drizzle-kit v1 RC) — pgTable / mysqlTable / sqliteTable, drizzle(), RQB (db.query) / defineRelations, magic sql, drizzle-kit generate / push / migrate, drizzle-zod / drizzle-seed, Drizzle Studio |
| [mssql](skills/mssql/) | mssql (node-mssql) — Node.js 向け Microsoft SQL Server クライアント, tedious / msnodesqlv8, ConnectionPool, sql.query タグ付きテンプレート, bulk / TVP, prepared statement, Diagnostics Channel |
| [github-docs](skills/github-docs/) | GitHub — REST API, Actions, Webhooks, gh CLI |
| [stripe](skills/stripe/) | Stripe — 決済, Checkout, Subscriptions, Webhooks, Connect, 全商品 API |
| [gws](skills/gws/) | Google Workspace CLI (gws) — Rust 製, Gmail / Drive / Calendar 等 19 サービス統一操作 |
| [upstash](skills/upstash/) | Upstash — サーバーレスデータ, @upstash/redis / ratelimit / QStash / vector / workflow |
| [vercel](skills/vercel/) | Vercel — CLI, vercel.json, Functions, Blob, Global Config (旧 Edge Config), デプロイメント管理 |
| [proxmox-ve](skills/proxmox-ve/) | Proxmox VE — KVM/LXC ハイパーバイザー, クラスター, Ceph, HA, SDN, CLI, REST API |
| [docker](skills/docker/) | Docker — Dockerfile, docker CLI, compose.yaml (Compose Specification), BuildKit / Buildx / Bake, マルチプラットフォーム, daemon.json, rootless |

### アーキテクチャ

| スキル | 説明 |
| -------- | ------ |
| [feature-sliced-design](skills/feature-sliced-design/) | Feature-Sliced Design — レイヤー構成, 依存方向, Public API パターン |

## エージェント

main エージェントは「対話・計画・委譲・報告」に徹し、token を消費する実作業（ドキュメント調査、references 作成、SKILL.md 作成、検証、lint、棚卸し）はすべて用途別サブエージェントへ委譲する。詳細は `.claude/rules/delegation.md` を参照。

| カテゴリ | エージェント | model | 役割 |
| -------- | ------------ | ----- | ---- |
| research | `reference-researcher` | sonnet | 公式ドキュメントをクロールして `references/` を作成（scope 毎に並列） |
| research | `reference-updater` | sonnet | 既存スキルを最新ドキュメントと差分比較・更新（check / apply） |
| research | `skill-coverage-analyzer` | opus | 読み取り専用のギャップ分析・新スキル提案 |
| author | `skill-author` | sonnet | references 完成後に `SKILL.md` を作成・更新 |
| author | `description-optimizer` | sonnet | `description` フィールドのヒット率・長さ最適化 |
| author | `readme-indexer` | haiku | カテゴリ README の索引表を再生成 |
| author | `sample-curator` | sonnet | 動く実例を `samples/` に整備 |
| author | `script-collector` | sonnet | 実行可能コマンドを `scripts/` に収集 |
| quality | `skill-structure-validator` | haiku | 読み取り専用の構造整合性チェック |
| quality | `reference-linter` | haiku | 読み取り専用のファイル・frontmatter lint |
| quality | `plan-verifier` | sonnet | 読み取り専用の計画完了検証 |

## 新しいスキルの追加手順

`/create-skill <library> [base_url]` を実行すると、委譲ベースで以下のフローを自動でオーケストレーションする（main エージェントは自分でドキュメントをクロールしない）。

1. (任意) `skill-coverage-analyzer` が追加価値とスコープを確認
2. `create-plan` が `_/local-plans/<library>-skill.md` を作成
3. `reference-researcher` を **scope 毎に並列実行** → `references/`、`sample-curator` → `samples/`、`script-collector` → `scripts/`
4. `skill-author` が `SKILL.md` を作成（必要に応じ `description-optimizer` が description を最適化）
5. `reference-linter` + `skill-structure-validator` が検証し、指摘を該当エージェントへ差し戻し
6. `update-docs` が新スキルを CLAUDE.md / README.md に反映

既存スキルを最新ドキュメントへ追従させる場合は `/update-skill <library> [check|apply]`（`reference-updater` が駆動）を実行する。

## 関連リポジトリ

| リポジトリ | 概要 |
| ---------- | ---- |
| [agent-cli-skills](https://github.com/Fandhe-AI/agent-cli-skills) | 開発ワークフロースキル集（コミット・PR・Issue・レビュー自動化） |
| [agent-util-skills](https://github.com/Fandhe-AI/agent-util-skills) | ユーティリティスキル集（レポート生成・ホスティングセットアップ等） |
| [template-skills](https://github.com/Fandhe-AI/template-skills) | スキルリポジトリの共通テンプレート。新しいスキルリポジトリはこのテンプレートから作成する |
