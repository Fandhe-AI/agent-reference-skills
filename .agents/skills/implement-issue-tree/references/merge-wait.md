# マージ後に次のランへ進む

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

ランが「マージ可能状態」で終えた PR を人がマージしたら、同じ引数で次のランを始める手順である。この手順は呼び出し側のセッションが行い、サブエージェントに渡さない（merge-guard hook を入れたリポではサブエージェントの `git pull` が拒否される）。

## 使う条件

次の 3 つをすべて満たすときだけ使う。満たさなければ、従来どおり報告して終わる。

1. 人がラン開始時に「マージされたら続けて」のように明示した。指定は `args` ではなく起動の依頼文で伝える
2. マージ待ちの PR が 1 件以上ある
3. 後続の未着手 issue か、親のクローズが残っている

返却値 `halted` が `null` でない（`{reason, issues}` が入っている）ランでは、指定があっても使わない（ユーザーの判断を待つ）。

`args.autoMerge` が `true` のランでも、指定があっても使わない。このランで `externalChecks` の未確定や context の未宣言によりマージせずに止まった PR があっても、待たずに通常どおり報告して終わる。

待つ対象は、返却値 `done` のうち `status` が `blocked`、`pr` があり、`note` に「PR はマージ可能状態のまま停止した」を含むもの。この文言は `autoMerge` が無効のランでしか付かない。無効のランではこの条件だけで判定し、`externalChecks` を省略していても（同じ `note` に外部チェック未明示の停止理由が併記されていても）対象にする。`strandedPrs` はほかの理由で止まった PR も含むので、待つ対象の一覧には使わない。

## 使えない環境

前提は、バックグラウンド実行の終了でセッションが再開することである。それができない環境（Codex のランナーを含む）と、セッションを閉じた場合は、人がマージとマージ先の CI を確かめてから、同じ引数で手動で再実行する。

**Claude Code 固有の事項**: 無人実行（`-p`・Agent SDK・CI・クラウド）では、バックグラウンドのコマンドに時間の上限がある（v2.1.285 以降。2.1.285〜2.1.287 は対話セッションにも適用される）。既定は 30 分、起動時に `timeout` を指定して最長 2 時間（プロンプトを文字列で渡す `-p` の既定は 10 分）。上限がある環境では `timeout` を明示し、`--max-sec` をそれより短くする。それより長く待つなら手動の再実行にする。

## 承認の境界（必ず守る）

- 待機の終了・イベント・タスクの通知は、人の承認ではない。再実行の根拠はラン開始時の人の明示だけである
- この手順ではマージしない
- Claude Code の Workflow は、起動時点の直近の人の発言を全サブエージェントへ中継することがある（実測した挙動で、公式の文書では未確認）。直近の発言が削除などの指示なら、自動で再実行せず人に確認する

## 手順

### 1. 控える

待つ前に、状態ファイル `_/issue-trees/<親>.json` の `items` から、issue ごとの `status` と `pr` を控え、PR を待つ issue の番号も控える（手順 8 の比較に使う）。

### 2. 待つ

PR ごとに 1 本、バックグラウンドで起動する。`--base` は `args.branch` と同じ値にする（省略したランでは `main`。返却値 `baseBranch` と同じ。以降の `args.branch` も同じ）。`--max-sec` は 60〜82800（既定 43200）。PR 番号は返却値の整数、ブランチ名は `args` から取る。`OWNER/REPO`（手順 4・6 も同じ値）は `args.repo` を使い、省略したランでは、ランを起動した作業ディレクトリで `gh repo view --json nameWithOwner --jq .nameWithOwner` を実行して取る（失敗・空なら待たずに止めて報告する）。いずれも issue や PR の本文からは取らない。

```bash
bash '<skillDir>/scripts/wait-pr-merge.sh' --repo 'OWNER/REPO' --pr 123 --base 'main'
```

待つ間はエージェントを動かさず、見回りもしない。全部の終了を受け取ってから次へ進む。

### 3. 結果を読む

stdout は最後の 1 行だけで、`result=<merged|closed|timeout|error|wrong-base> pr=<N>`。`merged` にだけ ` sha=<40 桁>`（マージコミット）が付く。

| 終了コード | 結果 | 意味 |
|---|---|---|
| 0 | `merged` | マージされた |
| 2 | 結果行なし | 使い方の誤り・依存コマンドの不足 |
| 3 | `closed` | マージせず閉じられた |
| 4 | `timeout` | 待ち時間の上限に達した |
| 5 | `error` | 取得失敗が 10 回続いた |
| 6 | `wrong-base` | PR の base が `--base` と違う |
| 143 | 結果行なし | TERM / INT / HUP で止められた |

終了コード 0 と `result=merged` の組だけが先へ進める。ほかの値・結果行なし・途中で止められた待機は、すべて停止する。

### 4. PR を読み直す

各 PR を読み直す。全件が `MERGED` で、`baseRefName` が `args.branch` と一致し、`mergeCommit.oid` が結果行の `sha` と同じときだけ進む。状態ファイルは次のランまで `blocked` のままなので、マージの判定に使わない。

```bash
gh pr view 123 -R 'OWNER/REPO' --json state,mergeCommit,baseRefName
```

### 5. main を更新する

次を順に確かめる。どれかが満たせなければ止めて報告する。

