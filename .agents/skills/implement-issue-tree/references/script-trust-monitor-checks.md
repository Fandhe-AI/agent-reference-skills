本書は [script-trust-model.md](script-trust-model.md)（索引）から分けた。文中の「上の」「末尾の」「次々節」などの位置を示す語と節名は分割前の 1 ファイルでの位置関係を指す。節の所在は索引で引く。

## base 側の失敗のゲート（`observe-pr.sh --mode failed-checks` / `--mode base-checks`）

monitor が needs-fix で失敗したチェックを申告したときだけ、fix の直前に専用の転記エージェント（`merge:failed-checks:#N`）が固定コマンドを実行し、ホストが封筒の nonce・入力のハッシュ（他のモードと同じ 9 行）・sha256 を照合して `classifyFailedChecks` で分類する。止める根拠は、PR の HEAD で不合格のチェックが base の最新コミットでも不合格（結論 3）であることだけで、同じ名前の PR が複数あることではない（判定と控えは `automerge-design/rescue-and-stranded.md` の「base 側の失敗のゲート」）。控えている名前の解除の再観測とラン開始時の確認は別の転記エージェント（`base-red:recheck:#N`・`--mode base-checks --all-names`）が行い、`classifyBaseChecks` で分類する。

- **観測（failed-checks）**: `gh pr view` で HEAD を固定し、check-run（`--paginate`）と commit status（`--paginate`）を `checks --until settled` と同じ関数（`fetch_latest_checks`）で読み、同じ分類の定義（`CHECKS_CLASSIFY_DEFS`）で不合格のものの名前を集める。取得・解析の失敗は `err:1`（「不合格 0 件」に畳まない）。`--wait` は取らない。`--base` が必須で、`names` が空でなければ base の最新コミットのチェックを GraphQL 1 クエリ（ページング。50 ページまで。ページをまたいだ oid の変化は取得失敗）で読み、名前ごとの結論を `baseVerdict` に出す。base の取得失敗はスクリプトの失敗（`err`）にせず `baseErr:1`・`baseSha:""`・全部 0 の `baseVerdict` で返す（PR 側の名前は使えるため）
- **観測（base-checks）**: `--base` と `--all-names` を取り、名前は引数で受け取らない（`--all-names` なし・`--check`・他のモードでの `--all-names` は exit 2）。base の最新コミットのチェックを全ページ読み（50 ページまで。ページをまたいだ oid の変化は取得失敗）、ある名前すべての結論を返す。入力のハッシュには固定の 1 行 `all-names` を足し、ホストが同じ定義で再計算して照合する。取得失敗と、重複なしの名前の総数（許可外の名前を含む）が 1000 を超える base は `err:1`（names・verdict は空。切り詰めて返さない）で、ホストはゲートの再観測を飛ばす（控えは変えない）
- **payload（failed-checks）**: `headSha`・`failed`（不合格の件数）・`unsafe`（`names` に入らなかった件数）・`names`・`baseErr`・`baseSha`・`baseVerdict`。「外部由来の文字列を含めない」の例外は `names` で、チェック名を安全な文字集合（先頭が英数字・英数字と空白 `. _ : / ( ) + , = @ # [ ] -`・100 文字以内）に合うものだけ・重複なしの昇順・20 件までに絞る。ホストも同じ形（`FAILED_CHECK_NAME_RE`）と件数の整合（`names` + `unsafe` ≦ `failed`・重複なし）、結論の長さと語彙（0〜3 の整数・`names` と同じ長さ）、`baseErr`・`baseSha`・結論の整合（`baseErr:1` なら `baseSha` が空で結論は全部 0。`names` が空なら `baseSha` も空）を確かめ直す
- **payload（base-checks）**: `baseSha`（40 桁の小文字 16 進）・`names`（base にある名前のうち failed-checks の `names` と同じ安全な形のもの。重複なし・昇順・1000 件まで）・`verdict`（`names` と同じ長さ・同じ順の 1〜3。ある名前だけを載せるので 0 は無い）・`unsafe`（形に合わず載せなかった名前の件数）。`names` は「外部由来の文字列を含めない」のもう 1 つの例外で、base 由来のデータである。ホストは件数・重複・`FAILED_CHECK_NAME_RE`・結論の長さと語彙（0 を拒否）を確かめ直し、通らなければ封筒ごと捨てる（`skip`。控えは変えない）
- **名前の使い道**: エージェントへのプロンプトにチェック名は入らない（再観測の固定コマンドは `--all-names` だけで名前を渡さない）。base-checks の payload の名前は、ホストが自分の名前（控え・前のランの記録）を回して結論を引く鍵（`Map`）にだけ使い、payload の名前を回してログ・プロンプト・状態ファイル・返却値へ出すことはしない。マージ判定（merge-exec・merge-gate）にも渡さない。failed-checks の名前は止める理由（状態ファイルの note・返却値の `checks`・ログ）には載せるが、ルート issue へのコメント（`notifyBlocked`）には載せない（番号と固定の分類だけ）
- **観測失敗は止めない**: fix-overlap と同じ向き。このゲートは空回りを省くためのもので、止めないときの最悪は従来の挙動（fix の上限で有界）にとどまる。base の取得失敗・再観測の失敗は控えを変えない
- **保証しないこと**:
  - base の最新コミットのチェックが無い（push で CI が起動しないリポジトリ・`paths` フィルタ）と証拠を得られず、止めない（許容した限界）
  - base の最新コミットで落ちているが PR の失敗の原因とは別の理由（同名の別ジョブ等）の場合も止める（止める向きにだけ働く。`args.baseRedGate` は既定 false の opt-in）
  - 文字集合に合わない名前（日本語など）・21 件目以降の名前は数えない（`unsafe`。その分は従来の挙動に倒れる）
  - base の結論では、check-run の `cancelled`・`stale`・`startup_failure`・`action_required` を不合格に、`skipped`（と `neutral`）を合格に数える（`checks --until settled` と同じ分類）。base で取り消し・未承認のまま終わったチェックも証拠になり、skipped で終わったチェックは控えを解く
  - 重複なしの名前が 1000 件を超える base は取得失敗にし、控えを解かない（現実の CI の名前の数より十分大きい安全弁）。Claude Code の経路では payload をモデルが転記して返すので、名前が多い base ほど転記の不一致で封筒が照合に落ち得る。上限超過も転記の不一致も控えを変えない側（解かない側）に倒れ、理由をログと終了時の案内に出す
  - monitor が申告しない（`failedChecks` も `baseFailureSuspected` も返さない）ラウンドは観測しない
  - 集約チェック（`args.aggregateChecks`）の除外は名前だけで、path・blob sha・tree の照合は行わない（それらは G0 の役割。除外は止める対象を減らす向きにしか働かない）
  - 封筒を偽造する悪意あるエージェント（偽の名前・偽の結論は、結論 3 の偽造で止める向き、結論 1 の偽造で控えを解く向きに働き得る。解除はマージ判定には渡らず、止まるのは fix の起動と新規着手だけ）


