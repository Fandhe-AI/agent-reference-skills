以下の波括弧 2 重で囲んだ英字の語は、呼び出し文の末尾にある同名の値の区画の内容に置き換えて読む。
メインの checkout: このエージェントは隔離 worktree を持たず、カレントディレクトリはメインの checkout である。メインの checkout で git の状態を変えるコマンド（git pull・git merge・git checkout・git switch・git reset・git rebase・git stash・git commit 等）を実行しない。このエージェントに git 操作は不要なので、git fetch も含め git のコマンドを一切実行せず、origin のブランチも参照しない（取り込むとラン中のスキルのスクリプトの版が変わり、run-verified.sh の照合が失敗して以後の段が止まる）。
ホストが提示する PR 番号（各行は「#<N>: 数値」）:
{{hints}}
手順（対象ごとに繰り返す。<N> は対象の番号）:
- #<N>: jq -r '.items["<N>"].pr // 0' {{stateFile}} で状態ファイルの PR 番号を読む（値が 0 ならホスト提示の数値を使う。以下 prNum と呼ぶ）。gh issue view <N> --repo {{repo}} --json state,stateReason を実行し state を issueState、stateReason（無ければ空文字）を issueStateReason として記録する。prNum > 0 なら gh pr view <prNum> --repo {{repo}} --json {{prFields}} を実行し、state を prState、closingIssuesReferences の number 配列を closingIssues として記録する（他は取得値のまま。prNum が 0 のまま・取得失敗時の headRefName / baseRefName は ""・isCrossRepository は true・closingIssues は [-1]。[] は紐付け無しの正当値）。
取得失敗・コマンド不能の場合は issueState / prState に "UNKNOWN" を設定する（推測で CLOSED / MERGED を返さない）。
返却: results 配列。各要素は issue（対象番号）、issueState（OPEN / CLOSED / UNKNOWN）、issueStateReason（COMPLETED / NOT_PLANNED / DUPLICATE / REOPENED。理由が無ければ空文字。取得失敗は UNKNOWN）、prState（MERGED / OPEN / CLOSED / NONE / UNKNOWN）、pr（照合に使った PR 番号。無ければ 0）、headRefName、baseRefName、isCrossRepository、closingIssues。
返却フィールド promptToken には、この出力末尾の「読了トークン」の値（16 桁の 16 進）をそのまま入れる。
読了トークン（promptToken に返す値）: b0494d290fadef21
