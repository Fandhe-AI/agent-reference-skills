# opt-in 記録・外部チェック・状態ファイルのハッシュ取得の観測のテスト

本書は [testing.md](../testing.md)（索引）から分けた主題別ファイル。opt-in テスト記録ゲート・外部チェック観測と対象外ラベル・`state.sh verify` の観測のテストと、偽 gh の `gh event listen`・イベント待ちのライブラリと `observe-pr.sh` のイベント待ちのテストを置く。他のファイルの節を指すときはファイル名と節名で書く。

## opt-in テスト記録ゲートの観測（Issue #603）

- `dev/implement-issue-tree/tests/optin-record-unit.test.mjs`（`scripts/lib/optin-record-lib.sh` の表: 宣言コマンドの許可形・本文の正規化・マーカー行の固定文字列一致〔pass は行全体・fail と not-run は部分一致で、U+3000・NBSP・U+2028 が付いた行も数える〕・pass と pass 以外の件数・パイプの途中の失敗は偽の tr / sed / grep で `return 1`。bash ごと）・`dev/implement-issue-tree/tests/observe-pr-optin-record.test.mjs`（偽 gh で実スクリプトを bash 3.2 / 5 の両方で実行: 件数・`gh pr view` が 1 回・`-R` 束縛・取得失敗と応答の形の違いは `err:1`・`body` が null は 0 件・引数の誤りは exit 2 で gh を呼ばない・`inputSha256` が個数と順序を束縛・全角空白付きの fail 行・本文の文字列が標準出力と標準エラーに出ないこと・偽の tr の失敗は `err:1`）・`dev/implement-issue-tree/tests/optin-record-gate.test.mjs`（ホスト: 封筒の nonce・sha256・入力の不一致と payload の形の拒否、観測失敗の haiku → sonnet の 1 回取り直しと全件不合格、プロンプトが固定コマンドの実行と転記だけであること・本文を取得せず測り直さない権限境界の文が入っていること・Unicode の空白付きの pass 以外の行でゲートが不合格になること）。マーカー行の書式（writer = `optinRecordMarkerLine`・`optinRecordRewriteLines`、reader = lib）の往復は `optin-tests-gate.test.mjs` の群 F が本物の lib で検査する。
- 変異テスト: `node dev/implement-issue-tree/tests/tools/mutate.mjs --run OR1-optin-count-substring …`（`OR1`〜`OR14`）。

## 外部チェック観測と対象外ラベルの取得（`repo-scan.sh`・計画 C の P4）

