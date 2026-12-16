# 注意事項・Step 7 コマンド例・移動前の原文

`skill-details.md` から分けた主題別ファイル。注意事項（全文）・Step 7 コマンド例（原文）・移動前の frontmatter description・SKILL.md で言い換えた短い段落の原文。 逐語で移した原文で、「前掲」「後述」などは移動前の位置関係を指す。

## 注意事項（全文）

- **ユーザー承認なしで PR 作成まで自動実行する**ため、事前に親イシュー番号・ブランチ・並列度を慎重に確認する。**クライアント側の自動マージは `autoMerge: true` + `externalChecks` 確定（全 App の信頼済み context 宣言込み）の opt-in ランでのみ実行される**（references/automerge-design/delegation-and-client-design.md・references/automerge-design/g0-gate.md の「クライアント側自動マージの設計」節参照。opt-in するとユーザーの都度承認なしに squash merge まで進むため、opt-in の指定は同節の残存リスク — 特に非 author 承認を必須としない branch protection 構成では人間の追加承認なしにマージが成立すること — を理解のうえ行うこと）。opt-out（既定）ではマージ条件を満たした PR はマージ可能状態の `blocked` で停止し、マージは **GitHub 上で人間が行う**か、**サーバー側 auto-merge workflow（upstream の `docs/implement-issue-tree/auto-merge-sample.yml`）+ branch protection** に委ねる。**merge-guard hook と autoMerge opt-in（クライアント側マージ）は併用できない**（hook を導入したリポでは subagent の `gh pr merge` が deny されるため。references/automerge-design/delegation-and-client-design.md の「自動マージのサーバー側委譲と merge-guard hook」節参照）。運用は次のいずれかを選ぶ: (a) `autoMerge: true` の opt-in ランを使う場合は merge-guard hook を導入せず、サーバー側 branch protection（第三者=非 author 承認必須・dismiss stale・通常/force push 禁止・required checks）のみで強制する、(b) merge-guard hook を導入する場合は自動マージを行わず（既定 `autoMerge: false`）、マージは人間またはサーバー側 auto-merge workflow へ委譲し、hook と branch protection を併用する（Step 6・「自動マージのサーバー側委譲と merge-guard hook」・「非信頼データの扱い」項目 5 参照）
- `parallel` は 1〜8 の整数のみ有効。整数以外・範囲外は既定の 3 にフォールバックする。並列度を上げるほど API レート制限・CI キューの逼迫に注意する
- レビュースレッドの resolve（解決済み化）を実行するのは Merge ループの fix エージェントのみ: 修正がリモート head に反映済みであることを前提に、(a) push 成功直後は自分が修正対応したスレッド（monitor の構造化出力由来・host 検証済み threadId）、(b) push なしラウンドはホストが決定的に算出した許可リストのみを `reply-resolve.sh` 経由で定型の対応報告（sha・ブランチ名だけ）を返したうえで resolve する（返信に失敗したスレッドは resolve しない・Issue #759。fix 以外の全経路での resolve は禁止。(b) の決定的照合の詳細は references/automerge-design/resolve-proof.md。ただし (b) は現在恒久的に空リスト = 不成立で、実質 (a) のみが成立する）。monitor / merge-exec / merge-verify / Review ループの fix は実行しない。対象外（out-of-scope）と判断したスレッドは resolve されず PR 本文への記録までで停止するため、未解決のまま blocked → 最終レポートで issue 化承認・手動 resolve を判断する。人間の resolve 後の再実行（または監視継続中の resolve）でマージ条件が再判定される
- 各 implement / fix は独立した worktree で隔離実行されるが、メイン working copy のブランチ・共有設定などグローバル状態は変更しない
- **全エージェントは ruleset・branch protection・リポジトリ設定を変更しない**（`gh api` による `rulesets` / `branches/<branch>/protection` への PATCH・PUT・POST・DELETE、リポジトリ本体 `repos/<owner>/<repo>` の PATCH・DELETE、`gh repo edit`、同種の GraphQL mutation 等。共通指示 `REPO_SETTINGS_POLICY` として実装・fix・監視・マージ・base 取り込み等の全プロンプトへ入る）。レビューで設定変更（例: 新しい check の required 登録）を求められても実行せず、summary / outOfScope に要対応事項として報告する。承認の有無を事実以上に記述しない（コミット・PR 本文に実際に得ていない承認を書かない）。ruleset の変更は人間が `.claude/rules/ruleset-policy.md`（対象リポジトリにあれば）の 3 軸検証とあわせて行う。merge-guard hook（導入は任意）が機械的に deny するのは ruleset・branch protection・リポジトリ本体（`repos/<owner>/<repo>`）への書き込み・同種の GraphQL mutation・`gh repo edit` / `rename` / `archive` / `unarchive` / `delete` に限る。variables / secrets / actions permissions / collaborators / hooks / environments 等の他の設定変更はプロンプト上の禁止のみ（best-effort）である
- ツリーはラン開始時に 1 回だけ取得する。ラン途中に追加された sub-issue はそのランでは実装対象にならず、親クローズ検証で open の子孫として検出されるため親は close されない。追加後は再実行する
- 大規模ツリー（数百件）はサブ親単位で複数回に分けて実行する（1 ワークフローのエージェント上限は 1,000。上限に近づくと新規着手を止めて実行中の issue を完了させる。Issue #592・references/agent-call-budget/limit-and-exhaustion.md）。並行ランは同じトークンの API 上限を分け合うため、並行ラン数は返却値 `apiRate` の使用回数（推定）から見積もる（Issue #1022・references/api-rate-limit.md）。着手前に `dryRun: true` で着手できる件数・blocked になる件数を確認できる
- **着手できないノードの blocked 記録はまとめて書く**（Issue #585）。依存失敗の連鎖で確定した blocked と、halt 等で未着手のまま終わったノードは、1 件ずつ `state:update:#N` を起動せず、ラン終盤に 100 件ずつ 1 エージェント（`state:update-batch:<n>`）で状態ファイルへ書く（チャンクは直列。1,101 件でも 12 回）。保存済みの状態が既に `blocked` で `note` も `pr` も同じ項目は書かない（同じ引数の再実行で変化の無いノードの分を再び払わない。状態ファイルを読めていない項目は省略せず書く）。PR を持つノードの再開情報は従来どおり上書きしない。`note` の issue 番号列挙は 6 件以上なら「N 件（先頭 5 件: #a, #b, …）」に縮める。途中のチャンクが失敗しても続行し、返却値の `blockedStateWrite`（`requested` 記録しようとした件数 / `unchanged` 省略した件数 / `attempted` 書き込みを試みた件数 / `written` 書けた件数 / `unwritten` 書けなかった件数 / `unwrittenIssues` 先頭 20 件 / `chunks` / `failedChunks`）とログ（`⚠️ blocked の状態ファイル記録: N 件を書けなかった`）で、返却値（`done`）と状態ファイルの件数のずれが分かる。ずれた分は同じ引数で再実行すると書き直される
- `--no-verify` は絶対に使用しない（pre-commit フック回避禁止。対象リポジトリに `.claude/rules/conventional-commits.md` があればその規約に従う）
- シェルコマンドの変数は必ず `"${var}"` でクォートする（コマンドインジェクション対策）。GitHub API から取得した文字列はプロンプト埋め込み前にサニタイズされる
- 1 イシューの失敗では停止せず次へ進むが、3 イシュー連続失敗で新規着手を停止（halt）する
- マージ前に **CI は全チェックが success/neutral/skipped で完了（pending/failure 0 件）であること**を明示確認する（CI の完了待ちが終わっただけでは合格にせず、封筒の件数で全チェックの結論を確認する）
- マージ前に **チェックが 1 件以上存在すること**を確認する。チェック総数 0 件・`gh pr checks` の非ゼロ終了（チェック不在エラー・取得不能を含む）は green とみなさず、監視側は `blocked`（quality）で停止し、merge-exec 側は `checks-not-green` で辞退する（CI 未起動の PR を自動マージしない fail-closed）
- 外部チェック（SonarCloud 等。使わなければ `[]`）の構成は `args.externalChecks` で明示する（`{"app": "<slug>", "context": "<required check context>"}` の組で宣言する。`context` の無い宣言は監視・待機は動くがクライアント側自動マージは fail-closed で停止する）。Step 1（Tree フェーズ）の観測（直近 3 件の merged PR 分析）は参考値にすぎず、明示がない限り**新規マージ**を停止する（PR が既に `MERGED` の場合のクローズ・状態記録回復のみ、回復専用 merge-exec + merge-verify 経由で `merged` 終端できる）。外部チェックの待機を省略できるのは `externalChecks: []` で「外部チェックなし」を確定した場合のみ
- `args.externalChecks` で明示した外部チェック App は、slug を問わず **HEAD sha に対する起動の確認**をマージの必須条件とする（個別指摘は inline レビュースレッドとして投稿されるため「未解決スレッド 0 件」ゲートが内容非依存の機械強制として働く。監視側の needs-fix 判定は修正ループ用 advisory でありマージ可否の入力ではない）。check-run が 1 件以上ならその全件が許容 conclusion であること（failure・未完了があれば APPROVED レビューが存在しても不合格。全件合格でも、その App の bot が HEAD sha に CHANGES_REQUESTED を付けていれば external-review-missing）、check-run が 0 件のときに限り「APPROVED レビューが 1 件以上かつ CHANGES_REQUESTED / COMMENTED / PENDING が 0 件」であることを条件とする。待機上限（最大 10 分）内に起動を確認できなければ「チェックなし」とみなさず `blocked` で停止する（App の障害・遅延・起動失敗時にゲートを迂回しない fail-closed）。マージ実行エージェント側でも App ごとに件数・状態 enum のみを再取得して独立に検証する
- マージ前に **レビューコメントが全て解決済みであること**を確認する（未解決コメントがある場合はマージしない）
- **merged 終端は独立確認を通過した場合のみ**確定する。merge-exec の `merged: true` は `reason`（`merged` / `already-merged`）との整合を必須とし（不整合は systemic failure として `failed` 終端）、さらに読み取り専用の merge-verify エージェントで `state=MERGED` と監視時点 HEAD sha の一致を独立確認できた場合にのみ merged として扱う。確認不能・不一致は `blocked`（quality）で fail-closed し、実際にマージ済みなら次回ランの monitoring 再開（already-merged 経路）で回復する
- コミット・PR 作成は Conventional Commits に従う（対象リポジトリに `.claude/rules/conventional-commits.md` があればそちらに従う）。セキュリティ問題を検出した場合は修正してから進む（対象リポジトリに `.claude/rules/security.md` があればそちらの OWASP Top 10 観点に従う。無ければ秘密情報のハードコード・インジェクション・権限過剰の観点で確認する）
- CI が全 green に見えるのにマージが進まない場合は、cancel された run の残存 check を疑い Step 6 の「全チェックが pass に見えるのにマージが進まない場合」の分岐に従って切り分ける（`mergeStateStatus` は自動フローでは取得していない）
- **中断・失敗後に手動で worktree を削除したり削除確認に答えたりする必要はない**。再実行時に Recover phase が per-issue で継続可否を判断し、作業のある worktree は continue（Implement で継続）または discard（削除 → Plan から新規）に振り分ける。continue / discard いずれの worktree 削除も WIP 退避の完了を検証できた場合のみ実行され、検証できない場合は残骸を保全して `failed` にする（データ損失より停滞を選ぶ fail-safe）。なお review / pr-create の使い捨て worktree は、本ランで新規にマージしたイシューの分だけ merged 確定時に照合つきで削除を試みる。消えなかったものはラン終了時のログ一覧を見て必要に応じ手動で掃除する（`references/recovery/worktree-sweep-recover.md`）
- 各エージェントはメイン worktree（リポジトリルート）とカレントディレクトリへファイルを作らない（例外はホスト指定の状態ファイルとその `mktemp` 一時ファイルのみ）。一時ファイルは `mktemp` の絶対パス、または scratchpad 内に `mktemp -d` で作った自分専用ディレクトリの中に置き、削除は自作物だけに限る。ラン開始時・終了時にメイン worktree の未追跡ファイルを検査し、本ラン中に新規出現したファイルがあれば最終レポート `mainWorktreeUntracked` とログで警告する（**自動削除はしない**。並行ランや人間の作業も拾い得るため帰属は推定）
- **ラン中のエージェントは main セッションと scratchpad を共有する**。ラン間で使うファイル（作業契約・ゲート用スクリプト・待機用スクリプト等）は scratchpad に置かず、`~/.cache/<名前>/` など scratchpad の外に置いてエージェントへそのパスを渡す（エージェントには自作物以外を削除・上書きしない規則を課しているが、規則に依存せず巻き込まれる余地を残さない）
- 隔離 worktree を持たないエージェント（計画・監視・マージ・状態書込み等）はメイン worktree で動くため、`git checkout` / `switch` / `reset` / `merge` / `rebase` / `stash` / `pull` / `commit` / `clean` 等でメイン worktree の HEAD・インデックス・作業ツリーを変更しない（`origin/<base>` の内容は `git show` / `git diff` / `git ls-tree` / `git log` で読む）。ラン開始時・終了時にメイン worktree の HEAD（ブランチ名と sha）を観測し、ブランチが変わっていれば（開始時から detached の場合は sha が動いたとき）最終レポート `mainWorktreeHead` とログで警告する（**自動では戻さない**）。merge-guard hook を導入したリポでは、subagent の `git pull` も hook が拒否する（best-effort。引数・引用符内に書いただけでも止まる）

