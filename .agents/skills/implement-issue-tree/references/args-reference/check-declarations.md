# orgWorkflows・aggregateChecks

本書は [args-reference.md](../args-reference.md)（索引）から分けた主題別ファイル。`orgWorkflows`・`aggregateChecks`を置く。他のファイルの節を指すときはファイル名と節名で書く。

## `orgWorkflows`

組織（Organization）の ruleset が `workflows` 規則（workflow の path を sha で固定）だけを掛けている base で、`autoMerge: true` の G0 を通すための宣言（Issue #1015）。

- 形式: `[{"path": ".github/workflows/validate.yml", "sha": "<40 桁の小文字 16 進>"}]`。最大 10 件・要素のキーは `path` と `sha` だけ。path は `.github/workflows/` 配下の `.yml` / `.yaml`（英数字と `. _ -`・`.` と `..` の成分なし・200 文字以内）。sha は必須で、ref 名だけの宣言は受けない。`repository_id` は宣言に含めない（path と sha の組で足りる）。重複は畳む。形式不正は起動時エラーで停止する。
- 既定: 未指定・`null`・`[]` は宣言なし。従来どおり Organization 継承 ruleset は `server-enforcement-missing`（detail `source`）で辞退する。
- 意味: 宣言と実測が一致するときだけ通す。実効規則と組織 ruleset の詳細の両方で、規則が workflows だけで全 workflow の path と sha が宣言に一致し、ruleset が active で `bypass_actors` が空であること。宣言した path の workflow が HEAD で出した成功の check-run は client-only に数えない（check-run 単位。同名の別 check-run や commit status は数える）。
- 限界: check-run 側で確かめられるのは path までで（event が pull_request / pull_request_target / merge_group の実行だけを認め、対象リポジトリ自身が同じ path の workflow を持つときは組織規則の実行と見分けられないため除外せず止める）、sha の固定はサーバー側の ruleset が強制していることだけを根拠とする。conclusion は `success` だけを除外の対象にする（skipped・neutral の宣言 workflow は client-only として止まる）。組織 ruleset の詳細を repo 側のエンドポイントで読めない認証（admin 権限が無い等）では `bypass`・`ruleset-fetch` で辞退する。
- 宣言は merge-gate の封筒の入力に束縛される。

## `aggregateChecks`

全 PR で起動する 1 本の workflow が、変更パスの判定 → `workflow_call` のテスト（`if` で絞る）→ 集約ジョブ（`if: always()`。例: `ci-complete`）で締まる構成で、`autoMerge: true` の G0 (f)（client-only の不在）を通すための宣言（Issue #1120）。必須チェックを集約ジョブだけにすると、配下のジョブの check-run は required に載らないため、宣言なしでは `server-enforcement-missing`（detail `client-only`）で止まる。`orgWorkflows` と同じく、人が確かめた版を宣言し、G0 が実測と一致したときだけ通す。

- 形式: `[{"name": "<集約チェック名>", "path": ".github/workflows/ci.yml", "sha": "<40 桁の小文字 16 進>", "pinPaths": ["scripts/ci-gate.sh"]}]`（`pinPaths` は任意）。最大 10 件・キーは `name`・`path`・`sha` と任意の `pinPaths` だけ。`pinPaths` は `coveredChecks` と同じ形（repo 相対のパス 1〜10 件・重複なし・英数字と `.` `_` `-` の成分を `/` で区切る・255 文字以内・`.` と `..` の成分なし）で、集約ジョブが依存する `.github/workflows` の外のファイル（スクリプト・composite action など）を宣言する。`name` は required context と同じ受理条件（1〜255 文字・制御文字と前後空白は不可）、`path` と `sha` は `orgWorkflows` と同じ形式（path は `.github/workflows/` 配下の `.yml` / `.yaml`。sha はその workflow ファイルの **git blob sha**。commit sha ではない）。完全に同じ要素の重複は畳み、同じ `name` に別の `path`・`sha`・`pinPaths` を重ねると起動時エラー（比較は JSON 文字列なので、同じパスでも順序が違えば別扱い）。宣言した `path`（`.github/workflows` 配下）は tree oid と blob sha の照合で既に固定されるので `pinPaths` に書かない（書いても照合は変わらない）。`.github/actions` の composite action や `.github/scripts` のスクリプトは `.github/workflows` の外なので、集約側では `pinPaths` に書かない限り照合されない（`coveredChecks` が `.github` 全体を見るのとは異なる）。文字列だけの旧形式は受けない。形式不正は起動時エラーで停止する。
- 既定: 未指定・`null`・`[]` は宣言なし。今までどおり client-only の check-run は 1 件でも辞退する。
- 運用者が宣言の前に確かめること（G0 は workflow を解析しないので、ここが除外の根拠になる）:
  1. 宣言する workflow ファイルを読み、集約ジョブが `needs` に**全ジョブ**（変更パスの判定・`workflow_call` を呼ぶジョブを含む）を列挙し、`if: always()` で `needs.*.result` を判定して失敗・cancelled を失敗にしていること。
  2. その版の blob sha を取る。例: `git rev-parse origin/main:.github/workflows/ci.yml`（`git hash-object .github/workflows/ci.yml` でも同じ値）。
  3. その sha を宣言する。workflow を変更するたびに、変更後の版を読み直して sha を更新する（PR が `.github/workflows` 配下を 1 つでも変えていると除外は効かなくなる。`pinPaths` ありの宣言でも同じ）。
  4. 集約ジョブとその `needs` のジョブが実行するスクリプト・設定・composite action の参照先を洗い出し、`.github/workflows` の外にあるものは全部 `pinPaths` に入れる（10 件に収まらなければディレクトリで宣言するか、依存を寄せる）。依存の網羅性は G0 が検証できない（workflow を読まない）ので、宣言漏れは宣言した repo の責任になる（残るリスク R6）。
  - 集約ジョブが `uses: ./.github/workflows/x.yml` で呼ぶ reusable workflow の中にある場合（例: `ai-review / ai-review-gate`）、宣言する `path` は run の path（呼び出し元ファイル）で、sha が固定するのも呼び出し元ファイルだけになる。`needs` と `if: always()` の判定は呼び出し先ファイルにある。PR による呼び出し先の変更は、除外の条件の tree oid の一致（下記）で除外しない。base 上で呼び出し先が変わった場合は、宣言した sha は呼び出し元だけを固定するため、人が確かめた版と異なり得る（現行動作）。`uses:` が別リポジトリの workflow を指す場合は、その中身はこの宣言では固定されない。いずれの場合も、呼び出し先も読んで確かめ、変更のレビューを別途行う。
