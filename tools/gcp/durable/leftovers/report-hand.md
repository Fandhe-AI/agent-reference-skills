# report-hand（2026-12-01、main が要約を転記。サブエージェントは書き込み不可だった）

- 9 ファイル（+38/−12）を直し #1489 に（branch fix/gcp-leftover-hand、clone `$SS/gcp-left/hand/repo`、差分 `$SS/gcp-left/hand/hand.diff`）。`$G/hand/` の原本 8 件に同期済み（services-index SKILL.md は原本なし）。
- read -rs: 全 gcp-* で該当は gcp-devops 2 ページのみ（agent-platform 2・agent-search 3 はサブシェルで後続なし、gcp-cli 2 は 1 行 fence）。同型の非 gcp: fandhe-frontend `references/guides/deployment.md:93`・`scripts/deploy.md:108`、inngest `scripts/cli.md:121`（cloudflare-pages `scripts/api.md:20` は read が最終行で非該当の可能性高）。
- umask: 該当 0。判断待ち: gcp-foundation `workforce-oauth-apps.md` は create/describe が同じ `oauth-client-credential.txt`、2 つの update が同じ `...-update.txt` に書くため、Notes L210「guarantees the file is newly created」と L101/L117「a new owner-only file」は字義どおりでない（0700 ディレクトリ内の 600 ファイルなので漏えいはない）。
- accessLevel: gcp-security は echo の中のシェルエスケープで正しい → Notes 1 行。hybrid-migration の「four characters」→ five。
- alpha/beta 文: EXAMPLES 付きは 61 件（9 スキル）。SKILL.md に「のみ」の文があり実態と食い違うのは gcp-devops のみ → device-run に限定。再生成で preview-examples 規則を広げたら各スキルの文も同じ PR で直すこと。
- 生成器の修正点: なし。
