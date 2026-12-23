# worktree.sh の契約

このスキルの `scripts/worktree.sh`（SKILL.md と同じディレクトリ）の仕様。依存は、存在を確かめる git・jq・find（find は remove だけ）と、存在を確かめない標準コマンドの date・mktemp・dirname・tr・rm・mkdir・mv・grep。対象の照合は `scripts/lib/worktree-guard.sh`（audit.sh と共用）。bash 3.2 と 5 の両方で動く。

## サブコマンドと終了コード

| コマンド | 内容 |
|---|---|
| `create --slug S --purpose T [--issue R] [--branch B] [--base REF] [--tool N]` | `<main ルート>/_/worktrees/S` に worktree を作り、メタ情報を書く |
| `list [--json]` | 読み取り専用。何も作らず書かない |
| `remove (--slug S \| --path P) [--dry-run]` | 安全ゲートを通った worktree だけを消す。`--force`・再帰 `rm` は使わない |

| 終了コード | 意味 |
|---|---|
| 0 | 成功 |
| 1 | 拒否・停止（入力の不正・衝突・包含違反・git の失敗・check-ignore の検査失敗・カレントの worktree の照合の不一致・`.meta` を読めない・remove でメタ情報を消せない） |
| 2 | 使い方の誤り（不明なサブコマンド・オプション、必須引数の欠落） |
| 3 | `_/` が無視されていない。`info/exclude` への追記を提案して止まる（何も書かない） |
| 4 | remove が保持した（安全ゲートに当たった。何も消さない） |

## 信頼境界

audit.sh にも同じ線引きを適用する。判定できないときは必ず保持・不明に倒す。

- 守る: 対象 worktree・その管理エントリ（`.git/worktrees/<id>/`）・submodule は信頼しない。そこに置かれた設定やフックで外部コマンドが動いたり、範囲外が消えたりしないようにする。
- 守らない: main worktree の共通 `.git/config`（filter を含む）・利用者の global 設定・PATH・同時に走る別プロセスによる差し替え（TOCTOU）。共通 config のコマンドは、利用者が普段の git で既に実行している。
- 対象の中で git を呼ぶ前に、ファイルの読み取りだけで次をすべて確かめる。外れたら対象の中では git を 1 回も呼ばない。
  - `.git` が symlink でない通常ファイルで、制御文字を含まない `gitdir:` の 1 行
  - その先が `<共通>/worktrees/<id>` で、`worktrees` と `<id>` が symlink でない
  - `commondir` が共通の管理領域を、`gitdir` が対象の `.git` を指す
  - `config.worktree` が無い（中身の安全は判定しない）
- submodule の中へは降りない。status は `--ignore-submodules=all` で呼び、index の gitlink の先に `.git` があるか、管理エントリに `modules` があれば初期化済みとみなす。gitlink のパスに置かれたファイルは親の status に出ないので、未初期化として通すのは、パスが無いか、空の実ディレクトリだと確かめられたときだけ。gitlink の変更は index と HEAD の比較で数える。
- 最初の git は、カレントから上で最初に `.git` を持つディレクトリで呼ぶ。そこが linked worktree なら、先に管理エントリの位置と `commondir` を確かめ、外れたら git を呼ばずに exit 1（全サブコマンド）。カレントの `.git` が独立したリポジトリを指すときは、利用者が選んだものとして信頼する。

### 検査しないもの

`git worktree remove` で失われ得るが、実害が小さいか判定が高くつくので、remove も audit も知らせない。

- reflog・`ORIG_HEAD`・`FETCH_HEAD` だけから辿れるコミット（reset や amend のたびに生じ、ほぼ全ての worktree が該当する）
- 書きかけのコミットメッセージ（`COMMIT_EDITMSG`・`MERGE_MSG`）と、管理エントリに手で置いたファイル
- `core.fileMode=false`・`core.symlinks=false` で隠れる、実行ビットとファイル種別だけの変更
- 大文字小文字を区別しない場所での、大文字小文字だけの改名（内容は失われない）
- 共通 config の clean filter が捨てる差（filter を通した内容が同じになる変更）
- サイズと更新時刻を保ったまま、index の記録と同じ秒のうちに行われた書き換え（git が変更と見なさない）
- 空のディレクトリ・FIFO・ソケット（git が扱わず、内容を持たない）

