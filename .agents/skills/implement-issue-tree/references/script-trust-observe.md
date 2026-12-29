本書は [script-trust-model.md](script-trust-model.md)（索引）から分けた。文中の「上の」「末尾の」「次々節」などの位置を示す語と節名は分割前の 1 ファイルでの位置関係を指す。節の所在は索引で引く。

## 観測スクリプトの既知の限界（第 2 弾）

- **壁時計の打ち切りは `pending`（または `exhausted`）で返る。** 残り時間で縮めた制限に掛かって gh を kill した場合は取得失敗（`err:1`）にせず、この起動では結論が出なかったものとして返す（件数は 0・`headSha` は空で、`met` ではない）。**ホストはこの封筒を「チェック 0 件」と採用しない**（`headSha` が 40 桁 16 進でない封筒は `applyChecksObservation` が `inconclusive` として不採用にする。実測した 0 件の `exhausted` は `headSha` を持つので従来どおり採用する）。ただし、その起動の中で取得失敗（HTTP エラー等）があり一度も取得に成功しないまま壁時計に達した場合は、「待ち切った」と読める封筒を出さず `err:1`・`error` にする。gh 自身の制限（25 秒）超過・非 0 終了・HTTP エラー・出力サイズ超過は `err:1`。したがって**成功の根拠は件数ではなく `outcome` が `met`（または待機なしの `observed` で `err:0`）であること**で、プロンプトもそう書く。
- **gh が遅すぎる環境:** 1 回の gh が約 23 秒を超えると、gh を 4 回呼ぶ `required` は壁時計 90 秒内に観測を終えられず、取得失敗か `pending` を返し続ける。時間制限を延ばして解決する種類の問題ではない（Bash ツールの既定 120 秒が上限）。
- **本体が SIGKILL された場合:** TERM・INT・HUP なら後始末するが、SIGKILL では走らせていた gh とウォッチャーが最大 25 秒残り、一時ファイルが 1 個残る（TMPDIR 配下）。`checks --until settled` のイベント待ちの間は、`gh event listen` が `--timeout` まで残り、その出力用の一時ファイルがさらに 2 個残る。
- **gh の出力サイズ:** 1 回 16 MiB（`OBSERVE_PR_MAX_OUT_BYTES`）を超えたら取得失敗にして、出力し続ける gh が一時ファイルを際限なく育てないようにした。
- **nonce の再現:** `boundaryNonce` は seed と keyMaterial から決定的に決まる。同じ seed のラン同士、および連番がリセットされる再開では、同じ nonce を再現し得る。別ランの封筒の流用を nonce だけでは完全には防げない。封筒の用途がチェック総数の採用（timeout → conflicting の再判定）に限られ、マージ経路に入らないことで許容している。
- **pid 単独の kill:** macOS の bash が setpgid に失敗してプロセスグループを作れなかったときは、ウォッチャーが gh の pid だけを kill する。その場合、gh の孫プロセスは残り得る。
- **標準エラーのノイズ:** macOS の bash が稀に `child setpgid … Operation not permitted` を出す（200 回に 1 回ほど）。判定は標準出力の 1 行だけで行い、スクリプトは起動ブロックの標準エラーを捨てる。


## 観測スクリプト（第 2 弾）が何に使われ、何に使われないか

`observe-pr.sh` の封筒は monitor エージェントの**助言的判定の材料**であり、マージ・クローズ・push・削除・イシューへの書き込みの可否には使われない（monitor の出力はマージ経路の入力にならない、という既存の性質を変えない。マージ可否は merge-exec が checks・HEAD sha・未解決スレッド数を自分で再取得して判定し、G0 がサーバー側強制を実測する）。

