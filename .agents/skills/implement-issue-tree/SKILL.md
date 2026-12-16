---
name: implement-issue-tree
description: >
  親イシュー配下のサブイシュー（孫以下の全子孫を含む）を依存順を保ちつつ worktree で並列に自動実装・push 前 review・PR 作成・CI 監視・マージ可能状態化まで一括自動化。
  「イシューツリーを並列実装」「配下のサブイシューをまとめて実装」「ツリー全体を並列で実装して」「イシュー階層を自動開発」で使用。
  per-issue 計画立案（Plan: セッション継承モデル）→実装（Implement: sonnet）の分業。push 前 review（Review 通過後にのみ push・PR 作成して CI を 1 回だけ起動）。
  外部チェック構成は args の externalChecks で明示（{"app", "context"} の組。[] で「なし」を確定・未指定なら自動マージ停止・context 未宣言は自動マージ fail-closed）。
  自動 squash merge は autoMerge: true + externalChecks 明示の opt-in のみ（merge-exec の自己取得再検証 + サーバー側 branch protection 実測が前提。既定 false はマージ可能状態で停止し人間がマージ）。並列度は parallel、依存は dependsOn で制御。
  Phase 単位で直列化するなら phaseGate: true、事前見積りは dryRun: true、人手の issue は skipLabels と notifyBlocked で待たせて知らせる。
  単一イシューの実装は implement-issue、PR レビューは implement-review-pr を参照。
model: sonnet
user-invocable: true
argument-hint: "<親イシュー番号> [マージ先ブランチ（省略時 main）] [並列度（省略時 3）]"
---

# implement-issue-tree

親イシュー番号を指定し、配下のサブイシュー（孫以下の全子孫を含む）を依存順を保ちつつ worktree で並列に自動実装・ローカル diff レビュー・push + PR 作成・CI 監視・マージ可能状態化まで自動化する Workflow を起動する。squash merge は `autoMerge: true` + `externalChecks` 明示（全 App の信頼済み check context 宣言込み）の opt-in ランでのみクライアント側で実行する（references/automerge-design/delegation-and-client-design.md・references/automerge-design/g0-gate.md の「クライアント側自動マージの設計」節参照）。既定（`autoMerge` 未指定 / `false`）ではマージせず停止し、マージは GitHub 上で人間が行う。

この SKILL.md は**手順の骨格と安全上の契約の要点**だけを置く。経緯・判定表・設計根拠は `references/` にあり、SKILL.md から移した本文は主題別の `references/skill-details-<主題>.md`（逐語）の同名の節にあり、索引は [references/skill-details.md](references/skill-details.md)。「詳細」と書いた箇所は必要になったときだけそこを読む。

**詳細の読み方:** `skill-details.md「…」` と書いた節は、索引 skill-details.md の表で置き場のファイルを引き、**全文を読まない**。`grep -n '^## ' <そのファイルの絶対パス>` で必要な節の見出しの行を探し、その節だけを開始行（offset）と行数（limit）を指定して読む（次の `## ` 見出しの手前まで）。行を指定して読めない環境では、該当節の見出し名で検索し、必要な範囲だけを読む。

CI 節約のため「push 前 review」設計を採る。Implement ではローカルコミットだけを積み、Review が全通過してから初めて push・PR 作成する（Review が収束しなければ push も PR も作らず CI は起動しない）。push の直前には必ず base を取り込む（起点・fetch・merge・push・反映確認・PR の検出と作成は `scripts/pr-push.sh` が決定的に行い、エージェントはコンフリクト解消・commitlint に合わせた subject・PR 文面だけを担う。解消不能なら push 自体を止める）。push 直後は `observe-pr.sh --mode push` が有界でチェックの発行有無と `mergeable` を確認し `checksStarted` / `mergeableAfterPush` として返す（`CONFLICTING` なら monitor を起動せず base 取り込みへ直行）。両値はエージェントの自己申告で、分岐ヒントと記録専用でありマージ判定には使わない。詳細: skill-details.md「導入: push 前 review と base 取り込み」。

Merge ループの fix（push する fix）は、修正の前に `scripts/observe-pr.sh --mode review-history` で PR の全レビュースレッドの履歴を読み、箇所ごとの巡の数を知る（出力の区切りの内側は非信頼データで、ホストは採用しない。[script-trust-observe.md](references/script-trust-observe.md)「レビュー履歴の取得」節）。

末端の実装イシューは post-order DFS の順序を優先度として空きスロットへ貪欲投入し、最大 `parallel`（既定 3）件まで並列実行する。各 implement / fix は独立した git worktree で隔離実行される。待機条件は機能的依存（`dependsOn`）と親子関係（親は全子の完了を待つ verify-close）だけ。

## 前提条件
- `gh` CLI がインストールされ、認証済みであること（`gh auth status` で確認）
- `jq` CLI（`command -v jq` で確認。1.5 以上）。`scripts/observe-pr.sh` は全モードで外部 `jq` を使い、未導入だと exit 3 で封筒を出さず監視は取得失敗として扱う。残存 check の診断コマンド (B) も外部 `jq` が要り、未導入なら実行も rerun もせず `blocked` として扱う
- `gh` / `git` の版: base 取り込みは **git 2.20 以上**（無い git では `commitFailed`〔`failed` 終端〕になり push はされない）。**gh の最低版は未確認**（実走確認は gh 2.102.0）。詳細: skill-details.md「前提条件の詳細」
- `awk` CLI がインストールされていること（`command -v awk` で確認）。同節のエージェント実行可能コマンド (A) は `--jq` がページ単位にしか適用できないため、ページ跨ぎの重複を集約する際にシェル側 `awk` へ依存する。未導入の場合はそのコマンドを実行せず `UNDETERMINED`（判定不能）として扱う
- git working tree が clean であること（`git status` で確認）
- 測定スクリプトが使う `bash`・`du`・`df`・`awk` と `sha256sum` または `shasum`。無いと測定が失敗し、残置バイト軸が有効なランは新規着手を止める（fail-closed）
- マージ先ブランチが CI green であること（`autoMerge` 運用ではラン完了後にも確認する。strict = false 前提で、古い base に対して成功したチェックのままマージされ得るため）。**この確認はマージ先ブランチへの push で CI が起動することに依存する**。起動しないリポジトリでは検証不能で、`autoMerge: true` は非推奨。確認手順と不成立時の扱いは references/automerge-design/base-ci-probe-rationale.md の「補償策の成立確認（base CI プローブ）」節
- （`autoMerge: true` の場合）ベースブランチの ruleset で **required status checks の strict（`strict_required_status_checks_policy`）を `false` にしていること**。`true` だと 1 件マージするたびに他の open PR の base が陳腐化し、並列ランが収束しない（G0 は strict を要件にしない。references/automerge-design/branch-protection-strict.md の「strict を G0 の要件にしない理由」節）
- 対象リポジトリへの書き込み権限があること。親と子が sub-issues API で紐付いていること（`create-issue` / `create-issue-tree`）

## 使い方

Workflow ツールで `scriptPath` にこのスキルディレクトリ内の `scripts/implement-issue-tree.js` を指定して起動する。パスは導入形態で異なり、後述の merge-guard hook のパスと**同じ導入形態なら同じルート配下**にある（js と hook は必ず同一のスキルディレクトリに同居する）。3 レイアウト:

- **upstream `skills/` レイアウト**（本リポジトリのソース）: `skills/implement-issue-tree/scripts/implement-issue-tree.js`
- **`.agents/skills/` に vendored**（`npx skills add Fandhe-AI/agent-cli-skills` で導入した downstream）: `.agents/skills/implement-issue-tree/scripts/implement-issue-tree.js`
- **`.claude/skills/` symlink 経由**（実体は `skills/` を指す）: `.claude/skills/implement-issue-tree/scripts/implement-issue-tree.js`

**`args.skillDir`（配布後は呼び出し側が必ず渡す）:** `scriptPath` と同じスキルディレクトリ（`scripts/` の 1 つ上）を**絶対パス**で渡す（例: `/Users/me/repo/.claude/skills/implement-issue-tree`）。切り出したスクリプト（測定・PR 観測・base 取り込み・push・状態書き込み・マージ前検証・worktree 掃除・Recover・ツリー取得・依存抽出・外部チェック観測）の実行場所をここから決める。**全ラン（`dryRun` を含む・named workflow でも）で必須**で、未指定・形式不正（相対パス・`..`・`//`・末尾 `/`・許可外の文字・400 文字超・文字列以外）はエージェントを呼ばず起動時エラーで停止する。**ラン開始時に全スクリプトのハッシュを実ファイルと 1 回照合し（`run-verified.sh --verify-only`）、版ずれ・欠落は何も着手せずに停止する**。サブエージェントは必ずメイン作業ディレクトリ側の `scripts/run-verified.sh` を `bash` で起動し（worktree 内のコピーは使わない）、各スクリプトは起動前に期待ハッシュと照合して不一致・欠落は fail-closed。静的プロンプトは `prompts/<name>.md` を `run-verified.sh --prompt` で sha256 照合してから読む。信頼モデルは [script-trust-model.md](references/script-trust-model.md)。詳細: skill-details.md「args.skillDir の詳細」。

