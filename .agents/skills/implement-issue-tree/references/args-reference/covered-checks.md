# coveredChecks・treeFetchEpoch

本書は [args-reference.md](../args-reference.md)（索引）から分けた主題別ファイル。`coveredChecks`・`treeFetchEpoch`を置く。他のファイルの節を指すときはファイル名と節名で書く。

## `coveredChecks`

required の集約 gate（例: `ai-review / ai-review-gate`）だけを必須チェックにし、gate の `needs` に入るジョブ（codex・antigravity）と、`needs` には入れず gate のステップが結果を読んで判定に含めるジョブ（local LLM のレビューなど。check-run 自体は赤・pending もありうる）を同じ reusable workflow の呼び出しで並べる構成で、`autoMerge: true` の G0 (f)（client-only の不在）と checks 段を通すための宣言（Issue #1126）。宣言なしでは、required に載らない兄弟の check-run が client-only として `server-enforcement-missing`（detail `client-only`）で止まり、gate が代表するジョブ（`needs` の外の local LLM など）の失敗・pending は checks 段で止まる。`aggregateChecks` と違い宣言した版（blob sha）を固定しないので、gate がどのジョブを代表するかは人の判断だけが根拠になる。ただし PR が gate の判定の依存ファイル（`.github` 配下全体と、宣言した `pinPaths`）を変えていない（HEAD と base の oid が一致する）ときだけ除く。**gate の判定が依存するファイルは `.github` 配下に置くか `pinPaths` で宣言する（下の「宣言する repo の義務」）。宣言の外の依存は照合できない。**

- 形式: `[{"gate": {"app": "<App slug>", "context": "<gate の required context>"}, "covers": ["<context>", "<名前空間> / <名前> / *"], "pinPaths": ["<任意。repo 相対のパス>"]}]`。最大 5 件・キーは `gate`・`covers`・`pinPaths`（任意）と `gate` の `app`・`context` だけ。
  - `gate.app` は GitHub App の slug（英小文字・数字・`-`、39 文字以内）。`gate.context` は required context と同じ受理条件（1〜255 文字・制御文字と前後空白は不可）で、` / ` を含む。最後の ` / ` より前を名前空間 N とする（`ai-review / ai-review-gate` なら `ai-review`）。
  - `covers` は 1〜20 件・重複なし。各要素は完全一致か、末尾が ` / *` の前方一致（`*` はそこだけ）。どちらも `N / ` で始まり、その後に 1 文字以上ある（`ai-review / *` のような名前空間そのものの前方一致・`*` 単独・別の名前空間は受けない）。前方一致 `P / *` は `P / ` で始まる名前に一致する。
  - `pinPaths` は任意で、gate の判定が `.github` の外のファイル（例 `scripts/review-gate.sh`・`tools/`）に依存するときに宣言する。1〜10 件・重複なし。各要素は repo 相対のディレクトリかファイルのパス（英数字と `.` `_` `-` の成分を `/` で区切る・255 文字以内）で、絶対パス・空・`.` と `..` の成分・末尾や連続の `/`・glob（`*` `?` `[`）・空白は受けない。宣言したときだけ正規化後の要素に置く（宣言なしの封筒の入力は従来とバイト一致）。例: `ai-review-multi.yml` の gate は `.github/workflows` 内のシェルと別リポジトリの reusable workflow だけで判定するので `pinPaths` は要らない。
  - covers が gate 自身・別の gate に一致する宣言、同じ gate の重複、`aggregateChecks` の `name` と同じ gate は受けない。
  - 形式不正は起動時エラーで停止する。未指定・`null`・`[]` は宣言なしで、従来と同じ動作（gh の呼び出し列・封筒の入力もバイト一致）。
- 宣言する repo の義務（Issue #1138）: `coveredChecks` を宣言する repo は、gate の判定が依存するファイルを **`.github` 配下に置くか、`pinPaths` に全部宣言する**。G0 は依存の網羅性を検証できない（gate の中身を読まないため）ので、宣言の漏れは機械では止まらず、宣言した repo の責任になる。宣言の前に次を確かめる。
  - gate のジョブが実行するスクリプト・設定・composite action の参照先を洗い出し、`.github` の外にあるものは `pinPaths` に入れる（`scripts/review-gate.sh` なら `"pinPaths": ["scripts/review-gate.sh"]`）。10 件に収まらないときは、依存を `.github/scripts` などの配下へ寄せてから宣言する。
  - gate が別リポジトリの reusable workflow・action を可変参照（`@latest`・ブランチ名）で呼ぶ依存は宣言できない（R6）。呼び出し先の変更は呼び出し先のリポジトリのレビューで扱い、宣言する repo は残るリスクとして受け入れる。
  - 宣言の漏れがあっても、`coveredChecks` が弱めるのはクライアント側の除外だけで、サーバーの強制は変わらない（R2 の末尾）。