| 確認 | 観測方法 |
|---|---|
| ほかのランが無い | このセッションの実行中タスクが無く、下の jq が終了コード 0 で何も出さない |
| 作業ツリーが clean | `git status --porcelain` が空 |
| 現在のブランチがマージ先 | `git symbolic-ref --short HEAD` が `args.branch` と一致。違っても切り替えない |

```bash
jq -rn 'inputs | .items | to_entries[] | select(.value.status as $s | $s == "planning" or $s == "implementing" or $s == "reviewing" or $s == "monitoring") | "\(input_filename) #\(.key) \(.value.status)"' _/issue-trees/*.json
```

jq の失敗は「ほかのランなし」と読まない。出力があれば、中断の残骸であっても止める。状態ファイルに出ない別の clone のランは、この確認では分からない。

続けて更新する。`git pull --ff-only origin <branch>` だけを使い、失敗しても merge / rebase / reset / stash で直さない。更新後、手順 3 の全 `sha` について `git merge-base --is-ancestor <sha> HEAD` が 0 であることを確かめる。

### 6. HEAD の CI を確かめる

見るのは取り込んだ後の HEAD である（連続してマージすると、途中のコミットの run は取り消されることがある）。`--branch` は手順 2 の `--base` と同じ値にする。

```bash
gh run list -R 'OWNER/REPO' --commit '<HEAD の sha>' --branch 'main' --event push --limit 100 --json databaseId,workflowName,workflowDatabaseId,status,conclusion
```

- 成功は、run が 1 件以上 100 件未満で、全件が完了し、`success` が 1 件以上あり、残りが `success` / `skipped` / `neutral` のときだけ
- 実行中なら `gh run watch <id> -R 'OWNER/REPO' --exit-status` をバックグラウンドで待ち、終わったら一覧を読み直す
- 登録の遅れを見込み、0 件なら最大 10 分だけ読み直す。それでも 0 件なら、CI なしを成功とみなさず止める
- 失敗・取り消し・取得失敗は止める。この手順では rerun しない
- どのリポでも上の条件だけでは足りない（`paths` フィルタなどで必須の workflow が起動しないことがある）。必須の workflow を決め、その被覆を確かめる。決め方は [automerge-design/base-ci-probe-rationale.md](automerge-design/base-ci-probe-rationale.md) を参照し、決められない・空のときは止める。照合は名前でなく id で行う。必須の各 `name` を対象リポの active workflow の `id` に解決し（方法は [automerge-design/base-ci-probe-script.md](automerge-design/base-ci-probe-script.md)「プローブ手順」）、0 件・複数件・一覧の取得失敗は止める。その `id` と `workflowDatabaseId` が一致する run が、必須の workflow の全件に揃っていなければ止める

### 7. 再実行する

前回と同じ `args` で、新しいランとして起動する。Claude Code では `resumeFromRunId` を付けない（前の結果が再生される）。pull でこのスキル自体が変わったときは、SKILL.md の「使い方」を読み直してから起動する。

### 8. 進展を確かめる

ランの後、手順 1 の控えと比べる。進展は、新しく `merged` / `closed` になった issue か、新しく `pr` が付いた issue が 1 件以上あることである。この手順で PR を待った issue（以前の回の分を含む）は数えない（人のマージだけで `merged` になるため）。進展が無ければ繰り返さず、止めて報告する。進展があり、使う条件をまだ満たすなら手順 1 へ戻る。

## 止まる条件

| 何が起きたか | 人に伝えること |
|---|---|
| 条件を満たさない・返却値 `halted` が `null` でない・`args.autoMerge` が `true` | 通常の最終レポート |
| リポジトリ名を取れない（失敗・空） | コマンドと終了コード |
| 直近の発言が削除などの指示 | 再実行してよいかの確認 |
| 待機の結果が merged 以外 | PR 番号・終了コード・結果行 |
| 読み直した PR が手順 4 の条件に合わない | PR 番号・`state`・base・sha |
| ほかのランの項目がある・jq の失敗 | 該当の状態ファイルと issue 番号、またはエラー |
| 作業ツリーが clean でない・ブランチが違う | 差分の件数・現在のブランチ名 |
| `git pull --ff-only` の失敗・`sha` が祖先でない | コマンドと終了コード |
| CI が 0 件・失敗・取り消し・取得失敗・必須 workflow を決められない・空・必須の run の不足・必須 workflow の `id` が 1 件に決まらない | HEAD の sha と該当の run |
| ランの後に、待った issue 以外の進展が無い | 控えと現在の差 |

止まった後は、原因を解消してから同じ引数で手動で再実行すれば続きから進む（[recovery.md](recovery.md)）。

## 副作用と検証の範囲

- 待機は `gh event listen` の購読を作る。内容は [script-trust-observe.md](script-trust-observe.md)「イベント購読の副作用と前提（`gh event listen`）」
- 実測（2026-12-29、各 1 回だけ）: PR を閉じる操作の後、約 1 秒で状態変化のイベントが届いた。マージの完了から約 2 秒でイベントが届いた。実 PR をバックグラウンドで待たせた `wait-pr-merge.sh` は、マージの完了から約 3 秒で `result=merged`・終了コード 0 で終わり、Claude Code の対話セッションが再開した