```json
{
  "scriptPath": "<このスキルディレクトリ>/scripts/implement-issue-tree.js",
  "args": {
    "parent": "<親イシュー番号>",
    "skillDir": "<このスキルディレクトリの絶対パス。全ランで必須>",
    "branch": "<マージ先ブランチ（既定 main）>",
    "parallel": "<並列度 1〜8（既定 3）>",
    "phaseGate": "<boolean。Phase 単位の厳密な直列化（opt-in）>",
    "dryRun": "<boolean。何も書かず着手見込みだけ返す>",
    "skipLabels": "<対象外ラベル名の配列（最大 10 件）>",
    "treeFetchEpoch": "<0〜1000 の整数。取得の検査で止まった run の再開用>",
    "notifyBlocked": "<boolean。待機中の issue をルート issue へ通知>",
    "externalChecks": "<[{\"app\": \"<slug>\", \"context\": \"<required check context>\"}]。使わない場合は []>",
    "optinTestCommands": "<opt-in テストの承認一覧（文字列配列・最大 20 件）>",
    "orgWorkflows": "<任意。組織 ruleset の workflows 規則の宣言>",
    "aggregateChecks": "<任意。集約ジョブの宣言>",
    "coveredChecks": "<任意。集約 gate が代表する context の宣言>",
    "autoMerge": "<boolean。クライアント側 squash merge の opt-in（既定 false）>",
    "maxResidualWorktrees": "<残置 worktree 件数の上限（既定 100）>",
    "maxResidualWorktreeBytes": "<残置 worktree バイト数の上限（既定 50 GiB）>",
    "baseRedGate": "<boolean。base 側の失敗のゲート（opt-in）>",
    "maxFixes": "<fix の合計回数の上限（1〜20・既定 6）>",
    "observeRetryWaitSeconds": "<観測失敗時の待ち秒数（0〜600・既定 60）>",
    "maxBaseMerges": "<自動 base 取り込みの上限（0〜10・既定 3）>",
    "agentCallLimit": "<呼び出し数の想定上限（81〜1000・既定 1000）>",
    "rateLimitCoreMin": "<REST core 残量の下限（既定 500）>",
    "rateLimitGraphqlMin": "<GraphQL 残量の下限（既定 500）>",
    "rateLimitMaxWaitSeconds": "<上限待ちの合計秒数（既定 3600）>",
    "repo": "<対象の owner/repo。base 取り込みの routing 期待値（ホスト側の明示宣言）>",
    "models": "<段階別のモデル上書き（plan / implement / review / securityReview / fix / prCreate / baseMerge）>",
    "securityReview": "<true または {\"enabled\": true}。セキュリティ専用 Review を足す（opt-in）>"
  }
}
```

例: 親イシュー `#42` の配下を `main` へ、並列度 3・外部チェック App なし（`externalChecks: []`）で実行する場合（マージ可能状態まで自動で進み、マージは GitHub 上で人間が行う）:

```json
{
  "scriptPath": ".claude/skills/implement-issue-tree/scripts/implement-issue-tree.js",
  "args": { "parent": 42, "skillDir": "/Users/me/repo/.claude/skills/implement-issue-tree", "branch": "main", "parallel": 3, "externalChecks": [] }
}
```

例: 品質を優先して計画を `fable`、実装と fix を `opus` に上げ、セキュリティ専用の Review を `opus` で足す場合（通常の Review・PR 作成・機械的な agent は既定のまま）:

```json
{
  "scriptPath": ".claude/skills/implement-issue-tree/scripts/implement-issue-tree.js",
  "args": { "parent": 42, "skillDir": "/Users/me/repo/.claude/skills/implement-issue-tree", "externalChecks": [], "models": { "plan": "fable", "implement": "opus", "fix": "opus", "securityReview": "opus" }, "securityReview": true }
}
```

プレースホルダの全文（Issue 番号つきの説明を含む）は skill-details.md「引数テンプレート（プレースホルダ全文）」。

### 引数
形式不正は**黙って読み替えず起動時エラーで停止**する（エージェントを呼ばない）のが原則（`parallel` だけは既定 3 へ落とす）。各引数の全文は skill-details.md「引数表（全文）」、仕様は [references/args-reference.md](references/args-reference.md)。

| 引数 | 必須 | 既定 | 要点 |
|------|------|------|------|
| `parent` | 必須 | — | 親（ルート）イシュー番号（`issue` でも可） |
| `skillDir` | 必須 | — | このスキルディレクトリの絶対パス。全ランで必須。不正・未指定は起動時エラー、ハッシュの不一致・欠落は新規着手を止める（fail-closed） |
| `branch` / `parallel` | 任意 | `main` / `3` | マージ先ブランチ（不正な文字はエラー）/ 並列度 1〜8（`1` は実質直列。性能ノブのため、**整数以外・範囲外はエラーにせず既定の 3 へ落とす**例外） |
| `phaseGate` | 任意 | `false` | `true` でルート直下の子を `siblingIndex`（sub-issues リスト順。タイトルは解析しない）に直列化し、前の単位の全子孫が `merged`/`closed` になるまで次に着手しない。合成辺を依存グラフへ足すだけで `monitoring` 再開にも効く |
| `dryRun` | 任意 | `false` | `true` で状態ファイル・worktree・PR・issue へ一切書かず、着手見込み・blocked の内訳（`skippedLabel`・`outOfTree`・`phaseGate`・`downstream` 等）・`preBlocked` を返す。halt・残置上限・CI の結果は含まない |
| `skipLabels` | 任意 | 未指定 | ラベルが付いた open ノードを `blocked`（halt 非カウント）で待たせる（最大 10 件・各 1〜50 文字。ノード自身にだけ効き子孫へ継承しない）。形式不正は agent を呼ぶ前にエラー |
| `treeFetchEpoch` | 任意 | `0` | 取得の検査で止まった run を `resumeFromRunId` で再開するとき、前回より大きい整数（0〜1000）にして取得を呼び直す |
| `notifyBlocked` | 任意 | `false` | `true` で、待ちまたは止まった PR があるときだけルート issue へ 1 回コメントし、返却値に `blockedWaiting` を足す。通知はメインセッションが Step 8 で行う。再実行のたびにコメントが増える |
| `externalChecks` | 任意 | 未指定 | 外部チェック宣言（最大 10 件）。**未指定と `[]` は意味が異なる**（下の 5 状態） |
| `orgWorkflows` / `aggregateChecks` / `coveredChecks` | 任意 | 宣言なし | G0 を通すための**人の宣言**（組織 ruleset の workflows 規則・集約ジョブ・集約 gate が代表する context）。宣言と実測が一致するときだけ通し、不一致・読めない・未宣言は辞退する。PR が `.github` を変えると使えない。詳細は args-reference/check-declarations.md・args-reference/covered-checks.md |
| `optinTestCommands` | 任意 | `[]` | opt-in テストの承認一覧（最大 20 件）。実行許可の**唯一の根拠**。許可形式外は起動時エラー、未指定・`[]` では本文に宣言があっても全件 invalid（fail-closed） |
| `autoMerge` | 任意 | `false` | `true` + `externalChecks` 確定でクライアント側 squash merge を実行する opt-in（「クライアント側自動マージの設計」）。既定・`externalChecks` 未確定・context 未宣言ではマージせず `blocked`（実装・Review・PR 作成・CI 監視・fix は進む）。merge-guard hook 導入リポでは併用できない。boolean 以外はエラー |
| `maxResidualWorktrees` / `maxResidualWorktreeBytes` | 任意 | `100` / 50 GiB | 残置 worktree の件数軸・バイト軸（OR）。超過見込み・観測失敗では**新規着手を停止**（fail-closed。走行中は止めない）。`0` はその軸だけ無効（バイト軸を 0 にすると空き容量の検査も止まるので件数軸を明示する） |
| `baseRedGate` | 任意 | `false` | opt-in。PR の HEAD で落ちたチェックが base の最新コミットでも落ちているときだけ、fix を呼ばず `blocked`（`base-red`）で止める |
| `maxFixes` | 任意 | `6` | Review と Merge の fix の合計回数（`fixCount`）の上限（1〜20）。到達した PR は `fix-budget-exhausted` で `strandedPrs` に載る |
| `observeRetryWaitSeconds` | 任意 | `60` | 観測失敗だけで `blocked` が返ったとき、待って監視し直す秒数（0〜600・2 回まで）。上限で `observe-failed` |
| `maxBaseMerges` | 任意 | `3` | `CONFLICTING` のとき fix 予算を使わず起動する base 取り込みの上限（0〜10）。**`args.repo` が未指定のランでは値によらず起動しない**。上限到達は `blocked`（quality。halt 非カウント）で、人間が base を取り込んで push する |
| `repo` | 任意（base 取り込みなら実質必須） | 未指定 | 対象の `owner/repo`。routing ガードが期待する**人間が明示するホスト側入力**（エージェントの自己申告値は使わない）。未指定なら base 取り込みは行わず conflicting は即 `blocked`。カレントのリポジトリと違えば `dryRun` 以外は着手前に停止する |
| `agentCallLimit` | 任意 | `1000` | 呼び出し数の予算の基準（81〜1000。`securityReview` 有効時は 83〜）。**新規着手・monitoring 再開を止める判断にだけ使い、呼び出しそのものは止めない**（references/agent-call-budget/counting-and-stop.md） |
| `rateLimitCoreMin` / `rateLimitGraphqlMin` / `rateLimitMaxWaitSeconds` | 任意 | `500` / `500` / `3600` | API 残量ゲート。残量が下限を割ったら新規着手・monitoring 再開を保留し、有界に待つ。待ちの合計が上限を超えるなら理由と再開可能時刻を返して止める（返却値 `apiRate`。references/api-rate-limit.md） |
| `models` | 任意 | `{}` | 判断を伴う agent のモデルの段階別上書き。**状態・Tree・monitor・merge-exec・merge-verify・close などの機械的・安全側の agent は対象外**（マージ判定に関わる agent のモデルを呼び出し側が変えられる経路を作らない）。未知のキー・許可外の値はエラー |
| `securityReview` | 任意 | `false` | opt-in。push 前 Review の各ラウンドにセキュリティ専用の Review を並列に足す。どちらかが `blocked` なら `blocked`、どちらかが `needs-fix` ならそのラウンドは通らず、fix へ指摘のある側の指摘をすべて渡す。有効時は呼び出し数の目安と使い捨て worktree の予約が増える。PR 作成時・Merge の base 取り込みには足さない |