- `dev/implement-issue-tree/tests/repo-scan-unit.test.mjs`（lib の表。形式検査・整列・収集・入力の束縛・payload の正規形を 1 回の bash 起動で）・`dev/implement-issue-tree/tests/repo-scan.test.mjs` と `dev/implement-issue-tree/tests/repo-scan-alt-bash.test.mjs`（偽 gh `dev/implement-issue-tree/tests/lib/gh-repo-scan-stub.mjs` で実スクリプトを bash ごとに並列実行。本体は `dev/implement-issue-tree/tests/lib/repo-scan-suite.mjs`）・`dev/implement-issue-tree/tests/repo-scan-host.test.mjs`（ホストの封筒照合の表・プロンプトの配線・返却スキーマ・実スクリプトの標準出力をホストの照合に通す結合）。
  - 偽 gh は `--jq` を応答の JSON に単体の jq で適用する（スクリプトが渡す jq フィルタそのものが実行される）。呼び出しは `calls.log` に残り、GET だけであること・`-f` を使わないこと・ラベルがパーセントエンコードされることを検査する。
  - 旧コマンド（切り出し前の origin/main がプロンプトへ埋め込んでいた文字列）は `dev/implement-issue-tree/tests/fixtures/repo-scan-old-external-checks-main.txt` と `repo-scan-old-skip-labels-main.txt` に凍結し、同じ偽 gh の応答で実行した結果と新スクリプトの結果を突き合わせる（apps・番号・存在確認・失敗が一致）。差が出る入力は『意図した差』として別テストで固定する（app が null の check-run を新版は落とす・check-runs の取得失敗の HTTP エラー本文を新版は apps に混ぜない）。
  - ロケール: `LC_ALL` を `C` / `en_US.UTF-8` / `ja_JP.UTF-8` に変えても出力が同じこと（並び・番号の数値順・全角文字の absent）。
  - 取り違え: ラベルの並びが違う入力で作られた封筒はホストの入力の束縛で拒否され、そのラベルの結果として採られない（`repo-scan-host`）。
  - リポジトリの束縛（Issue #808）: `--repo` の省略は exit 2。`args.repo` が無いランでは起動行の `--repo` と期待する `inputSha256` がツリー取得の封筒の `repo` になり、`args.repo` の束縛先（base 取り込み・通知コメントなど）には入らない。封筒の `repo` が形式不正なら repo-scan.sh を起動しない（`repo-scan-host`）。`fetch-tree.sh` は `--repo` を省くとルートの `repository_url` から `repo` を出し、形が違えば exit 5（`fetch-tree`）。
  - check-runs のページ送り（Issue #809）: 偽 gh は `page=N` で N ページ目を切り出し、`<sha>@N` でページ単位の失敗を注入できる。150 件目にだけある外部 App が apps に入る・ちょうど 100 件なら 2 ページ目まで読む・ページの取得失敗と件数行の形の違いは `errs`・上限 10 ページまで埋まっていれば `errs` に数えて 11 ページ目を読まない・3 PR すべて上限でも gh は 31 回で封筒は上限内（`repo-scan`）。
  - 交わり（Issue #807）: 5,000 件の open issue を持つラベルでも、`--numbers` と交わらない番号は出力に入らず封筒は上限内。交わりが上限を超えれば exit 7。`--numbers` の形（昇順・重複なし・上限 100,000 バイト）の誤りは exit 2。番号の形の違う行があれば交わりの外でもそのラベルは failed。ホストは open ノードだけを昇順で渡し、集合を束縛しない封筒を拒否する（`repo-scan`・`repo-scan-unit`・`skip-labels`・`repo-scan-host` の実スクリプト結合）。
  - API 上限の申告（Issue #1021）: 失敗があるときだけ `rate_limit` を 1 回引き（偽 gh は `rate_limit` の応答を登録できる）、残りが 0 なら `rateLimited:1`・`resetAt`・`waitSeconds`、取得失敗・形の崩れは 0 へ倒れる。ホストの待ちと停止は `skip-labels-rate-limit`（`fetchSkipLabelSets` を注入した `sleep` で流す）・`skip-labels`（停止時にノードごとのエージェントが 0 回）。
- 既存テストの stub が `plan:skip-labels` に平らな `{ entries: [{ i, x, numbers }] }` を返す場合は、`dev/implement-issue-tree/tests/lib/stub-run.mjs` が封筒に包む（`wrapSkipLabelsReply`。x = 1 は absent、entries に無い添字は failed）。`detect:external-checks` の既定の応答は `externalChecksReply(prompt)`。
- 変異テスト: `node dev/implement-issue-tree/tests/tools/mutate.mjs --run RS1-script-null-app-kept …`（`RS1`〜`RS35`・`FT-repo-from-cwd-blank`）。

## 状態ファイルのハッシュ取得 `state.sh verify`（Issue #603 計画 C の P5）

