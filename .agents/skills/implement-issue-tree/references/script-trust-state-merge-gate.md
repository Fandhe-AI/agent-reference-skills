本書は [script-trust-model.md](script-trust-model.md)（索引）から分けた。文中の「上の」「末尾の」「次々節」などの位置を示す語と節名は分割前の 1 ファイルでの位置関係を指す。節の所在は索引で引く。

## 第 5 弾: 状態ファイルの書き込み（`state.sh`）

### 位置づけ: 封筒なしで足りる理由

`state.sh` は状態ファイルへの書き込み（`.items[n]` へのマージ・一括初期化・高水位の更新）を、固定のコマンド列（`mktemp` → `jq` → `mv`）にした（Issue #603 第 5 弾）。ホストが読む値はエージェントの返却値（`ok`）と同じで、新しく採用する値は無いため、`base-merge.sh` と同じく封筒を付けない（(c) 自己申告値を判定に使わない設計）。`ok` が偽って `true` で返ると、保存できていない回復情報（PR 番号・worktree）のまま次へ進み得るが、これは自己申告の水準のままである。スクリプト化で、手順の組み立て（クォート・一時ファイル・原子的な置換）がエージェントの文章解釈に依らなくなった。

| 項目 | `state.sh` の契約 |
|------|-----------|
| 書き込み先 | `_/issue-trees/<正の整数>.json` の 1 形だけ（それ以外は exit 2 で何も書かない） |
| patch の渡し方 | ヒアドキュメント（終端は呼び出しごとの nonce で作り、本文から nonce を除く）+ `--slurpfile`。patch は jq のプログラム文字列に入らない |
| 入力の形 | 入力はちょうど 1 個の JSON 値（複数の値が続く入力は拒否。`jq -e` は最後の値しか見ないため）。`merge`: 番号は 1 以上の整数・patch はオブジェクト。`init`: type は `implement` / `verify-close`。形が違えば書かず `invalid-input` |
| 壊れた状態ファイル | 書き換え前に `.items` がオブジェクトかを確かめ、違えば書かない（`rewrite-failed`）。出力も同じ検査を通ってから置換する |
| 並行書き込み | スナップショットから計算し、置換の直前に元ファイルが変わっていないか確かめる。変わっていれば最初からやり直し、3 回続けば `changed-concurrently`（別ランの書き込みを失わない） |
| 一時ファイル | 3 つとも状態ファイルと同じディレクトリに作る（`<file>.in.XXXXXX`・`<file>.snap.XXXXXX`・`<file>.XXXXXX`）。`TMPDIR` は使わない（tmpfs が埋まっても書き込みが止まらず、`mv` が同じファイルシステム内で原子的になる）。`merge` は一時ファイルを作る前に状態ファイルの有無を確かめ、無ければ `no-file`。パスは trap から見える変数（`pf` / `ST_SNAP` / `ST_TMP`）で持ち、正常終了・失敗経路・TERM / INT / HUP のいずれでも消す（テストが残存 0 と SIGTERM 中断を確かめる）。SIGKILL では残る |

- **`state.sh` が持たないもの。** 状態の読み込み（`loadState` の `state:load`。`state:load-verify` のハッシュ取得だけは下の「`verify`」で `state.sh` に移した）と worktree / branch の削除（`state:cleanup`・最終スイープ。`--force` を使う別の安全判定を含み、第 7 弾で扱う）。掃除の手順 5（削除後の `.worktree` のクリア）だけは `state.sh merge` を呼ぶ。
- **変更検知はアドバイザリで、排他ロックではない。** 検知から `mv` までの数ミリ秒の窓は残る。同一ランの書き込みはホストが直列化している（`enqueueStateWrite`）ので、検知が対象にするのは別ランが同じ状態ファイルを書いた場合である。
- **掃除の手順 5 にも同じ判定指示を入れる。** `state.sh` は書き込みに失敗しても exit 0 で `STATE_RESULT {"ok":false,…}` を出すので、掃除プロンプトの手順 5 にも「`ok` が false・結果の行なし・非 0 終了なら掃除全体の `ok` を false で返す」を入れる（書き込みプロンプトと同じ `STATE_NOTE`）。open な項目が 0 件のときの `init` はホストが呼ばずに成功として扱う（`state.sh` は空配列を `invalid-input` で拒否する）。
- **失敗の返し方。** 結果の行が出ない・非 0 終了・`ok: false` は、エージェントが `ok: false` を返し、ホストの既存の経路（`StructuredOutput` 未返却は sonnet へ 1 回フォールバック、応答した上での失敗はフォールバックしない）に乗る。`merge` が失敗したら掃除をしない（回復情報を保全する）。
- **静的ガード**（`dev/implement-issue-tree/tests/script-static-guard.test.mjs`）は `state.sh` と `lib/state-lib.sh` も走査する。`rm` は自分が作った一時ファイルへの `rm -f` だけで、`rm -rf`・`--force` の綴りは無い。