**`externalChecks` の 5 状態:**

| 指定 | 意味 | マージ挙動 |
|------|------|-----------|
| 未指定 | 構成が**未確定** | 観測結果にかかわらず自動マージを停止し `blocked`（実装・PR 作成・CI までは進む） |
| `[]` | 「外部チェックなし」を人間が**確定** | 外部レビュー待機をスキップし、CI green と未解決スレッドなしのみで判定する |
| `[{"app", "context"}]` | 指定 App + 信頼済み context を正とする | 全 App の HEAD sha に対する check-run の起動を検証する（1 件以上なら全件が許容 conclusion かつ bot の CHANGES_REQUESTED が 0 件。0 件のときだけ APPROVED レビューのフォールバック）。G0 が `context` + App ID の組の required 化を照合する |
| 文字列だけの要素（`["sonarcloud"]`） | 入力エラー | 起動時に停止し agent を呼ばない |
| `[{"app": "…"}]`（context 未宣言） | App は確定・context が**未宣言** | 監視・待機は動くが、クライアント側自動マージは fail-closed で停止（`autoMerge: true` でも `blocked`） |

観測ベースの検出（直近 3 件の merged PR）は参考値で、完全性を保証しない。`externalChecks` の形式不正・11 件以上は既定値へ落とさずエラーで停止する（マージゲートの入力であり、誤記を黙って「未指定」「なし確定」に読み替えるとゲートが静かに弱まるため）。全文: skill-details.md「externalChecks の 5 状態と検証（全文）」。

### opt-in テストの宣言（任意・既定無効）
`#[ignore]` 付きテストや `make e2e-*` のように既定の CI では走らないテストを受入条件に含むイシューは、本文に HTML コメント `<!-- optin-tests: <コマンド> -->`（1 マーカー 1 コマンド・1 行で閉じる・最大 10 件）で宣言すると、マージ前ゲートに「PR 本文へ pass の実行記録があること」を足せる。宣言が無いイシューでは本節の分岐に一切入らない。

**実行を許可するコマンドは `args.optinTestCommands`（人間がラン起動時に明示する承認一覧）が唯一の根拠で、本文の宣言だけでは新しいコマンドを持ち込めない。** 宣言は正規化後に承認一覧と**文字列完全一致**したものだけを採用し、一致しない宣言・承認一覧が未指定 / `[]` での宣言は実装起動前に `blocked` で停止する（fail-closed）。`-->` が閉じない開始や、宣言の合計 1,000 文字超のイシューは宣言全体が invalid（blocked）になる。

- 採用された宣言は Implement / 回復 Implement が実行して `optinTestRuns` を報告する（実行していないものを pass と報告しない。できなければ `not-run`）。PR 本文に HEAD sha を束縛したマーカー行 `<!-- optin-test-record: <40 桁 sha> <pass|fail|not-run> <コマンド> -->` を書く。
- マージ前（新規マージ経路のみ）に、現在の headRefOid に束縛した pass マーカー行が宣言コマンドごとに 1 件以上・pass 以外が 0 件であることを、読み取り専用の観測エージェントが `observe-pr.sh --mode optin-record` で確かめ、別エージェント・別 nonce の 2 回目と一致したときだけ合格とする。不足・観測不能は `blocked`（quality）。post-push fix の実測（`optinFixState`）に非 pass が残っていれば不合格で、書込みに失敗すれば `blocked` で fail-closed 終端する。**`optinFixState` を削除・改変して latch を迂回する手順は用意しない。**
- 検証済みの headRefOid は期待 HEAD sha として merge-exec へ渡し、一致しなければ `head-moved` で辞退する。

詳細: [references/optin-tests.md](references/optin-tests.md)・復旧は [references/recovery/optin-and-tree-fetch.md](references/recovery/optin-and-tree-fetch.md)・全文は skill-details.md「opt-in テストの宣言（全文）」。

### 自動マージのサーバー側委譲と merge-guard hook（deny 専用・best-effort）

**クライアント側の自動マージは `autoMerge: true` + `externalChecks` 確定（全 App の信頼済み context 宣言込み）の opt-in ランでのみ実行する**（次節参照。opt-out 既定ではマージしない。auto-merge の予約（arm）は提供しない）。merge-guard hook は deny 専用（承認境界ではなく、迂回可能な best-effort の攻撃面削減）。

詳細: [references/automerge-design/delegation-and-client-design.md](references/automerge-design/delegation-and-client-design.md)

### クライアント側自動マージの設計（重要）

opt-in ランのクライアント側マージは、未信頼のレビュー本文を読む monitor の虚偽出力による未承認マージ誘導に対して次の 3 層で対処する: (1) monitor 出力のマージ経路からの分離、(2) merge-exec の自己取得再検証、(3) G0 = サーバー側強制の実測。G0 は required checks の bypass 不能性（ruleset の `bypass_actors` 空。classic branch protection のみは `classic-unsupported` で辞退）・レビュースレッド解消の必須化・合格判定対象チェック context の required 化（client-only チェックの不在）・外部チェック App の宣言 context + App ID 組束縛の required 化・required checks 全エントリの発行元 integration_id 束縛（同名 commit status 偽装の遮断。検証できなければ `issuer-unbound`）まで確認し、確認できなければ `server-enforcement-missing` で `blocked` 終端する。これにより共有 gh 認証のどのエージェントが直接マージを試みてもサーバーが同条件で拒否する構成を前提化する。

詳細: [references/automerge-design/delegation-and-client-design.md](references/automerge-design/delegation-and-client-design.md)・[references/automerge-design/g0-gate.md](references/automerge-design/g0-gate.md)

### branch protection（マージ判定の本体。人間マージ・サーバー側 auto-merge の両運用で必要）

対象ベースブランチには**サーバー側 branch protection / ruleset を設定することを強く推奨**する（ランタイムゲートではなく運用推奨）。compromised なローカルエージェントもサーバー側ルールは迂回できない。

詳細: [references/automerge-design/branch-protection-strict.md](references/automerge-design/branch-protection-strict.md)

## Codex で実行する

Codex には Workflow ランタイムが無いため、同梱のランナー `runner/run.mjs` が同じ生成物を Node で評価し、`agent()` を `codex exec` のエージェントで動かす。ホストの判断は Workflow 版と同じで、下の「フロー」と上の引数の意味もそのまま使える。起動は対象リポジトリのメイン worktree で `node <skillDir>/runner/run.mjs --tool codex --args <args.json>`（まず `--dry-run`）。前提・終了コード・autoMerge の前提・ガードの限界・ログの片づけは [references/runners.md](references/runners.md)、内部の詳細は [runner/README.md](runner/README.md) を参照する。OpenCode は未対応（`--tool opencode` は終了コード 3）。

## フロー

### Step 1: ツリーを取得して依存グラフ付き実行キューを構築する（Tree）

親イシュー配下の全ツリーを最下層まで取得し、post-order DFS で実行キューを構築する。取得は `scripts/fetch-tree.sh` が決定的に行い（`gh api` の GET のみ・幅優先・sub-issues のページ送り・closed ノードも `subIssuesTotal > 0` なら貫通・各子に `siblingIndex` を付与・親ごとに「取得した子の数 == `subIssuesTotal`」を自己点検し不一致・番号重複は exit 6）、`plan:issue-tree` エージェントは出力の TSV（number / parent / siblingIndex / state / subIssuesTotal / title / optinTests の 7 欄）を `nodes` へ写して封筒を転記するだけで、各 open イシューの本文を読む `dependsOn` の判断だけがエージェントに残る。

- **ホストの照合（fail-closed）**: `failure` 申告 → 重複の畳み込み → 型・値域 → 封筒（nonce・sha256・入力束縛）→ 件数とダイジェスト → 完全性。落ちたら `plan:issue-tree-retry` で 1 回だけ取り直し、2 回目も失敗したら Workflow を停止する（取り損ねたノードを leaf と誤認して配下を黙って未実装にしない）。止まった run の再開は `args.treeFetchEpoch` を前回より大きくする。検査値は書き写しの誤りを検出するが悪意あるエージェントの捏造は防がないため、ツリーの内容はマージ・push・削除の根拠にしない（[script-trust-tree-human.md](references/script-trust-tree-human.md)「ツリー取得」節）。
- **大きなツリー**: 出力が 1 ページ（20000 バイト）を超えるときは、ページごとに別のエージェントで `--page` を実行させて照合・連結し、`--release` で片づける。30 ページ超は exit 7 で着手前に停止する（`parent` に Phase 親を指定して分けて実行する）。
- **opt-in 宣言の抽出**: `fetch-tree.sh` が本文の `<!-- optin-tests: ... -->` を機械抽出して第 7 欄に出す。許可文字外は `?` に置き（invalid = blocked）、閉じない宣言・1 ノード合計 1,000 文字超は `["?"]` にする（黙って切り詰めて valid にしない）。
- 続いて直前 3 件の merged PR の check-runs から外部チェック App を観測する（`externalChecks` 明示ランと `dryRun` では観測しない）。**観測結果は参考値であり構成の確定情報ではない**。確定は `args.externalChecks` の明示入力で行い、明示がなければ Merge で自動マージを停止する。

