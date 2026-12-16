# Step 7: 粒度基準超の issue の分解

SKILL.md の Step 7 の判定規則。分解のフェンスは references/fence-step7-create-sub.md にある。

棚卸し中に実装時間が `${GRANULARITY}`（Step 1 で確定。既定 2h）超と判断した issue は、create-issue-tree と同じ粒度基準で sub-issue に分解する。
（この POST も `reassign-sub-issue.sh` を使わない。理由は Step 5〔references/step5-new-phase.md〕と同じ: 新規作成した
親なし issue への単発 POST）

## owner ラベルの判定規則

**owner ラベルは sub-issue ごとに判定する。** 基準は Step 2 の `owner-criteria` 区間のものを使い、この Step へ写さない。

- 分解元に付いた owner ラベルの有無にかかわらず、sub-issue を 1 件ずつ判定する。人の行為に当たるもの、受け入れ条件から実施者を読み取れないものにだけ `owner:human` を付けて作る。分解元のラベルは複写しない（ラベルは子孫へ継承されない）。`owner:joint` は新たに付けない。
- 作るのは、全件が人の行為に当たる分解か、全件が当たらない分解だけである。判定が混ざるときは同じ親の sub-issue にせず、分解もしない。Step 2 の「分割」と同じく提案だけにし、準備・人の作業・反映の 3 段を Phase 親の直下の別の子 issue として並べ、`## 前提` で繋ぐ案を Step 9 の要確認事項へ載せる（分割の適用は元の issue を閉じることを伴うので人が行う）。
- 分解元が `owner:joint` のときは、定義上判定が混ざるので分解しない。分割の提案だけにする。
- 分解元が `owner:human` のときは、全件が人の行為に当たる分解だけを作り、全 sub-issue に `owner:human` を付ける。全件が当たらないと判定されたときは分解元のラベルと判定が矛盾しているので、分解せず Step 2 の再判定（承認が要る「除去」）に回して Step 9 に載せる。分解元の `owner:human` はこの Step では外さない。
- 人の作業の結果を使う sub-issue は、本文に `## 前提` と `- #N` を書く。書く番号は Step 2 の「除去 + 前提追記」の条件（references/owner-relabel-prerequisites.md。ツリーの中にあること、自身・分解元・その祖先ではないこと、後ろの Phase に無いこと、循環を作らないこと）を満たすものに限り、分解元を待つ issue も前提にしない。確かめられない番号が 1 つでもあれば、その分解は作らず提案だけにする（前提を落として作らない）。
- 起動時の「確認なしで」で分解の確認を省いても、sub-issue ごとの owner の判定は省かない。非対話の (b) で Step 7 を続けるときも同じ規則に従う。
- `owner:human` を付けて作れないときは、ラベル無しで作り直さずに止める。
