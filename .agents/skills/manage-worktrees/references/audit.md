# audit.sh の契約

このスキルの `scripts/audit.sh`（SKILL.md と同じディレクトリ）の仕様。main 以外の全 worktree の事実を集め、マージ判定と分類（wip / open-pr / safe / review）まで行う。依存は、起動時に存在を確かめる git（2.36 以上）・jq・du・find・stat・date・mktemp、確かめずに使う標準コマンドの dirname・tr・rm と sleep・env（後の 2 つは通信する `--fetch` と PR の照会だけ）、PR 照会用の gh（任意）。判定の純関数は `scripts/lib/audit-classify.sh`、対象の照合は `scripts/lib/worktree-guard.sh`。bash 3.2 と 5 の両方で動く。

## 使い方と終了コード

`audit.sh [--json] [--fetch] [--no-gh]`。位置引数は取らない。対象は cwd のリポジトリ。

| 終了コード | 意味 |
|---|---|
| 0 | 成功。項目単位の不明（`?`・null）があっても 0 |
| 1 | 前提コマンドが無い・git リポジトリでない・カレントの worktree の照合の不一致・`git worktree list --porcelain -z` の失敗・bare |
| 2 | 使い方の誤り（不明なオプション・位置引数、数字でない `WT_AUDIT_NOW`、1〜9999 の整数でない `WT_AUDIT_TIMEOUT`） |

- `WT_AUDIT_NOW`: 現在時刻の epoch 秒（テスト用）。無ければ `date +%s`。
- `WT_AUDIT_TIMEOUT`: 通信（`--fetch` と PR の照会）1 回の期限の秒数。無ければ 60。超えたら子孫のプロセスごと止め、fetch は警告して既存の ref で続ける。PR の照会は残りの行も止めて `?` にする（待つのは 1 回だけ）。通信中は端末から入力できないので、パスフレーズや承認を求める認証も期限で失敗する。
- `--fetch`: origin があれば `fetch --quiet --no-tags --no-write-fetch-head origin` を 1 回だけ行う（`--prune` なし・`GIT_TERMINAL_PROMPT=0`）。origin が無い・失敗したときは警告して続行する。既定では何も更新しない。
- `--no-gh`: PR を照会しない。ブランチのある行の `pr` 列は不明になり、safe は出ない。detached は PR 照会の対象外で、`--no-gh` でも `pr` は `-` のまま（clean かつ origin/HEAD の祖先なら safe が出る）。gh が無い・origin が github.com の URL でないときも同じ（警告を 1 回出す）。

## 列（TSV は見出し行つき、`--json` は同じキーの配列）

| 列 | 内容 |
|---|---|
| `path` | worktree の絶対パス |
| `location` | `_/worktrees`・`.claude/worktrees`（main ルート直下の直接の子）・`other` |
| `branch` | ブランチ名。detached は `(detached)` |
| `head` | HEAD の sha（省略しない） |
| `sizeKB` | `du -sk` の値（KB） |
| `lastActivity` | worktree の index の更新時刻（UTC ISO）。index が無い・stat が使えないときは HEAD のコミット時刻 |
| `ageDays` | `lastActivity` から現在までの切り捨て日数 |
| `headCommitted` | HEAD のコミット時刻（UTC ISO） |
| `dirty` | 追跡ファイルの変更件数（rename・unmerged・gitlink の変更を含む。0 は clean）。submodule のパスが初期化済みか、空だと確かめられず、ほかに変更が無ければ `?` |
| `untracked` | 未追跡ファイルの有無 |
| `ignored` | 無視ファイルの有無（名前は出さない） |
| `locked`・`prunable` | porcelain の有無（理由文は出さない） |
| `meta` | `_/worktrees/<slug>` で、`.meta/<slug>.json` が読めて `path` 一致なら `yes`、有るが読めない・不一致なら `invalid`、無ければ `no`。`.meta` を検索できず有無を確かめられなければ `?` |
| `slug` | `_/worktrees/` 直下のディレクトリ名。それ以外は空 |
| `remote` | `detached`・`no-remote`（origin に同名ブランチが無い）・`pushed`・`ahead:N`。不明は `?` |
| `merged` | `ancestor`（HEAD が origin/HEAD の祖先）・`pr`（squash 等で、PR が MERGED かつ HEAD・base が一致）・`no`・`?` |
| `pr` | `open:N`・`merged:N`・`closed:N`・`none`・`-`（detached は照会しない）・`?`。番号と state だけで、タイトル等の自由文は出さない |
| `class` | `wip`・`open-pr`・`safe`・`review`（null にならない） |
| `hidden` | assume-unchanged・skip-worktree のビットが付いた追跡ファイルの有無（`git ls-files -v` のタグが小文字・`S`・未知なら yes。名前は出さない）。これらの変更は `dirty` に出ない |

