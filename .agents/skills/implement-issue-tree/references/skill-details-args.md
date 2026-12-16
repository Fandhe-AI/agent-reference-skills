# 引数テンプレートと externalChecks・opt-in テストの宣言

`skill-details.md` から分けた主題別ファイル。引数テンプレート（プレースホルダ全文）・externalChecks の 5 状態と検証・opt-in テストの宣言の全文。 逐語で移した原文で、「前掲」「後述」などは移動前の位置関係を指す。

## 引数テンプレート（プレースホルダ全文）

```json
{
  "scriptPath": "<このスキルディレクトリ>/scripts/implement-issue-tree.js",
  "args": {
    "parent": "<親イシュー番号>",
    "skillDir": "<このスキルディレクトリ（scripts/ の 1 つ上）の絶対パス。切り出したスクリプト（測定・PR の観測）の実行場所。全ランで必須（dryRun: true でも。ツリー取得がスクリプト経由）。形式不正はエラーで停止。Issue #603・#668>",
    "branch": "<マージ先ブランチ（省略時 main）>",
    "parallel": "<並列度 1〜8（省略時 3）>",
    "phaseGate": "<boolean。true でルート直下の子（Phase 親 or leaf）を sub-issues リスト順（siblingIndex）に直列化し、前 Phase の全子孫が merged/closed になるまで次 Phase 配下のノードに着手しない（opt-in。Issue #494）。既定 false は現行動作（post-order 優先度のみ・追い越しあり）を完全に維持する。boolean 以外はエラーで停止>",
    "dryRun": "<boolean。true で状態ファイル・worktree・PR・issue へ一切書かず、着手できる件数・blocked になる件数（ツリー外の前提待ち・phaseGate・下流の内訳）・ツリー外の open な前提 issue の一覧だけを返して終了する（事前見積り。Issue #585）。boolean 以外はエラーで停止>",
    "skipLabels": "<自動実装の対象から外すラベル名の文字列配列（任意・最大 10 件・各 1〜50 文字で制御文字・改行・`,`・前後空白は不可。`:` と空白は可。例: [\"owner:human\", \"owner:joint\"]）。付いた open ノードは着手せず blocked（halt 非カウント）で待たせる。ラベルは付いたノード自身にだけ効き子孫へは継承しない。未指定・[] は現行動作。形式不正は agent を呼ぶ前にエラーで停止。Issue #720>",
    "treeFetchEpoch": "<0〜1000 の整数。任意・既定 0。ツリー取得の検査で止まった run を resumeFromRunId で再開するとき、前回より大きい値にして取得を呼び直す。Issue #894>",
    "notifyBlocked": "<boolean。true で、ツリー外の前提または対象外ラベルで待っている issue があるとき、ラン終了時にルート issue へ 1 回コメントし、返却値に blockedWaiting を足す（opt-in。dryRun では投稿しない）。boolean 以外はエラーで停止。Issue #720>",
    "externalChecks": "<外部チェック App と信頼済み required check context の組の配列（例: [{\"app\": \"sonarcloud\", \"context\": \"SonarCloud Code Analysis\"}]。使用しない場合は []。slug 文字列だけの要素は起動時エラー。context の無い要素はクライアント側自動マージが fail-closed で停止する）>",
    "optinTestCommands": "<人間がラン起動時に明示する、opt-in テストとして実行してよいコマンドの承認一覧（文字列配列・最大 20 件。省略時 []。イシュー本文の <!-- optin-tests: ... --> 宣言はこの一覧と正規化後の文字列完全一致でのみ採用される。1 件でも許可形式外なら起動時エラーで停止。PR #503 codex P0: 本文だけでは新しいコマンドを持ち込めない設計。次節「opt-in テストの宣言」参照）>",
    "orgWorkflows": "<任意。組織の ruleset が workflows 規則だけを掛けている base で autoMerge を通す宣言（例: [{\"path\": \".github/workflows/validate.yml\", \"sha\": \"<40 桁の commit sha>\"}]）。未指定は宣言なしで org 継承 ruleset は辞退。詳細は references/args-reference/check-declarations.md>",
    "aggregateChecks": "<任意。全 PR で起動する workflow の集約ジョブを required にしている base で autoMerge を通す宣言（例: [{\"name\": \"ci-complete\", \"path\": \".github/workflows/ci.yml\", \"sha\": \"<その workflow ファイルの git blob sha>\"}]。最大 10 件。各要素に任意の `pinPaths`〔`.github/workflows` の外の依存を追加で固定する。緩めない〕を足せる）。人が workflow を読んで確かめた版を宣言し、G0 が HEAD・base の `.github/workflows` の tree oid（PR が workflow を変えていないこと）・blob sha と suite の workflow run の path を実測して一致したときだけ、同じ check suite の check-run を client-only から除く。PR が workflow を変えると除外は使えず自動マージは止まる。未指定は宣言なし。詳細は references/args-reference/check-declarations.md>",
    "coveredChecks": "<任意。required の集約 gate が代表する、同じ名前空間の context を client-only から除く宣言（例: [{\"gate\": {\"app\": \"github-actions\", \"context\": \"ai-review / ai-review-gate\"}, \"covers\": [\"ai-review / codex / *\", \"ai-review / local-llm / *\"]}]。最大 5 件）。gate が App ID 束縛で required に載り HEAD で success で PR が .github と pinPaths（任意。gate の判定が依存する .github の外のパス）を変えていないときだけ、covers に一致する同じ App・同じ suite の check-run を G0・checks 段・monitor の CI 完了待ちの判定から除く。未指定は宣言なし。詳細は references/args-reference/covered-checks.md>",
    "autoMerge": "<boolean。true + externalChecks 明示（確定。全 App の信頼済み context 宣言込み）でクライアント側 squash merge を実行する（opt-in。references/automerge-design/delegation-and-client-design.md・references/automerge-design/g0-gate.md の「クライアント側自動マージの設計」節参照）。既定 false / externalChecks 未確定時はマージ可能状態で停止し、マージは GitHub 上で人間が行うか、サーバー側 auto-merge workflow（upstream の docs/implement-issue-tree/auto-merge-sample.yml）+ branch protection に委ねる>",
    "maxResidualWorktrees": "<残置 worktree 総数の上限（0 以上の整数。省略時 100、0 でこの軸のみ上限なし）>",
    "maxResidualWorktreeBytes": "<残置 worktree ディスク使用量の上限（バイト。0 以上の整数。省略時 53687091200 ＝ 50 GiB、0 でこの軸のみ上限なし。件数軸とは独立、Issue #348）>",
    "baseRedGate": "<boolean。既定 false（opt-in）。true なら、PR の HEAD で落ちたチェックが base の最新コミットでも落ちている（観測した証拠がある）ときだけ、fix を呼ばずに blocked で止め新規着手を控える。解除は base の成功の観測だけ。push で CI が起動しないリポジトリでは証拠を得られずほぼ働かない。boolean 以外はエラーで停止>",
    "maxFixes": "<Review と Merge の fix の合計回数の上限（1〜20 の整数。省略時 6）。上限に届いた PR は返却値 strandedPrs で分類 fix-budget-exhausted として返す。範囲外はエラーで停止>",
    "observeRetryWaitSeconds": "<監視が観測の失敗（gh の取得失敗）だけで blocked を返したとき、監視し直す前に待つ秒数（0〜600 の整数。省略時 60）。監視し直すのは 2 回まで。範囲外はエラーで停止>",
    "maxBaseMerges": "<PR が base とコンフリクト（mergeable: CONFLICTING）した際の自動 base 取り込みの回数上限（0〜10 の整数。省略時 3、0 で自動 base 取り込みを無効化しコンフリクトを即 blocked にする）。fixCount とは独立の予算軸（Issue #441）>",
    "agentCallLimit": "<新規着手・monitoring 再開を止める判断に使う、ランタイム上限の想定値（81〜1000 の整数。`securityReview` 有効時は 83〜1000。省略時 1000＝ランタイムの上限。呼び出しそのものは止めない。範囲外・非整数はエラーで停止。Issue #592）>",
    "rateLimitCoreMin": "<REST core の残量の下限（0〜100000 の整数。省略時 500。下回ると新規着手・monitoring 再開を保留し復帰まで有界に待つ。0 でこの軸のゲートを無効化。Issue #1022）>",
    "rateLimitGraphqlMin": "<GraphQL の残量の下限（0〜100000 の整数。省略時 500。0 で無効化）>",
    "rateLimitMaxWaitSeconds": "<上限待ちに 1 ランで使える合計秒数（0〜14400 の整数。省略時 3600。0 は待たずに停止。超えると理由と再開可能時刻を返して止める）>",
    "repo": "<対象リポジトリの owner/repo（例: \"Fandhe-AI/agent-cli-skills\"）。base 取り込み（maxBaseMerges > 0）の worktree routing ガードが期待する owner/repo として使うホスト側明示宣言。未指定時は base 取り込みの自動起動が無効化され、コンフリクトは blocked+quality で終端する（PR #443 codex P0: エージェント自己申告値は信頼境界に使わない）>",
    "models": "<判断を伴う agent のモデルを段階ごとに上書きするオブジェクト（任意）。キーは plan / implement / review / securityReview / fix / prCreate / baseMerge、値は haiku / sonnet / opus / fable。未指定の段階は既定（plan はセッションのモデルを継ぐ・それ以外は sonnet）。オブジェクト以外・未知のキー・許可外の値はエラーで停止>",
    "securityReview": "<true または {\"enabled\": true} で push 前 Review の各ラウンドにセキュリティ専用の Review エージェントを並列に足し、両方の結果を合わせて判定する（opt-in）。未指定・false は現行動作。それ以外の形はエラーで停止>"
  }
}
```