| 観測 | 使い道 | ホストが封筒を照合して採用するか |
|------|--------|--------------------------------|
| `checks`（チェック総数 = check-run + commit status） | monitor が 3e・3 の観測状態表で使う。ホストは `state: timeout` かつ `checksTotal === 0` を conflicting（base 取り込み）へ再判定する | **する**。monitor が `checksObservation` に転記した封筒を `applyChecksObservation` が nonce・sha256・`inputSha256`・`mode`・`err` で照合し、通ったときだけ total を `checksTotal` に採用する。欠落・不正・取得失敗は `checksTotal` を省略する（従来の「取得失敗は省略」と同じ。timeout は 0 件再判定を受けず次ラウンドへ回る） |
| `pr`（state・mergeable・headSha・bound。取得失敗は err:1 かつ bound:-1 = 不明で、想定外の PR = 0 と区別する） | monitor の MERGED / CLOSED / CONFLICTING の分岐と PR 照合（bound = 想定ブランチ・base・fork でない・closing issue） | しない（monitor が読むだけ。ホストの PR 照合 `prBindingProblem` は別経路で独立に行う） |
| `required`（required context の不足件数） | autoMerge ラン専用の 3g。`ready` を返す前の助言的確認 | しない（発行元束縛は merge-exec (v-b) が独立に検証する。名前の存在確認は助言） |
| `reviews`（外部 App のレビュー・check-run 件数） | 外部 App の起動確認 | しない（merge-exec が `external-review-missing` を独立に判定する） |
| `threads` / `threads-detail`（未解決スレッド） | unresolved-comments の判定と fix への指摘の受け渡し | しない（merge-exec が未解決スレッド数を自分で再取得する） |
| `review-history`（PR の全スレッドの履歴） | push する fix が前の巡の指摘と箇所ごとの巡の数を知るため。手元の CLI での調査 | しない（表示専用。ホストは出力を読まず、マージ・resolve・停止の判定に使わない） |

**payload は整数と ASCII の固定語彙・40 桁 16 進だけ**で、PR のコメント本文・チェック名・context 名・ログイン名のような外部由来の文字列を含めない。そのため canonical JSON の定義の差（キー順・エスケープ・非 ASCII）が問題にならず、スクリプト（`jq -cS`）とホスト（`canonicalJson`）の出力が一致することを `dev/implement-issue-tree/tests/observe-pr-host.test.mjs` が実走で固定する。`threads-detail` の自由文は非信頼データとして監視エージェントが読むだけで、プロンプトに戻す値（封筒）には入らない。

**nonce は監視呼び出しごと・再試行ごとに別**にする（`monitorObserveSeq` の連番と試行番号を `boundaryNonce` の keyMaterial に含める）。1 回の呼び出しの中でエージェントが同じコマンドを再実行する待機（`pending` の繰り返し）は同じ nonce を使うが、それは同一呼び出しの再観測であって、別ラウンド・別試行の出力の流用ではない。流用した封筒は nonce の不一致で採用されない。

**待機の回数の上限はスクリプトが `--attempt` で強制する**（範囲外は exit 2）。1 回の起動は、gh が遅い・ハングする場合を含めて壁時計 90 秒（`OBSERVE_PR_WALL_SEC`）+ 後始末の数秒以内に必ず返る（gh 1 回ごとに 25 秒の時間制限を付けてグループごと kill し、残り時間が 1 観測分に満たなければ次の観測を始めない。Bash ツールの既定タイムアウト 120 秒に収まる）。エージェントは `pending` のたびに `--attempt` を 1 増やして同じコマンドを再実行する（最大 7 回 = およそ 10 分。現行の「最大 10 分」と同等）。CI の完了待ち（`checks --until settled`）だけは 1 回が壁時計 540 秒 + 数秒以内・最大 5 回で、Bash の timeout に 600000 の指定が要る（詳細は `script-trust-monitor-checks.md`）。ホストが 1 回ごとにエージェントを呼び直す設計にしなかった理由は `agent-call-budget/counting-and-stop.md` の「監視の待機」。エージェントが `--attempt` を進めずに（`--attempt 1` を打ち続けて）繰り返すことは止められない。スクリプトが保証するのは 1 回の起動の有界性と `--attempt` の範囲検査までで、foreground の長い sleep（ハーネスが拒否する）にはならないが、繰り返しの総数の上限はエージェントの遵守と監視枠に委ねる（次節「防がないこと」）。

## 測定値の使い方（なぜこの弾の自己申告で足りるか）

残置バイト・空き容量の測定値は、**新規着手を止めるか（ディスク枯渇の防止）**、および**次回ラン開始時の 1 worktree あたり予約見積りの下限（クランプ済みの高水位）**にだけ使う。マージ可否・push・worktree の削除・PR/issue への書き込みの判定には使わない。偽の小さい値は着手を許す側に働き得るが、それが損なうのはローカルのディスク容量の保護で、リポジトリの内容・マージ・認証には影響しない。逆に偽の大きい値は着手を止める側（安全側）に働く。したがって、この弾の信頼水準は「事故を検出できる」で足りる。**悪意のあるエージェントがディスク枯渇防止の弁を迂回できる**ことは受け入れた制約である（件数軸の元になる `git worktree list` の転記も同じ自己申告である）。

