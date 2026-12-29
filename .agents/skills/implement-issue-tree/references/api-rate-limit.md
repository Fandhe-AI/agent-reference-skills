# API 残量ゲートと使用回数

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

並行ランは同じトークンの GitHub API 上限を分け合う。残量を見て新規着手を控え、ランが使った回数（推定）を返す仕組み（Issue #1022）と、並行ラン数の見積り方をまとめる。実装は `dev/implement-issue-tree/scripts/implement-issue-tree.src.js` の `rateGate`・`rateRead`・`measureApiRate`・`rateGatePlan` 等、測定は `scripts/measure-rate-limit.sh`。

## 上限は並行ランで分け合う

- REST（core）は認証主体ごとに 1 時間 5,000 回（enterprise は上限が違う）。GraphQL は別枠で、`gh pr` / `gh issue` / `gh project` 系や Projects が使う。ラン開始時のツリー取得（`fetch-tree.sh`）と依存宣言の抽出（`declared-deps.sh`）も GraphQL を主経路にする（下の「ラン開始時の取得の消費」節）。
- 同じトークンで動くすべてのラン・人手の `gh` 操作・CI がこの枠を共有する。N 並行ランは 1 ランの N 倍の速さで枠を消費する。
- 枠を使い切ると、取得の失敗でランが止まったり、着手 0 のまま多数のエージェントが動いたりする。

## 何を見て何を控えるか

| 項目 | 内容 |
|------|------|
| 読み取り | `gh api rate_limit`（core 枠を消費しない）を `measure-rate-limit.sh` 経由で読む。ラン開始時の基準標本・新規着手と monitoring 再開の前（dispatch の周回ごとに 1 回まで）・ラン終了時 |
| 下限 | `rateLimitCoreMin`・`rateLimitGraphqlMin`（既定 500）。残量がこれを割った軸があれば新規着手・monitoring 再開を保留する。0 でその軸のゲートを無効にする（残量の記録は続ける） |
| 実行中ノード | 実行中のノードがある間は待たずに保留し、完了を優先する。完了ごとに再評価する |
| 待ち | 実行中が 0 のとき、復帰まで（復帰待ち秒 + 5 秒・下限 30 秒）待って読み直す。1 ランで合計 `rateLimitMaxWaitSeconds`（既定 3600 秒）・8 回まで |
| 停止 | 待ちの上限を超える・タイマーが無い環境では、新規着手を止めて返却値 `apiRate.stopped` と未着手の note に理由・残量・下限・再開可能時刻（復帰時刻）を出す。実行中のノードは完了まで進む |
| 測定失敗 | fail-open（着手を止めない）。残量の読み取り失敗は残量不足の証拠ではなく、このゲートは API 浪費の抑制でありディスク枯渇のような破壊的資源の保護ではないため。連続 2 回失敗したらこのランの測定を止める。`apiRate.waits.readFailures` に残る |
| 再試行との関係 | 待ちは他の失敗の再試行の回数（`monitorsLeft`・`fixCount`・連続失敗・`agentRetryOnce`・依存宣言の attempt）に数えない |

## ラン開始時の取得の消費（Issue #1081）

開始時の取得は、子を持つノード数を K、依存抽出の対象ノード数を N として、以前は REST（core 枠）を約 K + N 回使っていた（`fetch-tree.sh` は親ごとに `sub_issues`、`declared-deps.sh` は番号ごとに `issues/<N>`）。今は GraphQL のエイリアスで階層ごと・チャンクごとにまとめ、REST を使わない。

| 実測（2026-12-06・32 ノードのツリー・依存抽出の対象 12 件・読み取りのみ） | REST（core）の呼び出し | GraphQL の呼び出し |
|----|----|----|
| 以前の `fetch-tree.sh` | 9 回（ルート 1 + `sub_issues` 8） | 0 |
| 以前の `declared-deps.sh` | 12 回 | 0 |
| 今の `fetch-tree.sh` | 0 回 | 3 回（階層ごと） |
| 今の `declared-deps.sh` | 0 回 | 1 回（チャンク 1 つ） |

