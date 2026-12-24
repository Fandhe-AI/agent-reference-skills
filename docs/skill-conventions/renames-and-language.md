# 改名の経緯と原文言語の例外

CLAUDE.md の `## Conventions` にあったスキル・ファミリー個別の記述を、逐語で移したもの（元の順序を保つ）。常時ロードされないため、対象スキルを作成・更新・レビューする前に読むこと。索引は [README.md](./README.md)。

- `kicad` は旧 `kicad_10`（アンダースコアが名前規則違反）、`opencode-usage` は旧 `opencode`（OpenCode 組み込みスキル `opencode` を上書きしてしまうため）を改名したスキル。README に旧名からの移行手順を置く
- `react-router` は旧 `react-router-v7` を改名したスキルで、React Router v8 (現行安定版) に追随する。v8 で削除・改名された API のページは残し、`## Notes` に v8 での扱い (removed/renamed) を明記する
- `supabase` is an intentional **exception** to the "reference bodies in the source language" rule: its reference bodies (about 200 pages across all categories) are written in Japanese although supabase.com docs are English. This was the skill's original authoring style and is kept for consistency across the skill; do not translate individual pages piecemeal (e.g. `auth/server-side.md`, `auth/jwts.md`, `auth/social-login.md`, `functions/auth.md`, `server-sdk/middleware.md`, `ai-tools/mcp.md`). New pages added to `supabase` follow the existing Japanese-body style of the same category; API names, code, and CLI commands stay verbatim in the original language. The CLI commands and flags follow Supabase CLI v3.8.0 (checked against `-h` on 2026-12-24); the scope of the 2026-12-24 update and the areas not yet followed are listed in the skill's SKILL.md.