実行キューと依存グラフの構築ルール:
- 同一親内のサブイシューは `siblingIndex` で並べ、子がすべて完了してから親を処理する（親ノードは verify-close）。closed 済みはスキップし、人手マージで自動 close した `blocked` / `monitoring` の実装ノードは、PR のマージ済みを確認できたときだけ worktree を破棄して `merged` へ更新する（references/recovery/worktree-sweep-recover.md の「closed 後始末」）。closed の子の配下に open の子孫があれば、親の verify-close はその完了も待つ
- `dependsOn` には「機能的に先行完了が必須」の番号のみを入れる。Tree エージェントの判断に加えて、本文の依存宣言（依存見出し節の行頭の `#N`・`Depends on #N` / `Blocked by #N`・兄弟のタスク ID を指す先行記述）を機械抽出して**和集合**を取る（`plan:declared-deps-*`。取りこぼしの下限）。コードフェンス・引用・インラインコード・HTML コメント内、関連・参考・否定の行は除外する。欠落・契約違反は 1 回だけ再試行し、なお欠落すればラン開始前に停止する（fail-closed）。祖先への `dependsOn` は無視する
- **ツリー外の前提イシューを待つ（fail-closed・既定で有効）**: ツリー外の番号は毎ラン state だけを機械取得する（本文は読まない）。open の前提を持つイシューは着手せず `blocked`（halt 非カウント）にし、それを `dependsOn` に持つ後続も待たせる。state を取得できなかった番号は open 扱いで待つ。前提を close したあと同じ args で再実行すると着手する
- **却下・取りやめで閉じた前提は完了と扱わない（fail-closed）**: 前提が closed でも close の理由が `not planned`・`duplicate`（それ以外・取得できない値も）なら解消と扱わず、依存する open ノードを `blocked` にする。`completed`・空と PR の MERGED は解消。親の verify-close が子を待つ辺には使わない
- **対象外ラベルを待つ（`args.skipLabels`）**: ラベルが付いた open ノードは Plan / Implement を起動せず `blocked`（halt 非カウント）で待たせ、後続も待つ。ラベルは毎ラン `scripts/repo-scan.sh --mode skip-labels` で取得し直す。**取得できないラベルが 1 つでもあれば、ノードごとの処理の前にランを停止する**（fail-closed。`stoppedBeforeStart: true`・`reason: 'skip-labels-unavailable'`。API 上限が原因なら復帰まで待って取り直す）。存在しないラベルは警告して `skippedLabels.absent` に出す
- **人の作業の結果の判定**: 前提のうち `owner:human` が付いた close 済みの issue は、着手前に `scripts/human-result.sh` が結果を決まった規則で読む。assignee かつ OWNER / MEMBER / COLLABORATOR のコメントの最新 1 件で、1 行目が厳密に `結果: 成功` のときだけ成功。失敗・未実施・書式外・コメントなし・取得失敗は着手せず `blocked`（halt 非カウント。`blockedWaiting.humanResult`）で待つ。同じ gh 認証の構成では「人が書いたこと」は保証されないため、人の判断そのものが要る結果は人が反映まで確認する
- 依存グラフに循環があれば DFS で検出し、循環を構成する非ツリー辺（`dependsOn`）を除去する
- 依存ブロックは各周回で再判定する。**halt（3 イシュー連続で完了できなかった場合の新規着手停止。Step 8）発生前に限り**、前提がラン中に外部完了（CLOSED / MERGED）した場合は同一ラン内で下流を再判定して着手する。halt 後はプローブと状態記録のみで新規着手は再開しない（halt は自動解除しない）
- **既定（`phaseGate` 未指定 / `false`）では `siblingIndex` は post-order の優先度に過ぎず**、並列ランでは後続 Phase の leaf が追い越して投入され得る。sub-issues リスト順を**厳密に**保証したい場合は `phaseGate: true` を使う

詳細（取得・ページ送り・抽出規則・ツリー外前提・skipLabels・人の作業の結果の全文）: skill-details.md「Step 1 ツリー取得と依存グラフ（全文）」。

### Step 2: 中断作業の回復可否を per-issue で判断する（Recover）

各末端イシューに着手する前に、残骸 worktree / ブランチが存在するかを確認する。**既存作業がなければ Recover をスキップして Plan へ進む**。ある場合は Recover phase（セッション継承モデル）が継続できるかを判断し、どちらかへ分岐する。

- **continue（継続）**: 既存 branch を checkout し、回復ブリーフ（done / remaining / broken）を Implement へ渡して続きから実装する（Plan はスキップ。必ず Implement → Review → Merge を経由する）
- **discard（破棄）**: 既存 worktree と branch を削除し、通常の Plan → Implement で再実行する

判断軸は Review とは別で、「この途中作業から継続するのが妥当か」を見る（未完成でも方向が妥当なら continue）。未 commit 変更は WIP commit として branch へ退避してから worktree を削除するため、どちらの経路でもデータを失わない。対象ブランチの解決・WIP commit・`origin/<base>` の取得・差分の有無は `scripts/recover-prep.sh` が決定的に行い、エージェントに残るのは判断と回復ブリーフの作成だけ。削除後は reflog に残らないため、`worktree-remove.sh` は消す前のブランチ先頭 sha を結果に出し、ホストがログに残す。

**削除ゲート（continue / discard 共通）**: Recover エージェントの `wipCommitted` は自己申告で騙られ得る。worktree の削除は次の 2 条件を**両方**満たす場合にのみ実行する。(1) **申告ゲート**: `wipCommitted: true` を返している。(2) **事実ゲート**: 削除と同じプロセスで動く `scripts/worktree-remove.sh remove --mode discard` が、未 commit 変更も初期化済み submodule も無いことを確認し、`--force` なしで削除できている（lock した Claude Code のセッションが生きている場合も保持する）。どちらか一方でも満たさない場合、または掃除自体が失敗した場合は worktree / branch を削除せず `failed` で保全する（fail-safe。次回ランの Recover が再判断する。旧 worktree の掃除と状態遷移を戻り値で確認できなければ先へ進まない）。detached worktree の付け直しなどの詳細: skill-details.md「Step 2 回復（全文）」・[references/recovery/state-verify.md](references/recovery/state-verify.md)。

### Step 3: イシューごとに実装計画を立案する（Plan）

各 末端イシューを実装する前に、セッション継承モデルのエージェントで実装計画を立案する（worktree なし・読み取りのみ）。計画は Implement エージェントへ引数で渡す（worktree 跨ぎのファイル参照を避けるため）。

**Recover phase で continue 判定が出た場合は Plan をスキップ**し、回復ブリーフを受け取った Implement エージェントが既存 branch から直接実装を続行する。

計画には以下を含める:
- 背景・目的（イシューが解決する課題）
- 対象ファイル・変更箇所（パスと変更内容の概要）
- 実装ステップ（順番に実行可能な具体的手順）
- 検証方法（ビルド・lint・テスト・動作確認の手順）
- OWASP Top 10 観点のセキュリティ考慮事項

計画エージェントが異常終了または計画本文が空の場合は、該当イシューを `failed` として記録して次へ進む。

### Step 4: 末端イシューを worktree 隔離で並列実装する（Implement）

末端の実装イシューを post-order DFS 順を優先度として空きスロットへ貪欲投入し、最大 `parallel`（既定 3）件まで並列実行する。各 implement / fix は**独立した git worktree** で隔離実行される。**ここでは push も PR 作成も行わない**（Review 通過後にまとめて 1 回だけ行う）。

各イシューの処理（Step 3 の計画に従う）:
0. **worktree routing ガード**（最初）: `git remote get-url origin` とイシュータイトル照合で、正しいリポ・イシューか確認する
0b. **既存 PR・リモートブランチの確認**（中断再開・重複 PR 防止）: open PR があればそのブランチを取得して続きから作業し、無ければ `<type>/<N>-<short-name>` のリモートブランチを探して再利用する（`origin/<base>` から作り直さない）。どちらも無いときだけ新規ブランチを作る
1. 隔離 worktree で `git status` が clean か確認し、差分があれば作業せず失敗を返す
2. 指定ブランチから作業ブランチを作成する（ブランチ名にイシュー番号を含める。0b で既存ブランチを取得したときはスキップする。`origin/<base>` から `checkout -B` し直すと push 済みコミットを失う）
3. **渡された計画に従って実装する**。対象リポジトリの delegation ルール・専門サブエージェントがあれば役割単位で委譲する。コメントは役割・契約・理由（コードから読めない why）だけを短く書き、経緯はコミット・PR 本文へ書く（目安は doc 本文 5 行・ファイル冒頭 15 行・関数内 3 行。`.claude/rules/code-comment-style.md` があればそれに従う）
4. 対象リポジトリの CLAUDE.md・rules・テスト実行規約に従いビルド・lint・テストを通す。失敗したら根本原因を調査してから修正する（同一箇所で 3 回失敗したら `blocked` として記録し報告する）
4b. **opt-in テスト宣言がある場合のみ**: 宣言コマンドごとに実行前確認 → 単一コマンドとして実行（`sh -c` / `eval` 禁止）→ `pass` / `fail` / `not-run` を報告する。実行していないものを `pass` と報告してはならない
5. OWASP Top 10 観点でセキュリティチェックを実施し、問題があれば修正してから次へ進む
6. `create-commit` スキルに従い Conventional Commits で**実装コミットを 1 つ**作成する。コミット前に対象リポの commitlint 設定を**読み取って** `type-enum` / `scope-enum` を確認し、許可された値のみを使う（該当 scope が無ければ省略）。**scope にイシュー番号を置かない**（`scope-enum` を持つリポで必ず落ち、Review 3 巡を消費した後の push で初めて検出される）。紐付けは footer の `Refs #<N>` と PR 本文の `Closes #<N>`。base 取り込みマージコミットの subject も同じ手順で決める（拒否されたら `git merge --abort` して push せず fail-closed）
7. **push・PR 作成はここでは行わない**。追跡ファイルの未コミット変更があれば `git add -u` で追加コミットとして積み（amend しない）、`git checkout --detach` でブランチを worktree から外して終了し、Review へ渡す（Review の fix は別の隔離 worktree で detached HEAD のまま作業・コミットし、コミット後にだけブランチへ付けて `git merge --ff-only` で進め、直ちに detach する）