- 呼び出し回数は `gh` を包む記録用ラッパーで数えた値で、新旧の標準出力は同一だった（`fetch-tree.sh` は `--repo` あり・なしの両方、`declared-deps.sh` は同じ `--numbers`・`--input-sha256`）。`rate_limit` の `used` の前後差は、同じトークンを使う他の消費で揺れて新旧の比較に使えなかった（新の `fetch-tree.sh` の `--repo` あり: core・graphql とも差 0）ため、回数を主な証拠にする。
- GraphQL の 1 クエリの cost は `rateLimit.cost` で 1（読み取りの query に `rateLimit{cost}` を足して実測。子 100 件の `subIssues` を含むエイリアス 4 件と 20 件のどちらも 1）。`--repo` を省いた起動（`{owner}/{repo}` を gh が解決する経路）でも REST は 0 回・GraphQL は `fetch-tree.sh` 3 回・`declared-deps.sh` 1 回だった。1 回の問い合わせの親は 20 個・子の見込み 100 件までに分ける。
- 失敗・形の崩れ・応答の欠落は途中結果を捨てて REST の予備経路で取り直す。予備経路の消費は以前と同じ（K + N 回）で、GraphQL 枠が尽きて core が満タンの場合（#589 の実例）でも取得を続けられる。
- 下限（`rateLimitCoreMin`・`rateLimitGraphqlMin` の既定 500）は据え置く。開始時の GraphQL の消費は数ポイントで下限に対して無視でき、REST の予備経路でも以前を超えない。`declared-deps.sh --rate-limit` は core と graphql の少ない方（どちらかが 0 なら復帰が遅い方）を返し、依存抽出が枠の枯渇を見るときに両軸を見る。

## 返却値 `apiRate` の読み方

`usage` は `rate_limit` の `used` の差分による**推定**（`estimated: true`）。トークンを共有する他のランや人手の消費も含むため上界になる。窓（1 時間）が切り替わると、古い窓の末尾の消費が不明なので `lowerBound: true`（下限値）になる。残量の測定自体は枠を消費しない。測定に一度も成功しなければ `observed: false`。

| 欄 | 意味 |
|----|------|
| `enabled` | 少なくとも 1 軸のゲートが有効 |
| `thresholds` | `coreMin`・`graphqlMin`・`maxWaitSeconds` |
| `usage.core` / `usage.graphql` | `used`（推定回数）・`windowRolls`（窓の切替回数）・`lowerBound` |
| `usage.reads` | 測定に成功した回数 |
| `waits` | `count`・`seconds`（上限による待ちの回数・要求した待機秒の合計）・`readFailures`・`depsCount`・`depsSeconds`（依存宣言の抽出が待った分。参考値で、`count`・`seconds` とは別に数える） |
| `last` | 最後の標本の `remaining`・`limit`・`resetAt` |
| `stopped` | 待てずに止めたときの `reason`（`no-timer` / `wait-count` / `wait-budget`）・`resource`・`remaining`・`min`・`resetAt`・`waitSeconds`・`waitedSeconds`・`maxWaitSeconds`。止めていなければ `null` |

## 並行ラン数の見積り

1. 単独で 1 ランを流し、`usage.core.used`（窓切替がなければそのまま。`lowerBound` なら別のランの標本を足して見る）と、メインセッションが測る経過時間 T（時間）から、1 ランの消費率 r = used ÷ T（回/時）を求める。
2. 余裕率 m（例 0.7）を掛けて、並行ラン数 N ≲ floor(m × 5000 ÷ r) とする。GraphQL も同様に見積もり、小さい方を採る。
3. 例: r = 1,200 回/時なら 5000 × 0.7 ÷ 1200 ≒ 2.9 なので 2 並行。
4. `waits.count` や `stopped` が出たら見積りが楽観的だった目印で、N を下げる。`rateLimitCoreMin` は他のランが使い切る前に控えるための余白で、並行数が多いほど大きくする。

