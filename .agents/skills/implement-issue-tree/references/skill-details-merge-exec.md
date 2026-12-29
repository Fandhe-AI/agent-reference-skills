# Step 6 マージ実行条件・外部チェック待機・コマンド例

`skill-details.md` から分けた主題別ファイル。Step 6 のマージ実行条件と外部チェック待機・コマンド例の全文。 逐語で移した原文で、「前掲」「後述」などは移動前の位置関係を指す。

## Step 6 マージ実行条件と外部チェック待機

**マージ実行条件:**
1. **CI 全 green**: 全チェックが success / neutral / skipped で完了し、failure / cancelled / timed_out が 0 件かつ pending / queued / in_progress が 0 件であること。pending が残るなら監視を継続する。かつ**チェック総数が 1 件以上存在する**こと。0 件は green とみなさず、監視側は最大 10 分の再確認後に `blocked`（quality）で停止する（workflow の `on:` 条件・パスフィルタによる全 job スキップや required workflow 未配置で CI が一度も起動していない PR を自動マージしない fail-closed。merge-exec 側もチェック総数 0 件・`gh pr checks` の非ゼロ終了を `checks-not-green` として辞退する）。**例外**: state が `OPEN` かつ `mergeable: CONFLICTING` の PR はチェック総数 0 件であっても `blocked` へは進まず、そのまま `conflicting`（base 取り込み専用エージェントへ回す。`fixCount` を消費しない独立予算 `baseMergeCount`）へ回す — コンフリクト PR は test merge commit が作られないため `pull_request` トリガーの CI check-run が構造的に起動せず、待っても収束しないため。`mergeable: UNKNOWN` は算出待ちとして扱い、`CONFLICTING` とは扱わない（誤検出による base 取り込み予算の空費を防ぐ）。**required context の揃い待機（autoMerge ラン、Issue #577）**: monitor は ruleset の required context が HEAD 上に（check-run 名または commit status context として）揃うまで `ready` を返さず、最大 10 分の有界待機後も不足なら `timeout`（再監視）にする。速く終わる AI レビュー系チェックだけが先に揃った状態での早期 `ready` を防ぐ助言的判定で、発行元束縛は merge-exec (G0 (v-b)) が担う。merge-exec は束縛済み check-run の未発行のみ（integration_id が全て数値）なら `checks-not-green`（再監視）、integration_id が数値でない・検証不能なら `issuer-unbound`（終端）を返す。 **監視側の 0 件検出**: monitor は CI の完了待ち（`observe-pr.sh --mode checks --until settled`）に入る前に head のチェック総数（check-run + commit status の合計）を取得し、確定値が 0 件ならただちにこの総数 0 件の判定（有界待機 + `mergeable` 再判定）へ直行する（どちらかの取得に失敗した場合は 0 件扱いにせず `checksTotal` を省略して完了待ちへ進む）。完了待ちが `--attempt` の上限（最大 5 回）を使い切った場合も `timeout` を返さず総数確認へ進む。`timeout` を返してよいのは「チェックが 1 件以上存在し pending のまま監視上限に達した場合」のみで、ホストは `checksTotal: 0` の `timeout` を受理せず `conflicting` へ再判定する（0 件のまま監視枠 7 ラウンド〔1 ラウンド最長およそ 45 分〕を空費して `failed` 終端する経路を塞ぐ）。
2. **外部チェック指摘なし**（または「外部チェックなし」が `args.externalChecks: []` で確定していること）: `args.externalChecks` と Step 1 の観測結果に基づき後述の待機手順を実施する。構成が確定できない場合・確定済みの外部チェック App について HEAD sha に対する合格の根拠（許容 conclusion の check-run、または APPROVED レビュー）を確認できない場合はマージしない（「指定した App のチェックが緑」ではなく「指定した App のチェックが**存在し**かつ緑」を条件とする）。
3. **未解決レビューコメントなし**: GraphQL API で全スレッドが resolved 済みであること。**resolve を実行してよいのは Merge ループの fix エージェント（push する版）のみ**: 自分の修正がリモート head に反映済みであることを前提に、(a) 当該ラウンドの push 成功直後は自分が修正対応したスレッド（monitor の構造化出力由来・host 検証済みの threadId に限る。fix が自分でスレッド一覧を再取得して対象を広げることは禁止）を、(b) push なしラウンド（過去ラウンドで修正・push 済み）はホストが決定的に算出した許可リストのみを対象に、GraphQL `resolveReviewThread` mutation で resolve し（Issue #759）**resolve は fix が `scripts/reply-resolve.sh`（run-verified.sh 経由・1 コマンド）で実行し、resolve の前に sha とブランチ名だけの定型の対応報告をスレッドへ返す。返信が SUBMITTED で成功したスレッドだけを resolve し、返信に失敗したスレッドは未解決のまま残す（最終的に blocked で人間判断）。返信本文はレビュー本文・fix の自由文を含まず、sha はスクリプトが観測したローカル HEAD・origin・PR head の一致値。反論・議論のコメントは引き続き禁止。**、`required_review_thread_resolution` ゲートを人手なしで解消する（fix 以外の全経路での resolve は禁止する。オーナー判断）。**(b) の許可リストはホスト側の決定的照合のみで算出する**: monitor が毎ラウンド返す `compareStatus`（ホストが渡した前回観測 sha から今回 headSha までの `gh api compare` 結果）を純粋関数 `applyResolveProofObservation` が観測し、`ahead` かつ直前ラウンドで実際に push が成功していた場合のみ `resolveProof.pushHead` を進めて `changedFiles` を累積する（`behind`/`diverged`/取得不能は force-push 等とみなし fail-closed で全体をリセット）。許可リストは `computePermittedNoPushResolveIds` が、その `resolveProof.files`（host 実測済み push の変更ファイル集合）に `path`（GraphQL reviewThreads の path）が含まれるスレッドのみへ絞って算出する（fix 自身の申告 sha・自前の git fetch / merge-base --is-ancestor による反映確認は一切使わない。ファイル内容の反映確認による代替経路も設けない）。resolveProof はプロセス内限定で状態ファイルへ永続化せず、resume 直後は必ず空（fail-closed）から再測定する。**現状（2026-08-21）**: `compareStatus`/`changedFiles` は未信頼レビュー本文を読む monitor の自己申告にすぎず host が `gh api compare` を自ら実行して裏取りできないため、`computePermittedNoPushResolveIds` は proofState の内容に関わらず**常に空リストを返す**（fail-closed）。(b) 経路は専用の未信頼テキスト不読 proof エージェント新設まで**恒久的に不成立**であり、resolve が成立するのは (a) のみである。詳細な状態遷移・残存リスクは references/automerge-design/resolve-proof.md「resolve 前提のホスト側決定的照合」を参照。monitor / merge-exec / merge-verify / Review ループ（push 前）の fix は resolve mutation を実行しない。resolve の失敗は致命的ではなく、未解決のまま残ったスレッドは次周回の monitor が unresolved として拾う。fix エージェントが検討した結果 **fix 不能・現イシューのスコープ外と判断したコメント**は、**resolve せず**その場で Issue 化もせず、対応しない理由と対応案を references/out-of-scope-support.md の「実装対象外（out-of-scope）の扱い」節の手順に従い **PR 本文の「対象外（out-of-scope）」節に記録する**（対象外スレッドへの自動フローの責務は記録まで）。記録されたスレッドは未解決のまま残るため、人間が resolve しない限り監視は unresolved-comments → blocked へ落ち、最終レポートでの issue 化承認・手動 resolve の判断に乗る。**P0/P1 相当・セキュリティ上の指摘（脆弱性・認証認可・秘密情報露出・破壊的操作等）は「対応不要・スコープ外」の記録のみで済ませることを禁止する**（修正するか、修正不能なら blocked としてユーザー判断へ委ねる。判断がつかない場合は安全側に倒し P0/P1 相当として扱う）。**Issue 化の要否はユーザー承認前に確定させない**（Issue 化の実行判断は同節の手順 3・4 に従い最終レポート確認時にユーザー承認のうえで実施する）。

