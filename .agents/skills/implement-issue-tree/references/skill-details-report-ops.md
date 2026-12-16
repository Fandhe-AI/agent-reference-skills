# Step 8 最終レポート・開発ファイル・失敗例・運用ガード・モデル割り当て

`skill-details.md` から分けた主題別ファイル。Step 8 最終レポート・開発ファイルとビルド・よくある失敗・一斉同期の運用ガード・モデル／effort 割り当ての全文。 逐語で移した原文で、「前掲」「後述」などは移動前の位置関係を指す。

## Step 8 最終レポート（全文）

全イシューの処理結果をまとめてレポートを出力する。1 イシューの失敗では即停止せず次へ進むが、**3 イシュー連続で完了できなかった場合は新規着手を停止（halt）**し、ユーザーの判断を待つ。halt 後に着手しなかったイシューは `not-started` として記録される。out-of-scope 項目は各 PR 本文の「対象外（out-of-scope）」節（実装・セルフレビュー由来、**および Merge フェーズの未解決レビューコメント由来の記録を含む**）に記録されているため、レポート確認時にそれらを参照して Issue 化判断（承認後に references/out-of-scope-support.md「実装対象外（out-of-scope）の扱い」手順 3・4 を実行）を行う。あわせて、blocked / fix 対象外の未解決コメント（Merge ループの fixCount 上限到達・blocked 到達で自力解決できなかったレビュースレッド）は `done` 各エントリの `unresolvedComments`（構造化未解決コメント一覧）/ `outOfScope`（fix エージェントが対象外と判断したコメントのログ）フィールドに集約されるため、レポート生成時にそれらを本節へ一覧化する。

前提イシューがラン中に外部完了（人手マージ・クローズ）した場合、**halt 発生前に限り**下流の依存ブロック項目は同一ラン内で再判定され着手される。halt（3 イシュー連続で完了できなかった場合の新規着手停止）後もプローブと状態記録（`prereqTransitions` への記録・state ファイルへの永続化）は継続するが、新規着手ゲート自体は再開しない（halt は新規イシュー投入を止めるユーザー判断待ちの防御であり、外部完了検知を理由に自動解除しない）。halt 後に検知・記録された外部完了は、次回ランの再実行時に下流着手へ反映される。この再判定件数はレポートの返却値 `prereqTransitions` に記録される。前提の PR MERGED 判定は PR 番号の一致だけでなく、merge-verify と同じ PR と issue の結び付け照合（headRefName・base・同一リポジトリ・closingIssues）を満たす場合に限る（詳細は references/recovery/state-verify.md）。

**止まった PR（`strandedPrs`）**: 返却値 `strandedPrs` は、PR 番号を持ったまま issue が merged / closed にならなかったものの一覧（`[{ issue, pr, status, kind, checks?, threads? }]`）。`status` は issue 処理の状態で PR 自体の状態ではなく、PR 自体が open かは確かめていない（`pr-closed` で閉じた PR も入り得る）。ただしこのランで PR の MERGED（マージ済みの確認はできたが issue のクローズを確認できなかった）または CLOSED（merge-exec が `pr-closed` を返した）を観測した PR は除く。前のランの保存値だけの項目など観測の無いものは除かない。開始時の状態ファイルの記録に、このランで書けた分を重ねて組み、状態ファイルに pr が無い未監視の PR（`unmonitoredPrs`）も含める。`kind` は止まった理由の分類で、`base-red`（base 側の失敗とみたチェック。`checks` に名前）/ `out-of-scope-threads`（未解決のスレッドが fix の対象外の記録だけ。`threads` に threadId・URL・理由）/ `fix-budget-exhausted`（fix の回数の上限）/ `observe-failed`（観測の失敗が続いた）/ `other`（それ以外。監視の中断・halt など）。分類は終端で状態ファイルの項目の `strandedKind` にも書き、次のランが monitoring を再開するときに空へ戻す。空でなければ、レポートに一覧を必ず載せ、メインセッションは人に確認を促す（見落とし防止）。`notifyBlocked: true` のときは、ルート issue へのコメントにも番号と分類（固定の文言）だけを載せる（チェック名・URL・理由は載せない）。