## externalChecks の 5 状態と検証（全文）

**`externalChecks` の 5 状態:**

| 指定 | 意味 | マージ挙動 |
|------|------|-----------|
| 未指定 | 外部チェック構成が**未確定** | 観測結果にかかわらず自動マージを停止し `blocked` で終端する（実装・PR 作成・CI までは進む） |
| `[]` | 「外部チェックを使用しない」と人間が**確定** | 外部レビュー待機をスキップして CI green と未解決スレッドなしのみで判定する |
| `[{"app": "sonarcloud", "context": "SonarCloud Code Analysis"}]` 等（App の一例。外部チェックを使わない標準は `[]`。どの App も同じ規則で判定する。レビューの到着は待たない） | 指定 App + 信頼済み required check context を正とする（観測結果より優先） | 指定した**全 App** について HEAD sha に対する起動を検証する。check-run が 1 件以上ならその全件が許容 conclusion で、かつその App の bot が HEAD sha に付けた CHANGES_REQUESTED が 0 件であること（個別指摘はレビュースレッドとして残るため「未解決スレッド 0 件」ゲートが内容非依存に遮断する。監視側の内容評価は修正ループ用 advisory でありマージ可否の入力ではない）、check-run が 0 件のときに限りフォールバックとして「APPROVED レビューが 1 件以上かつ否定的レビュー 0 件」であることをマージ条件とする。opt-in マージでは G0 が宣言 `context` + App ID の組で required 化を照合する |
| `["sonarcloud"]` 等（文字列だけの要素） | 入力エラー | 起動時に停止し、agent を呼ばない（`{"app", "context"}` 形式へ書き換える） |
| `[{"app": "sonarcloud"}]` 等（context 未宣言） | App は確定するが信頼済み context が**未宣言** | 監視・外部レビュー待機は上と同じ。ただしクライアント側自動マージは fail-closed で停止する（`autoMerge: true` でもマージせず `blocked` 終端。App ID だけの照合では同一 App の無関係な context の required 化でも G0 を通過してしまうため） |