## 第 8 弾: monitor の CI 完了待ち（`observe-pr.sh --mode checks --until settled`）

### 位置づけ: 第 2 弾の観測の延長で、安全判定には使わない

monitor の CI 完了待ち（旧 `gh pr checks --watch`）を、第 2 弾の `observe-pr.sh` の `checks` モードに `--until settled` を足して置き換えた（Issue #603 第 8 弾）。**判定は助言的**で、位置づけは第 2 弾の節と同じである: monitor の出力（`ready` / `timeout` / `needs-fix` と件数）はマージ・クローズ・push・削除の可否に使われない（マージ可否は merge-exec が `merge-gate.sh` で再取得して判定する）。ホストが封筒を照合して採用するのは引き続きチェック総数だけ（手順 2 と 3e の `--until` を持たない checks の封筒）で、**`--until settled` の封筒は採用しない**。その封筒は `inputSha256` に `until` を含むため、転記されても `applyChecksObservation` が入力束縛の不一致（`input`）で採用せず、`checksTotal` を省略した fail-closed 経路に落ちる（テストが固定する）。

### 何をスクリプトにしたか

- check-run と commit status を、`lib/observe-snapshot-lib.sh` の GraphQL 1 回（rollup の `contexts`。100 件を超えるときだけ追いページ）で全件読み、REST 形へ写してから `lib/observe-checks-lib.sh` の純関数 `checks_classify` で「合格 / 未完了 / 不合格」に分類する。payload は既存の `checkRuns` / `statuses` / `total` に `passed` / `pending` / `failed` の 3 つの整数を足したもの（`--until` を付けた checks だけ。通常の checks の payload の形は変えない）。
- 分類は `merge-gate.sh` と同じ側に倒す。check-run は `(.conclusion // .status)` が `success` / `neutral` / `skipped` なら合格、`queued` / `in_progress` / `waiting` / `pending` / `requested` なら未完了、**それ以外はすべて不合格**（`failure` / `cancelled` / `timed_out` / `action_required` / `stale` / `startup_failure` と未知の語彙）。commit status は `success` が合格、`pending` が未完了、それ以外は不合格。combined status の最上位の `state` は使わない（status が 0 件でも `pending` を返すため）。形の違う入力は件数を出さず取得失敗にする（0 件に畳まない）。
- **重複排除と射影。** REST の `/commits/<sha>/check-runs` は古い check suite の `cancelled` を新しい `success` と並べて返す（実測: ある PR の head で REST 12 件・一意 7 件）。`gh pr checks`（`merge-gate.sh` が使う）は最新だけを見るので、揃えないと failed が誤って増え fix 予算を空費する。分類の前に、同じ `(app.id, name)` の check-run は `id` 最大の 1 件、同じ `context` の commit status も `id` 最大の 1 件に畳む（`checks_latest`。`id`〔数値〕か名前を持たない要素、`app.id` が数値でない〔null・欠落〕check-run は発行元を確かめられないので畳まずそのまま数える）。GraphQL の rollup 由来の commit status は `id` が null なので、同じ `context` は `createdAt`〔ISO 8601 の文字列比較〕が最大の 1 件に畳む（`createdAt` が無い・空・文字列でない要素と同時刻の要素は先後が決まらないので畳まず数える）。名前の形の検査（`CHECKS_SAFE_NAME_RE`）は両端を `\A` / `\z` で固定する（jq の `$` は末尾の改行の前でも一致する）。件数・総数・payload の `checkRuns` / `statuses` も畳んだ後の数。`status` が未完了語彙の check-run は `conclusion` を持っていても未完了に数える。取得時に分類へ必要な `id` / `name` / `status` / `conclusion` / `app.id`（status は `id` / `context` / `state`）だけに射影し、JSON は `jq --argjson`（1 引数）ではなく標準入力で渡す（Linux の 1 引数 128 KiB 上限で、巨大な `output.text` を含む応答が E2BIG になるのを防ぐ）。
- **met は「未完了が 0 件」**。不合格があっても未完了が 0 なら met で、全チェックの完了を待つ（失敗を見つけても早く返さない）。総数 0 件も未完了 0 なので met（`total: 0`）で、0 件で待ち続けない。0 件の扱い（コンフリクト再判定 #479・3e の有界待機）は monitor の手順 3e が決める。

