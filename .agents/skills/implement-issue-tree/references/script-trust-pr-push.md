本書は [script-trust-model.md](script-trust-model.md)（索引）から分けた。文中の「上の」「末尾の」「次々節」などの位置を示す語と節名は分割前の 1 ファイルでの位置関係を指す。節の所在は索引で引く。

## 第 4 弾: pr-create と fix の push（`pr-push.sh`）と起動時のハッシュ予検査

### `pr-push.sh`: 検証権限のある経路の push

`pr-push.sh` は pr-create と fix（検証権限を持つエージェント。ビルド・lint・テストを実行できる）が使う。`base-merge.sh`（検証権限を持たず、コンフリクトを解消しない）とは役割が違い、**push と base の取り込みを決定的にし、判断だけをエージェントに残す**。

| モード | スクリプトが行う | エージェントに残る判断 |
|--------|------------------|----------------------|
| `prepare` | routing ガード（`--repo` があるとき）・未コミットの変更の拒否・base の fetch（worktree ごとの ref に固定）・起点の確立と sha の一致確認・base の取り込み | コンフリクトの解消・commitlint に合わせた subject の決定（`--subject-file`）・ビルド・lint・テスト |
| `push` | routing ガード（`--repo` があるとき）・途中のマージ（MERGE_HEAD）の拒否・固定した base が HEAD の祖先でなければ拒否（`base-not-merged`）・差分ゼロの拒否（pr-create）・`pv_push_verified` による push と前後の突き合わせ（結果に `headSha` を添える）。fix のみ、メッセージだけの書き直しは lease 形の `pv_push_rewrite_verified`（`pushed-rewritten`・`replacedSha` を添える。下の「push の形は 2 形」） | 修正のコミット・opt-in テストの実行 |
| `pr` | routing ガード（`--repo` があるとき）・サーバー上のブランチ head と `--expect-sha` の照合・Closes 対象 Issue の milestone 確認・open PR の検出（同一リポジトリの head だけ。base と head の sha の照合）・`gh pr create` | タイトルと本文の文面・既存 PR 本文の追記 |