詳細: skill-details.md「Step 4 実装の手順（全文）」。

### Step 5: push 前のローカル diff を独立レビューする（Review）

Implement 完了後・push 前に、worktree 隔離で独立 Review エージェントを起動してローカル diff をレビューする。**push・PR 作成は行わず**ローカルコミットだけを対象にし、Review エージェントは**修正を行わず判定のみ**を担う（収束しなければ CI は一切起動しない）。

レビューは 2 段階: **①仕様準拠**（要件・受け入れ条件の充足・out-of-scope の混入・計画どおりか）→ **②コード品質**（可読性・重複・設計・OWASP Top 10）。詳細は `implement-review` スキル。`args.securityReview` 有効時は **③セキュリティ専用の Review** を各ラウンドで並列に起動し、ホストが両方を合わせて判定する（互いの結果は見せない。PR 作成時と Merge の base 取り込みには足さない。詳細: skill-details.md「Step 5 Review（全文）」）。

レビュー条件:
- `git checkout --detach <branch>` でローカルブランチを detached HEAD として取得する（`origin/<branch>` は push 前のため存在しない）
- レビュー直前に `git fetch origin <base-branch>:refs/remotes/origin/<base-branch>` を **必ず 1 回実行**して比較基準を最新化する（ref の存在有無で分岐しない）。**保存先を明示した refspec を使う**（取得元だけを与えた形は `FETCH_HEAD` を更新するだけで remote-tracking ref の更新を保証せず、解決に失敗して実施可能なレビューを `blocked` で落とす）
- `git diff origin/<base-branch>...HEAD` でローカル diff を確認する（3 点ドットのため比較点は分岐点に固定される）。fetch に失敗した場合・fetch 後も解決できない場合はレビューを実施せず `state: "blocked"` / `highestSeverity: "none"` で fail-closed 終端する（`needs-fix` / `critical` は使わない。無関係な修正試行で修正予算を消費させないため）
- **Low（要改善）含む指摘が 1 件でも `needs-fix`**。指摘なしなら `ok`

`ok` なら push + PR 作成（Step 5.5）を経て Merge へ進む。`needs-fix` なら fix エージェントで**ローカルに再コミット**し再レビューする（push しない）。**Review は最大 3 回**で（読了トークン `promptToken` の欠落〔不一致は除く〕は failed にせず同じラウンドを 1 回だけ呼び直す。回数に数えず 1 issue で 1 回まで）、最終回の `needs-fix` では fix を行わず収束失敗とする（fix は実質最大 2 回）。3 回で収束しない場合は**push も PR 作成も行わず** `blocked` として記録して次へ進み、残置 worktree・branch・最終指摘をレポートへ集約する（再実行は Recover → 通常 Implement から。[report-format.md](references/report-format.md)・[recovery/resume-flow.md](references/recovery/resume-flow.md)）。

Review / Merge の fix は `fixCount`（上限 `args.maxFixes`。既定 6）を共有する。base とのコンフリクト解消は `fixCount` を消費せず、独立予算 `baseMergeCount`（上限 `maxBaseMerges`。既定 3）で管理する。

### Step 5.5: Review 通過後に push + PR を作成する（PR Create）

Review が全通過（`ok`）した後にのみ実行する。この push が CI トリガーになる（push は 1 回のみ）。

```bash
# Review 通過後にはじめて push する（CI がここで起動する）
git push origin <branch>

# PR 作成（Closes でイシューと紐付け）
gh pr create \
  --base <branch> \
  --title "feat: イシュータイトル" \
  --body "$(cat <<'EOF'
## Summary
- 実装内容の要約

Closes #<N>
EOF
)"
```

- opt-in テスト宣言がある場合は、body に「## opt-in テスト実行記録」節（HEAD sha を束縛したマーカー行）も追記し、この push 前に base 取り込み後の HEAD に対して宣言テストを再実行する（転記しない）。
- **既存 open PR の再利用**: push 成功後・`gh pr create` の前に `gh pr list --state open --head <branch> --json number,baseRefName,headRefOid` で必ず確認する。再利用は**両方**満たすときだけ: `baseRefName` が指定 base と一致し、`headRefOid` が push したブランチ先端 sha（`refs/heads/<branch>`、無ければ `refs/remotes/origin/<branch>` から解決。隔離 worktree で動くため `git rev-parse HEAD` は使わない）と一致する。満たさない open PR しか無ければ再利用も新規作成もせず `prNumber: 0` と理由を返して停止する。
- 再利用で本文へ `Closes #<N>` を追記するとき、**既存本文をシェルコマンド文字列・HEREDOC へ埋め込んではならない**（本文は未信頼データで、HEREDOC 終端文字列を仕込まれると後続行が任意コマンドとして実行される）。`gh pr view <N> --json body --jq .body > "$f"` でファイルへ落とし、`grep -qF` で確認のうえ `printf` / 固定テンプレートの追記だけを行い、`gh pr edit <N> --body-file "$f"` で更新する。
- PR 作成が失敗したら `failed` として `branch` を保存する（次回は Recover を起動。push 済みコミットは rebase・amend・reset・squash で書き換えない。diverged のままなら両 sha を note に残して `blocked`〔halt 非カウント〕）。

詳細: skill-details.md「Step 5.5 PR 作成（全文）」。

### Step 6: CI / 外部チェック監視・レビューコメント解決確認・squash merge する（Merge）
`scripts/observe-pr.sh --mode checks --until settled`（`gh pr checks --watch` の置き換え）で CI の完了を待ち、以下の全条件を満たした場合のみ squash merge する。完了待ちが終わった（`met`）だけで合格にせず、封筒の件数（`passed` / `pending` / `failed` / `total`）で全チェックの結論を確認する。pending が残ったまま `exhausted` なら `timeout`、`failed` があれば fix へ渡す。

**マージ実行条件:**
1. **CI 全 green**: 全チェックが success / neutral / skipped で完了し、failure / cancelled / timed_out と pending / queued / in_progress が 0 件、かつ**チェック総数が 1 件以上**（0 件は green とみなさず、監視側は最大 10 分の再確認後に `blocked`〔quality〕、merge-exec 側は `checks-not-green` で辞退する）。**例外**: `OPEN` かつ `mergeable: CONFLICTING` は 0 件でも `conflicting`（base 取り込み専用エージェント）へ回す。`UNKNOWN` は算出待ちで `CONFLICTING` と扱わない。autoMerge ランでは required context が HEAD 上に揃うまで `ready` を返さない（最大 10 分の有界待機の後 `timeout`）。
2. **外部チェック指摘なし**（または `externalChecks: []` で「なし」を確定）: 構成を確定できない場合・確定済み App について HEAD sha に対する合格の根拠（許容 conclusion の check-run、または APPROVED レビュー）を確認できない場合はマージしない（「緑」ではなく「**存在し**かつ緑」が条件）。
3. **未解決レビューコメントなし**: GraphQL で全スレッドが resolved 済みであること（`reviewThreads` は 100 件超をページネーションで全件取得する。`pageInfo.hasNextPage` が false になるまで `after: $cursor` で繰り返す）。

**resolve を実行してよいのは Merge ループの fix エージェント（push する版）のみ**: (a) push 成功直後は自分が修正対応したスレッド（monitor 出力由来・host 検証済みの threadId に限る。fix が自分でスレッド一覧を再取得して対象を広げることは禁止）を、`scripts/reply-resolve.sh`（`run-verified.sh` 経由）で sha とブランチ名だけの定型の対応報告を返したうえで resolve する（返信に失敗したスレッドは未解決のまま残す。反論・議論のコメントは禁止）。(b) push なしラウンドの許可リストは、monitor の自己申告を host が裏取りできないため**現状は常に空（恒久的に不成立）**で、成立するのは (a) のみ。monitor / merge-exec / merge-verify / Review ループの fix は resolve を実行しない。fix 不能・スコープ外と判断したコメントは resolve も Issue 化もせず、[out-of-scope-support.md](references/out-of-scope-support.md) の手順で PR 本文の「対象外（out-of-scope）」節に記録する（未解決のまま残り、人間が resolve しない限り blocked → 最終レポート）。**P0/P1 相当・セキュリティ上の指摘は「対応不要・スコープ外」の記録のみで済ませてはならない**（修正するか、修正不能なら blocked としてユーザー判断へ）。

**merge 前の追加ゲート**（観測は `observe-pr.sh --mode …` の封筒をホストが照合する）: opt-in テスト記録ゲート（pass マーカー行を現在の headRefOid に束縛して確認。不足は `blocked`）・方針パスのゲート（`policy-paths`。`fixCount > 0` の PR で `.github/workflows/`・`.github/actions/`・`CODEOWNERS` の変更が計画の許可に無ければ `blocked`。観測できなければ飛ばさず `blocked`）・同じ行への指摘の連鎖ゲート（`fix-overlap`。連続 2 回で fix を止めて `blocked`）・新規追加ファイルの衝突ゲート（`added-files`。観測の失敗は飛ばして進む）。詳細: skill-details.md「Step 6 追加ゲート」。