- `dev/implement-issue-tree/tests/state-verify-script.test.mjs`（`scripts/lib/state-verify-lib.sh` と `state.sh verify` を実 jq で実行。bash 3.2 と 5 の両方）: 封筒（正規形・sha256・nonce・`inputSha256` がファイルとページを束縛）・100 件ごとのページ送り（250 件 = 3 ページ・ちょうど 100 件 = 1 ページ・0 件 = 1 ページ）・`nofile` と `error` の区別（壊れた JSON・空・配列・`items` の型違い〔`false` を含む〕・非負整数の number でない高水位〔`false`・`"4096"`・`-1`・`1.5`、Bytes と Version の両方〕・16 桁以上のキー〔要求したページに無くても〕・シンボリックリンク〔リンク先が正しいファイルでも・リンク切れでも〕・ディレクトリ・権限なし。無い・null の `items` と高水位は従来どおり ok）・外部由来の文字列を出さない・引数の誤りは exit 2・ロケール（C / UTF-8 / 未設定）で同じ封筒・sha256 のツールが無ければ exit 3・**何も書かないこと**（バイト・mtime・inode・ディレクトリの内容・`TMPDIR` が不変、無いファイルのとき `_/issue-trees` を作らない、書き込み不可でも成功、ライブラリのコード行に書き込みの綴りが無い、verify の分岐が `trap`・一時ファイル・`st_rewrite` より前にある）。差分テストは、P5 より前のインラインのコマンド（`OLD_COMMAND`）を同じ入力に流し、キーのダイジェスト・件数・高水位・項目ごとのハッシュの一致（サンプル・DEL と日本語・入れ子・数字以外のキー・先頭ゼロ・`items` なし / null・257 件）と、`error` になる入力を 2 種類に分けて確かめる: 従来が使えない・誤った値を返した入力（壊れた JSON・`items` が配列・複数の値・改行を含むキー・非整数の高水位）と、従来は値を返したが受理しない入力（16 桁以上のキー・`items` や高水位の `false`。停止側に厳しくした分）。5000 件の最終ページの時間も測る。
- `dev/implement-issue-tree/tests/state-verify-host.test.mjs`（ホスト。stub agent が `dev/implement-issue-tree/tests/lib/signed-output.mjs` の `stateVerifyReply` で、従来の平らな照合入力を node:crypto で独立に封筒へ変換して返す）: 250 件の 3 ページ（label・`--page`・nonce がページごと）・転記ミスは sonnet で取り直す・別の呼び出しの nonce の流用は停止・別のページ / 別のファイルの封筒を受理しない・`error` は sonnet へ回さず停止し `nofile` に倒さない（読込側が新規作成を申告していても）・ページ間の食い違い・重複キー・不正なキーは null・ページ上限 50（超える封筒は受理して sonnet へ回さず、2 ページ目を取らずに専用の文で停止する。再実行・退避を勧めない。偽の封筒〔pages 51〕で `loadState` を通しで確かめる）・返却スキーマに自由形式の object が無い。既存の `state:load-verify` のスタブは `dev/implement-issue-tree/tests/lib/stub-run.mjs` が封筒に包む（`stateVerifyReply`。ほかの自前のハンドラは各テストが包む）。`dev/implement-issue-tree/tests/state-load-verify.test.mjs` は `verifyLoadedItems` の表と `loadState` の振る舞いを意味を変えずに維持する。
- 変異テスト: `node dev/implement-issue-tree/tests/tools/mutate.mjs --run SV1-verify-error-as-nofile …`（`SV1`〜`SV23`。ホストの nonce・入力の束縛・error の扱い・ページの一致・上限〔上限超過で止める・無効扱いにしない〕、スクリプトのページ位置・キーの選別・改行を含むキーの拒否・書き込みの混入・書き込みモードの引数・`items` と高水位〔Bytes・Version〕の型・シンボリックリンク・全キーでの桁数検査・ページの値を 1 回の jq でまとめて取る経路〔項目そのものが文字列なら 1 件ずつ取り直す・行の欠け / 余り・jq の失敗を畳まない〕）。
- 終了時の照合の予備（PR #810 の codex 指摘）: `dev/implement-issue-tree/tests/agent-call-budget.test.mjs` が `terminalVerifyReserve` の表（100 件以下 0・101 件 2・3,000 件 58・5,000 件以上 98）、`agentBudgetHold` が最初の着手にも課すこと、状態 3,000 件のラン（照合 30 ページ × 2 回・しきい値 N で着手し N − 1 で着手しない）、大きなツリーの既存の予算テストの必要量に予備が入ることを固定する。`dev/implement-issue-tree/tests/fetch-tree-pages-host.test.mjs` はページ読みの事前検査、`dev/implement-issue-tree/tests/closed-skip-cleanup.test.mjs` は後始末のゲートの配線。変異 `TV1`〜`TV10`。
- 最初の着手の予算再判定（Issue #1027）: `dev/implement-issue-tree/tests/agent-call-budget.test.mjs` が `agentBudgetHold` の `credit`（remaining への加算・0 と未指定が同一・境界）、`dev/implement-issue-tree/tests/api-rate-limit.test.mjs` が結合として、事前検査がちょうど通る limit（状態 1,001 件で終了時の照合の予備を積み、下限 81 以上にする）で、待機なしなら最初の候補に着手する（対照・前進保証）、待機あり（待機後の再測定 1 回）なら着手せず保留時の観測値（used・required・needed）が残り失敗に数えない、limit を 1 回分増やせば着手することを固定する。変異 `RL5`〜`RL8`。