### 待ち時間の総上限（およそ 45 分）

待ち時間の総上限はおよそ 45 分である（旧 `gh pr checks --watch` は Bash の timeout 10 分 × 再実行 4 回 = およそ 40 分）。1 回の起動は**壁時計 540 秒 + 数秒以内**（第 2 弾の仕組み: gh 1 回ごとに 25 秒の制限・グループごと kill・残りが 1 観測分に満たなければ始めない）にし、`--attempt` を 1 から増やして再実行させる。待ちは check suite の完了イベントで切り上げる。ポーリング時の既定は**25 秒間隔・1 起動 最大 22 観測**で、起動は**最大 5 回**。Bash ツールの既定タイムアウト 120 秒には収まらないため、毎回 Bash の timeout に 600000 を指定して前景で実行する:

- **イベント経路**: `lib/observe-event-lib.sh` の `gh event listen` に接続してから最初の観測をし、未完了ならイベントか 120 秒の経過まで待って観測し直す。起床後の観測がまだ未完了なら、次の 1 回だけ 25 秒で観測し直す。取得失敗の後はイベントで起こさず 25 秒眠る。イベントは起床の合図だけで、判定は観測したスナップショットで行う。
- 起床した観測は 22 回に数えない。起床も 22 回までで、超えたら listen を止めて 25 秒間隔へ戻す（1 起動 最大 44 観測）。commit status だけの CI はイベントが無いので、気づくのが最大 120 秒遅れる。
- **ポーリング**: `--repo` が無い（`args.repo` 未指定のラン）・github.com 以外・古い gh・403・未接続・`listen` の途中終了のときは 25 秒間隔で、結果はイベント経路と同じ。
- 1 起動の観測回数は、gh の所要しだいで壁時計 540 秒が先に効き、減る。gh は 1 観測あたり通常 GraphQL 1 回（追いページを除く）。
- 1 起動の中で取得失敗が 4 回続くと、壁時計を使い切らずに `error` で返す（成功すると数え直す。`--until settled` だけ）。
- 合計の上限は 540 秒 × 5 回 = 45 分。gh が遅く 1 起動が早く切られるときは待ち時間が短くなる側にずれ、`exhausted` が早く出て `timeout`（次ラウンドの再監視）になる。
- **回数の上限はスクリプトが強制する**: `--attempt` は 1 以上 5 以下で、範囲外は exit 2（封筒なし）。既定値は `observe-pr.sh` の `env_int "${OBSERVE_PR_MAX_ATTEMPTS:-}" 5 5 1`（環境変数では引き上げられない）で、ホストの定数 `OBSERVE_CHECKS_SETTLE_MAX_ATTEMPTS`（プロンプトの「最大 5 回」）と一致することをテストが固定する。プロンプトは回数を書くだけで、書き換えても通らない。
- **既知の限界（第 2 弾と同じ）**: `--attempt` を進めずに同じコマンドを繰り返すこと、`--attempt 1` から何度でも始め直すことはスクリプトからは止められない（プロンプトの指示だけで強制される）。flaky の rerun（手順 3c の 1 回だけ）の後は `--attempt 1` から再監視する。
- 通常の `checks --wait`（手順 3e の「総数が 1 件以上になるまで」）の上限は従来どおり 7 回（およそ 10 分）で変えていない。
- `args.coveredChecks` の宣言があるランでは、手順 3 のコマンドに `--covered '<宣言>'` を足し、成立した gate が代表する check-run（`needs` の外で gate が結果を読む local LLM レビュー等）を合格・未完了・不合格のどれにも数えない。gate が未完了・失敗なら除かない。除外は重複を畳む前のスナップショット全件に当てる。依存ファイルの oid は照合しない（PR が依存ファイルを変えていても除く）。除外は助言的な観測の中だけで、`autoMerge: true` のランのマージ可否は `merge-gate.sh` の G0（`.github` と `pinPaths` の oid の照合を含む）と checks 段が自分で判定し直す。既定のランは merge-gate を通らないため、PR が依存ファイルを変えた場合も monitor の除外のままマージ可能状態で止まり得る（人がマージする前に確かめる。`args-reference/covered-checks.md` の `coveredChecks` 節）。手順 2・3e の `checks`（`applyChecksObservation` が照合する封筒）には渡さない。

