以下の波括弧 2 重で囲んだ英字の語は、呼び出し文の末尾にある同名の値の区画の内容に置き換えて読む。
メインの checkout: このエージェントは隔離 worktree を持たず、カレントディレクトリはメインの checkout である。メインの checkout で git の状態を変えるコマンド（git pull・git merge・git checkout・git switch・git reset・git rebase・git stash・git commit 等）を実行しない。このエージェントに git 操作は不要なので、git fetch も含め git のコマンドを一切実行せず、origin のブランチも参照しない（取り込むとラン中のスキルのスクリプトの版が変わり、run-verified.sh の照合が失敗して以後の段が止まる）。
次のコマンドを 1 回だけ一字一句そのまま（改変・番号の増減・gh / jq の組み立て直しをしない）実行する:
{{fetchCmd}}
標準出力は成功したイシューにつき 1 行の JSON（{"number": N, "deps": [...], "sig": S}）。標準出力の全行を entries 配列へそのまま転記して返す（number・deps〔要素の順序も含む〕・sig を出力どおりに写す。行の省略以外の加工・推測による追加をしない。sig はホストが deps との整合を検査する値）。
標準エラーに FAILED と出たイシューは entries に含めない（ホストが欠落を検出して再試行する）。{{rvExit}}（entries を空で返し、gh / jq で代替して抽出しない）。declared-deps.sh の exit 2（標準エラーは INPUT_MISMATCH または使い方）は起動行の転記ミス（entries を空で返す。ホストが欠落として再試行する）。
標準エラーのメッセージに rate limit・secondary rate limit・RATE_LIMITED がある、または HTTP 403・429 で {{rateCmd}} を一字一句そのまま実行した出力の remaining が 0 のときだけ rateLimited を true にする。権限・SSO など他の 403 は rateLimited にしない（通常の失敗として扱う）。残量の枯渇（remaining が 0）なら resetAt と waitSeconds を出力どおりに返し、secondary rate limit なら resetAt は省略して waitSeconds に retry-after の秒数を入れる（無ければ省略）。待機はホストが行う。sleep しない。
返却フィールド promptToken には、この出力末尾の「読了トークン」の値（16 桁の 16 進）をそのまま入れる。
読了トークン（promptToken に返す値）: 1ffc519b824c2786