### `state.sh verify`（計画 C の P5）: 読み取りモードを足した判断

**足したもの。** ホストの `state:load-verify` は、項目ごとの `jq -jcS '.items[$k]' | sha256sum` を回す約 1 KB のコマンドをプロンプトに埋め込み、エージェントが書き写して実行していた。書き写しの誤りで結果（`hashes`）が黙って変わる経路があり、返却スキーマにも自由形式の object が残っていた。これを `state.sh verify` に移し、返却を封筒 `{nonce, payload, sha256}` にした。payload は固定欄（`entries:[{k,h}]`・`highWaterBytes`・`highWaterVersion`・`inputSha256`・`keysCount`・`keysSha256`・`mode`・`outcome`・`page`・`pages`）だけで、自由形式の object を持たない。

**判断: 新しいスクリプトにせず `state.sh` に足した。** (1) 状態ファイルの形（`_/issue-trees/<N>.json`・`.items`・高水位の欄）の知識とパスの許可形（`st_valid_file`）を 1 か所に保てる。(2) `SCRIPT_SHA256` の行・予検査の表・launcher の対象が増えない。(3) ホストの呼び出し形（`run-verified.sh <sha> state.sh --file … <モード>`）が同じ。書き込み専用だったスクリプトに読み取りを足す懸念は、次で経路を分けて抑えた。

- **書き込みの経路と共有しない。** `verify` は引数の検証のあと、`trap`・日時・一時ファイル・`st_create`・`st_rewrite` より前に `lib/state-verify-lib.sh` の `sv_run` へ分岐して `exit` する（`dev/implement-issue-tree/tests/state-verify-script.test.mjs` が分岐の位置を静的に固定する）。共有するのは引数の解析と `st_valid_file` だけ。書き込みのモードは `--nonce` / `--page` を使い方の誤り（exit 2）にし、`verify` は `--bytes` / `--version` を使い方の誤りにする。
- **何も書かないことをテストで固定する。** ファイルのバイト・更新時刻・inode・ディレクトリの内容・`TMPDIR` が変わらない、無いファイルのとき `_/issue-trees` を作らない、書き込み不可のディレクトリでも成功する、ライブラリのコード行に `rm` / `mv` / `cp` / `ln` / `mktemp` / `tee` / `touch` / ファイルへのリダイレクトが無い、`TMPDIR` が存在しなくても動く。here-document（`<<`）と here-string（`<<<`）も使わない（bash 3.2 はどちらも一時ファイルで実装する）。キーの一覧は `set -f` + 改行だけの `IFS` の単語分割で回し、サブシェルに閉じる。ファイルは 1 回だけ変数へ読み、以降の jq はその内容へ流す（1 回の呼び出しで同じ版を見る）。
- **封筒で返す。** ホストが値（項目のハッシュ）を採用して項目の採否を決めるため、`STATE_RESULT` ではなく封筒にした。`inputSha256` はファイルのパスとページを束縛する。nonce は呼び出し連番（ラン開始時と終了時の `loadState`）とページごとに一意で、開始時の封筒を終了時の再読込へ流用できない。
- **outcome は 3 つ。** `ok` / `nofile`（ファイルが存在しない）/ `error`（`--file` がシンボリックリンク〔リンク切れを含む〕・存在するが読めない・JSON として不正・`.items` が〔無い・null 以外で〕オブジェクトでない〔`false` を含む〕・高水位が〔無い・null 以外で〕非負整数の number でない〔`false`・文字列の `"4096"`・負・小数を含む〕・16 桁以上のキー〔全キーを 1 回で検査し、要求したページに無くても error〕・改行を含むキー〔jq の `$` は末尾の改行の前にも当たる〕・項目のハッシュを取れない）。`nofile` だけが「読込側が新規作成した」ときの状態なしの続行に進める。`error` を `nofile` に倒さない。`error` の封筒は正しい観測なので sonnet へフォールバックせず、ホストは停止する。
- **ページ送り。** `entries` は 1 回 100 件（約 9 KB。1 回の出力上限 24000 バイトの内側）。ホストは `pages` が 2 以上のとき `--page 1…` を順に取り、全ページの `outcome`・`pages`・`keysSha256`・`keysCount`・高水位の一致と、キーの形（`/^[1-9]\d*$/`）・重複なしを要求する。上限は 50 ページ（5000 件）。超える封筒は正しい観測なので sonnet へ回さず、1 ページ目の直後に専用の文（項目数が照合の上限を超える）で停止する。再実行や退避では解消しないので、照合不成立の汎用の文は出さない。
- **従来との差（緩くならない側だけ）。** 移行前のコマンドと同じ式（キー選別・`jq -jcS` のハッシュ。高水位は無い・null なら 0 で `// 0` と同じ）で、サンプルの状態・DEL と日本語を含む項目・入れ子・数字以外のキー・先頭ゼロのキー・`items` なし / null を差分テストで一致させた。`error` になる入力は 2 種類ある。
  - 移行前が使えない・誤った値を返した入力: JSON として壊れたファイル・`items` が配列、複数の JSON 値、改行を含むキー、高水位が非整数・負・文字列。停止する点は同じか、黙った誤りを止める側。
  - 移行前は値を返したが受理しない入力（停止側に厳しくした分）: 16 桁以上のキー（15 桁以内は `state-lib.sh` の `st_uint` と同じ「JS の安全な整数の範囲」）、`.items` が `false`、高水位が `false`。いずれも `state.sh` とホストの書き込みが作る形ではないので、出会ったら停止して状態ファイルを確かめる。
  判定がロケールに依存しないこと（C / UTF-8 / 未設定で同じ封筒）もテストで固定する。
