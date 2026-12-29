本書は [script-trust-model.md](script-trust-model.md)（索引）から分けた。文中の「上の」「末尾の」「次々節」などの位置を示す語と節名は分割前の 1 ファイルでの位置関係を指す。節の所在は索引で引く。

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

決定的な手順（`gh` / `git` / `du` 等のコマンド列と分類規則）をプロンプトの文章から切り出し、スキル同梱のスクリプトにして、サブエージェントには「コマンドを実行して出力を転記する」ことだけをさせる設計（Issue #603）の、**何を防ぎ、何を防がないか**を書く。スクリプトは弾（第 1〜9 弾）ごとに足され、各弾の節が個別の契約を持つ: 第 1 弾は読み取り専用の測定 2 本、第 2 弾は monitor の観測と待機（`observe-pr.sh`）、第 3 弾は base 取り込みと push の検証（**`base-merge.sh` は push を実行する最初のスクリプト**）、第 4 弾は pr-create と fix の push（`pr-push.sh`）と起動時のハッシュ予検査、第 5 弾は状態ファイル（`state.sh`）、第 6 弾は merge-exec の G0 と再検証（`merge-gate.sh`）、第 7 弾は worktree の破棄・掃除（`worktree-remove.sh`）、第 8 弾は monitor の CI 完了待ち（助言的判定）、第 9 弾は Recover の機械手順（`recover-prep.sh`）。安全判定を含むスクリプトを足す弾は、本書の前提を満たすか、満たさない部分を別の機構で補うことを、その弾の PR で示す。


## 構成（続き）

