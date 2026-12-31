# docs/skill-conventions/

CLAUDE.md の `## Conventions` にあったスキル・ファミリー個別の規約を、逐語で移した置き場である。
常時ロードされない。`skills/<name>/` を作成・更新・レビューする前に、該当スキルの行を引いて対応するファイルを読む。
スキル横断の規約（ページテンプレート・fence 規則の例外・取得時の注意・命名・クロススキルリンク禁止）は CLAUDE.md に残している。
SKILL.md が 30KB を超えるときの補助ファイル（スキル直下の `layout.md`・`task-map.md`・`coverage.md`・`freshness.md`）の規約は `.claude/rules/skill-anatomy.md` の「補助ファイル」節にある。

## 索引

| ファイル | 収録スキル | 主な内容 |
|---------|-----------|---------|
| [fandhe-and-ui.md](./fandhe-and-ui.md) | `ark-ui` / `chakra-ui` / `fandhe-frontend` / `fandhe-backend` / `fandhe-ai` / `fandhe-db` | UI 系の同名 API の棲み分け・fandhe ファミリー（Rust 製・日本語原文）の収録範囲と pin |
| [android-windows.md](./android-windows.md) | `android-*` / `windows-*` | ドキュメント IA に沿った分割・同名別 API の統合禁止・API リファレンスの取得方法 |
| [gpu-apple.md](./gpu-apple.md) | `nvidia-cuda` / `amd-rocm` / `apple-silicon` / `apple-intelligence` / `apple-app-intents` | GPU コンピュートと Apple の担当範囲・取得方法 |
| [ai-vendors.md](./ai-vendors.md) | `openai-*` / `anthropic-*` / `google-gemini-api` / `google-gemini-cli` / `google-antigravity` / `xai-*` / `meta-muse-code` / `meta-model-api` / `hermes-agent` / `cursor-pstack` | ファミリーの系統分け・README レベルの距離線・pin・取得方法 |
| [libs-and-languages.md](./libs-and-languages.md) | `tanstack-*` / `fastify` / `mssql` / `drizzle` / `make` / `react` / `typescript` / `vite` / `tailwindcss` / `shadcn-ui` / `vercel-ai-sdk` / `mcp-spec` / `mcp-sdk` / `docker` / `uv` / `rust` / `kotlin` / `kotlin-multiplatform` / `flutter` / `expo` / `react-native` / `tauri` / `electron` / `react-three-fiber` / `react-three-drei` | 収録版の pin・取得元・取得時の注意 |
| [renames-and-language.md](./renames-and-language.md) | `kicad` / `opencode-usage` / `react-router` / `supabase` | 改名の経緯と、原文言語の例外 |
| [cloudflare-opencode.md](./cloudflare-opencode.md) | `cloudflare-*` / `opencode-*` | ファミリーの分割・波ごとの収録範囲 |
| [firebase.md](./firebase.md) | `firebase-*` | 4 スキルの担当範囲・pin・原文との照合の手順 |
| [gcp.md](./gcp.md) | `gcp-*` | 収録範囲・生成器の規則・pin・再生成ラウンドの経緯 |
| [slack.md](./slack.md) | `slack-*` | 3 スキルの担当範囲・転記の範囲（説明は書き直し）・取得と生成・照合 |
| [aws.md](./aws.md) | `aws-*` | 収録範囲・`description` の規則・pin |