- 除外の条件: 宣言ごとに、次の全部を満たしたときだけ、その集約と同じ check suite の GitHub Actions の check-run を client-only から除く（check-run 単位）。どれか 1 つでも確かめられなければ除かず、client-only として止まる（fail-closed）。
  - HEAD に同名の check-run があり、App を問わず全件が GitHub Actions（app.id 15368・slug `github-actions`）発行の completed / success。同じ suite・同じ App の中に再実行の古い attempt があれば id 最大の 1 件だけを見る（再実行で通す）。suite をまたぐ同名は全件が success のときだけ成立する。skipped・neutral・failure・未完了・cancelled の残存は成立させない。
  - required status checks に同じ名前が `integration_id` 15368 で載っている（未束縛・別 App の登録では成立しない）。
  - HEAD と base ブランチ先端の `.github/workflows` ディレクトリの tree oid が一致し、40 桁の 16 進で取れている（PR が `.github/workflows` 配下を 1 つも変えていない。宣言していない workflow や reusable workflow の呼び出し先だけを変える PR も除外しない）。oid が無い・null・40 桁 16 進でない・両側で一致しない場合は除かず client-only として止まる（oid の型が文字列でないなど応答の形が崩れているときは `client-only-fetch`（err 1）で止まる）。base が先に進んで `.github/workflows` が変わっていても一致しなくなるので、その場合は base を取り込んでから再実行する。
  - 宣言が `pinPaths` を持つときは、上の `.github/workflows` の tree oid の一致に**加えて**（置き換えない。`pinPaths` は締める方向だけに働く）、その全パスの oid（tree か blob）が HEAD と base ブランチ先端で一致し 40 桁 16 進で取れている。取れない（null・パスが無い場合を含む）・一致しないなら、その宣言では除かず client-only として止まる（別の宣言には影響しない）。別名の欠落・errors・形の崩れは `client-only-fetch`（err 1）。`.github/workflows` 全体の tree oid の一致を `pinPaths` ありの宣言でも外さないのは、外すと集約 workflow が呼ぶローカルの reusable workflow（`pinPaths` に無いもの）を常に success に書き換えた PR が除外を通るため（Issue #1175 の決定）。パスは `AggWorkflowTrees` に集約専用の別名（`q<i>h`・`q<i>b`。`coveredChecks` の別名 `p<i>h`・`p<i>b` とは共有しない）として足して同じ 1 回の問い合わせで取る（呼び出し回数は増えない）。`pinPaths` の無い宣言の照合は変わらない。
  - HEAD と base ブランチ先端の `.github/workflows` 直下で、宣言した path のファイルが blob で、blob sha が宣言の sha と一致する。tree oid が一致すれば両側の blob sha は同じ値になるが、宣言の sha との照合として両側を見る。
  - 宣言の suite すべてについて、その suite の workflow run（`actions/runs?check_suite_id=`）が 1 件で、path が宣言の path・event が `pull_request` / `pull_request_target` / `merge_group`・head_sha が HEAD。`push` など通常の event の run は認めない（push と pull_request で二重起動する構成は、push の suite があると成立しない）。run の status・conclusion は問わない。
  - 成立した suite が 1〜10 件（0 件・11 件以上なら何も照会せず、除かず client-only として止まる）。