| 要素 | 役割 |
|------|------|
| `scripts/lib/signed-output.sh` | 封筒の組み立て（`so_emit`）。sha256 の入力の定義はここと `verifySignedOutput` が共有する |
| `scripts/lib/optin-record-lib.sh` | `observe-pr.sh --mode optin-record` の判定（`optin_cmd_valid` = 宣言コマンドの許可形・`optin_record_normalize` = 本文の CR と行頭行末の空白の除去・`optin_record_counts` = 現在の HEAD の sha に対する pass と pass 以外〔fail + not-run〕のマーカー行数を固定文字列で数える。pass は行全体の一致・pass 以外は行内の部分一致。純関数・source 専用。Issue #603） |
| `scripts/lib/fix-overlap-lib.sh` | `observe-pr.sh --mode fix-overlap` の判定（`fix_overlap_count`。compare の patch の追加行と、起点より後のコミットで付いた新しい未解決スレッドの範囲の交差を数える。純関数・source 専用。Issue #910） |
| `scripts/lib/policy-paths-lib.sh` | `observe-pr.sh --mode policy-paths` の判定（`policy_paths_count`。方針パス = `.github/workflows/`・`.github/actions/`・CODEOWNERS 3 箇所の件数と、`--allow` に無い件数。リネームは新旧を数える。純関数・source 専用。Issue #760） |
| `scripts/lib/added-files-lib.sh` | `observe-pr.sh --mode added-files` の判定（`added_files_numbered_dirs` / `added_files_classify`。新規追加ファイルの同じパス・同じディレクトリの同じ連番の衝突を数える純関数。Issue #658） |
| `scripts/lib/observe-checks-lib.sh` | `observe-pr.sh --mode checks --until settled` の分類（`checks_classify`。check-run と commit status を合格 / 未完了 / 不合格の件数にする純関数。第 8 弾）と、`--mode failed-checks` の不合格の名前（`checks_failed_names`。同じ分類の定義 `CHECKS_CLASSIFY_DEFS` を共有する） |
| `scripts/lib/covered-checks-lib.sh` | `args.coveredChecks` の宣言の受理条件（`cov_valid`。ホストの `parseCoveredChecks` と同じ）と、gate の成立（`cov_gate_suites`）・covers に一致する check-run の除外（`cov_drop`）・checks 段で外す名前の絞り込み（`cov_checks_names`）と取り直した check-run の id での確かめ（`cov_checks_confirm`）・checks 段の行の除外（`cov_checks_filter`）の純関数。`merge-gate.sh` と `observe-pr.sh` が共有する（Issue #1126） |
| `scripts/lib/base-checks-lib.sh` | `observe-pr.sh --mode failed-checks` / `--mode base-checks` の base 側の読み取り（Issue #1113。source 専用。`observe-checks-lib.sh` の後に source する）。base ブランチの最新コミットのチェックを読む GraphQL の読み取りクエリ（`BASE_CHECKS_QUERY`。値は `-f` / `-F` の変数で渡す）、1 ページの応答の検証と REST 形への写し（`base_checks_page`。errors・ref の欠落・Commit でない target・oid の形・接続の形・未知の型・カーソルの形は取得失敗）、名前ごとの結論（`base_checks_verdict`。3 = 不合格 / 2 = 未完了 / 1 = 合格 / 0 = 無し。同じ名前は `checks_latest` と同じ畳み方で、`app.id` が null の check-run は畳まない）、base にある名前すべての結論（`base_checks_all`。base-checks の `--all-names`。同じ規則で、安全な形の名前だけを出し、形に合わない名前の件数と重複なしの総数を返す） |
| `scripts/lib/observe-snapshot-lib.sh` | `observe-pr.sh` の checks・required・reviews・threads・push が PR の状態・HEAD・チェック（rollup の check-run と commit status）・レビュー・スレッドを GraphQL 1 回で取る問い合わせ（`SNAPSHOT_QUERY`）と、応答の検証・REST 形への写像（`snapshot_page`・`snapshot_reviews_counts`・`snapshot_app_runs_counts` ほか。最新コミットの oid と headRefOid の不一致・errors・形の崩れは取得失敗）。純関数・source 専用。Issue #1083 |
| `scripts/lib/push-verify.sh` | push の前後でリモート head を突き合わせる共通部（`pv_push_verified`。第 3 弾）。`base-merge.sh` が使い、以降 pr-create の push と fix の push 検証も同じ部品へ移す |
| `scripts/lib/base-merge-lib.sh` | `base-merge.sh` の入力検証と remote URL の照合の純関数（`is_uint` / `valid_repo` / `url_allowed` / `routing_check_remotes` と許可ホストの定数）。第 3 弾の `base-merge.sh` 本体からロジックを変えずに PR #616 で切り出したもの。`pr-push.sh`・`merge-gate.sh`・`observe-pr.sh` も source する |
| `scripts/lib/pr-push-lib.sh` | `pr-push.sh` の判定だけの純関数（`pp_*`。起点の決定・既存 PR の分類・PR 番号の取り出し・形式検証。第 4 弾） |
| `scripts/lib/state-verify-lib.sh` | `state.sh verify` の本体（`sv_run`。項目ごとの `jq -jcS` の sha256・キーのダイジェスト・件数・高水位を封筒で出す読み取り専用の関数。書き込み側の `state-lib.sh` の関数を使わない。計画 C の P5） |
| `scripts/lib/state-lib.sh` | `state.sh` の入力検証と状態ファイルの書き換え（`st_valid_*`・`st_rewrite` と固定の jq プログラム。書き込み直前の変更検知つきで一時ファイルから `mv` する。第 5 弾） |
| `scripts/lib/merge-gate-lib.sh` | `merge-gate.sh` の判定だけの純関数（`mg_*`。取得済みの JSON を判定語・件数へ畳む。想定外の形は非ゼロ return で返し、呼び出し側が fail-closed に倒す。第 6 弾） |
| `scripts/lib/worktree-remove-lib.sh` | `worktree-remove.sh` の判断と入力検証の純関数（`wr_*`。削除・強制削除・保持の判断、lock の扱い、status の読み取り。`recover-prep.sh` も source する。第 7 弾） |
| `scripts/lib/recover-prep-lib.sh` | `recover-prep.sh` の判断だけの純関数（`rp_*`。対象ブランチの解決・WIP コミットの要否と結果の分類・base との差分の三値判定。第 9 弾） |
| `scripts/lib/observe-event-lib.sh` | PR の check suite の完了か PR の状態変化のイベントを `gh event listen` で待つ部品（`event_start` / `event_wait` / `event_stop`。source 専用。Issue #1425）。種別は固定の 2 語（`checks` / `state`）だけで選ぶ。利用元は `observe-pr.sh`（`checks`）と `wait-pr-merge.sh`（`state`）。**`listen` は読み取りではなく、GitHub 側に購読を作る**（24 時間で失効・削除しない。リポジトリ・PR・設定は変えない）。接続先は github.com の PR の URL に固定し（`GH_HOST` が別のホストなら起動しない）、イベントの内容と gh の標準エラーは解釈も表示もしない（見るのは行数と接続表示の 1 行だけ） |
| 生成物 `implement-issue-tree.js` の `SCRIPT_SHA256` | ビルダーが埋め込む期待ハッシュ。開発ファイルには置換前の目印を書き、`build-workflow.mjs` が置換する |
| `verifySignedOutput`（ホスト） | 転記された封筒を再計算して照合する |