- **ページの値はまとめて取る（PR #810）。** ページの 100 件は 1 回の `jq -jcS --argjson ks …` で 1 件 1 行に出し、1 件ずつ `so_sha256` に通す（1 件ごとの jq 起動は 1 ページで状態ファイル全体を 100 回パースする）。`-c` の出力は値の中に改行を含まない（文字列の中の改行は `\n` へエスケープされる）ので 1 件 1 行で区切れ、各行は 1 件ごとの出力と同じバイト列になる。例外は項目そのものが文字列の場合で、`-j` は文字列を生のまま出す（改行を含み得る）ため、その行は印の `"` 1 文字にして 1 件ずつ取り直す。行がキーより少ない・多い、またはまとめての `jq` が失敗したときは `error`（ハッシュを詰めて返さない）。差分テストに項目そのものが文字列のケース（改行・末尾の改行・`"` 1 文字・空文字）を足し、偽の `jq` で行の欠け・余り・失敗が `error` になることを固定する（変異 SV20〜SV23）。
- **停止しやすさ（liveness）。** ハッシュ 1 件の転記ミスは封筒の sha256 の不一致になり、そのページ全体が無効になる。sonnet へ 1 回フォールバックし、それでも有効な封筒が返らなければ照合不成立で、**ラン開始時はラン全体の停止**（新規着手 0 件）になる。安全側だが、1 ページの `entries` が多いほど転記ミスの機会が増える。終了時の再読込は例外を捕まえて孤立 worktree の記録・削除を見送るだけで、ランは止まらない。
- **残余リスク。** sha256 を自分で計算できる悪意あるエージェントは、nonce・payload・sha256 の組を作れる。ただし値は読込側が返した項目との照合にしか使われず、一致しない項目は採用されないので、偽装で増やせる権限は無い。

### `base-merge.sh` の共有 ref

第 4 弾の持ち越し: `base-merge.sh` は branch と base の取得先を `refs/worktree/base-merge/*` に変え、並列 worktree が共有する `refs/remotes/origin/*` を削除しない（実 git の 2 worktree テストと変異 U40 が固定する）。`refs/worktree/` が worktree ごとに分かれることは、git 2.54 でしか実測していない（最低版 2.20 では未確認）。

## 第 6 弾: merge-exec の G0 と再検証（`merge-gate.sh`）

### 位置づけ: マージの実行はプロンプトに残し、読み取り専用の検証だけを移す

merge-exec のプロンプトは、マージ直前に (a) ベースブランチのサーバー側強制の実測（G0: ruleset の source / `bypass_actors` / `enforcement` / required status checks の `integration_id` 束縛 / 外部チェック App の context + App ID の組 / レビュースレッド解消の必須化 / client-only チェックの不在）と、(b) チェック状態・未解決スレッド・mergeable・外部チェックの再検証を、`gh` / `jq` の手順として文章で持っていた。これを `scripts/merge-gate.sh`（判定は `lib/merge-gate-lib.sh` の純関数）へ移し、プロンプトは「コマンドを 1 回実行し、`payload.verdict` が `ok` ならマージ、それ以外は verdict をそのまま reason にして辞退する」だけにした。

