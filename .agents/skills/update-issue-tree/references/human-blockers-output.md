# Step 9: 人手の待ち行列の計測の詳細

SKILL.md の Step 9 の詳細。対象リポジトリの決め方・却下で閉じた前提・出力・ページ分割・終了コード・依存の読み方。

## 対象リポジトリの決め方

ルートは Step 1 で確定した番号を単一引用符のプレースホルダで示し、エージェントは置き換える前にも同じ形式（`^[1-9][0-9]*$`）を確かめ、
合わなければこのフェンスを実行せず引数の誤りとして報告して止める。対象リポジトリは、Step 1〜8 と同じ `gh api "repos/{owner}/{repo}"`
（gh の `{owner}/{repo}` の解決と、`gh api` の既定のホスト）の応答の `full_name` と `html_url` から決め、`<host>/<owner>/<repo>` の形を
確かめてから渡す。host は `html_url` のホストで、`gh api` が既定で読むホスト（GHES ではそのホスト）と同じになる。別の決め方（`gh repo view` 等）
にすると、fork の checkout や `gh repo set-default` の有無で Step 1〜8 と別のリポジトリ・ホストに解決し得て、同じ番号の別 issue を
ルートとして数えてしまう（`open=0 humans=0` で「人手 issue は 0 件」と誤って報告し得る）。
`scripts/human-blockers.sh`・`scripts/tree-lib.sh`・`scripts/declared-deps-filter.jq` は create-issue-tree の同名ファイルの写しで、
数え方は同じ版の create-issue-tree の完了レポートの人の作業の表と同じ（スキルを個別に更新すると、導入済みの create-issue-tree と版がずれて
数え方が違い得る）。スクリプトはほかのスキルのスクリプトを探すことも実行することもしないので、update-issue-tree だけを導入した配置でも数える。

## 却下・取りやめで閉じた前提

**却下・取りやめで閉じた前提**（`--rejected`。初回のページでだけ、人手の行より前に出る）: `{"prereq":<前提の番号>,"reason":"not_planned|duplicate|other","dependents":[<依存する open な issue の番号>]}` を
前提の番号の昇順に 1 行ずつ、合計 6,000 バイトまで出し（人手の行の 16,000 バイトと合わせても 24,000 バイトの出力上限に収まる）、`result=ok root=<n> rejected=<前提の数> repo=<host/owner/repo> offset=<k> shown=<出した行数> next=<k+shown | end>` の行が続く。`rejected=` は一意な前提の数、`shown` と `next` は出した行の数で、dependents が 100 件を超える前提は複数行になる（数が揃わない）。`next` が `end` でなければ続きがある（表には件数を断定せず「続きあり」と書き、番号は別の呼び出しの `--rejected --max-bytes 6000 --offset <next>` で読む）（人手の行の `result=ok` の行とは `rejected=` で見分ける）。
implement-issue-tree は、not planned・duplicate（それ以外の値も）で閉じた前提に依存する open な issue を blocked にして着手しない（承認の却下など）。
この棚卸しはその issue を事前に見つけて報告するだけで、ラベル・本文・前提は書き換えない。取得に失敗したときは stderr に `rejected=unmeasured exit=<n>` の 1 行が出る（stdout には何も出ない）
（この節だけを「未計測」にし、人手の待ち行列と Step 8 までの更新は止めない）。state_reason が completed・空の closed は解消済みで、自分の祖先・ルート自身への依存は数えない。

## 出力

**出力**: 人手 issue ごとに 1 行の JSON（`{"number":<n>,"title":"<題名>","advances":<依存する後続 issue 数>,"waiting_on":[<未完了の前提の番号>],"waiting_outside":[<未完了のツリー外の前提の番号>]}`）を
表に載せる順に出し、最後の行は `result=ok root=<n> open=<ツリーの open issue 数> humans=<人手 issue 数> repo=<host/owner/repo>`。
人手 issue はツリー内の open な issue のうち、`owner:human` か `owner:joint` が付いたもの（ラベル名は大小を区別しない）。
別リポジトリの sub-issue とその配下は辿らず、数えない（配下に対象リポジトリの issue があっても同じ）。
`waiting_on` はその人手 issue 自身の前提のうち open でツリー内のもの、`waiting_outside` はツリー外（ルートの子孫でない同じリポジトリの issue）で
open のもの（スクリプトが `issues/<N>` を読んで state を確かめる。読めなければ exit 3）。
並びは、未完了の前提（ツリー内・ツリー外のどちらか）が無いもの → 有るもの、その中で依存する後続 issue 数の多い順（同じなら番号の小さい順）。
表の並びは実行時の着手の可否とは条件が違う。open なルート自身・ツリー内の自分の祖先（Phase 親など）・ルートの祖先を前提に書いた
人手 issue は表では完了待ちに並ぶ（自分の祖先は `waiting_on`、ルート自身とルートの祖先は `waiting_outside` に出る）が、implement-issue-tree は
その前提を待たない。

## ページ分割