## monitor の観測の GraphQL 化（Issue #1083）

`observe-pr.sh` の checks・required・reviews・threads・push は、PR の状態・HEAD・mergeable・最新コミットのチェック（check-run と commit status）・レビュー・スレッドを GraphQL の 1 問い合わせ（`PrObserveSnapshot`。`scripts/lib/observe-snapshot-lib.sh`）で取る。判定は変えない。GraphQL の応答を REST の形（小文字の語彙）へ写し、分類と重複排除は従来どおり `lib/observe-checks-lib.sh` が行う。モード名・payload・`inputSha256`・終了コードは同じ。

### 1 観測あたりの gh 呼び出し（実測。2026-12-06・`Fandhe-AI/agent-cli-skills#1088`・gh のシムで数えた回数）

| モード | 変更前 | 変更後 |
|--------|--------|--------|
| `checks --until settled` | REST 2（check-runs・status）+ GraphQL 1（gh pr view） | REST 0 + GraphQL 1 |
| `checks`（件数のみ）・`push` | REST 2 + GraphQL 1 | REST 0 + GraphQL 1 |
| `reviews` | REST 2（pulls/reviews・check-runs）+ GraphQL 1 | REST 0 + GraphQL 1 |
| `threads` | GraphQL 1 | GraphQL 1（同じ） |
| `required` | REST 3（rules・check-runs・statuses）+ GraphQL 1 | REST 1（rules/branches だけ）+ GraphQL 1 |

`push` は上の測定の後で、チェックの接続を読む前に状態・head・mergeable だけの問い合わせを 1 回挟むようにした（head 未更新・想定外の PR・コンフリクトのときはチェックの形の崩れで取得失敗にしないため。この 3 つは GraphQL 1 回で返る）。head が一致して件数まで読む観測は GraphQL 2 回になる。

CI 完了待ちは 1 起動でポーリング時は最大 22 観測、イベント経路は起床分を含め最大 44 観測・最大 5 起動なので、1 PR の 1 回の完了待ちあたり最大 220 観測（ポーリングのみなら 110）で、REST を最大 440 回減らす（GraphQL は追いページを除き最大 220 point）。GraphQL 1 回のコストは `rateLimit { cost }` で 1 point（check-run 15 件・レビュー 2 件・スレッド 4 件の PR で測定）。接続が 100 件を超えるときだけ追いページ（`after` カーソル。続きのある接続だけを取り直す）で、合計 50 回を超えたら取得失敗にする。

CI 完了待ちの起床には `gh event listen` の購読を使い、読み直しの間隔を延ばす。購読の件数にはアカウントごとの上限があり、並行ランは同じアカウントの枠を分け合う。購読による API 消費は未測定（副作用と前提は [script-trust-observe.md](script-trust-observe.md)「イベント購読の副作用と前提（`gh event listen`）」）。

### 新旧の比較（同じ実 PR に新旧のスクリプトを当てた payload）

`checks --until settled`・`checks`・`reviews`（外部レビュー App の slug・`github-actions`・`chatgpt-codex-connector`）・`threads`・`required` の 7 通りを、次の 6 PR で比べた。**全 42 組が payload（`inputSha256` を含む）まで一致**した（`push` はローカルの HEAD に依存するため対象外で、偽 gh の単体・結合テストで確かめた）。

| PR | 特徴 |
|----|------|
| `agent-cli-skills#1088` | open・未解決スレッド 4・bot（外部レビュー App・github-actions）のレビュー・不合格 2 |
| `agent-cli-skills#1099`・`#1102` | merged・チェック 15 件・スレッド解決済みと 0 件 |
| `actions#340` | closed・check-run の再実行あり（REST で重複込み 8 件・一意 6 件） |
| `actions#388` | 人（User）と bot のレビューが混在 |
| `actions#384` | github-actions のレビューだけ |