**squash merge の実行（`--match-head-commit` 付きの 1 形）はスクリプトに入れない。** `script-static-guard` はスクリプトにマージ系の綴りを禁じ、`merge-guard-hook.sh` は Bash のコマンド文字列でマージを拒否する。マージ実行をスクリプトに入れるとガードの例外化と hook の素通りが生じる。除外リストと hook はこの弾で変えていない（変えたのは `/rulesets` の 1 パターンだけで、下の「静的ガード」参照）。merge-verify（マージ後の `gh pr view` 1 コマンドの独立確認）は、移しても削減が無いうえ「別コンテキストが独立に観測する」ことが本質なので移していない。

### 封筒を使う理由: ホストの受理条件に入る

`state.sh` と違い、出力はホストのゲート判定の入力になる。ホストは `merged: true / reason: merged` を受理する前に、merge-exec が転記した封筒（返却の `gate`）を `verifyMergeGate` で照合し、次がすべて揃ったときだけ受理する。

- 封筒の nonce が、そのラウンドの merge-exec 呼び出しに対してホストが決めた nonce と一致する（呼び出しごと・ラウンドごとに別。前の封筒の流用は通らない）
- sha256 が nonce + payload の正規形から再計算した値と一致する
- `payload.inputSha256` が、ホストが自分の引数（PR・repo・base・期待 sha・外部チェックの宣言の文字列）から再計算した値と一致する（別の PR・別の宣言を検証した出力は通らない）
- `verdict == ok`・`err == 0`・`stage == done`（最後の段階まで到達した）
- 封筒の `headSha` が merge-exec 申告の `headSha` と一致する（ホストが opt-in ゲートの期待 sha を持つときはそれとも一致）。続けて既存の merge-verify の独立観測 `headRefOid` との一致も要求する

**この照合はマージの後に行われ、マージを防ぐ仕組みではない**（マージを防ぐのはサーバー側の ruleset と hook で、照合は不正・転記漏れの検出と `blocked` 化を担う）。不合格は既存の「独立確認で裏付けられなかった」経路（`blocked` + `quality`、次回ランの monitoring 再開で `already-merged` 回復）へ流す。ホストの分岐の意味は変えていない。`already-merged` の回復は新規マージではないので封筒を要求しない。reason が `merged` でない辞退（`checks-not-green` など）の分岐は従来どおり merge-exec の reason を使う。

payload に入れるのは整数・固定語彙（verdict / stage / detail）・40 桁 16 進だけで、ruleset 名・context 名・App 名・PR のタイトルのような GitHub 由来の自由文字列は入れない（テストが外部由来の文字列を含む fixture で標準出力に出ないことを確かめる）。外部チェックの宣言（App の slug と context）は `--external` の引数文字列 1 つで渡し、封筒の `inputSha256` がそれを束縛する。

### 判定の対応（プロンプトの旧手順との同値性）

| 段階 | 判定語 | プロンプトの手順（移行元） |
|------|--------|--------|
| view | `head-moved`（取得失敗・HEAD sha の形式・OPEN でない・期待 sha の不一致）/ `pr-closed` / `wrong-target`（base 不一致・draft） | 手順 2 |
| g0 | `classic-unsupported`（required status checks が 0 件・取得失敗）/ `server-enforcement-missing`（Organization 継承・ruleset の取得失敗・`bypass_actors` が空でない・スレッド解消の強制なし・外部チェックの App ID + context の組が required に無い・client-only チェックあり・取得失敗）/ `issuer-unbound`（`integration_id` が数値でない・取得失敗）/ `checks-not-green`（束縛済み check-run が HEAD に未発行 = 一過性） | 手順 2b (i)〜(v-b) |
| checks | `checks-not-green`（総数 0・合格以外あり・終了コード 8 = pending あり〔一過性 = `err 0`。出力が解析できれば解析結果で、全件 green に読めても止める〕。8 以外の非 0 終了・時間切れ・解析失敗は取得失敗 = `err 1`） | 手順 3 |
| threads | `unresolved-threads` / `head-moved`（取得失敗） | 手順 4 |
| mergeable | `not-mergeable`（CONFLICTING のみ。UNKNOWN は止めない） | 手順 4 |
| external | `external-review-missing` / `checks-not-green`（check-run が不合格） | 手順 4x |