安全判定を含むスクリプト（G0・マージ実行・opt-in ゲート・worktree の破棄の確認・base 取り込み）を切り出す弾では、この水準では足りない。出力の用途がマージ可否に及ぶ場合は、(a) ホスト側の独立な再取得、(b) サーバー側強制（ruleset の実測）、(c) 自己申告値を判定に使わない設計、のいずれかで補うこと。nonce と sha256 の照合は補強にならない（封筒の sha256 に鍵は無く、nonce もプロンプトに載っているため、照合で検出できるのは転記の誤り・別の入力・別の呼び出しの流用までで、観測エージェント自身の捏造は検出できない）。

**例外: `optin-record`（次々節）**。この観測の封筒は opt-in テスト記録ゲートの合否の材料になる。封筒の水準に、(a) の代わりとして**独立な 2 回の観測の一致**を重ねて使う（Issue #804）。合格の観測は、別のエージェント（`optin-record-reverify:#N`。1 回目と違うモデルから始める）・別の nonce で取り直した 2 回目と、`headSha` と全コマンドの件数が完全に一致したときだけ採る。2 回目の観測失敗・不一致は全件不合格（`blocked`）で、merge-exec を起動しない。
- **得られる保証**: 単独のエージェントの捏造・誤り（転記を含む）を、独立な観測との不一致で検出する。鍵が無いので、どの観測も単独では捏造を止められない。2 回とも同じ値を捏造した場合は検出しない（相関した誤り・共謀）。観測エージェントのコンテキストには本文が載らない（本文はスクリプトの中だけで読み、封筒は整数と 40 桁 16 進だけ）ので、本文経由の注入で 2 回の観測をそろえて操作する経路は無い。
- **独立なのはエージェントのコンテキストと nonce だけ**。2 回とも同じスクリプト・同じ `gh` 認証・同じ GitHub の状態を読む。スクリプト自体の誤り、観測とマージの間の本文の編集、merge-exec 自身の判断は、この照合の対象外である。ホストが自分で取り直す再取得ではない（ホストは観測をエージェント経由でしか行えない）。
- **契約との関係**: merge-exec の「本文を読まない」契約が守っているのは、エージェントのコンテキストに本文を入れないこと（`MERGE_CONTEXT_COMMON` の「enum・件数・sha のみ読む独立コンテキスト」・`automerge-design/g0-gate.md` の「未信頼テキストを読まないため、注入経路は存在せず」）であり、スクリプトが本文に触れること自体ではない（`merge-gate.sh` はチェック名をスクリプトの中で読む）。merge-gate 側での数え直しも契約には反しないが採らなかった: 数え直しが不合格のときにマージを止めるのは merge-exec（エージェント）が verdict に従うことだけになり、ホストは封筒の照合（マージの後。第 6 弾の節）で事後に検出するだけになる。`automerge-design/optin-record-gate.md` は「`mergeExecutePrompt` / `MERGE_EXEC_SCHEMA` / `classifyMergeExecDispatch` はこのゲートのために変更しない」と定めている。採った方式は、ホストが merge-exec の起動前に止められる。
- 偽の pass が両方の観測を通った場合も、post-push fix の実測との AND・merge-exec の再検証・サーバー側の強制の内側に収まる（下記「防がないもの」）。


## イベント購読の副作用と前提（`gh event listen`）

CI の完了待ち（`observe-pr.sh --mode checks --until settled --wait`）は、起床の合図に `gh event listen` を使う。待ち方（120 秒・25 秒・起床の上限）は `script-trust-monitor-checks.md`「待ち時間の総上限」。

