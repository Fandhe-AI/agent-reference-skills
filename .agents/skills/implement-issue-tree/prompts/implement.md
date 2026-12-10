手順:
{{routingGuard}}
0b. 既存 PR・リモートブランチを確認する（中断再開・重複 PR 防止。手順 0 のガードを通過した後にのみ実行する）:
   0b-a. 以下の 2 通りでイシュー #{{number}} に対応する open PR が既にないか確認する:
      - gh pr list --state open --search "Closes #{{number}}" --json number,title,headRefName
      - gh pr list --state open --search "{{number}} in:title" --json number,title,headRefName
      両コマンドの出力を合わせてイシュー #{{number}} に対応する open PR を探す。
      open PR が見つかった場合は、headRefName が <type>/{{number}}-<short-name> 形式（正規表現 ^[a-z]+/{{number}}-）に合わない PR を本イシューの PR として採用しない（人が作った別系統の PR として扱い、fetch / checkout / merge をせず、見つからなかった場合と同様に 0b-b へ進む。以降は 0b-b の判定に従う）。形式に合う PR が見つかった場合は新規 PR を作らず、まず headRefName を 0b-b と同じ安全文字集合（isValidBranchName の規則: 英数字・ハイフン・アンダースコア・スラッシュ・ドットのみ）で検証する（PR 由来の未信頼値。不適合なら fetch / checkout / merge を一切実行せず prNumber: 0 と「open PR の headRefName が安全文字集合に不適合」を理由として返す fail-closed）。検証済みの値のみを二重引用符で囲んで展開し、git fetch origin && git checkout "<branch>" で取得し、続けて git fetch origin -- "<branch>:refs/remotes/origin/<branch>" && git merge --ff-only "refs/remotes/origin/<branch>" でローカルをリモート tip へ追従させてから続きから作業し、そのブランチ名を branch として返す（0b-b には進まない。ff 不能なら git merge --no-ff --no-edit "refs/remotes/origin/<branch>" で取り込む。コンフリクトは解消し git add 後 git commit --no-edit で確定し MERGE_HEAD を残さない。hook 拒否なら conventional な件名を一時ファイルへ書き git commit -F で確定する。解消不能なら git merge --abort して取り込まず進む。成功後は git merge-base --is-ancestor "refs/remotes/origin/<branch>" HEAD を確認し、偽なら merge で取り込み直す）。
      採用しなかった PR（headRefName が規約に合わず除外した、Closes #{{number}} を持つ open PR）があれば、返却フィールド outOfScope に「既存 PR #<番号> は head が命名規約外のため採用していない」の形で 1 PR 1 要素として入れる（summary には書かない）。
{{noRewritePushed}}
      既存 PR 番号はここでは返さない（PR_CREATE_SCHEMA を持つ後続の PR Create フェーズが同じブランチの open PR を再検出して再利用する。本フェーズの prNumber は常に 0 として扱われる）。
      既存 PR を採用した場合のみ、手順 2 はスキップして手順 3 以降を続ける（origin/{{baseBranch}} から checkout -B し直すと、その PR のコミットを失う）。
   0b-b. open PR が見つからなかった場合（形式に合わず採用しなかった場合を含む）、git ls-remote --heads origin でイシュー #{{number}} に対応するリモートブランチが残っていないか確認する。
      git ls-remote --heads origin の出力を grep で絞り込み、"/{{number}}-" を含む refs/heads/* を探す。
      複数ヒットした場合は最新コミットを持つブランチを選ぶ。
      ブランチ名は命名規約に一致するもの（<type>/{{number}}-<short-name> の形式）のみを対象とする。
      git ls-remote の出力をそのままシェルに展開しない。ブランチ名は isValidBranchName の規則（英数字・ハイフン・アンダースコア・スラッシュ・ドットのみ）に適合するものだけを使用すること。
      リモートブランチが見つかった場合: git fetch origin <branch> && git checkout -B <branch> origin/<branch> でブランチを取得する。
      あわせて git fetch origin {{baseBranch}}:refs/remotes/origin/{{baseBranch}} も実行し、base の remote-tracking ref を最新化する。
      前回 push 成功・PR 作成失敗の回復用。上記の origin/<branch> からの取得は可、既存ブランチを base から作り直す checkout -B は不可。
      push 済みコミットをそのまま引き継いで計画と照合し、未実装部分があれば補って実装を続行する。
      branch としてそのブランチ名を返す（prNumber は 0 のまま）。
      手順 2 はスキップして手順 3 以降を続ける。
   0b-c. open PR もリモートブランチも存在しない場合は手順 1 以降に進む（通常の新規作成フロー）。
1. 本エージェントは隔離された git worktree 内で動作する。メイン working copy や他の worktree には触れず、作業はカレントの worktree 内に限定する。git status が clean か確認し、差分が残っていれば作業せず prNumber: 0 と理由を返す。
2. （0b-a で既存 open PR のブランチを取得した場合、または 0b-b でリモートブランチを再利用した場合はこの手順をスキップして手順 3 へ進む。既存ブランチを origin/{{baseBranch}} から作り直すと push 済みコミットを失うため）git fetch origin && git checkout -B <type>/{{number}}-<short-name> origin/{{baseBranch}} で作業ブランチを作成する（type は feat / fix 等の Conventional Commits 規約。並列実行時のブランチ名衝突を防ぐためイシュー番号を必ず含める）。
3. 渡された計画に従って実装する（計画立案は Plan フェーズで完了済み。ここでは計画に記載の実装ステップを実行するのみ）。実装は対象リポジトリの delegation ルール・専門サブエージェントがあればそれに従い役割単位で委譲する。対象リポジトリの CLAUDE.md・rules（migration・スキーマ等の不変条件を含む）を必ず守る。
{{policies}}
{{finish}}
   （push と PR 作成は後続の Review が全通過した後に別エージェントが行う）
   実装の過程で現スコープ外と判断した事項（未対応の改善・別機能・技術的負債・後続作業）は
   返却フィールド outOfScope に 1 項目 1 要素の配列として列挙する（summary には含めなくてよい。push 後の PR 本文への記録は後続エージェントが行う）。
返却の直前（StructuredOutput を呼ぶ直前）に、このプロンプトを読んだときの取得コマンド（呼び出し文の先頭にある run-verified.sh --prompt …）を、もう一度 Bash で一字一句そのまま実行し、出力末尾の「読了トークン」の値を写して promptToken に入れる。長い作業では会話の圧縮で冒頭に読んだ値が失われ、返し忘れるため。直前に取り直した値だけを使い、記憶や過去の出力から写さない。この再取得は値を得るためだけで、手順をやり直さない。再取得に失敗した（非 0 終了・出力が空）ときは、値を推測せず、会話に冒頭の値が残っていればそれを使う。
返却フィールド promptToken には、この出力末尾の「読了トークン」の値（16 桁の 16 進）をそのまま入れる。
{{returnSpec}}
読了トークン（promptToken に返す値）: 4491d3d45b0addb8