移行時の手順との差は、各 ruleset の `enforcement` が `active` であることの検査を足した 1 点だけ（`evaluate` / `disabled` を通さない側にだけ厳しい。`ruleset-policy.md` の「strict 以外の必須構成」表の enforcement 行に対応）。

- **取得失敗・ページ不完全は合格に倒さない**: `gh` の非 0 終了（`--paginate` のページ途中の失敗を含む）・出力サイズ超過・時間切れ（1 回 25 秒・全体 100 秒、孫プロセスごと kill）・想定外の形（HTTP エラー本文が exit 0 で出た等）は、それぞれの段階の fail-closed の判定語と `err == 1` で返す。未解決スレッドは `hasNextPage` が真で `endCursor` が無ければ打ち切らず取得失敗にする。
- **`strict_required_status_checks_policy` は読まない**（`ruleset-policy.md`）。
- **HEAD sha の出所**: スクリプトが `gh pr view` で 1 回取得して固定し、封筒で返す。エージェントはその値だけを `--match-head-commit` に使う。ホストが opt-in ゲートの確認値を持つときは `--expect-sha` で束縛し、不一致は `head-moved`。`--repo` は任意引数（`args.repo` を持つラン）で、持たないランは `observe-pr.sh` と同じく cwd のリポジトリに解決する。

### 静的ガード

G0 は適用 ruleset の `bypass_actors` を読むため `gh_api "${repo_path}/rulesets/${id}" || …` の 1 行が `/rulesets` を含む。`script-static-guard` の「ruleset / リポジトリ設定」パターンは `/rulesets` を設定変更の経路として拒否するので、**この 1 行の形（`/${id}" ||` が続く GET）だけを許す**。許す行が `merge-gate.sh` 以外に無く形が 1 つであること、`gh_api()` ラッパーの本体が `run_timed "${gh_timeout}" gh api "$@"` の 1 形（メソッド指定を含まない。変数でメソッドを切り替えると `/rulesets/${id}` が DELETE になり得るため）であることは専用テストが固定する。書き込み（`-X`・`--method`・`-f` による暗黙 POST）は別のパターンが拒否する。`EXCLUDED`（除外リスト）と `merge-guard-hook.sh` は変更していない。

### check-runs・statuses・reviews の取得元とキャッシュ（Issue #1084）

check-runs・commit statuses・reviews は、observe-pr.sh と同じ読み取り専用の GraphQL スナップショットから取る（REST の削減。詳細は `api-rate-limit.md`）。信頼の前提は変えない: (a) スナップショットの `head` を view の HEAD に固定し、違えば `head-moved` で辞退する（REST の `commits/<HEAD>` と同じ固定）。(b) errors・形の崩れ・最新コミットの oid の不一致・ページ間の head の変化・ページ数の超過は取得失敗（`err 1`）で、合格に倒さない。(c) `checkSuite.app` が null の check-run は発行元を確認できないので `unissued` などへ倒れる。(d) external のレビューは `__typename` が Bot で login が slug か `slug[bot]`、かつ HEAD の commit に付いたものだけを数える（同名の User は数えない）。

**merge-gate.sh は gh のディスクキャッシュ（`--cache`）を使わない。** gh のキャッシュは同じユーザーなら誰でも書き換えられるファイルなので、G0 の根拠にしない（`merge-gate.test.mjs` が呼び出しの引数とスクリプトのコードに `--cache` が無いことを固定する）。`rules/branches` のキャッシュは助言的な観測（`observe-pr.sh --mode required`。第 2 弾）に限り、取得失敗はメモせず、キャッシュ経由が失敗したらキャッシュなしで取り直す。ruleset が変わっても、ゲートは毎回取り直した `rules/branches` で判定する。

### この弾の検証範囲

テストが固定している事実: 判定の表・偽 `gh` を差し替えたスクリプト全体・ホストの封筒照合・プロンプトの配線、変異（危険側 38 件）。**`autoMerge: true` の実ランでは未検証**: 実 GitHub の ruleset / App に対する G0 の通過、`gh pr checks --json state --jq` の実出力と終了コード（pending で 8 を返すかは未確認。8 は一過性の `checks-not-green`、それ以外の非 0 終了は取得失敗で、どちらも合格に倒さない。exit 0 で PENDING が混じっても `checks-not-green`）、隔離 worktree からの `run-verified.sh` 経由の起動。`apps/<slug>`（外部チェック App の ID 取得）は GitHub 側がリポジトリに束縛できないグローバルな endpoint で、他の `gh` 呼び出しがすべて対象リポジトリを明示するのに対する唯一の例外である。