- **いつ作るか**: この待機で `--repo` があるときだけ。ほかのモードと待機なしの観測では作らない。`dryRun` は監視へ進まないので作らない
- **副作用**: gh の認証アカウントに、PR ごとに 1 件の購読ができる（種別は check suite の完了だけ）。同じ PR と種別なら再利用される（`--attempt` の再実行や fix 後の待機でも同じ）。24 時間で失効し、スクリプトは削除しない。リポジトリ・PR・設定は変えない
- **「読み取り」の意味**: このスキルの文書とプロンプトで監視・観測を「読み取り」「書き込みをしない」と書くときは、リポジトリ・PR・設定を変えないことを指す。購読の作成はその例外で、純粋な読み取りではない
- **前提（任意）**: gh 2.105.0 以降（`gh event` は preview）・github.com の PR・有効化されたアカウント・`args.repo` の指定。必須ではない
- **使えないとき**: `--repo` なし・`GH_HOST` が別ホスト・古い gh・403・接続できない・`listen` の途中終了では、25 秒間隔のポーリングになる。一時的な通信切断は gh が再接続し、`listen` が動いている間はイベント経路のまま（再接続は help の記述とコードによる。未検証）。ランは止まらず、判定は同じで、利用者の操作は要らない。`--repo` なしと別ホストでは `listen` を起動しないので購読は作らない。接続の表示が 10 秒以内に出ない場合や途中で終了した場合は、購読が作られた後のこともあり、残り得る（未検証）
- **限界**: 購読するのは check suite の完了だけである。commit status・check の登録・required の揃いを知らせるイベントは無い。コンフリクトのイベントはあるが購読せず、mergeable になったことを知らせるイベントは無い（gh 2.106.0 の help 時点）。切断中のイベントは後から届かない。そのため 120 秒ごとの観測を残し、判定は観測したスナップショットだけで行う
- **件数**: 購読の数にはアカウントごとの上限がある。作れなければポーリングになる
- **根拠と検証の範囲**: 版・利用条件は公式の gh リファレンス、失効・再利用・上限・切断の扱いは `gh event listen --help`（2.106.0）による。2.105.0 での実走と、実 GitHub の PR での `observe-pr.sh` の起床は未検証

## レビュー履歴の取得（`observe-pr.sh --mode review-history`）

PR の全レビュースレッド（resolve 済み・AI レビューの旧指摘・人や他エージェントのスレッドを含む）を、読み取り専用で取る。push する fix は手順 1b で次のコマンドを実行し、手元でも同じスクリプトで取れる。

```sh
bash <skillDir>/scripts/observe-pr.sh --nonce manual --mode review-history --repo OWNER/REPO --pr 123
```

- **出力は 2 部構成**: (1) `----- BEGIN UNTRUSTED DATA <nonce> …` と `----- END UNTRUSTED DATA <nonce> -----` の行に挟んだ履歴 JSON 1 行、(2) 最終行の封筒。封筒の payload は整数だけ（`totalThreads`・`fetchedThreads`・`includedThreads`・`files`・`truncated`・`filesTruncated`）で、自由文は区切りの内側にだけ出す（封筒には外部由来の文字列を入れない不変条件を保つ）。書き手は nonce を知らないので区切りを偽装できない
- **履歴 JSON の形**: `version` / `repo` / `pr` / `total_threads` / `fetched_threads` / `included_threads` / `truncated` / `files[]`（`path`・`review_rounds`・`threads`・`resolved`・`ai_findings`。巡の数の降順）/ `files_truncated` / `threads[]`（時系列。`id`・`path`・`line`・`is_resolved`・`resolved_by`・`is_outdated`・`author`・`is_ai_finding`・`ai_reviewer`・`original_commit`・`comment`・`reply_count`・`replies[]`）。形は Fandhe-AI/actions の `ai-review/scripts/collect-review-history.mjs` の出力にそろえる。`is_ai_finding` は投稿者が `github-actions` で、本文の末尾が ai-review のマーカー行のときだけ真
- **上限**: ページ数 10（`OBSERVE_PR_HISTORY_PAGES`）、出すスレッド数 100（`OBSERVE_PR_HISTORY_MAX_THREADS`）、整形後 JSON の文字数 30000（`OBSERVE_PR_HISTORY_MAX_CHARS`。1000〜60000）、先頭コメント 1500 文字・返信 500 文字 × 最新 3 件、`files[]` 100 件。超えたら古い側から落とし（最新 1 件は必ず残す）`truncated` を真にする。壁時計の残りが足りず 2 ページ目以降を取れないときも取得失敗ではなく `truncated`
- **終了コード**: 0 = 取得できた / 2 = 使い方の誤り（`--wait` は取らない）/ 3 = 封筒を作れなかった / 5 = 取得失敗。取得失敗は区切りのデータを出さず `err:1`・`outcome:error` の封筒だけを出す（「スレッド 0 件」へ畳まない）
- **保証しないこと**: 本文・ログイン名・`is_resolved`・`resolved_by` は PR の参加者が作れる非信頼データで、resolve 済みは決着を意味しない（レビュー側は自分の旧指摘を毎巡 resolve する）。履歴は P0/P1・セキュリティの指摘を対象外にする根拠にしない。ホストは出力を採用しない。文字数は jq のコードポイントで数えるため、UTF-16 で数える上流の実装と境界の数値が少しずれ得る。ホスト側の台帳（監視結果から積む履歴と巡回数）は、取得に失敗したときと再開時の代わりとして残る


## 外部チェック観測と対象外ラベルの取得（`repo-scan.sh`・計画 C の P4）の旧版との差と運用上の注意

