# 後片付けの手順

audit の結果から remove までを、データを失わない順で進める手順。`references/audit.md` と `references/scripts.md` の契約に従い、この文書はそれを変えない。コマンドは SKILL.md の各フェンスを使い、ここには複製しない。

## 流れ

1. audit を実行する。PR を照会できる環境では `--no-gh` を付けない（ただし、対象リポジトリの規約が通信に明示の承認を求めていて未承認なら付ける。SKILL.md Step 2）。`--fetch` は利用者が求めたときだけ付ける。
2. 各行に「使用中の確かめ方」を適用し、使用中か判定できないものを保持へ回す。
3. 「分類ごとの扱い」で振り分ける。
4. safe の行を remove の dry-run に通す（読み取りだけなので確認は要らない）。
5. dry-run を通った一覧を示し、明示の承認を 1 回得る。
6. `MODE='run'` で 1 件ずつ実行する。
7. 結果を報告する。`unpushed` が 1 以上なら必ず伝え、ブランチは残ることも伝える。
8. audit をもう一度実行して確かめる。

「safe を自動で進める」とは、1 件ずつ判断を求めずに dry-run まで進めることだけを指す。削除は、この会話の中でユーザーの明示の返答を得るまで `MODE='run'` で実行しない。起動時の「確認なしで」等は返答にならない。返答を得られない環境（非対話実行）では実行せず、dry-run の結果を報告して止める。無人で削除する経路は無い。承認から実行までに時間が空いたら、run の直前に dry-run と使用中の確認をやり直す。

## 分類ごとの扱い

| class | 扱い |
|---|---|
| safe | 使用中の確認を通ったものだけを dry-run へ進め、まとめて承認を得る。dry-run が exit 4 なら保持し、理由を報告する |
| wip | 削除へ進めない。判断材料として、追跡ファイルの変更件数・未追跡と無視ファイルの有無だけを示す（下の「wip の件数の見方」のとおり audit の列を使い、ファイル名は出さない。diff の本文も転載しない）。選択肢を番号付きで示す: (1) 保持する、(2) 利用者がコミットか push をしてから棚卸しし直す、(3) 利用者が自分で片付ける。無視ファイルだけが残る worktree（node_modules 等）も remove は必ず保持する |
| open-pr | 保持する。PR 番号だけを示す |
| review | 保持する。理由になった列（locked・prunable・`dirty` の `?`・`hidden`・`merged` の `no`/`?`・`pr` の `?`・remote）と、stderr の `警告:` に出た理由（進行中の操作・固有の ref など）を示す。辿れない detached（remove が保持する）、PR を照会できない、ブランチ名の再利用などは利用者の確認事項として列挙する |

- 不明（`?`・null）は safe の根拠にしない。
- `hidden` が true の行は、assume-unchanged・skip-worktree のファイルの変更が status に出ないので review に留まる。sparse-checkout の worktree は除外したファイルに skip-worktree が付くため、変更が無くても常にこの扱いになる。消すかどうかは利用者が中身を確かめて決める（ビットを外す操作はエージェントが提案も実行もしない）。
- lock は外さない。prunable に対して全体の `git worktree prune` を勧めない（コミットや staged の変更の唯一の参照を失い得る。実体を戻せば元どおり使える）。
- エージェントは `--force`・`rm`・`git clean`・unlock・ブランチの強制削除を提案も実行もしない。

## wip の件数の見方

audit の出力だけを使う。`dirty` が追跡ファイルの変更件数（ステージ済みを含む）、`untracked`・`ignored` が未追跡・無視ファイルの有無。`?`（JSON は null）は不明であり、0 件や「なし」とは扱わない。

対象の中で `git status` や `git diff` を直接実行しない。audit と同じ照合（`references/scripts.md` の「信頼境界」）を通らず、対象に置かれた設定のコマンドが動き得る。詳しい差分が要るときは、利用者が自分で中身を確かめる。

## 使用中の worktree を消さない確かめ方

**いずれか 1 つでも当たる、または確かめられない（コマンドが無い・失敗した）ときは保持する（fail-closed）。**