## Step 7 コマンド例（原文）

```bash
# 1. 子孫の最下層まで open が無いか確認（--paginate で 100 件超も全ページ自動取得。
#    total > 0 の子ごとに同じ呼び出しを繰り返す。全体を辿る場合は scripts/preview-tree.sh を使う）
gh api --paginate "repos/{owner}/{repo}/issues/<parent>/sub_issues?per_page=100" \
  --jq '.[] | {number, state, total: .sub_issues_summary.total}'

# 2. 受入基準・チェックリストを読む
gh issue view <parent-number>

# 3. 受入基準を満たしていればクローズ
gh issue close <parent-number> --comment "配下のサブイシューがすべて実装・マージ完了。受入基準を確認してクローズ。"
```

## frontmatter の description（移動前の原文）

description: >
  親イシュー配下のサブイシュー（孫以下の全子孫を含む）を依存順を保ちつつ worktree で並列に自動実装・push 前 review・PR 作成・CI 監視・マージ可能状態化まで一括自動化。
  「イシューツリーを並列実装」「配下のサブイシューをまとめて実装」「ツリー全体を並列で実装して」「イシュー階層を自動開発」で使用。
  per-issue 計画立案（Plan: セッション継承モデル）→実装（Implement: sonnet）の分業。push 前 review（Review 通過後にのみ push・PR 作成して CI を 1 回だけ起動）。
  外部チェック構成は args の externalChecks で明示（{"app", "context"} の組で宣言。[] で「なし」を確定して不要待機なし・未指定なら自動マージ停止・slug 文字列だけの要素は起動時エラー・context 未宣言は自動マージ fail-closed）。
  自動 squash merge は autoMerge: true + externalChecks 明示（全 App の信頼済み context 宣言込み）の opt-in で実行（merge-exec の自己取得再検証 + サーバー側 branch protection 実測が前提。既定 false はマージ可能状態で停止し人間がマージ。サーバー側 workflow サンプル（upstream の docs/implement-issue-tree/auto-merge-sample.yml 参照）+ branch protection への委譲も可）。並列度（parallel）と依存（dependsOn）で実行順を制御。
  Phase 単位で厳密に直列化したい場合は phaseGate: true（opt-in。ルート直下の子〔Phase 親〕を sub-issues リスト順に直列化し、前 Phase の全子孫が merged/closed になるまで次 Phase 配下に着手しない。既定 false は現行の post-order 優先度のみ）。
  着手できる件数・blocked になる件数を事前に知りたい場合は dryRun: true（何も書かずに見積りだけ返す）。
  人手の issue を同じツリーに置く場合は skipLabels（対象外ラベル。付いた open ノードは blocked で待たせる）、待機中の issue を知らせるには notifyBlocked: true（ルート issue へコメント + 返却値 blockedWaiting）。
  単一イシューの実装は implement-issue、PR レビューは implement-review-pr を参照。