プロンプトに埋め込んでいたコマンドを `repo-scan.sh` へ切り出した（Issue #603。移行前後の差の詳細は PR の履歴に譲る）。判定の向きは変えていない: 観測できなければ external-checks は参考値の `apps: []`、skip-labels は取得できなかったラベルとして再試行のうえ、ノードごとの処理の前にランを停止する（fail-closed。Issue #1021）。

- **取得と検査の契約**:
  1. check-runs は `?per_page=100` で読み、101 件目以降は `page=` を数えてページ送りで読む（Issue #809。`--paginate` は上限を置けないため使わない）。jq の 1 行目にそのページの件数を出し（slug の候補には混ぜない）、100 件未満なら終わる。ページの取得失敗・件数行の形の違い・上限の 10 ページまで埋まっていた場合は `errs` に数え、その PR の残りのページは読まない（取りこぼしを黙らない。読めたページの App は返す）。gh の呼び出しは最大で `gh pr list` 1 回 + 3 PR × 10 ページ = 31 回で、1 回の Bash 呼び出しに収める。観測は停止理由の文言にだけ使うので、上限で止めてもマージの判断は緩まない。
  2. `.app` が null の check-run は落とす。slug の形（小文字英数字とハイフン・64 文字以内）でない値は捨てて `dropped` に数える（ホストのプロンプトへ届かせない）。
  3. check-runs の取得に失敗した PR の HTTP エラー本文（gh は標準出力へ出す）を apps に混ぜず、失敗は `errs` に数える。slug の整列（`sort`）の失敗も `errs` に数え、apps を空の成功にしない。
  4. 番号は先頭 0 なしの 1〜9 桁の正の整数だけを受け入れる。形の違う行（先頭 0 の `007`・桁あふれ・エラー本文）が 1 行でもあればそのラベルは取得失敗（`failed`）にする。番号の整列・結合（`sort` / `paste`）の失敗、入力があるのに結果が空になる場合、ラベル名のエンコード（jq `@uri`）の失敗も `failed`（番号が空の成功として扱わない。エンコード失敗では gh を呼ばない）。
  5. ラベル一覧との照合は ASCII の大文字小文字を区別しない完全一致で、ロケールに依存しない。照合の jq が失敗したときは `absent` を判定しない（存在しないラベルの警告が出ない側へ倒れるだけで、待機の判定には影響しない）。
  6. 出力は封筒（`{nonce, payload, sha256}`）で、ホストが入力の束縛（`inputSha256`）を照合する。封筒が 24000 バイトを超えると exit 7 で、ホストはラベルを取得できなかったものとして扱う。
- **運用上の注意**:
  - 出力はツリーの open ノードとの交わりだけである（Issue #807）。ホストはツリーの open ノードの番号を昇順のカンマ区切りで `--numbers` に渡し、`inputSha256` にも入れる。ツリーと交わらない番号は出力に入らない。引数の長さは、`fetch-tree.sh` の上限（約 4,500 ノード）× 最大 10 バイト（9 桁 + カンマ）で 45,000 バイトであり、Linux の 1 引数の上限（MAX_ARG_STRLEN 131,072 バイト）に収まる。スクリプトは 100,000 バイトを超える `--numbers` を exit 2 にする。残る限界は 2 つ。(1) ツリー内で同じラベルが付いた open ノードが約 3,400 件を超えると exit 7 で全 open ノードが待機（fail-closed）になる。(2) 起動行をエージェントが転記するため、open ノードが数千件のツリーでは起動行も数万文字になる。転記の誤りは `inputSha256` で検出され、取得できなかったものとして全 open ノードが待機になる（危険側には倒れない）。取得失敗の fail-closed（1 回再試行のうえ全 open ノードを待たせる）は変えていない。
  - 走査するリポジトリは常にツリーのリポジトリに束縛する（Issue #808）。`repo-scan.sh` は `--repo` を必須にし、省略は exit 2（カレントのリポジトリへ倒れない）。ホストは `args.repo` があればそれを、無ければツリー取得の封筒の `repo`（`fetch-tree.sh` がルートの `repository_url` から解決した値）を渡し、`inputSha256` の repo 欄も同じ値で計算する。封筒の `repo` が形式不正なら `repo-scan.sh` を呼ばず、観測は未観測、対象外ラベルは全 open ノード待機（fail-closed）にする。`args.repo` 自体の束縛先（base 取り込み・merge-gate・通知コメントなど）は広げない（ツリーの `repo` は `repo-scan.sh` 専用）。