- **封筒を使わない。** 結果の最後の 1 行 `PR_PUSH_RESULT {…}` は固定語彙・整数・40 桁 16 進だけで、ホストは採用しない。`base-merge.sh` と同じ理由（上の第 3 弾「封筒なしで足りる理由」）で、ホストが読む値は従来のエージェントの返却値（`prNumber`・`pushed`・`commitFailed`）と同じで、新しく採用する値は無い。`pushed: true` の誤報が resolve (a) を解禁し得る点は従来と同じ経路で、`pushed` は `pv_push_verified` の二条件でしか `pushed` にならない（スクリプトを経由しない自己申告に戻らない）。
- **routing ガードは `base-merge.sh` と同じ関数。** `lib/base-merge-lib.sh` の `routing_check_remotes`（fetch URL と push 先 URL の全行を `url_allowed` で照合）を共有する。`--repo` はホストが `args.repo` を持つときだけ渡す。**持たないランでは照合しない**（従来の pr-create / fix も照合していない）。この場合の別リポジトリへの push の防御は、fix の手順 0（`gh issue view` の title 照合）と、隔離 worktree の運用に依存したままである。`args.repo` を渡すと pr-create / fix も `base-merge.sh` と同じ強さになる（`prepare` だけでなく `push` の push の直前と `pr` の gh の前にも同じ照合を実行する。remote の URL は本体の `.git/config` を共有する worktree 間で書き換えられ得るため）。`pr` モードの `gh pr list` / `gh pr create` / `gh issue view` も `-R <repo>` で束縛し、milestone の件数を読む `gh api` は path に repo を埋める。プロンプトが実行する再利用 PR の本文取得・更新（`gh pr view` / `gh pr edit`）にも同じ `-R` を渡す。
- **コンフリクトの扱いは `base-merge.sh` と逆。** 検証権限のある経路なので、`prepare` はコンフリクトを解消せず**マージを途中のまま残して `conflict` を返す**（エージェントが解消し `git commit -F` で確定する）。途中のまま `push` を呼んでも、`MERGE_HEAD` が残っていれば `merge-in-progress` で止まり push しない。commit hook が既定 subject を拒否したときは abort して `hook-rejected` を返し、エージェントが subject を決めて `--subject-file` つきで再実行する。解消後のコミットが hook に拒否されたときは、エージェントが `git merge --abort` して失敗で返す（プロンプトが固定する）。
- **push の形は 2 形。** 通常は `git push --no-follow-tags origin HEAD:refs/heads/<branch>`（`lib/push-verify.sh` の `pv_git_push`）。`--no-verify` を使わない。例外は **fix の push だけ**（Issue #696）: fix が CI（commitlint など）に拒否された既存コミットのメッセージだけを書き直すと、リモート head が HEAD の祖先でなくなり通常の push は non-fast-forward で拒否される。そこで `try_rewrite_push` がスクリプト自身の `git fetch` で観測したリモート head R について、`R --not HEAD`（捨てるコミット）の**すべて**に、tree が同じ・親の数が同じ・親が位置ごとに対応する（捨てる側の親は対応先、それ以外は同じ sha）コミットが `HEAD --not R` の側にちょうど 1 つあること（`pp_rewrite_equivalent`。各 100 件まで。候補が複数なら拒否）を確かめたときだけ、`pv_git_push_lease`（`--force-with-lease=refs/heads/<branch>:<R>`。期待値は呼び出し側が `pv_is_sha` を通した観測値で、エージェントの申告値ではない。値なしの lease・`+` refspec・`--force` は使わない）で push する。結果は `pushed-rewritten`（ls-remote の値が HEAD と一致）・`race`（lease で拒否され、リモート head が観測値とも HEAD とも違う）・`push-failed`（hook・通信エラー・サーバー側の force push 禁止、または tree か親が変わる書き換えで判定が合わなかったとき）。判定できない（fetch 失敗・ブランチ無し）、R が HEAD の祖先のときは通常の push に任せる。HEAD に新しいコミット（base のマージや修正）が余分にあっても許す: fast-forward の push でも同じ内容が送られ、force によって新たに失われるものは無いため。`pr-create` では lease を使わない（コード上でこの分岐に入らない）。静的ガードは lease 形を `lib/push-verify.sh` の 1 行に固定する。ruleset が force push を禁じているリポジトリでは拒否されて `push-failed` になる（設定は変えない）。push の標準エラーは URL を含み得る行（`To <url>`・`failed to push some refs to '<url>'`・`://` を含む行）を除いて出す（どの出力にも URL を出さない）。
- **起点の取り違えを止める。** `prepare` は checkout 後の HEAD が決めた sha と一致することを確かめ（`sha-mismatch`）、`push` は pr-create で base との差分ゼロなら push しない（`no-diff`）。remote ahead（第三者の push と区別できない）は採用せず `remote-ahead`、双方向とも祖先でないなら `diverged`、リモートにあるのにローカルの `refs/heads/` が無ければ `local-missing` で止まる（判定は `lib/pr-push-lib.sh` の `pp_decide_origin` で、表の単体テストが固定する）。
- **既存 PR の再利用は base と head の sha が一致する 1 件だけ。** base が違う PR・head が動いている PR・複数の PR は再利用も新規作成もしない（`pp_classify_pr`）。fork の同名ブランチの PR（`isCrossRepository`）は一覧から除く。
- **PR の head はサーバーで確認してから使う。** `push` の結果（`race`・`unverified` を含む）に関わらず、`pr` モードは `git ls-remote` で得たサーバー上のブランチ head が `--expect-sha`（`push` の結果の `headSha`）と一致しなければ、作成も再利用もしない（`remote-head-mismatch`・`remote-head-unknown`・`remote-head-missing`）。ローカル HEAD が `--expect-sha` と違えば `head-moved`。push 後に第三者が積んだ未レビューのコミットを含む PR を自動マージ経路へ渡さない。プロンプトは `race` で PR 作成を止める（`unverified` はこの照合に委ねる）。
- **base は worktree ごとの ref に固定する。** `prepare` は base を `refs/worktree/pr-push/base`（linked worktree 間で共有されない）へ取得し、以降の取り込み・`push` の base 検査・差分ゼロ確認はこの ref を使う。並列 worktree が共有する `refs/remotes/origin/<base>` は削除しない（別の worktree が参照中に消すと、そちらの取り込みや検査が解決できず正常な作業を失敗終端させる）。`git fetch` による共有 ref の前進は git の通常動作で、固定した base には影響しない。
- **milestone の確認（create-pr スキル Step 2.5 の手順 3 と同じ判定）。** リポジトリに milestone が 1 件も無ければ非運用とみなして確認しない（`not-used`）。件数・Issue の milestone を取得できなければ PR を作らず止まる（`milestone-check-failed`。取得失敗を非運用や割当済みと読み替えない）。未割当は警告つきで続行し、新規作成なら PR 本文へ警告行を足す（再利用ならプロンプトが追記する）。自律運転ではユーザーの同意を取れないため、create-pr の『候補が 1 件なら同意を得て割り当てる』は行わない（milestone を書き換えない）。判定は `lib/pr-push-lib.sh` の `pp_milestone_status`（表の単体テストが固定する）。
- **milestone の取得失敗の原因分類と再試行（Issue #732）。** 失敗した gh の標準エラーは `pp_gh_cause` が固定語彙（`rate-limited` / `forbidden` / `not-found` / `server-error` / `network` / `other`）へ分類する。本文は照合にだけ使い、結果にも診断にも出さない（外部由来の文字列を通さない）。`rate-limited` / `server-error` / `network` は有界に再試行する（`PR_PUSH_MS_ATTEMPTS` 既定 3 回・上限 5、`PR_PUSH_MS_WAIT_S` 既定 5 秒 × 試行番号・上限 30。不正な値は既定へ戻す）。再試行しても **レート制限だけは `milestone: unknown` で続行**する: milestone の確認は PR 本文の警告にしか使わず（割り当てはしない）、一過性の API 制限で push 済みの PR 作成まで落とすと、次ランが高コストな Recover になるため。新規作成なら本文に「確認できなかった」警告を足す（再利用でもプロンプトの追記指示は `unassigned` / `unknown` の両方で警告を足す）。**それ以外の原因（権限・404・原因不明・再試行後も続く 5xx / ネットワーク）は従来どおり `milestone-check-failed` で止まる（fail-closed）。** 結果には固定語彙の `cause` と、再試行したときだけ整数の `milestoneAttempts` を添える。
- **静的ガード**（`dev/implement-issue-tree/tests/script-static-guard.test.mjs`）は `pr-push.sh` と `lib/pr-push-lib.sh` も走査する。`gh` は `pr list` / `pr create` / `issue view` と、milestone 件数を読む `gh api`（GET のみ）だけを呼ぶ（merge・review・close・edit・API の書き込みの綴りが無い）。