実測で確かめたこと（測定日 2026-12-06）:

- **重複排除**: rollup の `contexts` は REST と同じく再実行の古い分も返す（`actions#340` は rollup 8 件で、REST の 8 件と id の集合が一致）。最新だけを返す機構ではないので、写像のあとに従来の規則（同じ `(app.id, name)` は id 最大の 1 件）で畳む。畳んだ結果は REST 経路と一致（settled の total 6・非 settled の total 8）。
- **件数**: rollup の `totalCount` は REST の `total_count` + commit status の件数と同じ。non-settled の `total` は重複込みで REST と同じ数値になる。
- **`checkSuite.app`**: GitHub Actions と、測定時の外部レビュー App の check-run で null にならず、`databaseId`・`slug` が REST の `app.id`・`app.slug` と一致する。null の場合（外部の check-run など）は app 不明のキーとして畳まず数える。
- **レビューの作者**: REST は `<slug>[bot]`（例: `sonarcloud[bot]`）、GraphQL は `__typename: "Bot"` で login が `<slug>`（`[bot]` なし。実測当時は外部レビュー App の slug）。`__typename` が `Bot` で login が slug か `slug[bot]` のものだけを App の作者とみなし、同名の User は数えない。
- **StatusContext**: 測定した 4 リポジトリ（`agent-cli-skills`・`actions`・`fandhe-backend`・`fandhe-frontend`）の直近 PR に commit status を持つものが無く、**実データでは未測定**。次は設計上の扱いで、単体表（`observe-snapshot-unit.test.mjs`）で固定している。`state` は小文字化して REST と同じ語彙にする。`EXPECTED`（未報告の必須 context）は REST の `status`・`statuses` に現れないので外す。同じ context が複数あれば `createdAt` が最新の 1 件に畳む（rollup が最新だけを返す保証に頼らない）。

### 失敗の扱い

GraphQL の `errors`・`pullRequest` の欠落・最新コミットの oid が `headRefOid` と一致しない応答・ページをまたいだ head の変化・要求した接続の欠落・未知の node 型・ページ数の超過は、すべて取得失敗（`err: 1`）で、「0 件」「未完了 0」「レビュー 0」へ畳まない。`statusCheckRollup` が null で oid が一致する場合だけチェック 0 件として扱う。

## merge-gate の読み取りと rules/branches のキャッシュ（Issue #1084）

### merge-gate の check-runs・statuses・reviews を GraphQL に寄せる

`merge-gate.sh` は、`commits/<HEAD>/check-runs`・`commits/<HEAD>/statuses`・`pulls/<n>/reviews` の REST を、observe-pr.sh と同じ `PrObserveSnapshot`（`lib/observe-snapshot-lib.sh`）に置き換えた。ruleset（`rules/branches`・`rulesets/<id>`）・`apps/<slug>`・`actions/workflows`・`actions/runs`・`git/trees` は REST のまま。`gh pr view`・`gh pr checks`・スレッドの GraphQL は元から GraphQL なので触らない（`gh pr checks` は件数 `checks` の源）。判定語・段階・payload のキーは変えない。

- g0 の client-only の位置で 1 回（`withChecks`）。external の段階に入るところで、外部 App が 1 件以上あるときだけ 1 回（`withChecks` と `withReviews`）取り、App ごとのループで使い回す。`args.coveredChecks` の宣言で checks 段から外す名前があるときだけ、`gh pr checks` の後に 1 回（`withChecks`）取り直す（Issue #1126）。100 件を超える接続だけ追いページ（上限 50 ページ）。
- スナップショットの `head` が view の HEAD と違えば `head-moved`（g0 は `g0/head-changed`、checks 段の取り直しは `checks/head-changed`、external は `external/head-changed`）で止める。REST は `commits/<HEAD>` で HEAD に固定していたので、その固定を保つための検査。
- 既知の差: `checkSuite.app` が null の check-run は発行元を確認できず、`unissued`（`checks-not-green`）か external の not-green / missing に倒れる（合格には倒れない）。実行の途中で head が動いたとき、旧経路は古い HEAD のデータで先へ進み後段の `--match-head-commit` で落ちたが、新経路はゲートの中で止まる（どちらも辞退。早く止まるだけ）。