## create の検証

- slug: `^[a-z0-9]+(-[a-z0-9]+)*$`、1〜64 文字。`.meta` は通らない。
- purpose: 必須。UTF-8 で 1500 バイト（約 500 文字）以内。制御文字は拒否。
- issue: `N` か `owner/repo#N`。tool: `^[A-Za-z0-9._-]{1,64}$`（既定 `unknown`）。
- branch: 既定 `wt/<slug>`。`git check-ref-format --branch` を通り、`-` で始まらず、既存でないこと（既存ブランチは流用しない）。
- base: 既定 `HEAD`（呼び出し元の cwd で解決する。linked worktree から呼べばその HEAD）。`-` で始まらず、commit に解決できること。ref と解決した sha の両方を記録する。
- `_`・`_/worktrees`・`_/worktrees/.meta` が symlink か通常ディレクトリでなければ拒否する。作成先・メタ情報・porcelain への登録（prunable を含む）のどれかが既にあれば止まる。
- `_/worktrees/<slug>` を `git check-ignore` で確かめ、1（無視されていない）なら exit 3、それ以外の失敗は exit 1（fail-closed）。`info/exclude` は書き換えない。
- worktree は作れたがメタ情報を書けなかったときは exit 1。worktree は消さない。成功時の stdout は `path=<絶対パス>` と `meta=<絶対パス>` の 2 行。

## メタ情報（`_/worktrees/.meta/<slug>.json`）

worktree の外に置く。mktemp と mv で原子的に書く。

| キー | 内容 |
|---|---|
| `schemaVersion` | 1 |
| `slug`・`path`・`branch` | 作成した worktree の識別子・絶対パス・ブランチ |
| `purpose` | 目的 |
| `issue` | 関連 issue。無ければ null |
| `base`・`baseSha` | 指定した ref と解決した sha |
| `createdAt` | UTC の ISO 8601（`YYYY-MM-DDTHH:MM:SSZ`） |
| `createdBy` | 作成したツール名 |

## list の出力

main worktree のルートは `git worktree list --porcelain -z`（NUL 区切り・パスを引用しない）の先頭エントリで解決する。出力は見出し行つきの TSV。`--json` は同じ列のオブジェクトの配列。列は `kind`・`path`・`branch`（detached は `(detached)`）・`head`（12 桁）・`flags`（bare・locked・prunable をカンマ区切り）・`slug`・`purpose`・`issue`・`createdAt`・`createdBy`。値の制御文字は空白にする。

| kind | 意味 |
|---|---|
| `main` | 先頭エントリ |
| `managed` | `_/worktrees/<slug>` にあり、メタ情報の `path` が一致する |
| `unmanaged` | メタ情報が無い（`.claude/worktrees/` など外部が作ったもの） |
| `invalid-meta` | メタ情報が JSON として読めない、または `path` が一致しない |
| `orphan-meta` | `.meta/*.json` に対応する worktree が無い |

`git worktree list` が失敗したら、途中まで出力があっても exit 1（空や途中までの一覧で進まない。create・remove・audit も同じ）。`.meta` があるのに読み取り・検索の権限が無いときも、`orphan-meta` 0 件に見せず exit 1。

## remove の判定

対象は `--slug`（`_/worktrees/<slug>`）か `--path`（絶対パス・制御文字と `.`/`..` の成分なし・symlink でない・main ルートの配下）。`git worktree list --porcelain -z` の登録と完全一致しなければ拒否する。