## 偽 gh の `gh event listen`（Issue #1424）

`dev/implement-issue-tree/tests/lib/gh-observe-stub.mjs` の偽 gh は、`gh event listen` を実 API と購読なしで再現する（テストは `dev/implement-issue-tree/tests/gh-event-stub.test.mjs`。shebang の `/bin/sh` と dash）。起動した PID は `eventPids()`（`{ live: true }` は生きているものだけ）で読む。起動回数は `eventPids().length`。

受ける引数は `--resource`・`--event`・`--follow`・`--timeout`（`N` か `Ns`。`N` は 0 と先頭 0 を除く数字）で、4 つとも必須。`--event` は 1 回だけで、対応する実在の種別は `com.github.pull_request.check_suite.status.changed.v1` と `com.github.pull_request.state.changed.v1` の 2 つ。`--event` の繰り返し・カンマ区切り・ほかの実在の種別、下表の形式に合わない `GH_STUB_EVENTS`・`GH_STUB_EVENT_TIMEOUT_MS`、ほかの引数、`GH_STUB_EVENT` が未設定か未知の値、`gh event` の別のサブコマンドは、従来どおり exit 99。`GH_STUB_DELAY`・`GH_STUB_DELAYS`・`GH_STUB_FLOOD`・`GH_STUB_HANG` は listen に効かない。

`--resource` が github.com の URL のときは `https://github.com/<owner>/<repo>/pull/<番号>` の形だけを受け、ほかの形（リポジトリや issue の URL、`http://`、番号の後ろに続きがあるもの、GitHub の名前に使えない文字）は `GH_STUB_EVENT` の値によらず exit 99。

| 環境変数 | 意味 |
|---|---|
| `GH_STUB_EVENT` | `on`（接続する）・`noconnect`（接続表示を出さず時間切れまで待つ）・`forbidden`（403）・`unauth`（未認証）・`badtoken`（401）・`notfound`（存在しない PR）・`old`（`event` を知らない gh） |
| `GH_STUB_EVENTS` | 空白区切りの列。check suite の購読は `<前からのミリ秒>:<check suite の番号>:<conclusion>`、状態変化の購読は `<ミリ秒>:state` で 1 件。どちらも `<ミリ秒>:drop` で途中切断（exit 1）。購読の種別に合わない要素は exit 99。同じ要素を 2 回書くと同一の行が重複する。ミリ秒と番号は数字（ミリ秒は先頭 0 なし）、conclusion は英小文字と `_`。ほかの形式は exit 99 |
| `GH_STUB_EVENT_TIMEOUT_MS` | `--timeout` の値の代わりに使うミリ秒。数字（先頭 0 なし）。ほかの形式は exit 99（空は未指定と同じ） |

時間切れの判定は指定したミリ秒の合計で行う（実時間ではない）。合計が時間切れに達するイベントは届かない。GHES の URL（github.com 以外）と実在しない種別（exit 1 の 422）は、`on` と `noconnect` のとき引数から判定する。

文言と終了コードの根拠:

