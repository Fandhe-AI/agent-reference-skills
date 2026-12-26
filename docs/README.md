# docs/

本ディレクトリはリポジトリの運用メモ置き場である。`skills/` のように `npx skills add` で
導入先へ配布される対象ではなく、本リポジトリを管理する側だけが参照する。

## 索引

| ファイル | 概要 |
|---------|------|
| [azure-skills.md](./azure-skills.md) | 保留中の Azure スキル群（`azure-*`）の引き継ぎ資料。状態・対象範囲・出典と pin・生成器と検査・unit 数・決定・訂正の規則・再開の手順（追跡 issue #2280） |
| [skill-conventions/](./skill-conventions/README.md) | CLAUDE.md の Conventions から移したスキル・ファミリー個別の規約（収録範囲・版 pin・取得方法・棲み分け・生成器の規則・改名の経緯）。常時ロードされない |
| [rules/](./rules/security/) | `.claude/rules/` から移した規約の詳細（`security/`: OWASP の表・秘密情報の検出コマンド・コマンドインジェクションの例・SSRF の禁止アドレス、`verification/`: 完了宣言の例）。常時ロードされない |
| [agents/](./agents/reference-updater/report-format.md) | `.claude/agents/` から移した Agent の詳細（`reference-updater` の報告書式、`reference-researcher` の報告書式・コード例を省ける対象・エラーハンドリング）。各 Agent 本文が Read する時機を指定する。常時ロードされない |
| [context-budget.md](./context-budget.md) | context 予算規約（`.claude/rules/context-budget.md`）の根拠・予算ごとの実測・references の 30 KB 超の現状と例外の候補・測り方 |
| [skills-list.md](./skills-list.md) | 配布スキル（`skills/`）の名前一覧。CLAUDE.md の `## Current Skills (N)` から移したもので、件数 N は CLAUDE.md の見出しに残る。常時ロードされない |
| [claude-md-details.md](./claude-md-details.md) | CLAUDE.md から移した詳細（スキル追加の手順） |

## 外部参照

- sandbox / proxy 環境での GitHub 操作は agent-cli-skills の
  [docs/sandbox-tls.md](https://github.com/Fandhe-AI/agent-cli-skills/blob/main/docs/sandbox-tls.md)
  を参照（転載しない）