### 手順 3 で変えた点（`--watch` 時代との差）

- **観測状態の 3 状態（整合 / 確定 0 件 / 不整合）の判定入力は REST の 1 本**。不整合は「手順 2 の確定値が 1 件以上なのに手順 3 が met で total 0」と「手順 3 が取得不能（error・非 0 終了・JSON なし・`headSha` が空のまま exhausted）」。再取得（30 秒間隔・最大 3 回）と終端（`blocked` / `quality`。`ready` にも `timeout` にも 3e にも倒さない）がある。手順 2 が取得失敗で手順 3 も取得不能なら、状態 3 の再取得 → `blocked` / `quality`（fail-closed）。
- `exhausted`（`headSha` あり = 未完了が残ったまま待機上限）の扱いは状態 1 の「exhausted の規則」が唯一の定義で、`failed` が 1 件以上なら手順 3c の `needs-fix` を優先し、0 件のときだけ `timeout` にする（手順 b と 3e はこの規則を参照するだけで、3e → 手順 3 の往復後の `exhausted` も同じ）。
- 手順 3c の失敗原因の調査（`gh run view --log-failed`）は monitor の判断として残す。スクリプトは件数だけを返し、チェック名・ログは封筒に入れない（外部由来の文字列を入れない方針は第 2 弾と同じ）。

### この弾の検証範囲

テストが固定している事実: `checks_classify` の表・偽 `gh` を差し替えたスクリプト全体・ホストの封筒照合・プロンプトの配線、変異（危険側 19 件）。**実 GitHub の PR に対する実ランでは未検証**（`gh api --paginate` の `/commits/<sha>/status` が 100 件超の status を複数ページで返すときの合算、実際の check-run の `conclusion` 語彙、45 分規模の実待機と 1 起動 540 秒の待機、`gh event listen` のイベントでの起床を含む）。