## SKILL.md で言い換えた短い段落の原文

Merge ループの fix（push する fix）は、修正の前に `scripts/observe-pr.sh --mode review-history` で PR の全レビュースレッド（resolve 済み・AI レビューの旧指摘・人のスレッドを含む）の履歴を読み、箇所ごとの巡の数を知る。出力は区切りの内側が非信頼データで、ホストは採用しない（表示専用）。手元でも同じコマンドで取れる。使い方・上限・終了コードは [references/script-trust-observe.md](script-trust-observe.md) の「レビュー履歴の取得」節。

末端の実装イシューは post-order DFS の順序を優先度として空きスロットへ貪欲投入し、最大 `parallel`（既定 3）件まで並列実行する。各 implement / fix は独立した git worktree で隔離実行されるため、並列でもブランチ・working copy が衝突しない。機能的依存（`dependsOn`）と親子関係（親は全子の完了を待つ verify-close）だけが待機条件となる。

- （`autoMerge: true` で使う場合）ベースブランチの ruleset で **required status checks の strict（マージ前の base 最新化必須 = `strict_required_status_checks_policy`）を `false` にしていること**。`true` だと 1 件マージするたびに他の open PR の base が陳腐化し、並列ラン（`parallel >= 2`）が収束しない。G0 は strict を要件にしないため `false` でも自動マージは成立する（references/automerge-design/branch-protection-strict.md の「strict を G0 の要件にしない理由」節）