- 不明は TSV で `?`、JSON で null。「なし」と区別し、消してよい根拠にしない。ディレクトリが無い（prunable）・status や ls-files や du の失敗・git の管理領域がその worktree と一致しない場合は該当列を不明にして行を出し、stderr に `警告:` を出す。
- JSON の型: `sizeKB`・`ageDays`・`dirty` は数値、`untracked`・`ignored`・`locked`・`prunable`・`hidden` は真偽値、他は文字列（`meta`・`merged`・`pr` の不明は null）。
- 値の制御文字は空白に置き換える。worktree の無いメタ情報（orphan-meta）は出さない（`worktree.sh list` が出す）。

## マージ判定と PR

- 基準は `refs/remotes/origin/HEAD`（名前は決め打ちしない）。解決できなければ祖先判定は `?`（`git remote set-head origin --auto` を人が実行する）。判定は `merge-base --is-ancestor`。remote-tracking ref が古いと merged 側に寄らないだけ（safe が減る）。新しくするには `--fetch`。
- PR はブランチのある行だけ、`gh pr list -R github.com/<owner>/<repo> --state all --head=<branch> --limit 100` で 1 回ずつ読む。リポジトリは origin の URL（github.com の https・ssh 形式）から許可リストの正規表現で取り出す。
- gh が無い・非 0・期限超過・空の出力・JSON 不正・要素の形式不正は `?`。成功して空配列なら `none`。fork 由来（`isCrossRepository`）は除く。
- `merged=pr` は、MERGED の PR の `headRefOid` が HEAD と完全一致し、`baseRefName` が origin/HEAD の名前と一致するときだけ。ブランチ名の再利用や、squash 後に足したコミットは merged にしない。

## 分類

先に当たったものを採る。

| 順 | class | 条件 |
|---|---|---|
| 1 | `wip` | `dirty` が 1 以上、`untracked`・`ignored` のどれかが yes（不明は陽性にしない） |
| 2 | `open-pr` | `pr` が `open:N` |
| 3 | `safe` | `dirty`=0・未追跡なし・無視なし・`hidden` なし・非 locked・非 prunable で、`pr` が `none`・`merged:N`・`closed:N`・`-` のどれか、かつ `merged` が `ancestor` か `pr` |
| 4 | `review` | 上のどれにも当たらない |

- 不明（`?`）は safe の根拠にしない。gh が使えず `pr` が不明なら、祖先でも review。locked と prunable は review。
- `hidden` が yes・不明なら review（変更の有無を status で確かめられない）。wip・open-pr の判定は変えない。sparse-checkout の worktree は除外したファイルに skip-worktree が付くので、常に review になる。
- submodule のパスの中は調べない。初期化済みか、空だと確かめられないものがあれば safe にしない（ほかに変更が無ければ `dirty` が不明で review）。
- 表の条件で safe になっても、進行中の操作・worktree 固有の ref だけが指すもの・入れ子の `.git`・読めないディレクトリのどれかがあれば review にし、理由を stderr に `警告: <path>: <理由>` で出す（列には出ない。safe にならない行では調べない）。語彙は `references/scripts.md` の「remove の判定」と同じ。
- `create` 直後でコミットの無い `wt/<slug>` は、clean なら origin/HEAD の祖先なので safe になる（失うデータが無い）。
- `safe` は削除の候補にすぎない。実削除は `worktree.sh remove` の dry-run と承認を経る（分類は remove の判定に連動しない）。

## 読み取り専用の保証

- 信頼境界は `references/scripts.md` の「信頼境界」と同じ。照合に外れた worktree の中では git を 1 回も呼ばず、status・`hidden`・最終更新・経過日数を不明にする。`config.worktree` を持つもの（`git sparse-checkout` を使ったものなど）と、`.git/worktrees` が symlink のリポジトリの worktree もこの扱いになる。
- worktree 内の git は `--no-optional-locks -c core.fsmonitor=false -c core.trustctime=true -c core.checkStat=default` で呼ぶ。index を書き戻さず、worktree 側の設定による外部コマンドの実行を避ける。
- status は `--porcelain=v2 -z --untracked-files=all --ignored=traditional --ignore-submodules=all`。追跡の変更・未追跡・無視を別々に数える（未追跡ディレクトリ内の無視ファイルも見つけるため `all`）。assume-unchanged・skip-worktree と submodule は `ls-files -v -s -z`、gitlink の変更は `diff-index --cached --raw` で調べる。照合を通っても、トップレベルか HEAD が登録内容と一致しない worktree は同じく不明にする。
- gh は `pr list` の読み取りだけ。worktree・ブランチ・メタ情報・`info/exclude` を書かない。一時ファイルは `mktemp` の 1 つだけ（終了時に消す）。

## GNU と BSD の吸収

`stat`（`-c %Y` か `-f %m`）と `date`（`-d @N` か `-r N`）は別々に実行時に判定する。どちらも使えなければ、index の更新時刻は HEAD のコミット時刻に戻り（警告）、ISO 列は不明になる（`ageDays` は算術だけなので出る）。`du` は `-sk` だけを使う。

## 限界

- submodule の中の変更は調べない（safe にしないだけ）。safe でも失われ得るものは `references/scripts.md` の「検査しないもの」。
- `ageDays` の基準は index の更新時刻で、直近の編集とは限らない。
- GHE など github.com 以外のホストは PR を照会しない（`?`）。同名の PR が 100 件を超える分は見ない。
