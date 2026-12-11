# 担当 hand: 手書きページ・SKILL.md の小修正（gcp-* のみ）

`brief-common.md` を先に読む。作業場所 `$SS/gcp-left/hand/`（clone を置く）。報告 `$G/durable/leftovers/report-hand.md`。

対象（台帳 `$G/durable/carryover.md` の「本文の修正候補」のうち gcp-*）:
1. `read -rs` で読んだ秘密を、同じ fence の後続コマンドで使う型（apimig 最終 PR で Codex が指摘した型。直し方は apimig で採った形を `$G/durable/apimig/` と main の git log（`gh pr view 1480/1481/1482 --repo Fandhe-AI/agent-reference-skills --json files` と差分）から確認して同じにする）。gcp-devops 2 ページのほか、全 gcp-* を走査する。
2. `umask 077` の後に既存ファイルへ `>` で上書きする型 → `mktemp` で新規ファイルを作る形（apimig で直した形に揃える）。全 gcp-* を走査。
3. gcp-security `references/vpc-service-controls-concepts/context-aware-access.md:49` の `accessLevel: \"*\"`。gcp-hybrid-migration で `"*"` に訂正した形（そのページの Notes の書き方）を確認し、同じ根拠で揃える。
4. gcp-services-index の SKILL.md 探索手順 step 4 の文言、gcp-agent-search の SKILL.md L82「予定を含む」— 実態（現在の main のファイル）と合わない記述を直す。何が合わないかを先に示す。
5. gcp-* の各 SKILL.md の「alpha / beta は NAME と SYNOPSIS のみ」の文。GA の無いコマンドは EXAMPLES も載る（gcp-devops は #1483 で「alpha / beta は NAME と SYNOPSIS のみ（GA の無いコマンドは EXAMPLES も載せる。各ページ冒頭に明記）」に直した）。他スキルで、実際に GA の無いコマンドのページに EXAMPLES があるかを確認し、該当するスキルだけ同じ文に直す。

重要: 直す前に、そのページが機械生成（`references/gcloud/`・`commands/`・`rest/`・`rest-schemas/`・`iam/`、生成器の出力）か手書きかを確認する。機械生成ページなら clone を直さず、生成器（`add_runnable.py` 等）のどこを直すべきかを報告に書くだけにする（別担当が再生成する）。手書きページは clone の branch `fix/gcp-leftover-hand` で直す。
fandhe-frontend / inngest / cloudflare-pages の同型は直さず、該当箇所（ファイル:行）だけ報告に列挙する。

完了条件: clone で `npx -y markdownlint-cli2` を変更ファイルに 0 件、`python3 -I $G/check_gcp_skills.py`（使い方はファイル冒頭を読む）を変更スキルに 0 件、`git diff --staged --unified=0 | python3 -I $G/durable/bin-2026-12-01/secret_gate.py` が review 0（stage は可、commit 不可）。報告に変更ファイル一覧・差分行数・各修正の根拠（どの公式ページ / 先例 PR か）を書く。