観測ベースの検出は直近 3 件の merged PR しか見ないため、新規導入 App・条件付き起動 App・直近 3 件で実行されなかった App を取りこぼす。「検出なし」が不在の証明にならないのはもちろん、**「検出あり」も集合としての完全性を保証しない**（例: 観測で `sonarcloud` だけを拾い、実際には必須の `codecov` を取りこぼしたまま「確定済み」として codecov の起動確認を省いてしまう）。したがって観測結果は確定情報として扱わず、参考値としてログ・停止理由・返却値に残すだけにする（観測は `externalChecks` 未指定の通常ランだけで行う。明示時と `dryRun` では起動せず、返却値 `externalChecksObserved` は `[]`。Issue #806）。`externalChecks` が配列でない・slug / context の形式不正（context は 1〜255 文字で、制御文字（改行・タブ等）と前後空白のみ不可。GitHub の context には文字種契約がないため文字種は制限せず、matrix 由来の `build [ubuntu]` や日本語を含む context もそのまま宣言できる — シェル / jq への埋め込み安全性は単一引用符リテラル + `jq --arg` の値渡しで保証する）・11 件以上の場合は既定値へフォールバックせずエラーで停止する（`parallel` は性能ノブのため不正値を既定 3 へ落とすが、`externalChecks` はマージゲートの入力であり、誤記を黙って「未指定」や「なし確定」に読み替えるとゲートが静かに弱まるため）。

## opt-in テストの宣言（全文）