- 拒否（exit 1・何も消さない）: 入力の不正、未登録、main worktree、bare、main ルートの外、`_`・`_/worktrees`・対象が symlink、`git worktree list` の失敗、`.meta` を検索できない（`_/worktrees/<slug>` の対象。`--dry-run` も同じ）。このほか、削除の後に登録が残っているか確かめられないときも exit 1（対象は消えていることがある。メタ情報は残す）。
- 保持（exit 4・何も消さない）: stderr に `保持: <理由>` を全件出す。理由は次の語彙。
  - カレントディレクトリが対象の中にある / lock されている / 実体が無い（移動や取り外しのこともある。中を検査できない）
  - `.git` の構成を検証できない（「信頼境界」の照合に外れた）・git のトップレベルが対象と一致しない・`git status` や submodule の検査に失敗した（検査不能）
  - 未コミットの変更（staged と gitlink の変更を含む）・未追跡ファイル・無視ファイル（件数だけ出し、ファイル名は出さない）
  - submodule のパスに中身がある、または空だと確かめられない
  - 進行中の操作がある（rebase・am・merge・cherry-pick・revert・bisect・notes のマージ。autostash は管理エントリだけが指す）
  - worktree 固有の ref（`refs/worktree`・`refs/bisect`・`refs/rewritten`）だけが指すものがある、または確かめられない（ブランチ・リモート・タグから辿れるコミットなら保持しない）
  - 入れ子の `.git` がある（追跡ファイルのあるディレクトリの `.git` は status に出ない）/ 読めないディレクトリがある（検査不能。git は途中まで消してから失敗する）
  - 初期化済みの submodule を含む / detached の HEAD がどのブランチ・リモート・タグからも辿れない
  - `git worktree remove`（force なし）が拒否した
- status は `--untracked-files=all --ignored=matching` を明示し、利用者の `status.showUntrackedFiles` に左右されない。stat の比較を緩める `core.trustctime`・`core.checkStat` は既定値で上書きし、大文字小文字を区別する場所では `core.ignorecase=true` を打ち消す。rename・copy は 1 件に数える。
- `git worktree prune` は呼ばない。`git worktree remove` は対象の管理領域を自分で消す。prune は全体に効き、実体が一時的に無い（移動・外付けディスクの取り外し）別の worktree の管理領域（staged の変更・`refs/worktree`・autostash の唯一の参照）まで消し、エントリが symlink ならリンク先の中身も消す。
- 対象の外で変わるのは、対象のメタ情報と、最後の 1 件を消したときに git が消す空の `<共通>/worktrees` だけ。別の worktree の管理領域・ref・config は書かない。
- メタ情報は、削除が確かめられた後に `_/worktrees/.meta/<slug>.json` が通常ファイルで `path` が対象と一致するときだけ消す。一致しなければ残して警告する（exit 0）。
- 消す条件を満たすのに削除が失敗したら exit 1。worktree は削除済みで、stdout には何も出さず、残ったパスと直し方を stderr に出す。原因を直してそのファイルを手で削除する（remove の再実行は未登録で拒否される。残ると同じ slug の create が拒否される）。
- ブランチは消さない。未 push は通知だけ（ブロックしない）。リモート追跡 ref が 1 本も無ければ `unknown`。

## remove の出力

- `--dry-run`（exit 0）: `would-remove=` `branch=` `unpushed=` `meta=`（無ければ `none`）。何も書かない。保持なら dry-run でも exit 4。
- 本削除（exit 0）: `removed=` `branch=` `unpushed=` `meta-removed=`（無ければ `none`）。

## 限界

- remove は確認と削除の間の変更（TOCTOU）を防げない。git が原子的な手段を持たず、直前の再検査は `git worktree remove` が未追跡と変更について行うが、無視ファイルは git が検査しない。
- 無視ファイルがあると必ず保持する。残すか消すかは利用者が手で決める。
- main ルートの外にある worktree は remove の対象外。
- `config.worktree` を持つ worktree（`git sparse-checkout` を使ったものなど）と、`.git/worktrees` が symlink のリポジトリの worktree は必ず保持する。
- メタ情報の `path` は main ルートの実体のパスで比較する。リポジトリを移動すると invalid-meta になる。
- purpose の文字数は UTF-8 のバイト数で近似する。
- bare リポジトリは対象外。