実行の流れ: ホストが nonce を決めてコマンドを組み立てる → サブエージェントが 1 回の Bash 呼び出しで実行する → launcher が期待ハッシュと照合して起動する → スクリプトが `{nonce, payload, sha256}` を 1 行で出す → エージェントがそれを StructuredOutput へ転記する → ホストが nonce と sha256 を再計算して照合し、通ったときだけ payload を使う。

封筒の `sha256` は `SHA-256(nonce + "\n" + payload の正規形)`。正規形はキー昇順・空白なしの JSON で、payload は整数と ASCII の固定文字列だけにする（`jq` の数値表記やエスケープの差に依存しないため、スクリプトは `printf` で直接組み立てる）。

payload には**入力の束縛** `inputSha256` を入れる。残置バイトは標準入力のパス列（末尾の改行 1 つを除く）、空き容量は対象パスの SHA-256 で、ホストは自分が送った値（`sha256Hex(パス列)`）から再計算して `verifySignedOutput` の第 3 引数で照合する。nonce は「どの呼び出しの出力か」を、`inputSha256` は「ホストが送った入力を測った出力か」を結び付ける。nonce は `boundaryNonce` に**呼び出し連番**を含めて作り、同じ対象を何度測っても呼び出し・再試行ごとに異なる（連番を含めないと同じパスの測定は同じ nonce になり、前回の封筒を流用しても受理される。PR #611 codex P1）。


## 何を防ぐか

| 事象 | 検出の仕組み |
|------|-------------|
| エージェントの**転記ミス**（数値の取り違え・桁落ち・項目の脱落） | ホストの sha256 再計算が一致しない → 破棄して有界に再測定（既存の「転記失敗は別エージェントで再測定」と同じ扱い） |
| **別の呼び出しの出力の流用**（前回の結果の使い回し） | nonce は呼び出しごとにホストが決める。流用した封筒は nonce が一致しない |
| **測定を実行せず値を推測で作った**（sha256 を合わせずに返した） | 値を作っても sha256 が一致しない（計算するには nonce と payload の正規形を使った SHA-256 が要る。うっかり省いた・推測で埋めた場合を検出する。意図して計算する者は下の「防がない」） |
| **送った入力と違うものを測った**（コマンド中のパスを 1 文字打ち間違えた・一部を省いた） | payload の `inputSha256` がホストの送った入力の SHA-256 と一致しない。件数が同じでも拒否される（`count` 照合だけでは過小な値が通った穴） |
| **Workflow とスクリプトの版ずれ**（同期が片方だけ届いた・古いコピーが残った） | launcher が期待ハッシュと不一致で起動しない（exit 3）。出力が無いので上と同じ測定失敗になる |
| スクリプトの**書き換え**（スキルディレクトリ内） | 同上。スクリプト本体と `scripts/lib/*.sh` のバイト列を対象にするので lib の書き換えも検出する |
| **入力のシェル再評価**（パスに `$(…)`・`;`・バッククォート） | スクリプトは `eval` を使わず、変数をすべてクォートし、許可文字集合（英数字・`/`・`-`・`_`・`.`・半角スペース）外のパスは `du` に渡さず `err` に数える |
| **実行場所の取り違え**（相対パスが worktree 内のコピーに解決される） | ホストが組み立てるコマンドの実行場所は `args.skillDir`（絶対パス）で決まり、相対パスの `skillDir` は受理しない。launcher は自分と同じディレクトリから名前だけでスクリプトを解決し、パス区切りと `..` を含む名前を拒否する。これは**ホストが正しいコマンドを渡す**ことと、**エージェントがそれをそのまま実行する**ことを前提にした設計上の取り決めであり、エージェントが別の場所の launcher を実行する行為そのものは止めない（下の「防がない」） |


