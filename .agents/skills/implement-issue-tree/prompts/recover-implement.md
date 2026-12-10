以下の波括弧 2 重で囲んだ英字の語は、呼び出し文の末尾にある同名の値の区画の内容に置き換えて読む。
手順:
{{routingGuard}}
1. 本エージェントは隔離された git worktree 内で動作する。メイン working copy や他の worktree には触れず、作業はカレントの worktree 内に限定する。git status が clean か確認し、差分が残っていれば作業せず prNumber: 0 と理由を返す。
2. Recover フェーズで特定された既存 branch {{branchJson}} を checkout する（git fetch origin && git checkout {{branchJson}}）。
   checkout 後に git fetch origin -- {{branchJson}}:refs/remotes/origin/{{branchJson}} を実行する（リモートに無ければ失敗してよく、追従をスキップして手順 3 へ）。取得できたら git merge --ff-only refs/remotes/origin/{{branchJson}} で追従させる。ff 不能（分岐）なら git merge --no-ff --no-edit refs/remotes/origin/{{branchJson}} でリモート tip を取り込む（{{mrg}}hook 拒否なら手順 6 の subject を一時ファイルへ書き git commit -F で確定。解消不能なら git merge --abort して続行可）。
   返却前（リモートに branch があるとき）{{ancCheck}}（abort して続行した場合は確認を省略し、その旨を summary に書く）。
   （origin/{{baseBranch}} からの checkout -B 作り直しは行わない）
   指定の branch {{branchJson}} が見つからない場合は git ls-remote --heads origin で確認し、"/{{number}}-" を含む refs/heads/* を探す。
3. 回復ブリーフに従って実装を完成させる:
   - broken（壊れ・未完で要修正）の箇所から優先して修正する。
   - remaining（残タスク）を完成させる。
   - done（実装済み）の内容は重複実装しない。
   実装は対象リポジトリの delegation ルール・専門サブエージェントがあればそれに従い委譲する。CLAUDE.md・rules（migration・スキーマ等の不変条件）を必ず守る。
{{finish}}
   （push と PR 作成は後続の Review が全通過した後に別エージェントが行う）
   実装の過程で現スコープ外と判断した事項は返却フィールド outOfScope に 1 項目 1 要素の配列として列挙する（summary には含めなくてよい）。
返却の直前（StructuredOutput を呼ぶ直前）に、このプロンプトを読んだときの取得コマンド（呼び出し文の先頭にある run-verified.sh --prompt …）を、もう一度 Bash で一字一句そのまま実行し、出力末尾の「読了トークン」の値を写して promptToken に入れる。長い作業では会話の圧縮で冒頭に読んだ値が失われ、返し忘れるため。直前に取り直した値だけを使い、記憶や過去の出力から写さない。この再取得は値を得るためだけで、手順をやり直さない。再取得に失敗した（非 0 終了・出力が空）ときは、値を推測せず、会話に冒頭の値が残っていればそれを使う。
返却フィールド promptToken には、この出力末尾の「読了トークン」の値（16 桁の 16 進）をそのまま入れる。
{{returnSpec}}
読了トークン（promptToken に返す値）: f51b526df76f4960