完了待ちが終わった（`met`）だけで合格にしない。封筒の件数（`passed` / `pending` / `failed` / `total`）で全チェックの結論を確認する。pending が残ったまま待機上限（`exhausted`）なら `timeout`。`failed` があれば修正エージェント（fix）へ渡す。

**外部チェック待機の 4 分岐（`args.externalChecks` と Step 1 の観測結果による）:**
- **確定不能（`externalChecks` 未指定）**: 外部レビューを省略してよいか判断できないため、CI の結果にかかわらず `state: blocked` で停止する。ホスト側にも同じゲートがあり、監視エージェントが `ready` を返しても**新規マージ**は行わず `blocked` で終端する（プロンプト + ホストの二重検証）。停止理由には観測結果（参考値）と再実行用の `args` 例が記録され、`blocked` + `pr` は次回ランの monitoring 再開対象となる。ただし PR が既に `MERGED` の場合（前回ランでマージ済み・状態記録に失敗した PR）のクローズ・状態記録の回復は、回復専用 merge-exec（allowMerge=false。プロンプトに `gh pr merge` を含まない）+ merge-verify の `state=MERGED` 独立確認を経て `merged` 終端できる（新規マージ経路は開かず、PR がマージ済みでなければ未確定理由の `blocked` で終端する）。
- **外部チェックなし確定（`externalChecks: []`）**: 外部レビュー待機はスキップする。CI 全 green と未解決スレッドなしのみで判定する。
- **外部チェック（例: sonarcloud）**: CI の完了待ち（`--until settled`）は「**存在する**チェックが緑になったか」しか保証せず、App がそもそも起動していなければ何も監視しないまま全 green と判定される。そのため App ごとに **HEAD sha に対する check-run の起動そのもの**を確認する（この確認がないと、`externalChecks` で `sonarcloud` を明示しても SonarCloud が未起動のままマージできる fail-open になる）。0 件なら最大 10 分待って再確認し、それでも 0 件なら `state: blocked` で停止する。check-run を作らずレビューのみ投稿する App のために `<slug>[bot]` レビューの HEAD sha 一致もフォールバックとして確認する（**レビューは `state` まで検証する**。合格にできるのは「`APPROVED` が 1 件以上、かつ `CHANGES_REQUESTED` / `COMMENTED` / `PENDING` が 0 件」の場合のみで、否定的レビューが `APPROVED` と併存する場合も不合格とする。merge-exec はレビュー本文を読まず内容を評価できないため、評価できないものは fail-closed で不合格とする。`DISMISSED` は GitHub 上で無効化済みのため判定に含めない）。
  - 以前のレビュー型の App（レビューの到着を待ち、レビュー起動のコメントで催促していた App）も、他の App と同じく check-run だけで判定する（旧レビュー型の特別扱いは廃止）。
  - `blocked` が再実行でも解消しない場合は slug の誤記、または当該 App が対象リポジトリで動作していない可能性がある。App の導入状況を確認するか、`args.externalChecks` から当該 slug を除外して再実行する。

