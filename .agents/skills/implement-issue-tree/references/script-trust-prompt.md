本書は [script-trust-model.md](script-trust-model.md)（索引）から分けた。文中の「上の」「末尾の」「次々節」などの位置を示す語と節名は分割前の 1 ファイルでの位置関係を指す。節の所在は索引で引く。

## プロンプトの取得（`run-verified.sh --prompt`・Issue #1186）

プロンプトの静的な文をスキル内の `prompts/<name>.md` へ移して生成物を縮めるための基盤。Workflow スクリプトはファイルを読めないので、エージェントが `bash '<skillDir>/scripts/run-verified.sh' --prompt <sha256> <name>` を 1 回実行して本文を読む。移した段は `implement`（新規 Implement。Issue #1187）・`monitor`（PR 監視。Issue #1188）・`fix`（レビュー指摘の修正。Issue #1189）・`review`（push 前のローカル diff レビュー）・`pr-create`（push と PR 作成。どちらも Issue #1190）。

### 取得の契約

- 引数は `--prompt <64 桁の小文字 16 進> <name>` の 2 つだけ。`<name>` は `[a-z0-9][a-z0-9-]*`（`/`・`..`・`.`・大文字・先頭 `-` は exit 2）。読む先は `pwd -P` で解決した `scripts/` の兄弟の `prompts/<name>.md` だけ。
- ファイルを 1 回だけ読み、そのバイト列のハッシュが期待値と一致したときだけ同じバイト列を `printf '%s'` で出す（読み直さないので、照合したものと出すものが食い違わない。本文は評価も実行もしない）。ハッシュはファイル全体の sha256 で、`scripts/lib/` は連結しない。
- 終了コード: 2 使い方の誤り / 3 ハッシュ不一致 / 4 欠落・読めない・`prompts` またはファイルが symlink・ハッシュを計算できない。**どの失敗でも標準出力は空**で、標準エラーへ短い理由だけを出す（本文は出さない）。`skillDir` 自体が symlink の配置（vendored）は拒否しない。NUL を含むファイルは bash が落とすのでハッシュが合わず exit 3。

### 読了トークン

- 各ファイルの最終行は `読了トークン（promptToken に返す値）: <16 桁の小文字 16 進>` で、改行 1 つで終える。値は `sha256("iit-prompt-token\n" + トークン行より前のバイト列)` の先頭 16 桁。定義はビルダーの `promptToken(body)` の 1 か所で、`run-verified.sh` は計算しない。コマンド行に出るのはファイル全体の sha256 だけなので、そこからトークンは逆算できない。呼び出し文にトークンの値は書かない。
- Implement・回復 Implement・fix・Review（通常・セキュリティ専用とも `prompts/review.md`）のプロンプトは、返却の直前（StructuredOutput を呼ぶ直前）に呼び出し文の取得コマンドをもう一度実行してトークンを取り直させる。会話の圧縮で冒頭の値が失われて `promptToken` を返し忘れるのを補うためで、再取得に失敗したときは値を推測させない。検知の範囲（未読・版ずれの検知であって信頼境界ではない）は変わらない。
- ビルダー（`embedPromptHashes`）は、`prompts/*.md` の sha256 とトークンの期待値を目印 `@@PROMPT_SHA256:<name>@@` / `@@PROMPT_TOKEN:<name>@@` の置換として生成物へ埋め込む。トークン行が本文と合わなければ期待値を表示して止める。`prompts/` に置けるのは名前・UTF-8・NUL なし・CR なし・64 KiB 以下・通常ファイルを満たす `.md` だけで、参照とファイルの集合が一致しなければ止める（ファイルの追加・変更は `--check` の鮮度ゲートが検出する）。
- ホストの `promptTokenOk(files, name, got)` は、`got` が 16 桁の 16 進で期待値と完全一致するときだけ真にする。ビルド前の目印の文字列とは決して一致しない（fail-closed）。偽は schema 不適合と同じく「その段の失敗」として扱う。`promptTokenState` は欠落（既知のプロンプトで `undefined`・`null`・空文字。返し忘れ）・不一致（値はあるが一致しない・型や形式の違い・未知のプロンプト）・一致の 3 値で、理由の文を分ける（値は書かない）。欠落の失敗は failed として記録するが halt の連続失敗には数えず（`tokenMissing`。`halted.issues` にも含めない）、不一致（版ずれ）は従来どおり数える。数えるのは failItem・recordFailure に流れる plan・implement・recover-implement・Review・Review fix・pr-create・close の 7 か所で、blocked や他の経路は変えない。