**クライアント側の自動マージは opt-in ランでのみ実行する**（references/automerge-design/delegation-and-client-design.md・references/automerge-design/g0-gate.md の「クライアント側自動マージの設計」節）: `autoMerge: true` + `externalChecks` 確定のランでは、monitor の `ready` 後に merge-exec が `scripts/merge-gate.sh` で HEAD sha を取得・固定して全条件（checks・未解決スレッド数・外部チェック起動・G0）を独立再検証し、`gh pr merge --squash --delete-branch --match-head-commit <自己取得 sha>` を実行する。さらに merge-verify の独立確認（`state=MERGED` + sha の完全一致）を通ったときだけ `merged` 終端する。**monitor の出力（`ready` / `headSha`）はマージ経路の入力に使われない。** G0 を確認できないリポジトリは `server-enforcement-missing`（classic のみは `classic-unsupported`）で `blocked` 終端する。opt-out（既定）・`externalChecks` 未確定・context 未宣言のランは新規マージを行わず、PR をマージ可能状態のまま `blocked`（quality）+ `pr` 保持で終端し、merge-exec は `gh pr merge` を含まない回復専用経路（recoveryOnly）に固定される。マージ済み PR のクローズ回復（already-merged）は両モードで通る。

**採らない方式**: hook で grant を発行して許可する方式は、monitor が未信頼本文を読みつつ merge-exec と同じ gh 認証を共有し grant を自作できる（grant 偽造）ため承認境界を作れず採らない。merge-guard hook は deny 専用（best-effort）で、**実際にマージを止めるのは opt-out 既定の fail-closed とサーバー側 branch protection**。opt-in ランでも G0 が同条件を実測確認できない限りマージしない。詳細: skill-details.md「Step 6 クライアント側自動マージの契約と採らない方式」。

**監視・マージ実行・独立確認の 3 エージェントの分離**（権限の剥奪ではなく**コンテキスト分離**。未信頼テキストをマージ実行主体へ入れない）:
- **monitor**: `state`（`ready` / `needs-fix` / `unresolved-comments` / `timeout` / `blocked`）と `headSha` を返す助言的判定のみ。未信頼のレビュー本文を読むため、`gh pr merge` / `gh issue close` / `gh pr edit` / resolve の権限を持たない。観測と待機は `scripts/observe-pr.sh`（1 行 JSON 封筒。取得失敗は `err: 1` で 0 件に倒さない）。ホストが採用するのはチェック総数だけ（[script-trust-model.md](references/script-trust-model.md)）
- **merge-exec**: レビュー本文・Issue 本文・**チェック名**・リポジトリ内ファイルを一切読まない。マージ直前の検証は `merge-gate.sh` が行い、`ok` のときだけ squash merge。HEAD sha は自身の観測から取得・固定し（monitor から受け取らない）、`--match-head-commit` で TOCTOU を塞ぐ。issue のクローズを確認できなければ `merged` にしない
- **merge-verify**: `merged: true` を未検証の出力として扱い、別コンテキストの読み取り専用エージェントが返す `state` と HEAD をホストが再検証する（`MERGED` と監視時点 HEAD sha の一致）。裏付けられなければ `blocked`（quality）にし、worktree 削除・後続の解放は行わない

merge-exec の辞退理由（`head-moved` / `checks-not-green` / `merge-failed` → 再監視、`unresolved-threads` → fix、`not-mergeable` → `conflicting`、`wrong-target` / `pr-closed` / `external-review-missing` / `issuer-unbound` / `server-enforcement-missing` → blocked 等）の全写像: skill-details.md「Step 6 監視・マージ実行・独立確認の分離」。

**外部チェック待機:** `externalChecks` 未指定 → CI にかかわらず `blocked`（既に MERGED の PR のクローズ回復だけ回復専用 merge-exec で可）。`[]` → 待機をスキップ。外部チェック App → HEAD sha に対する check-run の**起動そのもの**を確認し、0 件なら最大 10 分待って再確認、なお 0 件なら `blocked`（フォールバックは「`APPROVED` が 1 件以上、かつ `CHANGES_REQUESTED` / `COMMENTED` / `PENDING` が 0 件」のときだけ。否定的レビューが `APPROVED` と併存すれば不合格）。取得は `--jq` で件数・状態 enum のみへ正規化し（チェック名・description・本文は取得しない。merge-exec も同様に独立再取得する）、`--paginate` の `--jq` はページごとに適用されるので全ページの件数を合計して判定する。全文: skill-details.md「Step 6 マージ実行条件と外部チェック待機」「Step 6 コマンド例」。

```bash
HEAD_SHA=$(gh pr view <pr-number> --json headRefOid -q .headRefOid)
# CI の完了待ち（monitor が run-verified.sh 経由で実行する。--attempt を 1 から最大 30 回まで増やして再実行 = およそ 40 分。上限はスクリプトが強制する）
bash "<skillDir>/scripts/run-verified.sh" <sha256> observe-pr.sh --nonce <nonce> --mode checks --pr <pr-number> --until settled --wait --attempt 1
# マージは merge-exec が条件を自ら再取得して検証したうえで実行する
gh pr merge <pr-number> --squash --delete-branch --match-head-commit <検証した HEAD sha>
```

**全チェックが pass に見えるのにマージが進まない場合（cancel された run の残存 check）:** `gh pr checks` が全 pass・`MERGEABLE`・コンフリクトも未解決スレッドもないのに `mergeStateStatus` が `BLOCKED` のまま動かないときは、cancel された run の失敗結論の check を疑う。検知コマンド (A)（エージェントが実行してよい。出力は `UNDETERMINED` と `dup=<D> bad=<B> pend=<P>` の 2 形）・(B)（人間の診断専用）と対処は [references/residual-check.md](references/residual-check.md)。判断・実行の主体はラン運用者／ホスト側。判定不能（`UNDETERMINED`・2 形以外）を「重複なし」と読んで CI 由来を除外せず、`blocked`（quality）として最終レポートへ回す。

**fix**: CI 失敗・外部チェック指摘・未解決スレッドは、fix が detached HEAD で対象ブランチを取得し、修正の前に base を取り込んで再 push する。

**base 取り込み専用ループ**: `mergeable: CONFLICTING` の PR は fix へ回さず base 取り込みエージェントを起動する。routing 照合・fetch・マージ・push と検証は `scripts/base-merge.sh` が決定的に行い、エージェントは 1 コマンドを実行して `BASE_MERGE_RESULT {…}` を転記するだけ。コンフリクトは解消せず（fail-closed）、内容コンフリクトと commit hook 拒否は fix 経路へ委譲し、他の `commitFailed` は `failed` 終端する。`fixCount` は消費せず独立予算 `baseMergeCount`（上限 `maxBaseMerges`）で有界化し、上限到達は `blocked`（quality。halt 非カウント）。fix の resolve 方針・対象外コメント・無進捗ラウンドの `blocked` 化を含む詳細は [base-merge.md](references/base-merge.md)。

**base 側の失敗のゲート（`baseRedGate`。opt-in）:** needs-fix の失敗チェックが base の最新コミットでも不合格のときだけ、fix を起動せず `blocked`（`base-red`）で止めて新規着手を控える（観測は `observe-pr.sh --mode failed-checks` の封筒。名前の一致だけでは止めず、解除は base での成功の観測だけ。観測できなければ fix へ進む）。詳細: skill-details.md「Step 6 base 側の失敗のゲート（baseRedGate）」。

**修正上限（`maxFixes`）到達時:** 分類 `fix-budget-exhausted`。`blocked` へ落ちる際、未解決スレッドが実在する `unresolved-comments` は `quality`（monitoring 再開対象）、`needs-fix`（CI 失敗等）は予算切れで `unrecoverable`（`failed` 終端・再開対象外）。base 取り込み上限到達は人間が解消し得るため `quality`。

**StructuredOutput 未返却時:** Merge ループ内（PR が既に存在する）のエージェントが StructuredOutput を返さず終了した場合は、重複 PR を作らないよう `failed` ではなく `blocked`（次回 monitoring 再開）に分類する（monitor だけ 1 回即時再試行〔`gh run rerun`・レビュー起動のコメント投稿等の書き込みを禁止した観測専用の指示付き〕。書き込みを伴う fix は再試行しない。halt 防御は弱めない。[recovery/resume-flow.md](references/recovery/resume-flow.md)「StructuredOutput 未返却時の fail-safe」節）。

**強制スレッド再走査の救済ラウンド:** merge-exec が件数だけの `unresolved-threads` を返し内容の一覧が無いとき、fix を起動せず `forceThreadRescan` で次ラウンドの monitor に再走査を指示する。監視予算が尽きていても**実行全体で 1 回だけ**枠を延長する（[automerge-design/rescue-and-stranded.md](references/automerge-design/rescue-and-stranded.md)「救済ラウンドの終端分類」節）。

**対象外と記録したスレッドだけが残った場合（対象外コメント）:** 未解決スレッドの threadId がすべて対象外として記録済みなら fix を起動せず `blocked`（`out-of-scope-threads`）で止める（記録は fix の自己申告なので止める向きにだけ使う。P0/P1・セキュリティを対象外にしない方針は不変）。詳細: skill-details.md「Step 6 対象外コメントの扱い」。

Step 6 の上記各項の全文: skill-details.md「Step 6 全チェックが pass に見えるのにマージが進まない場合」「Step 6 fix と base 取り込み専用ループ」「Step 6 修正上限到達の分類と StructuredOutput 未返却の fail-safe」「Step 6 強制スレッド再走査の救済ラウンド」。