**待機中の issue の通知（`notifyBlocked: true` のとき）**: 返却値 `blockedWaiting`（`outOfTree`〔ツリー外の前提で blocked〕/ `skippedLabel`〔対象外ラベルで blocked〕/ `humanResult`〔人の作業の結果待ちで blocked。#932〕/ `waitingOn`〔残っている `outOfTree` の項目が待っているツリー外の前提と、`humanResult` の項目が待っている人の作業の番号〕）のいずれかが空でなければ、メインセッションが PushNotification で番号の一覧を通知する（Workflow スクリプトからは通知できないため、この経路だけ）。ルート issue へのコメントはスクリプトが投稿済みで、再実行のたびに増える。`notifyBlocked` が無い、または `outOfTree` / `skippedLabel` / `humanResult` の 3 つ（`waitingOn` は除く）とも空なら通知しない。

レポート出力テンプレート（処理結果サマリー・完了イシュー・失敗/未着手イシュー・対象外/未解決コメントの各節）と返却値フィールドの説明は以下を参照。

返却値 `mainWorktreeUntracked` にメイン worktree（リポジトリルート）の未追跡ファイル検査結果が入る。ラン開始時・終了時の観測差分から本ラン中に新規出現したファイルを検出し、**削除はせず警告のみ**行う（並行ランや人間の作業も拾い得るため帰属は推定）。`observed: false` は検査自体が不成立だったことを示し、その場合は `git status` で手動確認する。1 件以上検出した場合はレポートにも記載し、ユーザーへ手動確認・削除を促す。

返却値 `mainWorktreeHead` にメイン worktree の HEAD 検査結果（`observed` / `changed` / `shaChanged` / `baselineRef` / `endRef`）が入る。`changed: true` はラン中にブランチが切り替わった（または detached HEAD のまま動いた）ことを示す。**自動では戻さない**ので、`git status` で確認して手動で元のブランチへ戻す。`observed: false` は検査不成立のため手動確認する。

## 検証: 開発ファイルとビルド（全文）

各実装エージェントはテストコマンドを新規実行し、出力全体と終了コードを確認してから完了を宣言する（対象リポジトリに `.claude/rules/verification.md` が存在する場合はそちらの5段階ゲートに従う）。「〜のはず」「たぶん通る」等の推測語での完了主張は禁止。テスト出力・終了コードを証拠として引用してから完了を宣言する。

最終レポートの「完了イシュー」に全対象イシューが列挙され、「停止イシュー」が空であることを確認する。`scripts/implement-issue-tree.js` を変更した場合の非信頼データ境界・残置 worktree 上限ゲート・merge-guard hook・メイン worktree への一時ファイル残置防止の適用確認手順（grep コマンド・期待結果）は以下を参照。