## 何を防がないか

- **エージェントが待機コマンドを繰り返す回数**は止められない。`--attempt` の上限（範囲外は exit 2）を強制できるのは、エージェントが正しく 1 から 7 へ進めたときだけで、`--attempt 1` を何度も実行されればホストは見ない（ホストが見るのは転記された封筒だけ）。1 回ごとは壁時計で有界なので、影響は監視の所要時間の延びに限られ、マージ・push・削除の判定には届かない。
- **悪意のあるエージェント**は防げない。nonce と `inputSha256` の元になる入力はホストがプロンプトに書くので、エージェントは両方を知っている。`sha256sum` を自分で回せば、捏造した payload にも正しい sha256 と `inputSha256` を付けられる。nonce・sha256・`inputSha256` の照合は、**事故（転記ミス・使い回し・入力の打ち間違い・うっかりの未実行）の検出**であって、敵対的な改竄への認証ではない。
- **コマンドを組み直して別の launcher・別のスクリプトを実行すること**は止められない。ホストが検証するのは封筒の中身だけで、どのファイルを実行したかは見えない。エージェントが `bash` で別の場所の `run-verified.sh` や自作のスクリプトを起動し、同じ形式の封筒を出力して転記すれば、ホストはそれを区別できない（launcher のハッシュ照合は、正しい launcher を経由したときの版ずれ・書き換えを止めるだけである）。「スクリプトを実行せず自己流で進めた」ことの検出は、値を推測で作って sha256 を合わせなかった場合に限る。
- **StructuredOutput 経由の値は、転記の時点で自己申告になる。** スクリプトの出力そのものはホストから見えず、ホストが見るのはエージェントが返した封筒だけである。ホストは「この封筒は、この nonce に対してこの payload から計算できる sha256 を持つ」ことまでしか確かめられない。`args.repo` の先例（PR #443）と同じく、エージェントの自己申告値を**マージ・push・削除の判定には使わない**。
- **スキルディレクトリへ書き込める者**は防げない。launcher 自身は照合の対象外で、期待ハッシュを持つ生成物も同じスキルディレクトリ（またはその同期元）にある。信頼の根はスキルディレクトリであり、そこを書き換えられる者は launcher とハッシュを一緒に書き換えられる。これは `merge-guard-hook.sh` が同じディレクトリにあることと同じ前提で、本書の対象外。
- **照合から起動までの間の差し替え（TOCTOU）** は防がない。launcher はハッシュを計算してから `exec` するまでにファイルを読み直す。メイン作業ディレクトリは他のエージェントが書き込む前提の場所ではなく（実装系のエージェントは隔離 worktree で作業する）、この競合を悪用するにはスキルディレクトリへの書き込みが要るため、上の項目に含まれる。
- **`du` / `df` 自体が返す値の正しさ**は測れない（ファイルシステム上の実値を信じる）。`du` の実失敗は `err` に数え、0 に畳み込まずに測定失敗として扱う。
- **sha256sum / shasum が無い環境**では検証できない。launcher は exit 4 で起動せず、スクリプトも exit 3 で封筒を出さない。検証できないまま通すことはしない。


## 関連

- `./automerge-design.md` — G0 とサーバー側強制（安全判定の信頼境界）
- `./verification.md` — 起動可否契約とサイズ予算
- `../../../.claude/rules/security.md` — OWASP A03（インジェクション）・A08（整合性）の観点
