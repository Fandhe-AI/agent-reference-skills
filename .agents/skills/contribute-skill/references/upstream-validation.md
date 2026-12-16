# Step 2 の補足: upstream 検証（Fandhe-AI 安全弁）の背景

SKILL.md の Step 2 から参照される。検証を行う安全弁のフェンスは SKILL.md の Step 2 本文にあり、そこで実行する（このファイルを読まなくても実行できる）。ここには検査の根拠を置く。

- `source` は正規化後の `OWNER/REPO` が `^Fandhe-AI/[A-Za-z0-9._-]+$` に完全一致する場合のみ許可する（安全弁: 見知らぬリポジトリへ意図せず push しないため）。`../` を含むパストラバーサル・クエリ（`?x=1`）・フラグメント（`#frag`）・余剰パスセグメント（`/extra`）を含む値は正規表現に一致せずエラーで中止する。`[A-Za-z0-9._-]+` は `/`・`?`・`#`・空文字を含められないため、これらをすべて拒否できる（前方一致では `Fandhe-AI/../../attacker/repo` のような値が通過する）
- 検証は必ず `.git` 除去などの正規化の**後**に行う。正規化前に検証すると `Fandhe-AI/..git` のような値が正規化後に別の値へ化けてすり抜ける。末尾 `.git` の除去は URL 形式・短縮形の両方に共通で行う（URL 分岐内だけで除去すると、短縮形 `Fandhe-AI/<repo>.git` が `.git` 付きのまま正規表現を通過する）
- `.`・`..` は上の正規表現を通過してしまうため、repo 名として明示的に拒否する（例: `Fandhe-AI/..git` は `.git` 除去後に `Fandhe-AI/.` へ化ける）
- `sourceType` が `github` 以外の場合もエラーで中止する（GitHub 以外の source は本スキルの想定外であり、`gh repo clone` / `gh pr create` が正常動作しないため）
- 未登録・`source` 欠落・lock 解析失敗は fail-closed で中止する（`skills-contribute.sh` と同じ判定）
- 正規化後の `REPO_SLUG` は以降の Step で `gh repo clone`・`gh pr create --repo` に利用する