### 検知するもの・しないもの

- 検知する: 取得コマンドを実行して読まなかったこと（トークンを返せない）、取得の失敗、スキルとプロンプトの版ずれ・書き換え（ハッシュ不一致）。
- 検知しない: コマンドを実行して読んだうえで手順に従わないこと、sha256 を自分で計算できる悪意あるエージェントの捏造（トークンは本文を読めば分かる）。トークンは未読の検知であって信頼境界ではない。スキルディレクトリを書ける者への防御でもない（launcher と同じ）。

### インラインに残すもの

エージェントが読まなかったときに防御が抜ける規則は、ファイルへ移さずホストが出す文字列に置く: `mergeExecutePrompt` 全体・`UNTRUSTED_POLICY`・`TEMP_FILE_POLICY`・`commitlintCheckInstruction`・`subjectDecisionRules`。非信頼の値は従来どおり nonce つきの UNTRUSTED 境界で包んでから値として渡す。

### 名前つきの置き場所と値の区画

- 本文中の動的な値は `{{camelCase名}}`（`^[a-z][a-zA-Z0-9]*$`）で書く。`promptCallText(files, name, vars)` は値を `==== {{k}} ====` と `==== {{/k}} ====` で囲んで呼び出し文の後ろに並べる。未知の `name`・不正なキー・値に `==== {{` を含む場合は throw（呼び出し側が段の失敗にする）。区画の囲みは安全境界ではない。
- `args` の bool で出し分ける固定文は、「条件 X のとき」の形でファイルへ移してよい。

### 後続の issue の手順

1. `prompts/<name>.md` を置き、末尾にトークン行を付ける（ビルドが期待値を表示する）。
2. `PROMPT_FILES` に `'<name>': { sha256: '@@PROMPT_SHA256:<name>@@', token: '@@PROMPT_TOKEN:<name>@@' }` を足す。
3. 対象の段の schema に `promptToken`（任意のプロパティ。`PROMPT_TOKEN_PROP`）を足し、呼び出し箇所で `promptTokenOk` が偽なら段の失敗にする（欠落は halt に数えず不一致は数える。理由は `tokenFailReason`。照合はホストが行う。schema の `required` には入れない。IMPL_SCHEMA は回復 Implement と共有するため）。
4. テストは `dev/implement-issue-tree/tests/lib/prompt-expand.mjs`（stub と偽アダプタの入口で呼び出し文を本文へ展開し、既定応答へ `promptToken` を足す）で文面を assert する。`check-tool-neutral.sh` は `prompts/*.md` を走査しないので、ツール中立の規約に従って書く。

### 移したもの