**スクリプトの編集は開発ファイルに対して行う**: `scripts/implement-issue-tree.js` は Workflow へ渡す実行ファイル（生成物）であり、直接編集しない。編集は `dev/implement-issue-tree/scripts/implement-issue-tree.src.js`（コメント込みの開発ファイル）に対して行い、`node dev/implement-issue-tree/scripts/build-workflow.mjs` でコメント・先頭インデント・トークン間の不要な半角スペースを除去した実行ファイルを再生成する（行番号は両者で一致し、列番号は一致しない）。ビルダーは生成物と開発ファイルを acorn のパーサ（`acorn.parse` の `onToken`。ブロックかオブジェクトか・条件の括弧・`for await` 等の文脈つき）で読んでトークン列（文字列・テンプレートの中身を含む）を照合する。読みは module と、Workflow ランタイムが実際に評価する形（先頭の `export const meta` の `export ` を外した本体を関数本体として評価 = script。`<!--` と行頭の `-->` が行末コメントになる）の 2 つで、両方で一致しなければならない。不一致・どちらかがパースできない・照合を実行できない・照合結果が想定の形でない場合は生成ファイルを書かずに中止する。照合を差し替える CLI 引数は無い。このあと改名器（`mangle-identifiers.cjs`）が束縛名（変数・関数・引数）を短縮し、独立の検証器（`alpha-verify.cjs`）が段 1 との α 同値（識別子の一貫した改名だけの差）を照合する。照合 2 の失敗や、改名器が拒否する構文（`class`・`var`・ラベル・ブロック内の関数宣言）でも書かずに中止する。識別子を探す grep は生成物でなく開発ファイルに対して行う。**中止になる開発ファイルの書き方**（実測）: `}` の直後に置いた正規表現が `//` `/*` を含む（普通の `/re/.test(s)` は通る）、`for (` の括弧の中で変数 `of` を除算に使う行（`i < of / 2`）と同じ行に `//` を含むブロックコメントがある（同じ行に `/` を含むテンプレートがあり、その後に複数行のテンプレート等がある場合も）、`class A extends /[//]/…` のように `extends` の直後に `//` `/*` 入りの正規表現を置く（括弧で包めば通る）、`o?.in / 2` のように `?.` の直後のキーワード名プロパティの直後に `/` を置く（同梱 acorn が誤読してパースできない。`(o?.in) / 2` で避ける）、`with` 文、`<!--` を行末コメントとして使い後ろに `/*` を置く形。中止にはならないが生成物が縮まない形もある（意味は同じ。開発用コメントが配布物に残る）: `}` の直後の `` /`/ `` や対にならないクォートを含む正規表現（`/a b['"]x/.test(s)`）、`of` の除算の行（行末の `//` コメントが残る。同じ行に `/` を含むテンプレートがあると以降のコメントとインデントも残る）、メソッド名が `for` の定義の括弧内で `of` を除算に使う形。**これらの正確な条件は `build-workflow.mjs` の `stripComments` の doc コメント（「残る制約」）を正とする**（ここでは代表的な形だけを挙げる）。同期漏れ・直接編集は CI の `dev/implement-issue-tree/tests/build-workflow.test.mjs`（鮮度ゲート）が検出する。

## よくある失敗（全文）

| 問題 | 回避策 |
|------|--------|
| テスト失敗の原因を調査せず当て推量で修正を繰り返す | 対象リポジトリに `.claude/rules/debugging.md` があればその4フェーズ、無ければ同じ方針（調査→分析→仮説→修正）を踏む。3回失敗したら `blocked` にしてユーザーへ報告 |
| 完了待ちが終わった（met）だけで CI 合格と判断する | 封筒の件数（passed / pending / failed / total）で全チェックの結論を確認する。total 0 件は green とみなさない |
| 仕様準拠を確認せずにコード品質レビューへ移行する | Step 5 のレビューは①仕様準拠→②コード品質の順に実施する |
| Review 前に push・PR 作成を行う | push・PR 作成は Review 全通過後の Step 5.5 で行う。Review 失敗時に CI を起動させないための設計 |
| Review fix で push してしまう | Review ループの fix はローカルコミットのみ。push は Step 5.5 のみで行う |
| 状態ファイルが壊れたまま再実行して重複 PR を作成する | パースエラー時は即停止。`cat _/issue-trees/<N>.json` で確認してから再実行する |
| 中断後に手動で worktree を削除してから再実行する | 再実行時に Recover phase が自動処理するため手動削除は不要。手動削除してしまうと Recover が残骸なしと判定し、中断前の作業を引き継がずに Plan から新規実行する |
| fix 以外のエージェントがレビュースレッドを resolve する / fix が対象外スレッドまで resolve する | resolve mutation を実行してよいのは Merge ループの fix（push する版）だけで、対象はリモート head に反映済みの修正（(a) push 成功直後は自分が修正対応したスレッド、(b) push なしラウンドはホストが決定的に算出した許可リストのみ。fix 自身の申告 sha・自前の反映確認は不使用。(b) は現在恒久的に空リスト = 不成立）に限る。monitor / merge-exec / merge-verify / Review ループの fix は実行しない。対象外（out-of-scope）スレッドは resolve せず記録までで停止し、人間が resolve しない限り blocked → 最終レポートへ |
| 実装コミットの scope にイシュー番号を置く（例: `feat` の scope に `42` を入れる） | `scope-enum` を持つリポでは commitlint が必ず落ちる。Review 3 巡を消費した後の push で初めて検出され、`--no-verify` は禁止のため回避もできない。scope はモジュール・ディレクトリ名にするか省略し、イシューの紐付けは `Refs #<N>` / `Closes #<N>` で行う |
| P0/P1 相当・セキュリティ指摘を対象外扱いにする | fix エージェントは単独で対象外と判定して記録のみで済ませてはならない。修正するか、ユーザーまたは指摘者の承認を得るまで `blocked` として扱う（安全側ガード） |
| 全チェックが pass に見えるので CI 起因を除外し、PR の差分を疑って調査を続ける | 同名 check-run の重複件数を実測する（Step 6 の該当分岐）。cancel された run の残存 check が BLOCKED の原因になり得る |
| (A) の出力を検証せず `0` を「重複なし」と読む | 取得失敗・空出力・形式不一致は `UNDETERMINED`。CI 由来を除外せず `blocked`（quality）に倒す |
| opt-in テスト記録不足で `blocked` になったまま再実行を繰り返す | `optinFixState` の非 pass・unbound 由来の不合格（latch）は設計上意図した fail-closed であり（ホストは fix の自己申告テスト実行を直接観測できないため自動解除しない）、自動では解除しない。解消は (a) 宣言テストが実際に pass する新しいコミットを push する（既存経路。新 HEAD の pass 記録へ自動的に置き換わる）、または (b) 人間が内容を確認して GitHub 上で手動マージする、のいずれか。(b) は手動マージ後に同じ args で再実行すれば、次回実行の独立確認により opt-in ゲートを介さずイシュークローズ確認まで自動的に完了する（Issue #509）。状態ファイルの `optinFixState` を削除・改変して迂回する手順は用意していない。PR 本文のみが原因（latch ではない通常の記録不足）の場合は [references/recovery/optin-and-tree-fetch.md](recovery/optin-and-tree-fetch.md) の手順（手元で現在の HEAD に対して実行 → PR 本文の該当マーカー行を現在の HEAD sha・pass で更新 → 同じ args で再実行）に従う |
| 重複の bad を cancelled / failure / timed_out のみに限定し、pending・action_required・startup_failure・stale を「正常な重複」に含める | `success`・`neutral`・`skipped`（required status checks 上は合格・非ブロック扱い）以外は正常扱いしない。pending（未完了）は別枠の `pend` で検知し、それ自体が BLOCKED の原因になり得るため rerun 対象探索へ進まず待機する |
| `neutral`・`skipped` を bad（通常の CI 失敗）として rerun 対象探索へ進める | `neutral`・`skipped` は GitHub の required status checks 判定で合格扱いになる conclusion であり fail-closed 対象ではない。`success`・`neutral`・`skipped` の重複は正常な再実行として扱い、BLOCKED の別原因を疑う |
| 差分と無関係なテスト失敗を確認せず flaky と決めつけて rerun する | main での同ジョブ green と差分スコープの 2 点を実測してから rerun する（下記「一斉同期・大量 PR 投入時の運用ガード」参照） |
| ツリー取得の停止で `nodes: []` を見て、取得エージェントが空で返したと判断する | `pages >= 2` の取得では `nodes: []` が正しい。ジャーナルで返却の封筒の欄名を確かめる（[references/recovery/optin-and-tree-fetch.md](recovery/optin-and-tree-fetch.md) の「ツリー取得で止まったときの切り分け」節） |

## 一斉同期・大量 PR 投入時の運用ガード（全文）

同一の変更を多数のリポジトリへ同時に投入する運用（skill 同期など）では、差分内容と無関係な CI 由来の失敗が出る。以下は誤診しやすい 3 類型と切り分け手順。

| 事象 | 症状 | 対処 |
|------|------|------|
| 並列負荷による OOM | リンク中に `ld terminated with signal 9 [Killed]` | runner のメモリ逼迫が原因のため、混雑中に rerun しても同じ結果になる。キューが空くまで待つ |
| 新規 CI 導入リポのラベル不足 | CI を新規導入したリポでは `dependencies` / `automated` ラベルが無く `gh pr create --label` が exit 1 になり、PR がそもそも作られない | 投入前にラベルを作成する |
| flaky の誤判定 | 差分と無関係なテストが落ちる | 「main で同じジョブが green」「差分が当該テストに影響しえない（変更パスを実測）」の 2 点を確認してから rerun する。前者は `gh run list --branch main` を単独では使わない（別 workflow の成功や skip されたジョブが紛れ込み、肝心の failing job が実は main でも失敗・未実行のまま green と誤認し得る）。失敗した PR 上の workflow ファイル名と job 名を特定したうえで、`gh run list --branch main --workflow <workflow-file> --json databaseId,conclusion --limit 1 --jq '.[0].databaseId'` で直近 run の ID を取得し、`gh api repos/OWNER/REPO/actions/runs/<run-id>/jobs --jq '.jobs[] | select(.name == "<job名>") | .conclusion'` で同一 job 名の conclusion が `success` であることを実測する。推測で flaky 扱いにしない |

**推奨投入単位**: 1 バッチあたり 5 リポジトリ以下に分割し、前バッチの run がすべて完了（`gh run list` で `in_progress` / `queued` が 0）してから次バッチを投入する（バッチ数は `ceil(対象リポジトリ数 / 5)` で導出する）。これは「注意事項」にある `parallel` の並列度指針（並列度を上げるほど CI キューが逼迫する）のリポジトリ横断版にあたる。

一斉投入時に BLOCKED が出た場合は Step 6 の「全チェックが pass に見えるのにマージが進まない場合」の分岐を参照する。

## モデル / effort 割り当て（全文）

| エージェント | model | effort | 根拠 |
|------------|-------|--------|------|
| `plan:issue-tree`（Tree 取得・依存抽出） | sonnet | medium | 本文読解・依存判断。取得そのもの（幅優先・ページ送り・siblingIndex・件数の自己点検）は `scripts/fetch-tree.sh`、エージェントは出力を nodes へ写して封筒を転記するだけ（出力が 1 ページに収まらない大きなツリーは、ホストがページごとに `plan:issue-tree-page-<P>` を起動して読ませる〔#690〕。上限は約 4,500 ノード相当 = 30 ページで、超えると exit 7。exit 7 は取り直さない。当たった試行で打ち切る）。ホストは全欄一致の重複ノードを畳んだうえで型・封筒・件数・ダイジェストを 7 欄から計算し直して照合し、続けて完全性を検査する。失敗は `plan:issue-tree-retry` で 1 回だけ取り直す（スクリプトの失敗は終了コードと理由つきでログ・最終例外に出る。返却値 `treeFetch` に `attempts`・`foldedDuplicates`。Issue #668） |
| `plan:declared-deps-*`（本文の依存宣言の機械抽出） | haiku | low | 定型コマンド出力の転記（判断なし） |
| `plan:out-of-tree-deps-*` / `plan:root-ancestors-<round>`（ツリー外前提の state・ルートの祖先チェーンの機械取得） | haiku | low | 定型コマンド出力の転記（判断なし）。ツリー外の前提がある場合のみ起動。祖先チェーンはラウンドごとにラベルが変わる（`plan:root-ancestors-1` 等、最大 5 ラウンド） |
| `plan:human-result:#N`（`-retry`）（前提の人の作業の結果の機械取得） | haiku（再試行は sonnet） | low | 起動行の実行と封筒の転記（判断なし）。前提を持つ実装ノードの着手前に 1 体（再試行で最大 +1） |
| `plan:skip-labels`（`-retry`）（対象外ラベルの open issue 番号の機械取得） | haiku | low | 起動行の実行と封筒の転記（判断なし）。`args.skipLabels` 指定時のみ 1 体（検査失敗の再試行で最大 +1）。ラベルの数に依存しない |
| `notify-blocked`（ルート issue への待機中 issue のコメント） | haiku | low | 固定の本文を `gh issue comment` で投稿するだけ。`args.notifyBlocked: true` で待ちがあるときのみ 1 回（失敗は非致命） |
| `detect:external-checks`（外部チェック判定） | haiku | low | `repo-scan.sh --mode external-checks` の起動行の実行と封筒の転記（参考値。照合に通らなければ apps: [] で続行。`externalChecks` 明示時と `dryRun` では起動しない） |
| `state:load` / `state:load-verify`（`state.sh verify` の封筒の転記・ページごとに 1 回） / `state:load-fill` / `state:update` / `state:update-batch:<n>` / `state:cleanup` / `state:init-all` / `state:high-water` | haiku（未返却時 sonnet へ 1 回フォールバック） | low | jq の機械処理。StructuredOutput 未返却（例外・null・schema 不適合）が続く場合のみ同一プロンプトで sonnet へ 1 回フォールバックする。`state:load-verify` は読込結果を項目ごとの sha256 で照合する独立エージェント。`state:load-fill` は返らなかったキーをホスト組み立ての jq で 5 件ずつ再取得する（詳細は `references/recovery/state-verify.md`）。`state:update-batch:<n>` は着手できないノードの blocked 記録を 100 件ずつ 1 回で書く（件数に比例して起動しない。後述） |
| `nonce:seed`（境界トークン用 seed 生成） | haiku | low | `/dev/urandom` 読み出しのみ（driver に乱数源が無いため。下記「非信頼データの扱い」2 を参照） |
| `recover:#N`（中断作業の継続可否判断） | （指定なし＝セッション継承） | medium | 計画判断相当（Plan と同じ軸で判断） |
| `plan:#N`（per-issue 計画立案） | （指定なし＝セッション継承） | high | 最も複雑な計画立案 |
| `impl:#N`（実装） | sonnet | medium | 計画に沿った実装（コスト最適化） |
| `review:#N`（独立 Review） | sonnet | medium | 品質・セキュリティ判定 |
| `fix:#N`（修正） | sonnet | medium | 実装系・コスト最適化 |
| `pr-bind:#N`（monitoring 再開前・新規 PR の Merge ループ投入前の PR 照合） | sonnet | low | `gh pr view` の取得値の転記のみ（実在・headRefName・closingIssuesReferences の判定はホスト側） |
| `merge:#N`（CI/レビュー監視・マージ） | sonnet | medium | CI/レビュー判定・マージ可否ゲート |
| `merge:added-files:#N`（新規追加ファイルの衝突ゲートの観測。Issue #658） | haiku（転記ミス・例外・取得失敗のときだけ sonnet で 1 回取り直す） | low | `observe-pr.sh --mode added-files` の封筒の転記のみ（判定はホストの決定的コード） |
| `optin-record-verify:#N`（opt-in テスト記録ゲートの観測。Issue #495 / #603） | haiku（転記ミス・例外・取得失敗のときだけ sonnet で 1 回取り直す） | low | `observe-pr.sh --mode optin-record` の封筒の転記のみ（判定は `classifyOptinRecordGate`。観測できなければ全件不合格 = `blocked`） |
| `optin-record-reverify:#N`（上の観測が合格のときだけの独立な 2 回目。Issue #804） | sonnet（失敗のとき sonnet で 1 回取り直す） | low | 同じコマンドを別の nonce で実行した封筒の転記のみ（1 回目と一致しなければ `blocked`） |
| `merge:fix-overlap:#N`（同じ行への指摘の連鎖ゲートの観測。Issue #910） | haiku（転記ミス・例外・取得失敗のときだけ sonnet で 1 回取り直す） | low | `observe-pr.sh --mode fix-overlap` の封筒の転記のみ（判定はホストの決定的コード。観測できなければ止めずに進む） |
| `merge:failed-checks:#N`（base 側の失敗のゲートの観測。monitor が needs-fix で失敗したチェックを申告したときだけ）・`base-red:recheck:#N`（控えの解除の再観測。控えている間だけ。再観測はラン全体で最大 7 回・1 回の再観測の呼び出しは 1 回） | haiku（転記ミス・例外・取得失敗のときだけ sonnet で 1 回取り直す） | low | `observe-pr.sh --mode failed-checks` / `--mode base-checks` の封筒の転記のみ（判定はホストの決定的コード。観測できなければ止めずに進む） |
| `merge:policy-paths:#N`（方針パスのゲートの観測。Issue #760） | haiku（転記ミス・例外・取得失敗のときだけ sonnet で 1 回取り直す） | low | `observe-pr.sh --mode policy-paths` の封筒の転記のみ（判定はホストの決定的コード。観測できなければ `blocked`） |
| `close:#N`（受入基準確認・クローズ） | sonnet | medium | 受入基準確認・クローズ |