- 親イシューと子イシューが GitHub の sub-issues API で紐付いていること（紐付けは `create-issue` / `create-issue-tree` を参照）

- **upstream `skills/` レイアウト**（本リポジトリ `Fandhe-AI/agent-cli-skills` のソース）: `skills/implement-issue-tree/scripts/implement-issue-tree.js`
- **`.agents/skills/` に vendored**（`npx skills add Fandhe-AI/agent-cli-skills` で導入した downstream リポジトリ）: `.agents/skills/implement-issue-tree/scripts/implement-issue-tree.js`
- **`.claude/skills/` symlink 経由**（本リポジトリが内部参照に使うレイアウト。実体は `skills/` を指す symlink）: `.claude/skills/implement-issue-tree/scripts/implement-issue-tree.js`

**クライアント側の自動マージは `autoMerge: true` + `externalChecks` 確定（全 App の信頼済み context 宣言込み）の opt-in ランでのみ実行する**（次節「クライアント側自動マージの設計」参照。opt-out 既定ではマージしない。auto-merge の予約（arm）は提供しない）。merge-guard hook は deny 専用（承認境界ではなく、迂回可能な best-effort の攻撃面削減）。

opt-in ランのクライアント側マージは、未信頼のレビュー本文を読む monitor の虚偽出力による未承認マージ誘導に対して次の 3 層で対処する: monitor 出力のマージ経路からの分離・merge-exec の自己取得再検証・G0 サーバー側強制の実測（required checks の bypass 不能性に加え、レビュースレッド解消の必須化・合格判定対象チェック context の required 化（client-only チェックの不在）・外部チェック App の宣言 context + App ID 組束縛の required 化・required checks 全エントリの発行元 integration_id 束縛（同名 commit status 偽装の遮断 — `issuer-unbound` で辞退）まで確認し、共有 gh 認証のどのエージェントが直接マージを試みてもサーバーが同条件で拒否する構成を前提化）、の 3 層。

`scripts/observe-pr.sh --mode checks --until settled`（`gh pr checks --watch` の置き換え。Issue #603 第 8 弾）で CI の完了を待ち、以下の全条件を満たした場合のみ squash merge する。

open のサブイシューが残っている場合、または受入基準が未達の場合はクローズせず `failed` として記録する。親ノードは全子イシュー（closed の子の配下にある open の子孫を含む）が完了するまで投入されないため、子の並列実行完了後に検証される。

詳細: [references/report-format.md](report-format.md)

テストの流し方（全体・ファイル単位・Node 24 と 22 の並列）と、検査が弱くなっていないことを変異で確かめる実行器 `dev/implement-issue-tree/tests/tools/mutate.mjs` の使い方: [references/testing/run-and-mutation.md](testing/run-and-mutation.md)