- `implement`（Issue #1187）: 新規 Implement（`implementPrompt`）の手順 0・0b・1〜3・手順 7 の後の注記・返却の見出しを `prompts/implement.md` へ移した。読了トークンの照合は新規 Implement の呼び出し箇所で、偽なら `failItem`（理由に値を出さない。欠落は halt に数えない）。回復 Implement（`recoverImplementPrompt`）は #1191 の `recover-implement` として照合し、偽なら同じく `failItem` する（下の `plan`・`recover-implement` の項）。
- 値の区画（ホストが出す文字列。取得しなくても本文に残る）: `number`・`baseBranch`・`routingGuard`（手順 0 の routing ガード）・`noRewritePushed`・`policies`（連番ファイルとコメント方針）・`finish`（手順 4〜7。commitlint の確認・push しない手順を含む）・`returnSpec`。計画（Issue 本文由来）は区画に入れず、従来どおり UNTRUSTED 境界の計画ブロックとして呼び出し文の前に置く（区画の囲みを含む細工で Implement を止められないため）。
- `monitor`（Issue #1188）: 監視（`monitorPrompt`）の観測コマンドの読み方・手順 1〜7・返却を `prompts/monitor.md` へ移した。インラインに残すのは担当文・`COMMON`・権限境界の行・`MONITOR_NO_REBUTTAL_POLICY`・取得の呼び出し・再試行の付記（`MONITOR_RETRY_OBSERVE_ONLY`）。観測コマンドはすべて値の区画に置くので、再試行の nonce の書き換え（生の文字列の置換）はそのまま効く。`BLOCK_Q`・`OBSERVE_MAX_ATTEMPTS`・`OBSERVE_CHECKS_SETTLE_MAX_ATTEMPTS`・3e の「state が OPEN でなければ…」の文は本文に直書きし、`monitor-prompt-file.test.mjs` が JS 側との一致を検査する。
- `monitor` の値の区画: 値そのもの（`pr`・`number`・`baseBranch`・`branch`・各観測コマンド `prCmd` `prWaitCmd` `checksCmd` `settleCmd` `checksWaitCmd` `requiredCmd` `threadsCmd` `threadsDetailCmd`・`apps`・`appCommands`・`appBot`）と、条件の出し分け。出し分けは 2 方式で、H はその文自体を区画に入れる（`compareStep`・`coveredNote`・`rescanNote`。条件が偽のときは空か番兵の文）、F は両方の分岐を本文に書き、区画の値（`branchOk`〔はい / いいえ〕・`autoMerge`〔はい / いいえ〕・`externalMode`〔未確定 / なし / あり〕）で読み分けさせる。条件が偽のコマンドの区画は実行しない旨の番兵の文にする（`requiredCmd`・`prCmd`）。全キーを毎回渡す。
- `monitor` の読了トークンの照合は監視の実呼び出しの直後 1 か所（合成の conflicting ラウンドは対象外）。偽のときは failed ではなく `agent-output-missing`（blocked。次回ランが同じ PR の監視を再開する）に落とす。PR は保存済みで、failed で終えると次回ランが Recover から再実装へ流れて重複 PR を作り得るため。マージへは進まない（fail-closed）。理由には失敗の種類だけを書き、トークンの値は出さない。再試行（`agentRetryOnce`）は従来どおり出力なし・例外のときだけで、トークンの不一致では再試行しない。
- `fix`（Issue #1189）: 修正（`fixPrompt`）の手順 0〜7・選び方 2a・push の status の読み方・対象外の記録・返却を `prompts/fix.md` へ移した。Merge（push する）と Review（push しない）は 1 ファイルに書き、本文は値 `mode`（merge / review）で読み分ける。インラインに残すのは担当文・`COMMON`・`FIX_NO_DISCUSSION_POLICY`・`fixScopePolicy`・`REVIEW_HISTORY_POLICY`・UNTRUSTED 境界（指摘内容・未解決スレッド・履歴）・取得の呼び出し。境界は呼び出し文より前に置き、値の区画には入れない（区画の囲みを含む細工で fix を止められないため）。`DELEG_RULE` の文言と `FIX_CHOICE_ROUNDS`（3）は本文に直書きし、`fix-prompt-file.test.mjs` が JS 側との一致を検査する。
- `fix` の値の区画: 値そのもの（`number`・`pr`・`branch`・`baseBranch`・`repoOpt`・`mode`）と、ホストが作る文（`checkout`・`historyStep`・`hotNote`・`optinRun`・`optinRecord`・`commitlint`・`pushCmd`・`pushNote`・`postPush`・`resolveCmdA`・`resolveCmdB`・`returnExtra`）。未信頼の値は入れない。Review モードでは push と resolve のコマンドの区画を実コマンドではなく「実行しない」旨の番兵の文にする（Review の展開後に `pr-push.sh`・`reply-resolve.sh` の実行行が出ない）。全キーを毎回渡す。
- `fix` の読了トークンの照合は 2 か所で、どちらも `pushed`・`routingError`・`commitFailed` を読む前に行う（未読の `pushed: false` を「修正済み・push 不要」の no-push ラウンドとして消費させないため）。Merge ループは StructuredOutput 未返却と同じ行き先（`failMergeTerminal` の blocked。PR は保存済みで、failed にすると次回ランが Recover から再実装へ流れて重複 PR を作り得る）、Review ループは無効な結果と同じ行き先（failed・`pr: 0`。PR はまだ無い）。どちらも `fixCount` を進めず、理由には失敗の種類だけを書いてトークンの値は出さない。トークンの不一致では再試行しない。
- `review` と `pr-create`（Issue #1190）: 手順・観点・返却を `prompts/review.md`・`prompts/pr-create.md` へ移した。`review` は 1 ファイルに通常とセキュリティ専用を書き、本文は値 `mode`（quality / security）で読み分ける（値は `mode`・`branch`・`branchJson`・`baseBranch`）。インラインに残すのは担当文・`COMMON`・「判定のみ・コードの変更・コミット・push は行わない」の固定文。`pr-create` は、担当文（非信頼のタイトル）・`COMMON`・「Review 全通過後にのみ呼ばれる」の固定文・PR 本文テンプレート（対象外欄は Implement の summary 由来の非信頼データ。値の区画に入れると `==== {{` を含む値で呼び出し文の生成が throw するため、呼び出し文より前に置く）をインラインに残す。push 権限を持つ段なので、ファイルを読まなくても見える push コマンドに対して止める規則は JS が作る値の区画で渡す: push 前の不変確認 `0b2`・`0d`（宣言があるとき）、セキュリティ確認 `0e`、push の止め方（`git push` を自分で組み立てない・push-failed・no-diff・race などで PR を作らず `prNumber: 0`）。条件が偽の手順は「（なし）」の番兵にする。
- `review` の読了トークンの照合は、通常の Review とセキュリティ専用の Review を別々に、結果を読む前（`combineReviews` は `promptToken` を落とすので合成より前）に行う。不一致は null にせず（needs-fix として fix を誘発するため）、Review fix の不一致と同じ行き先（failed・`pr: 0`・`fixCount` は進めない）にする。`pr-create` の照合は `prNumber`・`divergedShas` を読む前に行い、不一致は無効な結果と同じ行き先（failed・`pr: 0`・`branch` を保存。次回ランは Recover → 回復 Implement → pr-create の reused 検出で回復する）にして、未読のエージェントが返した `prNumber` を `unverifiedPr`・monitoring へ上げない。`prNumber` が正の整数なら note に「PR が作られた可能性がある（手動確認）」を添える。どちらも理由には失敗の種類だけを書いてトークンの値は出さない。pr-create と Review の不一致は再試行しない。Review の欠落（通常・専用のうち照合に落ちた側がすべて欠落で、不一致を含まない）だけは、failed にせず同じラウンドの Review（有効なら両方）を 1 回だけ呼び直す（Review の残り回数は消費しない。1 issue で 1 回まで）。呼び直しでも照合に落ちれば従来どおり failed で、欠落なら halt に数えない。読んだうえで返し忘れただけの失敗で issue を落とさないためで、レビューの判定そのものは呼び直し後の結果だけを使う。
- `plan`・`close`・`tree-fetch`・`declared-deps`・`prereq-probe`・`recover`・`recover-implement`（Issue #1191）: 各手順と返却を `prompts/<name>.md` へ移した。インラインに残すのは、ファイルを読めなくても効く規則（担当文・`COMMON`・読み取り専用の権限境界・HEAD を動かさない規則・本文を非信頼データとする旨・人の作業の結果の節・recover-prep.sh の単独の起動行・取り直しの注意）。値の区画に入れるのはホストが組んだ検証済みの文字列だけ。読了トークンの照合はどの段も fail-closed: plan・recover-implement は failItem、close は closed:false、prereq-probe は遷移なしで 0、tree-fetch と declared-deps は取り直し後なお不一致なら停止、recover は保全へ倒して破棄へ進めない。`merge-verify`・`base-merge` は削減が 800 B に届かないため移していない。
- プロンプトは起動時のハッシュ予検査（`--verify-only`）に含めない。スキルとプロンプトの版がずれたときは、各イシューが Implement の段で失敗し（fail-closed）、連続失敗の halt で止まる。