### opt-in テストの宣言（任意・既定無効・Issue #495 / PR #503 codex P0）

`#[ignore]` 付きテストや `make e2e-*` のように既定の CI・テストでは走らないテストを受入条件に含むイシューでは、イシュー本文に HTML コメントで宣言することで、マージ前ゲートに「PR 本文へ pass の実行記録があること」を追加できる。宣言が無いイシューでは本節の分岐に一切入らない（プロンプト・判定・PR 本文のいずれも現行と一致する。既定無効）。

**実行を許可するコマンドは `args.optinTestCommands`（人間がラン起動時に明示する承認一覧）が唯一の根拠であり、イシュー本文の宣言だけでは新しいコマンドを持ち込めない**。宣言は正規化後に承認一覧の要素と**文字列完全一致**したものだけを採用し、一致しない宣言・承認一覧が未指定 / `[]` での宣言は実装起動前に `blocked` で停止する（fail-closed）。

宣言の書式（1 マーカー 1 コマンド、最大 10 件。承認一覧側の上限は `args.optinTestCommands` 最大 20 件）:

```html
<!-- optin-tests: make e2e-three-client -->
<!-- optin-tests: cargo test -- --ignored -->
```

マーカーは開始の `<!--` から `-->` までを 1 行に書く。同じ行で `-->` が閉じない開始（本文中の構文の説明を含む）があるイシュー、宣言の合計が 1,000 文字を超えるイシューは、宣言全体が invalid（blocked）になる（後述「Step 1」のツリー取得の段落参照。Issue #802 / #803）。

上記の宣言が採用されるには、`args.optinTestCommands` に正規化後の値と完全一致する要素（例: `["make e2e-three-client", "cargo test -- --ignored"]`）が含まれている必要がある。

要点（全文は [references/optin-tests.md](optin-tests.md)）:

- `args.optinTestCommands` の各要素は起動時に許可形式（許可されたテストランナーとサブコマンド。シェルメタ文字・改行・親ディレクトリ参照・`//`・絶対パス引数を含まない）を検証し、1 件でも外れたら**起動時エラーで停止**する。詳細: [optin-tests.md#承認一覧の許可形式](optin-tests.md#承認一覧の許可形式)
- 宣言が採用されたイシューでは、Implement / 回復 Implement エージェントが各コマンドを実行して `optinTestRuns` を報告する（実行していないものを pass と報告しない。実行できなければ `not-run` と理由）。PR 本文には「## opt-in テスト実行記録」節を、HEAD sha を束縛したマーカー行（`<!-- optin-test-record: <40 桁 sha> <pass|fail|not-run> <コマンド> -->`）で書く。詳細: [optin-tests.md#実行と-pr-本文の記録](optin-tests.md#実行と-pr-本文の記録)
- マージ前（新規マージ経路のみ。`recoveryOnly` では適用しない）に、現在の headRefOid に束縛した pass マーカー行が宣言コマンドごとに 1 件以上・pass 以外が 0 件であることを、読み取り専用の観測エージェントが `observe-pr.sh --mode optin-record` で確かめ、別のエージェント・別の nonce の 2 回目と一致したときだけ合格とする。観測できない・不足があればマージせず `blocked`（`blockedReason: quality`）。post-push fix の実測（`optinFixState`）に非 pass が残っていれば、PR 本文が pass でも不合格。詳細: [optin-tests.md#マージ前の記録ゲート](optin-tests.md#マージ前の記録ゲート)
- 検証済みの headRefOid は期待 HEAD sha として merge-exec へ渡し、merge-exec は自己取得値と一致しなければ `head-moved` で辞退する（マージ許可を広げる入力にはならない）。宣言テストが無いイシューでは merge-exec は不変。詳細: [optin-tests.md#merge-exec-への期待-head-sha](optin-tests.md#merge-exec-への期待-head-sha)

永続化（`optinFixState`）は、post-push fix が push した（`f.pushed === true`）ラウンドごとに `runs`・`headSha` を状態ファイルへ書き込む。書込みは成否を確認し、失敗時は 1 回再試行、それでも失敗すれば `blocked` で fail-closed 終端する。終端経路（`failMergeTerminal`）の状態ファイル更新にも `optinFixState` を含める（含めないと、fix 実行後に別経路で終端したラウンドの実測が失われるため）。復旧手順は [references/recovery/optin-and-tree-fetch.md](recovery/optin-and-tree-fetch.md) を参照。