### Step 7: 親イシューを検証してクローズする

子を持つノード（親イシュー）は、配下のすべての子孫が完了した時点で以下を確認してクローズする。直下の子だけでなく、`sub_issues_summary.total > 0` の子を再帰的に辿り、子孫の最下層まで open が無いことを確認する。

```bash
# 1. 子孫の最下層まで open が無いか確認（--paginate。total > 0 の子ごとに繰り返す。全体は scripts/preview-tree.sh）
gh api --paginate "repos/{owner}/{repo}/issues/<parent>/sub_issues?per_page=100" \
  --jq '.[] | {number, state, total: .sub_issues_summary.total}'

# 2. 受入基準・チェックリストを読む
gh issue view <parent-number>

# 3. 受入基準を満たしていればクローズ
gh issue close <parent-number> --comment "配下のサブイシューがすべて実装・マージ完了。受入基準を確認してクローズ。"
```

open のサブイシューが残っている場合、または受入基準が未達の場合はクローズせず `failed` として記録する。親ノードは全子イシュー（closed の子の配下にある open の子孫を含む）が完了するまで投入されない。

### Step 8: 最終レポートを生成する

全イシューの処理結果をまとめてレポートを出力する。1 イシューの失敗では即停止せず次へ進むが、**3 イシュー連続で完了できなかった場合は新規着手を停止（halt）**し、ユーザーの判断を待つ（halt 後に着手しなかったものは `not-started`。外部完了の検知を理由に自動解除しない）。halt 前なら、前提のラン中の外部完了で下流が再判定され、件数は返却値 `prereqTransitions` に記録される。out-of-scope 項目は各 PR 本文の「対象外（out-of-scope）」節にあるので、レポート確認時に参照して Issue 化判断（承認後に references/out-of-scope-support.md の手順 3・4）を行う。blocked / fix 対象外の未解決コメントは `done` 各エントリの `unresolvedComments` / `outOfScope` に集約されるので一覧化する。

- **止まった PR（`strandedPrs`）**: PR 番号を持ったまま issue が merged / closed にならなかったものの一覧（`[{ issue, pr, status, kind, checks?, threads? }]`）。`kind` は止まった理由の分類で、`base-red`（base 側の失敗とみたチェック。`checks` に名前）/ `out-of-scope-threads`（未解決スレッドが fix の対象外の記録だけ。`threads` に threadId・URL・理由）/ `fix-budget-exhausted`（fix の回数の上限）/ `observe-failed`（観測の失敗が続いた）/ `other`（監視の中断・halt など）。空でなければレポートに必ず載せ、メインセッションは人に確認を促す。`notifyBlocked: true` のときはルート issue のコメントにも番号と分類（固定の文言）だけを載せる
- **待機中の issue の通知（`notifyBlocked: true`）**: 返却値 `blockedWaiting`（`outOfTree` / `skippedLabel` / `humanResult` / `waitingOn`）のいずれかが空でなければ、メインセッションが PushNotification で番号の一覧を通知する（Workflow スクリプトからは通知できない）。`outOfTree` / `skippedLabel` / `humanResult` の 3 つとも空なら通知しない
- **メイン worktree の検査**: `mainWorktreeUntracked`（ラン中に新規出現した未追跡ファイル。**削除せず警告のみ**）と `mainWorktreeHead`（HEAD の変化。**自動では戻さない**ので `git status` で確認して手動で戻す）。`observed: false` は検査不成立のため手動確認する

テンプレートと返却値フィールド: [references/report-format.md](references/report-format.md)・skill-details.md「Step 8 最終レポート（全文）」。

## 検証

各実装エージェントはテストコマンドを新規実行し、出力全体と終了コードを確認してから完了を宣言する（対象リポジトリに `.claude/rules/verification.md` があればその 5 段階ゲートに従う）。「〜のはず」「たぶん通る」等の推測語での完了主張は禁止し、テスト出力・終了コードを証拠として引用してから完了を宣言する。最終レポートの「完了イシュー」に全対象イシューが列挙され、「停止イシュー」が空であることを確認する。

**スクリプトの編集は開発ファイルに対して行う**: `scripts/implement-issue-tree.js` は Workflow へ渡す生成物であり、直接編集しない。編集は `dev/implement-issue-tree/scripts/implement-issue-tree.src.js` に対して行い、`node dev/implement-issue-tree/scripts/build-workflow.mjs` でコメント・インデント・不要な空白を除去した実行ファイルを再生成する（acorn によるトークン照合・識別子の改名・α 同値の照合のどれかが失敗すれば書かずに中止する）。識別子を探す grep は生成物でなく開発ファイルに対して行う。同期漏れ・直接編集は CI の `dev/implement-issue-tree/tests/build-workflow.test.mjs`（鮮度ゲート）が検出する。中止になる開発ファイルの書き方の実測と条件は skill-details.md「検証: 開発ファイルとビルド（全文）」と `build-workflow.mjs` の `stripComments` の doc コメントを正とする。

詳細: [references/verification.md](references/verification.md)

テストの流し方と、検査が弱くなっていないことを変異で確かめる実行器 `dev/implement-issue-tree/tests/tools/mutate.mjs` の使い方: [references/testing/run-and-mutation.md](references/testing/run-and-mutation.md)

## よくある失敗

| 問題 | 回避策 |
|------|--------|
| テスト失敗の原因を調査せず当て推量で修正する / 仕様準拠を見ずに品質レビューへ移る | 調査→分析→仮説→修正を踏み、3 回失敗したら `blocked` にして報告する。Step 5 は①仕様準拠→②コード品質の順 |
| 完了待ちが終わった（met）だけで CI 合格と判断する | 封筒の件数（passed / pending / failed / total）で全チェックの結論を確認する。total 0 件は green とみなさない |
| Review 前に push・PR 作成を行う / Review fix で push する | push・PR 作成は Review 全通過後の Step 5.5 のみ。Review ループの fix はローカルコミットだけ |
| 状態ファイルが壊れたまま再実行して重複 PR を作る | パースエラー時は即停止。`cat _/issue-trees/<N>.json` で確認してから再実行する |
| 中断後に手動で worktree を削除してから再実行する | Recover phase が自動処理する。消すと Recover が残骸なしと判定し、中断前の作業を引き継がず Plan から新規実行する |
| fix 以外がスレッドを resolve する / fix が対象外スレッドまで resolve する | resolve してよいのは Merge ループの fix（push する版）だけで、対象は (a) push 成功直後に自分が修正対応したスレッド。(b) は現在恒久的に空。対象外スレッドは resolve せず記録までで停止し、人間が resolve しない限り blocked → 最終レポート |
| 実装コミットの scope にイシュー番号を置く | `scope-enum` を持つリポで commitlint が必ず落ち、`--no-verify` も禁止。scope はモジュール名か省略し、紐付けは `Refs #<N>` / `Closes #<N>` |
| P0/P1 相当・セキュリティ指摘を対象外扱いにする | 単独で対象外と判定して記録のみで済ませない。修正するか、承認を得るまで `blocked` |
| 全チェックが pass に見えるので CI 起因を除外し、PR の差分を疑い続ける | 同名 check-run の重複件数を実測する（Step 6 の該当分岐）。cancel された run の残存 check が BLOCKED の原因になり得る |
| (A) の出力を検証せず `0` を「重複なし」と読む | 取得失敗・空出力・形式不一致は `UNDETERMINED`。CI 由来を除外せず `blocked`（quality）に倒す |
| opt-in テスト記録不足で `blocked` のまま再実行を繰り返す | `optinFixState` の非 pass 由来の不合格（latch）は設計上の fail-closed で自動解除しない。解消は (a) 宣言テストが pass する新しいコミットを push する、または (b) 人間が確認して手動マージし同じ args で再実行する。`optinFixState` を削除・改変して迂回する手順は無い。PR 本文だけが原因なら [references/recovery/optin-and-tree-fetch.md](references/recovery/optin-and-tree-fetch.md) の手順 |
| 重複の bad を一部の conclusion に限定する / `neutral`・`skipped` を bad とする | `success`・`neutral`・`skipped` 以外は正常扱いしない。pending は別枠 `pend` で検知して待機する |
| 差分と無関係なテスト失敗を確認せず flaky と決めつけて rerun する | main での同ジョブ green と差分スコープの 2 点を実測してから rerun する（下の運用ガード） |
| ツリー取得の停止で `nodes: []` を見て、取得エージェントが空で返したと判断する | `pages >= 2` の取得では `nodes: []` が正しい。ジャーナルで封筒の欄名を確かめる（[references/recovery/optin-and-tree-fetch.md](references/recovery/optin-and-tree-fetch.md)「ツリー取得で止まったときの切り分け」節） |

各行の全文: skill-details.md「よくある失敗（全文）」。

## 一斉同期・大量 PR 投入時の運用ガード

同一の変更を多数のリポジトリへ同時に投入する運用では、差分と無関係な CI 由来の失敗が出る。誤診しやすい 3 類型: (1) 並列負荷による OOM（`ld terminated with signal 9 [Killed]`。混雑中の rerun は無意味でキューが空くまで待つ）、(2) 新規 CI 導入リポのラベル不足（`gh pr create --label` が exit 1 で PR が作られない。投入前にラベルを作成する）、(3) flaky の誤判定（「main で同じジョブが green」と「差分が当該テストに影響しえない」の 2 点を実測してから rerun する。`gh run list --branch main` 単独は使わず、workflow ファイル名と job 名を特定して同一 job の conclusion が `success` であることを実測する。推測で flaky 扱いにしない）。