## ハッシュ埋め込みと鮮度

- 開発ファイル（`implement-issue-tree.src.js`）には、スクリプトごとの期待ハッシュの代わりに置換前の目印（`SCRIPT_SHA256` の値）を書く。`build-workflow.mjs` は**コメント除去とトークン照合より前に**、同じディレクトリのスクリプトの `bundleSha256`（スクリプト本体 + `scripts/lib/*.sh` のバイト列連結の SHA-256）へ置換する。置換後の文字列を「開発ファイル」としてトークン照合に使うので、照合の定義（種類・値・開始行）は変わらない。生成物に目印が残らない。
- スクリプトまたは lib を書き換えると生成物の内容が変わる。`--check`（鮮度ゲート）と `dev/implement-issue-tree/tests/build-workflow.test.mjs` は、スクリプトだけが変わって生成物が再生成されていない状態を検出する。
- スクリプトが無い・目印の書式が不正（置換されずに残る）ならビルドは生成物を書かずに中止する。
- プロンプトの `@@PROMPT_SHA256:…@@` / `@@PROMPT_TOKEN:…@@` も同じ段（コメント除去の前）で置換する。`prompts/` の追加・変更も生成物の内容を変えるので `--check` が検出する（`prompt-build.test.mjs`）。
- `launcher` と `bundleSha256` の定義の一致（sha256sum 経路・shasum 経路の両方）は `dev/implement-issue-tree/tests/script-launcher.test.mjs` が検証する。