- **lock**: `git worktree list --porcelain` の `locked` 行の理由に `(pid <N>)` があれば、`<N>` が `^[0-9]+$` に一致するときだけ `ps -p "<N>"` で生存を確かめる。生きていれば使用中。生きていなくても unlock はせず、事実を報告して利用者に委ねる。理由の文は表示せず、pid の有無と生死だけを伝える。
- **プロセスのカレントディレクトリ**: そのパスの配下を cwd にしているプロセスが無いことを 引数なしの `lsof -a -d cwd -Fn` の出力（`n` で始まる行）を、対象パスと一致する、または `<path>/` で始まるかで照合して確かめる（Linux は `/proc/*/cwd` も使える）。パスは SKILL.md Step 1 の許可形式を通したものだけを `TARGET='<path>'` と単一引用符で代入し、以降は `"${TARGET}"` で参照する。`lsof` が無い・失敗したときは不明として保持する。remove 自身が拒否するのは呼び出し元の cwd が対象の中にある場合だけで、他のプロセスは見ない。
- **implement-issue-tree の状態ファイル**（`_/issue-trees/*.json` がある場合）: パスが `items.<N>.worktree` 等に載っていれば保持する（`TARGET='<パス>'` と代入した上で、各状態ファイルを `jq -e --arg t "${TARGET}" 'any(.. | strings; . == $t)'` で解析して比較する。生文字列の grep はエスケープされた引用符・バックスラッシュ入りのパスを見逃すので使わない。終了コード 1（載っていない）以外、つまり 0（載っている）と解析失敗（2 等）は保持側に倒す）。状態ファイルが直近に更新されている（`updatedAt` か mtime）ときはランが走っている可能性があるので、`.claude/worktrees/` と `_/worktrees/` の detached の worktree を今回の対象から外す（ラン中の使い捨て worktree は状態ファイルに載る前に存在し得る）。読めないときは不明として保持する。
- **直近の活動**: `ageDays` が 0 なら使用中の可能性がある。利用者に確かめるまで保持する。
- **名前**: `wf_*`・`agent-*`・`<runId>-N` などの名前は、保持側に倒す根拠にだけ使う。削除の根拠にしない。

lock が無いことは、使われていないことを意味しない。中断した再実行用の worktree もラン中の使い捨て worktree も、lock を持たないことがある。確認と削除のあいだの変化（TOCTOU）は防げない（`references/scripts.md` の限界と同じ）。

## implement-issue-tree の残置との関係

implement-issue-tree は実装 worktree の絶対パスを状態ファイル `_/issue-trees/<親>.json` の `items.<N>.worktree` に記録する。failed・blocked・monitoring の worktree は意図して残してあり、再実行の Recover がこの記録と `git worktree list --porcelain` を突き合わせて、続きから進めるか（continue）破棄するか（discard）を決める。手で消すと Recover は残骸なしと判断し、中断前の作業を引き継がずに Plan から新規実行する。未コミットの変更は WIP の退避を経ずに失われる。

- 状態ファイルに載る worktree は、status を問わずこのスキルでは消さない。implement-issue-tree の再実行（Recover・ラン終了時のスイープ・closed 後始末）に任せる。
- 状態ファイルで merged なのに残っているもの（implement-issue-tree の削除が保持したもの）も、まずその再実行で回収させる。
- 使い捨ての review・PR 作成の worktree（detached）は remove が保持する。implement-issue-tree の手順に従い、中身を確かめてから利用者が手で片付ける。
- 詳細は、implement-issue-tree スキルが導入されていれば、その `references/recovery/worktree-sweep-recover.md` と `references/recovery/worktree-delete.md` を読む。内容はここに複製しない。導入されていないリポジトリでは状態ファイルが無く、この確認は当たらないだけで無害。

## `.claude/worktrees/` の既存の残骸

`agent-*`・`wf_*` など、エージェントの隔離 worktree やワークフローが作ったもの。メタ情報は無く（list は unmanaged、audit は `meta=no`・`location=.claude/worktrees`）、main ルートの配下なので remove の対象になる。`--slug` ではなく `--path "<絶対パス>"` で扱う。隔離 worktree の作成先を変えても、終了時の削除が発火せず worktree が残ることが実測されており、これが残骸がたまる理由である。

- 上の流れと同じ手順で、`location` が `.claude/worktrees` の行を対象にする。
- safe はまれ。squash マージでリモートのブランチが消えた行は `remote=no-remote` になる。PR を照会でき、PR の head が worktree の HEAD と一致すれば `merged=pr` で safe になり得る。照会できなければ review。
- 辿れない detached は remove が保持する。無視ファイルを持つ行は wip になる。
- 保持された残骸は、事実（パス・class・保持の理由・unpushed）を一覧で渡し、片付けるかどうかは利用者に委ねる。
- remove はブランチを消さない。残ったブランチは一覧に載せるだけで、このスキルでは消さない。

## 報告の形

- 消したもの: `removed=`・`unpushed`・`meta-removed`。
- 保持したもの: パス・class・保持の理由・利用者の確認事項。
- 不明だったもの: どの確認が成立しなかったか（「なし」と報告しない）。
- 秘密情報やファイル名の一覧は出さない。wip でも「wip の件数の見方」の件数と有無にとどめる。