### 起動時のハッシュ予検査（`run-verified.sh --verify-only`）

**何をするか。** ラン開始時（シードの取得の直後・状態の読み込みの前）に 1 回、`SCRIPT_SHA256` の全エントリ（`<sha256> <スクリプト名>` を 1 行ずつ）を skillDir の実ファイルと照合する。`skillDir` を渡したランで行う（`dryRun` を含む。`dryRun` で `skillDir` を省略したラン〔スクリプトを使わない〕では行わない）。不一致・欠落があれば、状態の読み込みも Plan も実装も始めずに、件数と先頭のスクリプト名を示して停止する。

**ホストは bash を実行できないので、エージェント 1 回で確かめる。** 表を標準入力のヒアドキュメントで渡し、`bash <skillDir>/scripts/run-verified.sh --verify-only --nonce <nonce>` を一字一句そのまま実行させ、出力の封筒（`nonce`・`payload`・`sha256`）を転記させる。`--verify-only` は**スクリプトを実行せず**、各行を通常の起動と同じ定義のハッシュ（スクリプト本体 + `lib/*.sh`）で照合する。payload は整数と入力のハッシュだけ（`count`・`ok`・`mismatch`・`missing`・`firstBad`・`inputSha256`）。ホストは `verifySignedOutput` で再計算し、(1) nonce が呼び出しごとに一意（試行番号を材料に含める）、(2) `inputSha256` がホストの送った表と一致、(3) `count` が表の行数と一致し `ok + mismatch + missing == count`、のときだけ採用する。

| 結果 | ホストの動作 |
|------|------------|
| 全行一致（`mismatch == 0 && missing == 0`） | 続行 |
| 封筒の形が不完全・nonce 不一致・sha256 不一致・別の表を検査した・件数が合わない | 転記ミスまたはスクリプト未実行とみなし、別エージェント（sonnet）で 1 回だけ再試行する。使い切れば停止する |
| agent 例外・出力欠落 | 同上（再試行 1 回、使い切れば停止） |
| 不一致・欠落（封筒は正しい） | 再試行せず停止する（実ファイルが埋め込みと違うことは、再試行しても変わらない） |

**エージェントの自己申告だけで「一致」を信じない。** 「一致した」とだけ報告させても検証できないので、ホストが再計算できる封筒を要求する。ただし、これは**転記ミス・未実行・別の呼び出しの流用・別の表の検査を検出するもの**で、`sha256sum` を自分で回せる悪意あるエージェントの捏造（nonce と表はプロンプトに書かれているため、正しい封筒を作れる）は検出しない。launcher 自身も照合の対象外である。

**予検査は信頼境界ではない。** 各スクリプトの起動時のハッシュ照合（`run-verified.sh` の exit 3 / 4）は予検査とは別に毎回働き、マージ・push・削除の可否は予検査の結果に依らない。予検査が防ぐのは『版ずれのままラン途中まで進んでから止まる』ことで（すでに状態を書き、worktree を作った後に止まる）、『版ずれのスクリプトが実行される』ことは起動時の照合が防ぐ。予検査を通過した後にスクリプトが書き換わる競合（TOCTOU）も防がない（上の限界と同じ）。

**エージェント呼び出し数。** 予検査は 1 回（再試行で最大 2 回）で、開始処理の見積り（30）の余裕の内に収まる。`agentCallLimit` の下限（81）は変えない（`references/agent-call-budget/limit-and-exhaustion.md`）。

### `observe-pr.sh --repo`

ホストが `args.repo` を持つときは、観測コマンドに `--repo OWNER/REPO` を渡し、スクリプト内の `gh` を対象リポジトリへ束縛する（`gh pr view -R`・`gh api repos/OWNER/REPO/…`・GraphQL の owner / name）。持たないランは従来どおり（`gh` が cwd のリポジトリに解決する）。`--repo` は封筒の `inputSha256` の材料に含まれるので、`--repo` を落として実行した出力は、repo 入りの入力を期待するホストの照合で `input` として拒否される。形式検証は `lib/base-merge-lib.sh` の `valid_repo` を共有する。