- gate が成立する条件（G0。どれか 1 つでも満たさなければ除かず、client-only として止まる）:
  - `apps/<gate.app>` で App ID G を引ける（slug ごとに 1 回。取れなければ `client-only-fetch`（err 1））。
  - required status checks に `{context: gate.context, integration_id: G}` がある（未束縛・別 App の登録では成立しない）。
  - HEAD に gate と同名の check-run があり、(check_suite.id, app.id) ごとに id 最大の 1 件（最新 attempt）に畳んだ全件が App G 発行の completed / success（別 App の同名・別 suite の cancelled の残存・skipped・neutral は成立させない）。
  - 成立した suite が 1〜10 件。check-run の id・suite id が数値でなければ `client-only-fetch`（err 1）。
  - HEAD と base 先端の `.github` ディレクトリの tree oid が一致し（PR が workflow・`.github/actions` の composite action・`.github/scripts` などを 1 つも変えていない）、全宣言の `pinPaths` の各パスの oid（tree か blob）も HEAD と base で一致する。`aggregateChecks` と同じ GraphQL（`AggWorkflowTrees`）に別名（`.github` は `gh`・`gb`、パスは重複を除いた昇順に `p<i>h`・`p<i>b`）を足して取り、両方の宣言があっても 1 回だけ呼ぶ（集約の照合は `.github/workflows` の tree oid を見て、`pinPaths` ありの集約宣言はそれに加えて別名 `q<i>` で各パスを見る。`pinPaths` の無い集約だけの宣言の照会は変えない。併用すると、`.github`（workflows 以外を含む）を変える PR は gate 側で止まる）。上の条件で gate が 1 件以上成立したときだけ照会する。どれか取れない（パスが無い場合を含む）・一致しないなら gate を 1 件も成立させず、何も除かない（client-only として止まる）。応答の errors・別名の欠落・形の崩れは `client-only-fetch`（err 1）。
- 除かれる範囲: name が covers に一致し、App G 発行で、gate が成立した suite に属し、required の context でない check-run。status・conclusion は問わない。別の名前空間・covers に無い名前・別 suite・別 App の check-run と commit status は除かず client-only に数える。required の context は covers に一致しても除かない（checks 段がそのまま判定する）。
- checks 段: 除いた名前があるときだけ `gh pr checks` を `--json name,state` で取り、G0 で実際に除いた名前の行を判定から外す（covers を当て直さない）。行は名前でしか区別できないので、次の両方を満たす名前に限る。
  - G0 の時点: 除外前の全 check-run（集約・組織の宣言で除く前）と commit status に、除いていない同名が残らない（集約の suite の同名の失敗を隠さない）。
  - `gh pr checks` の後: check-run と commit status をスナップショット（`PrObserveSnapshot`）で取り直し、その名前の check-run が 1 件以上あって全部 G0 で除いた check-run（id で照合）で、同名の commit status も無い。check-run と commit status は消えないので、後から取った集合は `gh pr checks` が見た行を含む。G0 の後に別 suite・別 App・再実行で増えた同名の行は外さず判定させる。取り直しの失敗は `checks-fetch`（err 1）、head が変わっていれば `head-moved`（detail `head-changed`）。
  - 終了コード 8（pending あり）は、残りが全件合格のときだけ通す。除いた名前が無ければ従来の取得（`--json state`）と同じ。