| 1 回のゲート（k = 適用 ruleset 数・n = 宣言した外部 App 数） | 変更前 | 変更後 |
|--------------|--------|--------|
| REST | rules 1 + rulesets k + apps n + check-runs 1 + statuses 1 + reviews n + check-runs n | rules 1 + rulesets k + apps n |
| GraphQL | gh pr view 1 + gh pr checks 1 + スレッド 1 | 上 + スナップショット 1（g0）+ 1（n >= 1 のとき） |

例: 外部 App を 1 件だけ宣言（k = 1・n = 1）なら REST は 7 回から 3 回、GraphQL は 3 回から 5 回（別の枠）。

実測（2026-12-06・`Fandhe-AI/agent-cli-skills#1106`・gh のシムで数えた回数。ゲートは checks 段階で止まったので external は未到達）: `--external` が外部レビュー App 1 つだけの構成で REST 5 → 3、GraphQL 2 → 3。payload（`inputSha256` を除く）は新旧で一致した。external の段階まで進む場合は、REST の reviews 1 回（当時レビュー型として扱っていた外部レビュー App 以外の App があればさらに check-runs 1 回）が App 数分だけ減り、GraphQL は 1 回増える。GraphQL は別の枠（5,000 points/時。1 回 1 point）で、core 枠の REST を減らすのが目的。

### rules/branches のキャッシュ

- **observe-pr.sh `--mode required` だけがキャッシュする**（助言的な観測。出力はマージ可否に使わない）。(a) 1 起動の中では、最初に取得・解析に成功した required context の集合をプロセス内に覚え、`--wait` の 2 回目以降の観測で取り直さない。(b) 起動をまたぐ分は `gh api --cache <秒>s` のディスクキャッシュ（`OBSERVE_PR_RULES_CACHE_SEC`。既定 600・最大 3600・0 で付けない。範囲外・数字以外は既定へ戻す）。monitor の 3g は 1 起動で最大 6 観測、それを attempt の回数だけ繰り返すので、REST は 1 観測 1 回から 1 起動 1 回（TTL 内の再起動では 0 回）になる。
- **merge-gate.sh は使わない**。G0 は `rules/branches` の中身が判定の根拠で、ruleset の変更を安く確実に検知する手段が無い（`rulesets` の `updated_at` を読むにも REST が 1 回要り、ETag の条件付きリクエストは `--paginate` と組み合わせにくい）。gh のキャッシュは同じユーザーなら誰でも書き換えられるので、ゲートの根拠にしない（静的テストで `--cache` を禁じる）。
- **無効化の条件**: TTL の経過、プロセスの終了（(a)）。取得・解析に失敗したら覚えず、gh のキャッシュ経由の取得が失敗したときはキャッシュなしで 1 回取り直す（下の実測のとおり gh は 404 も TTL の間返すため）。古いキャッシュで起こりうるのは、monitor の 3g が不足 0 を早めに出す、または外れた context を待ち続けて exhausted になる、の 2 つだけ。どちらも merge-gate が毎回 `rules/branches` を取り直して判定するので、G0 と unissued の判定は常に最新の ruleset に基づく。
- 実測（gh 2.106.0・2026-12-06・キャッシュ先を一時ディレクトリにして読み取りだけ）: `--cache 60s --paginate` の 2 回目はネットワークに出ない（所要 0.8 ms。1 回目は 300 ms）。404 の応答もキャッシュされ 2 回目は即座に返る（計画時の想定と違った。上のキャッシュなし再取得で吸収）。存在しないブランチの `rules/branches` は 200 の空配列で、これもキャッシュされる（従来と同じ「required 0 件」）。キャッシュ先に書き込めなくても終了コードは 0。