| 区分 | 内容 |
|---|---|
| 実測（Issue #1424・gh 2.106.0） | 接続表示の 2 行が stderr に出ること、イベントが stdout の 1 行の JSON で `type`・`time`・`data.api_url`・`data.conclusion` を持つこと、終了コード 8（時間切れ）・4（未認証）・143（TERM）、GHES・存在しない PR・未対応の種別・不正なトークンが exit 1 で終わること |
| 実測（実装計画時・gh 2.106.0） | GHES の文言、未対応の種別の 422、未知コマンドの `unknown command "…" for "gh"`（いずれも exit 1） |
| 公開ソース・文書で確認（cli/cli v2.106.0） | 時間切れの `Timed out waiting for events.`、存在しない PR の文言（`resource not found: HTTP 404: …` を含む）、接続表示が 2 行であること、途中切断の文言 `the subscription ended because access to the resource was revoked`、購読が無効なアカウントの 403 の文言と終了コード 1（再試行されない）、401 で `Try authenticating with:` の行が続くこと、未認証の先頭行（`authHelp()`）。HTTP エラーの `HTTP <code>: <message> (<url>)` の形は go-gh v2.17.0 |
| 公開ソース・文書で確認（cli/cli v2.106.0・状態変化の行の形） | `data.api_url` が変わった対象（PR）を指し、`conclusion` は check suite のイベントだけが持つこと（`docs/event-listen-preview.md`）。URL の形 `…/pulls/<番号>`（`listen_test.go` の例）。実イベントでは確かめていない |
| 先頭行だけを再現 | 未認証（`unauth`）と未知コマンド（`old`）の stderr。実物は、未認証では 2 行目以降に `GH_TOKEN` の案内が続き（CI では先頭行から別の文言）、未知コマンドでは空行と usage が続く（`gh nosuchcmd` の実測・gh 2.106.0）。利用側は終了コードと先頭行だけに頼り、未認証は終了コード 4 で見分ける |
| 仮定 | API が返す 401 と 404 の message（`Bad credentials`・`Not Found`）、401 の案内のコマンド（トークンを環境変数で渡した場合の形） |

モデル化していない範囲: 通信断からの自動再接続と再接続の表示（途中切断は「プロセスが早く終わる」ことだけを再現する）、INT・HUP の終了コード、`--count`・`--jq`・`--subscription`、`--follow` なしの動作、check suite と状態変化以外の種別と複数の種別の購読（exit 99）。

## イベント待ちのライブラリ `observe-event-lib.sh`（Issue #1425）

- `dev/implement-issue-tree/tests/observe-event-lib.test.mjs`: lib を source するドライバを上の偽 gh で走らせる（bash 3.2 と 5 の両方）。接続・待機・切断・時間切れ・`poll` から戻さないこと・不正な入力で gh を呼ばないこと・通常終了と TERM / INT / HUP の後にプロセスグループと一時ファイルが残らないことを固定する。
- 種別の選択（`event_start` の第 5 引数。省略と `checks` は check suite、`state` は状態変化、ほかは gh を呼ばずに `poll`）を listen の引数の完全一致で固定し、接続・起床・時間切れ・切断は両方の種別で回す。
- 既定の接続待ち 10 秒と `event_wait` の秒数は、ドライバの `sleep` と `date` を仮の時計に差し替えて確かめる（実時間で待たない）。
- 変異テスト: `node dev/implement-issue-tree/tests/tools/mutate.mjs --run EL1-latch-removed …`（`EL1`〜`EL12`）。

## `observe-pr.sh` のイベント待ち（Issue #1426）

- `dev/implement-issue-tree/tests/observe-pr-event-wait.test.mjs`: `checks --until settled --wait` を偽 gh で走らせる。イベントでの起床・フォールバック（403・古い gh・github.com 以外・`--repo` なし・途中切断）・起床の上限・取得失敗の間隔・信号の後始末・listen を起動しないモードを固定する。全ケースで listen のプロセスグループと一時ファイルが残らないことを確かめる。
- 待ちの間隔は偽の `date` / `sleep` の仮想時計で、観測どうしの差分を見る。偽 gh は接続表示を出した後に `event.connected` を作り、仮想時計は接続前に進まない。
- 変異テスト: `mutations.mjs` の `EW1`〜`EW12`。

## `wait-pr-merge.sh`（Issue #1440）

- `dev/implement-issue-tree/tests/wait-pr-merge.test.mjs`: 偽 gh で bash ごとに走らせる。結果行と終了コード・状態変化の listen が最初の読み取りより前であること・読み直しの間隔（通知あり 600 秒・なし 60 秒・起床後 25 秒を 1 回）・取得失敗 10 回・マージコミットの無い MERGED・base の不一致・gh の時間の上限・使い方の誤り・listen と一時ファイルが残らないことを固定する。
- 仮想時計は `sleep 1` だけが 5 秒進め、最初の `pr view` までは進めない。イベントは実時間なので、起床までの最初の間隔は照合しない。
- TERM / INT / HUP は後始末して exit 143・結果行なし（終了コード表の外の値）。
- 変異テスト: `mutations.mjs` の `WM1`〜`WM18`。busybox と実 GitHub の状態変化イベントでは確かめていない。