## Step 6 コマンド例

```bash
# HEAD sha を取得（push のたびに取り直す）
HEAD_SHA=$(gh pr view <pr-number> --json headRefOid -q .headRefOid)

# CI の完了待ち（monitor が run-verified.sh 経由で実行する。--attempt を 1 から最大 5 回まで増やして再実行 = およそ 45 分。Bash の timeout は 600000。上限はスクリプトが強制する）
bash "<skillDir>/scripts/run-verified.sh" <sha256> observe-pr.sh --nonce <nonce> --mode checks --pr <pr-number> --until settled --wait --attempt 1
# 封筒の payload: passed / pending / failed / total。pending が 0 件で met。failed が 0 件、pending が 0 件であること

# 外部チェック App（例: sonarcloud）が HEAD sha に対して起動しているかを確認する
# commits/<sha>/check-runs は sha でスコープ済みのため jq 側で sha 比較は不要
gh api --paginate "repos/{owner}/{repo}/commits/${HEAD_SHA}/check-runs" \
  --jq '[.check_runs[] | select(.app.slug == "sonarcloud") | (.conclusion // .status)] | group_by(.) | map({v: .[0], count: length})'
# → 出力は状態 enum ごとの件数のみ（チェック名・description は取得しない）
# → 全ページの count 合計が 0 なら未起動。最大 10 分待って再確認し、なお 0 なら blocked で停止する
# → 0 件のときは <slug>[bot] レビューをフォールバックとして確認する（state 別件数のみ取得する）
gh api --paginate "repos/{owner}/{repo}/pulls/<pr-number>/reviews" \
  --jq "[.[] | select(.user.login == \"sonarcloud[bot]\" and .commit_id == \"${HEAD_SHA}\") | .state] | group_by(.) | map({v: .[0], count: length})"
# → 合格にできるのは APPROVED が 1 件以上かつ CHANGES_REQUESTED / COMMENTED / PENDING が
#   0 件の場合のみ。否定的レビューが APPROVED と併存する場合も不合格（fail-closed）
#   （check-run が 1 件以上ある App は check-run の合格に加え CHANGES_REQUESTED 0 件が条件）

# マージ実行エージェント側の再検証も本文を読まず「件数・状態 enum」のみへ正規化して取得する
# （確定済み App ごとに実行する。合格の根拠が 1 件もなければ external-review-missing でマージしない）
gh api --paginate "repos/{owner}/{repo}/commits/<検証した HEAD sha>/check-runs" \
  --jq '[.check_runs[] | select(.app.slug == "sonarcloud") | (.conclusion // .status)] | group_by(.) | map({v: .[0], count: length})'
# → --jq はページごとに適用されるため出力はページ数ぶんになる。全ページを合計して判定する

# レビュースレッドの解決確認（GraphQL）— 100 件超はページネーションで全件取得する
# after: $cursor を使い pageInfo.hasNextPage が false になるまでループする
gh api graphql -f query='
  query($owner: String!, $name: String!, $number: Int!, $cursor: String) {
    repository(owner: $owner, name: $name) {
      pullRequest(number: $number) {
        reviewThreads(first: 100, after: $cursor) {
          nodes { isResolved comments(last: 1) { nodes { body author { login } } } }
          pageInfo { hasNextPage endCursor }
        }
      }
    }
  }' -F owner="{owner}" -F name="{repo}" -F number=<pr-number> -F cursor=""

# CI 全 green・外部チェック指摘なし・未解決レビューコメントなしの場合のみ squash merge
# （実行するのは監視エージェントではなくマージ実行エージェント。上記条件を自ら再取得して検証したうえで実行する）
gh pr merge <pr-number> --squash --delete-branch --match-head-commit <検証した HEAD sha>
```