### 複数 PR のエイリアス一括化は採らない

観測とゲートは PR ごとに別の monitor / merge-exec エージェントが別のプロセスで起動し、封筒の nonce と `inputSha256` も PR ごとに束縛される。複数 PR を 1 回の問い合わせにまとめるには、ホスト側でまとめて観測する担い手と PR ごとの封筒への分配、プロンプトと照合、生成物の予算をまとめて作り直す必要がある。#1083 の「統合モードは見送り」と同じ判断で、REST の削減は上の変更で十分と見て採らない。

## base 側の失敗のゲートの読み取り（Issue #1113）

`args.baseRedGate: true` のときだけ、`observe-pr.sh` の `failed-checks`（`names` が空でないとき）と `base-checks` が、base ブランチの最新コミットのチェックを GraphQL の 1 クエリ（`BaseChecks`。`ref.target.statusCheckRollup.contexts` を 100 件ずつ。読み取りだけ）で読む。1 ページに収まれば 1 リクエストで、100 件を超えるときだけ追いページ（50 ページが上限で、超えると取得失敗）。

- **回数**: 止める判定の観測は fix 前の `failed-checks` の 1 回に便乗する（追加のリクエストはその 1 クエリだけ）。再観測は、控えている間のマージ成功・CI の通過の合図で最大 6 回（ラン開始時の観測を含む）と、実行中が 0 になる直前の 1 回で、ラン全体で最大 7 回。並行する合図は 1 回に共有する。1 回の再観測は名前を渡さず（`--all-names`）、base の最新コミットのチェックを全ページ読んで、控えている名前を全部判定する（控えの件数に依らず 1 観測。100 件以内なら 1 クエリで、追いページは別）ので、観測はラン全体で最大 7 回（取り直しを足すと最大 14 回）。重複なしの名前が 1000 件を超える base は取得失敗にする。`baseRedGate` が false なら 0 回。
- **実測（2026-12-07・`refs/heads/main`）**: `BASE_CHECKS_QUERY` は実 API でそのまま通った（target は `Commit`・contexts は 10 件・`pageInfo` あり・CheckRun の `checkSuite.databaseId` と `app.slug` も取れた）。末尾に `rateLimit { cost }` を足した実測で cost は 1。測ったのは contexts が 1 ページに収まる場合だけで、追いページのコストは測っていない。
- **失敗の扱い**: GraphQL の `errors`・`ref` の欠落・Commit でない target・oid の形の崩れ・ページをまたいだ oid の変化・未知の node 型・カーソルの形の崩れは取得失敗で、「チェック 0 件」に畳まない（`statusCheckRollup` が null で oid が取れた場合だけ 0 件）。取得失敗はゲートを新しく止めない向きに倒し、控えも変えない。


## 制約と非目標

- 待ちの再評価は実行中ノードの完了ごと・全体が止まった後にしか行わない（長い monitor の最中は再評価が遅れる）。タイマーによる定期再評価は今回の範囲外。
- `waits.seconds` は要求した待機秒の合計で、実測の壁時計ではない。
- `dryRun: true` では測定しない（`apiRate.observed` は `false`）。
- 各エージェント内の `gh` 呼び出しの個別のレート制限は、既存の再試行・分類（`pr-push` の `rate-limited` など）に任せる。このゲートは新規着手・再開の頭でだけ働く。
- 封筒つきの測定値は転記ミスの検出であり、マージ・push・削除の可否には使わない（`script-trust-model.md`）。
- ゲートの測定と待機後の再測定は agent 呼び出しを使う。最初の着手でも通過後に予算を再判定し、待機前の測定分は免除、待機後の再測定分は数える（Issue #1027。`agent-call-budget/counting-and-stop.md` の前進保証）。