**ページ分割**: フェンスは `--offset "${PAGE_OFFSET}" --max-bytes 16000` を渡し、人手 issue の行を 1 ページ 16,000 バイトまでに分けて出す
（エージェントの出力上限 24,000 バイトを超えて、末尾の件数行が切れるのを避けるため。引数を渡さない呼び出しは行を全部 1 回で出す）。
このとき最後の 2 行は `result=ok root=<n> open=<o> humans=<人手 issue 数> repo=<host/owner/repo> offset=<k> shown=<このページの行数> next=<k+shown か end>` と
`sig=<全行の指紋>` になる。1 ページでは終わらないので、次の手順で全ページを取る。

1. `PAGE_OFFSET` を `0` にして実行する。置き換える前に `^(0|[1-9][0-9]*)$` を確かめ、合わなければフェンスを実行せず引数の誤りとして報告して止める。
2. 最後から 2 行目の `next` が `end` でなければ、`PAGE_OFFSET` をその値にして再実行する（`end` になるまで繰り返す）。
3. 全ページで `root`・`repo`・`open`・`humans`・`sig` が同じことを確かめ、JSON の行をページの順に連結して 1 つの出力として扱う。
4. 食い違ったときと、途中のページが exit 3（`--offset` が人手 issue 数以上）になったときは、数えている間にツリーが変わっている。`PAGE_OFFSET` を `0` にして 1 回だけやり直し、それでも食い違えば表を「未計測（数えている間にツリーが変わった）」にする。

## 終了コード

**終了コード**（エラーメッセージは stderr。0 以外では stdout に何も出さない）

| exit | 意味 | 報告の人手の待ち行列の節 |
|------|------|------------------------|
| 0 | 数えた | `humans=` が 1 以上なら 2 つの区分の表、0 なら「人手ラベル付きの open issue は 0 件」（着手の可否と件数は書かない） |
| 1 | 引数の不正（`ROOT_NUMBER`・`PAGE_OFFSET` のプレースホルダの置き忘れ・形式の誤り）、またはこのフェンスが `SKILL_DIR` を確かめられない（`SKILL.md`・`human-blockers.sh` が無い場合を含む。`gh` を呼ばない） | 「未計測（引数の誤り等の理由）」 |
| 2 | 前提不備（`jq`・`gh` が無い〔このフェンスが先に確かめる〕、スクリプトの symlink を実体まで辿れない、`tree-lib.sh` を読み込めない・`list_subs` か `CELL` を定義していない、同梱の `scripts/declared-deps-filter.jq` が無い・読めない・空・壊れている〔`gh` を呼ぶ前に試しの入力で確かめる〕） | 「未計測（理由）」 |
| 3 | GitHub の読み取りか jq の失敗（対象リポジトリの決定〔`gh api "repos/{owner}/{repo}"` の失敗・応答の形が違う〕、ルート・ツリー・issue・ツリー外の前提の取得、依存の抽出、`--offset` が人手 issue 数以上〔数えている間にツリーが変わった。offset 0 からやり直す〕、`issues/<N>` の応答が対象リポジトリの issue と確かめられない〔別リポジトリ（移管された issue・改名や移管でリダイレクトされたルート）、番号が違う、PR〕、sub-issue・issue の応答の形が違う。欠落を空の値で埋めて数えない。失敗した issue を依存なしとして数え続けない。詳細は `scripts/human-blockers.sh` の冒頭コメント） | 「未計測（取得に失敗した）」。原因を直してフェンスを再実行してよい。ツリー外の前提が読めない（削除・番号違いなど）ときは、直す先はその前提を書いた人手 issue の本文の `## 前提` |

0 以外の終了でも報告のほかの節はそのまま書く（棚卸しの書き込みは Step 8 までで済んでいる。Step 2 の (a) では書き込みをしていない）。

## 依存の読み方

依存は、このスキルに同梱した `scripts/declared-deps-filter.jq` で、各 open issue の本文から読む（中身は同じ版の implement-issue-tree の
`scripts/declared-deps.sh --print-filter` の出力の写し）。読むのは、依存の見出し節（`## 前提`・`## 依存`・`## Depends on` 等）の
行頭の `#N` と、本文の `Depends on #N`・`blocked by #N` である。見出し節の行頭の `#N` は、「関連」「参考」等を含む行では依存にしない。
`Depends on #N`・`blocked by #N` は、行に「関連」「参考」等があっても依存として数える（`not`・`no longer`・`never`・`n't` が直前〔間の英単語は 1 語まで〕にある否定形は数えない）。
タスク ID や「前の工程」で書いた依存は数えない。依存の辺は open でツリー内の issue どうしだけで、closed の issue とツリー外の issue（別リポジトリの
issue・ルートの子孫でない issue）は辺にせず、経由もしない（ツリーは closed の issue の下も辿る）。
このスキルは人が書いた既存のツリーを読むので、「T2 の完了後」のようにタスク ID で書いた前提は `waiting_on` にも `waiting_outside` にも入らず、
implement-issue-tree の実行時の判定（エージェントによる依存の抽出）とは異なり得る。