- 除かれる範囲: 検証できた宣言の suite に属する GitHub Actions の check-run。兄弟の status・conclusion は問わない（`if` で skipped になったジョブを通すため）。別 suite・別 App・suite id が取れない check-run と commit status は除かず client-only に数える。兄弟の失敗・pending は G0 を通っても、続く checks 段（`gh pr checks`）が `checks-not-green` で止める。
- 運用上の影響: PR が `.github/workflows` 配下を変えると、その PR では集約による除外を使えず、自動マージは `server-enforcement-missing`（detail `client-only`）で止まる（workflow の変更は人がレビューしてマージする）。PR が宣言の `pinPaths` のどれかを変えた場合も、その宣言の除外は使えず client-only で止まる。
- API 呼び出し: 宣言のうち check-run の条件を満たしたものがあるときだけ、tree oid と blob sha を読む GraphQL（`AggWorkflowTrees`。問い合わせは 1 回で追加の呼び出しは増えない。`pinPaths` は全宣言の和集合を昇順・重複除去して別名 `q<i>h`・`q<i>b` として同じ問い合わせに入るので回数は増えず、`coveredChecks` と併用しても 1 回）を 1 回、続けて tree oid と blob sha が合った宣言の suite ごとに workflow run の REST を 1 回（最大 10 回）呼ぶ。宣言なしの経路は従来と同じで追加の呼び出しは無い（`pinPaths` も `coveredChecks` も無ければ問い合わせ文字列は従来とバイト一致）。取得失敗・形の崩れ・errors・check-run の id や suite id が数値でないときは `client-only-fetch`（err 1）で止める。
- 宣言は merge-gate の封筒の入力に束縛される（`--org-workflows` の欄の次に固定の位置で足す。集約だけのときは `--org-workflows` の欄が空になる）。束縛される宣言の文字列は `pinPaths` を含み、`pinPaths` だけ違う宣言で検証した封筒も受理しない。`pinPaths` を宣言しなければ封筒の入力は従来とバイト一致。別の宣言で検証した封筒は受理しない。
- 残るリスク（G0 が検出できないもの。サーバーが強制しない部分は人のレビューと ai-review で扱う）:
  - R1: 集約ジョブの `needs` に漏れがあっても検出できない。根拠は「宣言した sha の workflow を人が確かめた」ことだけで、確かめた版を誤れば漏れたジョブの失敗はサーバー側のマージ条件にならない（クライアント側は checks 段が止めるが、同じ認証での直接マージはサーバーが止めない）。集約ジョブが呼び出し先の reusable workflow にある場合、sha は呼び出し元ファイルだけを固定する。PR による呼び出し先の変更は tree oid の一致で除外しないが、base 上で呼び出し先が変わった場合は宣言した sha が人の確かめた版と異なり得る（現行動作）。`uses:` が別リポジトリの workflow を指す場合は固定されない。`GITHUB_TOKEN` で API から作った check-run が同じ suite に入る場合も同類として扱う。
  - R2: PR が集約の定義（`needs`・判定の処理）や `.github/workflows` 配下のどのファイルを書き換える経路も、tree oid と HEAD の blob sha が合わなくなるため除外が効かない。PR が同名ジョブを持つ別の workflow を足しても、その suite の workflow run の path が宣言と合わず、同名の suite のどれかが検証できなければ宣言ごと除かない。同じ workflow に `name:` が同じジョブを複数置くと、同じ suite・同じ App の同名は id 最大の 1 件だけを見るため、id の小さい failure が隠れ得る（再実行の古い attempt と区別できない）。この場合は宣言した sha が変わるので、人が読み直す段階で見つける。`pinPaths` のパスを書き換える経路も oid の不一致で除外が効かない。
  - R3: 集約ジョブに `if: always()` が無いと、上流の失敗で skip された集約がサーバー側では合格扱いになる。G0 は `success` だけを認めるのでクライアント側では止まるが、直接マージはサーバーが止めない。`if: always()` の有無は宣言の前に人が確かめる。
  - R4（運用）: suite をまたぐ残存 check（concurrency で cancel された古い run の集約）があると集約は不成立になり、古い suite の兄弟も client-only に数える。checks 段が通っても G0 だけが止まるが、サーバー側も残存 check で BLOCKED になるため判定は食い違わない。復旧は [residual-check.md](../residual-check.md) の手順に従う。
  - R5（時点の限界）: blob sha は G0 の時点の HEAD と base の値で、run が実行された時点の workflow の版ではない。run からは使った版を読めないため、run の後に base 側の workflow が宣言の版へ変わった場合などは区別できない。
  - R6: `.github/workflows` の外にあって `pinPaths` に書いていない依存（`.github/actions` の composite action・`.github/scripts` や repo 内のスクリプト・別リポジトリの action や reusable workflow・実行時に取得するもの）を PR が変え、集約を常に success にする経路は検出できない。この経路は ai-review と人のレビューで扱う（宣言する repo の義務は上の手順 4）。