**推奨投入単位**: 1 バッチ 5 リポジトリ以下に分割し、前バッチの run がすべて完了してから次を投入する。一斉投入時に BLOCKED が出たら Step 6 の「全チェックが pass に見えるのにマージが進まない場合」の分岐を参照する。全文: skill-details.md「一斉同期・大量 PR 投入時の運用ガード（全文）」。

## モデル / effort 割り当て

| エージェント | model | effort |
|------------|-------|--------|
| `recover:#N`・`plan:#N`（計画判断） | セッション継承 | medium（recover）/ high（plan） |
| `impl:#N`・`review:#N`・`fix:#N`・`merge:#N`（監視）・`close:#N` | sonnet | medium |
| `plan:issue-tree`（Tree 取得・依存抽出）・`pr-bind:#N` | sonnet | medium（plan:issue-tree）/ low（pr-bind） |
| `plan:declared-deps-*`・`plan:out-of-tree-deps-*`・`plan:root-ancestors-<round>`・`plan:skip-labels`・`notify-blocked`・`detect:external-checks`・`state:*`・`nonce:seed` | haiku（`state:*` は未返却時 sonnet へ 1 回フォールバック） | low |
| `merge:added-files:#N`・`optin-record-verify:#N`・`merge:fix-overlap:#N`・`merge:failed-checks:#N`・`base-red:recheck:#N`・`merge:policy-paths:#N`（観測の封筒の転記） | haiku（転記ミス・例外・取得失敗のときだけ sonnet で 1 回取り直す） | low |
| `plan:human-result:#N`（`-retry`。前提の人の作業の結果の機械取得） | haiku（再試行は sonnet） | low |
| `optin-record-reverify:#N`（2 回目の独立観測） | sonnet（失敗のとき sonnet で 1 回取り直す） | low |

機械的な agent は封筒の転記だけで判断を持たない（判定はホストの決定的コード）。行ごとの根拠・起動条件は skill-details.md「モデル / effort 割り当て（全文）」。

## 中断・失敗からの再開

実行中の状態は `_/issue-trees/<親イシュー番号>.json` に自動保存される。セッションが中断・強制終了した場合でも、**同じ `args` で再実行するだけで再開できる**。状態ファイルの `status` 遷移表・worktree の自動削除・実装エージェントによる既存 PR / リモートブランチの再利用手順は以下を参照。

詳細: [references/recovery.md](references/recovery.md)

## 実装対象外（out-of-scope）の扱い

各サブイシューの実装およびセルフレビュー（処理内容の手順 7: implement-review）の過程で、対応すべきだが現スコープ外と判断した事項（未対応の改善・別機能・技術的負債・後続作業）が発生した場合は、放置せず必ず追跡する。**Merge フェーズ（Step 6）で fix エージェントが検討した未解決レビューコメントのうち、fix 不能・現イシューのスコープ外と判断したもの**も同様に検出源として扱う。手順・非信頼データの扱い（プロンプトインジェクション緩和）は以下を参照。

詳細: [references/out-of-scope-support.md](references/out-of-scope-support.md)

## 注意事項

- **ユーザー承認なしで PR 作成まで自動実行する**ため、事前に親イシュー番号・ブランチ・並列度を慎重に確認する。**クライアント側の自動マージは `autoMerge: true` + `externalChecks` 確定の opt-in ランでのみ実行される**（ユーザーの都度承認なしに squash merge まで進む。references/automerge-design/g0-gate.md の残存リスク — 特に非 author 承認を必須としない branch protection 構成では人間の追加承認なしにマージが成立すること — を理解のうえ行う）。opt-out（既定）では `blocked` で停止し、マージは人間かサーバー側 auto-merge workflow + branch protection に委ねる。**merge-guard hook と autoMerge opt-in は併用できない**（hook 導入リポでは subagent の `gh pr merge` が deny される）。運用は (a) `autoMerge: true` なら hook を導入せずサーバー側 branch protection（第三者=非 author 承認必須・dismiss stale・通常/force push 禁止・required checks）のみで強制する、(b) hook を導入するなら既定 `autoMerge: false` のまま人間またはサーバー側 workflow がマージする、のいずれか
- `parallel` は 1〜8 の整数のみ有効（範囲外は既定の 3）。並列度を上げるほど API レート制限・CI キューが逼迫する。大規模ツリー（数百件）はサブ親単位で分けて実行する（1 ワークフローのエージェント上限は 1,000。references/agent-call-budget/limit-and-exhaustion.md）。並行ランは同じトークンの API 上限を分け合う（返却値 `apiRate`・references/api-rate-limit.md）。着手前に `dryRun: true` で件数を確認できる
- **全エージェントは ruleset・branch protection・リポジトリ設定を変更しない**（`gh api` による `rulesets` / `branches/<branch>/protection` への書き込み、リポジトリ本体の PATCH・DELETE、`gh repo edit`、同種の GraphQL mutation 等。全プロンプトへ共通指示 `REPO_SETTINGS_POLICY` として入る）。設定変更を求められても実行せず summary / outOfScope に要対応事項として報告する。承認の有無を事実以上に記述しない。ruleset の変更は人間が `.claude/rules/ruleset-policy.md`（あれば）の 3 軸検証とあわせて行う。merge-guard hook が機械的に deny するのは ruleset・branch protection・リポジトリ本体への書き込み・同種の mutation・`gh repo edit` / `rename` / `archive` / `unarchive` / `delete` に限り、他の設定変更はプロンプト上の禁止のみ（best-effort）
- 各 implement / fix は独立した worktree で隔離実行されるが、メイン working copy のブランチ・共有設定などグローバル状態は変更しない。ツリーはラン開始時に 1 回だけ取得し、ラン途中に追加された sub-issue は実装対象にならず親は close されない（追加後は再実行する）
- 着手できないノードの blocked 記録は、ラン終盤に 100 件ずつ 1 エージェント（`state:update-batch:<n>`）でまとめて書く。書けなかった分は返却値 `blockedStateWrite` とログに出るので、同じ引数で再実行して書き直す
- `--no-verify` は絶対に使用しない。シェルコマンドの変数は必ず `"${var}"` でクォートする（コマンドインジェクション対策）。GitHub API から取得した文字列はプロンプト埋め込み前にサニタイズされる。コミット・PR 作成は Conventional Commits に従い、セキュリティ問題を検出した場合は修正してから進む（対象リポジトリの `.claude/rules/` に規約があればそちらに従う）
- 1 イシューの失敗では停止せず次へ進むが、3 イシュー連続失敗で新規着手を停止（halt）する
- マージ前に **CI は全チェックが success/neutral/skipped で完了し、チェックが 1 件以上存在し**、**レビューコメントが全て解決済み**であることを明示確認する（0 件・`gh pr checks` の非ゼロ終了は green とみなさない）。外部チェックの構成は `args.externalChecks` で明示し、観測（Step 1）は参考値にすぎず、明示がなければ**新規マージ**を停止する（PR が既に `MERGED` の回復だけ可）。明示した App は **HEAD sha に対する起動の確認**が必須で、最大 10 分で確認できなければ「チェックなし」とみなさず `blocked`
- **merged 終端は独立確認を通過した場合のみ**確定する（merge-exec の `merged: true` は `reason` との整合を必須とし、merge-verify で `state=MERGED` と監視時点 HEAD sha の一致を確認する。確認不能・不一致は `blocked`〔quality〕で fail-closed し、実際にマージ済みなら次回ランで回復する）
- **中断・失敗後に手動で worktree を削除する必要はない**。再実行時に Recover phase が継続か破棄に振り分け、削除は WIP 退避の完了を検証できた場合のみ実行される（検証できなければ保全して `failed`。データ損失より停滞を選ぶ）。review / pr-create の使い捨て worktree は、本ランで新規にマージしたイシューの分だけ merged 確定時に照合つきで削除を試みる。消えなかったものはラン終了時のログを見て手動で掃除する（`references/recovery/worktree-sweep-recover.md`）
- 各エージェントはメイン worktree（リポジトリルート）とカレントディレクトリへファイルを作らない（例外はホスト指定の状態ファイルとその `mktemp` 一時ファイルのみ）。一時ファイルは `mktemp` の絶対パス、または scratchpad 内に `mktemp -d` で作った自分専用ディレクトリに置き、削除は自作物だけに限る。ラン開始時・終了時の未追跡ファイルの検査で新規出現があれば `mainWorktreeUntracked` とログで警告する（**自動削除はしない**）
- **ラン中のエージェントは main セッションと scratchpad を共有する**。ラン間で使うファイル（作業契約・ゲート用スクリプト・待機用スクリプト等）は scratchpad に置かず、`~/.cache/<名前>/` など scratchpad の外に置いてエージェントへそのパスを渡す
- 隔離 worktree を持たないエージェント（計画・監視・マージ・状態書込み等）はメイン worktree で動くため、`git checkout` / `switch` / `reset` / `merge` / `rebase` / `stash` / `pull` / `commit` / `clean` 等でメイン worktree の HEAD・インデックス・作業ツリーを変更しない（`origin/<base>` の内容は `git show` / `git diff` / `git ls-tree` / `git log` で読む）。HEAD に変化があれば `mainWorktreeHead` とログで警告する（**自動では戻さない**）。merge-guard hook 導入リポでは subagent の `git pull` も拒否される（best-effort）

各項目の全文: skill-details.md「注意事項（全文）」。

## sandbox 環境での実行

このスキルはネットワーク越しの GitHub 操作（`git fetch` / `git push` / PR 作成・マージ）を必須とする。該当コマンドはコマンド単位で sandbox 無効にして実行する。ネットワーク遮断を解除できない環境では実行できない。