- monitor（助言的）: 宣言があるとき、手順 3 の CI 完了待ち（`observe-pr.sh --mode checks --until settled`）と base 側の失敗のゲート（`--mode failed-checks`）に `--covered` で同じ宣言を渡す。gate の同名の最新 attempt が全件 gate.app の slug の App の success のときだけ、covers に一致する同じ App・同じ suite の check-run を数えない（required の照合と App ID の照会はしない = REST の呼び出しは増えない）。gate が未完了・失敗なら除かず数える。除外はスナップショット全件に当ててから同名の重複を畳む（先に畳むと、除く run が同名の別 suite の古い失敗を隠す）。依存ファイルの oid は照合しない（照会を増やさない）。PR が依存ファイルを変えた場合も monitor は除く。`autoMerge: true` のランでは、マージ可否は G0（`.github` と `pinPaths` の oid の照合を含む）と checks 段が自分で取り直して決め、monitor の結果をマージ経路の入力に使わない。既定（`autoMerge: false`）のランは merge-gate を通らないので、PR が依存ファイルを変えて gate を常に success にした場合も、monitor は兄弟を数えずにマージ可能状態（ready）で止まり得る（残るリスク。人がマージする前に依存ファイルの差分を確かめる。サーバー側は required の gate だけを見る）。
- API 呼び出し: G0 で slug ごとに `apps/<slug>` を 1 回（gate 1 件なら 1 回）と、gate が成立したときに `AggWorkflowTrees` を 1 回（`aggregateChecks` で呼んだ後なら 0 回。`.github` と `pinPaths` の別名は同じ問い合わせに入るので、件数を問わず回数は増えない）。checks 段で外す名前があるときに `PrObserveSnapshot`（check-run のみ）をページ数分。宣言なしの経路は従来と同じで追加の呼び出しは無い。
- 宣言は merge-gate の封筒の入力に束縛される（`--org-workflows`・`--aggregate-checks` の欄の次の固定の位置。前の欄は空でも置く）。observe-pr の封筒も、宣言を渡したときだけ入力の最後の行に足す。別の宣言で検証した封筒は受理しない。
- 残るリスク（G0 が検出できないもの）:
  - R1: gate が covers の一部しか `needs` に持たない（local LLM のように gate のステップが別の経路で読む設計を含む）・`if: always()` で失敗を失敗にしていなくても検出できない。根拠は「gate が covers を代表する」という人の判断だけ。
  - R2: PR が `.github` 配下（workflow・composite action・スクリプト）か `pinPaths` のパスを書き換える経路は、oid が base と合わなくなるため除外が効かない（client-only として止まる）。照合するのはこの 2 つだけで、宣言の外の依存（`.github` の外にあって `pinPaths` に書いていないファイル・別リポジトリの reusable workflow や action〔R6〕・実行時に取得するもの）は照合できない。PR がそれらを変えて gate を常に success にしても検出できない。依存を `.github` 配下に置くか `pinPaths` で宣言するのは宣言する repo の義務（上の「宣言する repo の義務」）で、それ以外の依存は人のレビューと ai-review で扱う。サーバー（ruleset）が強制するのは required の gate だけなので、同じ改変は `coveredChecks` が無くても gate を通して手動でマージできる。クライアント側でゲートする条件はサーバー側で強制される条件の範囲に収まり（G0 の不変条件）、この残るリスクで `coveredChecks` がサーバーより弱くなることはない。
  - R3: covers に一致する名前のジョブを同じ workflow（同じ App・同じ suite）に足す変更は、PR の中では R2 の oid の照合で除外が効かない。base に入った後は宣言の対象になり、その失敗はマージ条件にならない（base の workflow の変更は人のレビューで扱う）。
  - R4（運用）: suite をまたぐ gate の残存（concurrency で cancel された古い run の gate）があると gate は不成立になり、兄弟は client-only に数える。復旧は [residual-check.md](../residual-check.md) の手順に従う。
  - R5（時点の限界）: oid は G0 の時点の HEAD と base の値で、run が実行された時点の版ではない。checks 段で外す行は、`gh pr checks` の後に取り直した check-run の id で G0 の除外と対応づける。
  - R6: gate が別リポジトリの reusable workflow（`@latest` などの動く参照）の中にある場合、gate がどのジョブを `needs` に持つかは呼び出し先の版で変わり、宣言はその版を固定しない。呼び出し先の変更は呼び出し先のリポジトリのレビューで扱う。可変参照の呼び出し先は `pinPaths` でも宣言できないので、この依存は宣言する repo が受け入れるリスクとして残る。
  - R7（運用）: covers に一致する名前のジョブを別の workflow ファイル（別 suite）で出すと除けず、client-only として止まる（安全側）。gate と同じ呼び出しの中に置く。
  - gate が代表するジョブの check-run 自体の失敗・pending はサーバー側のマージ条件にならず、クライアント側でも止めない（この宣言の目的）。その結果の扱いは gate が持つ（local LLM は完走して P0/P1 のときだけ gate が落ちる）。

## `treeFetchEpoch`

ツリー取得の検査（封筒・件数・ダイジェスト）で止まった run を `resumeFromRunId` で再開するときに、取得を呼び直すための任意の整数（0〜1000・既定 0。Issue #894）。

- 背景: 再開は prompt が同じ完了済みの agent の保存結果を開始順に再生する。検査は agent の返却の後にホストが行うため、検査に落ちた取得の返却も完了済みとして再生され、同じ args の再開は取得 agent を 1 体も起動せず同じ理由で止まる。スクリプトの中には再開ごとに変わる値が無いので、変える値は args で人が明示する。
- 効果: ルート取得の nonce の鍵素材にだけ混ぜる。前回より大きい値にして再開すると、取得の prompt が変わり、取得とそれ以降が実際に動く。それより前（`nonce:seed`・状態の読み込み等）は再生のまま使える。0 のときは従来と同一の nonce・prompt。
- 使いどころ: 取得の失敗後の再開に限る。毎回上げると取得以降の再生がすべて無効になる。
- 代替: 新しいランとして起動する（seed が変わるため全 agent が動き直し、状態の読み込みもやり直す）。
- 形式不正（負・1001 以上・小数・文字列・boolean）はエージェントを呼ぶ前に停止する。
- 注意: args を変えた再開で取得より前の保存結果が保たれることは、Workflow の公式仕様（prompt が同じ完了済み agent は再生される）から導いたもので、実機では未確認。