## 運用

- `args.skillDir` は呼び出し側（起動手順）が渡す。配布後、既存の呼び出し手順は更新が必要になる。`dryRun` でないランで未指定なら起動時エラーで停止する（第 2 弾から、monitor が毎回 `observe-pr.sh` を使うため、`maxResidualWorktreeBytes: 0` のランも対象）。named workflow（`{name: "implement-issue-tree"}`）で起動する場合も同じ。
- 同期で届くのはスキルディレクトリ全体（Workflow とスクリプトを同じコミットで）なので、通常は版ずれは起きない。`run-verified.sh` が exit 3 を出したときは、スキルの同期が途中か、スクリプトがローカルで変更されている。同期し直す。
- 新しいスクリプトを足すとき: `scripts/` 直下に `*.sh`（小文字・数字・`-`・`.`）で置き、`SCRIPT_SHA256` に目印を足し、`bash <skillDir>/scripts/run-verified.sh` 経由で起動し、封筒で返す（ホストが値を採用しないスクリプトは、上の第 3 弾の節の理由づけを示したうえで封筒なしにできる）。`scripts/lib/*.sh` を足すと、**すべてのスクリプトのハッシュが変わる**（`run-verified.sh` は lib 全体をハッシュに含める）。再ビルドで追従する。`dev/implement-issue-tree/tests/script-static-guard.test.mjs` の走査対象は `scripts/*.sh` と `scripts/lib/*.sh` の全体なので、新しいスクリプトも自動で対象になる。冒頭コメントに入力・出力・終了コードを書く。`bash 3.2`（macOS）と GNU の両方で動く書き方に限る（`paste`・`bc`・GNU 専用フラグ・`date -d`・`sed -i`・`mapfile`・連想配列を使わない）。

- プロンプトを足すとき: `prompts/<name>.md` を置いて再ビルドする（上の「プロンプトの取得」の手順）。`prompts/` に置けるのは名前の規則を満たす `.md` だけで、参照されないファイルはビルドエラーになる。
