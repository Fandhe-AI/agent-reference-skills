# resolve 前提のホスト側決定的照合（Issue #430）

本書は [automerge-design.md](../automerge-design.md)（索引）から分けた主題別ファイル。resolve 前提のホスト側決定的照合を置く。他のファイルの節を指すときはファイル名と節名で書く。

### resolve 前提のホスト側決定的照合（Issue #430）

**補足（Issue #759）**: fix への伝達は `reply-resolve.sh` の 1 コマンド（`--allow` はホストが検証した `finding.unresolvedComments` の threadId）。スクリプトが sha を観測して定型の返信を投稿し、返信成功のスレッドだけを resolve する。返信失敗のスレッドは未解決のまま残る。

**背景**: resolve 例外条件 (b)（push なしラウンドでの resolve）の前提「過去 push 済みの
修正がリモート head に反映済みであること」を fix エージェント自身の `git fetch` +
`merge-base --is-ancestor` 実行と自己申告に依存させると、fix の申告 sha は形式検証を
経ても任意の祖先 sha で ancestry 照合を通過でき、対象スレッドと修正コミットの対応も
fix 自身の未検証な判断に委ねられる。そのため AGENTS.md「例外(b)」節は、(b) は次の
2 条件をホストが決定的に検証できた場合に限って成立するとしている:
1. host が自ら観測した push の結果 sha に対する判定であること（fix 申告 sha は使わない）。
2. リモート head への反映（ancestry）と、対象スレッドと修正コミットの対応の両方を、
   エージェント出力に依存せず決定的に立証できること。

**実装（`skills/implement-issue-tree/scripts/implement-issue-tree.js`）**: Merge ループの
各ラウンド、fix 起動より前に必ず実行される monitor（`monitorPrompt`）に観測を相乗りさせる。
**monitor はレビュー本文等の未信頼テキストを読むエージェントであり、merge-verify（未信頼
テキストを一切読まない）とは異なる**——本来はこの観測専用に merge-verify と同型の未信頼
テキスト不読エージェントを新設するのが強い設計だが、`implement-issue-tree.js` のバイト
予算（後述）の制約により見送り、既存の monitor 呼び出しへ相乗りさせている（残存リスクは
本節末尾で述べる）。host へ渡らせる値は次の狭い形のみに限定し、
自由文フィールドは持たせない:

| 観測値 | 内容 |
|---|---|
| `headSha` | `gh pr view --json headRefOid`（既存の診断用フィールド。手順 1 で毎ラウンド取得） |
| `compareStatus` | ホストが渡した前回観測 sha（`prevSha`）から今回 `headSha` までの `gh api repos/{owner}/{repo}/compare/<prevSha>...<headSha>` の `.status`（`identical` / `ahead` / `behind` / `diverged`）。`prevSha` が空なら省略、取得失敗時は `unknown` |
| `changedFiles` | 同じ compare の `.files[].filename`（上限 200 件） |
| `path`（`unresolvedComments` の各要素） | GraphQL `reviewThreads` の `path` フィールド（手順 5 の走査に相乗り） |

ホストは純粋関数でこの観測値から決定的に許可リストを算出する（`dev/implement-issue-tree/tests/resolve-host-proof.test.mjs` が契約を固定）:

- **`applyResolveProofObservation(proofState, obs, lastRoundPushed)`**: 直前ラウンドの
  `fix.pushed` が `true` で、かつ今回の `compareStatus` が `ahead` のときだけ「push がリモートに
  実在した」と認定し、`proofState.pushHead` を今回 `headSha` へ進め、`changedFiles`（
  `sanitizeRepoRelPath` 通過分のみ・上限 200）を `proofState.files` へ合算する。`identical` は
  push 申告はあっても前進していないため `pushHead` を据え置き、`behind` / `diverged`（
  force-push 等の履歴書き換え）・`unknown`（取得不能）・`headSha` 形式不正は `proofState` を
  `{ head, pushHead: '', files: [] }` へ全体リセットする（fail-closed。誤って (b) の許可を
  広げるより機会損失を選ぶ）。fix の申告 sha は一切参照しない。
- **`computePermittedNoPushResolveIds(proofState, unresolvedComments)`**: `proofState.pushHead`
  が未確立なら常に空配列を返す。確立していれば、`unresolvedComments` のうち `path` が
  `proofState.files` に含まれるスレッドの `threadId` のみを返す（path 一致による上界判定）。
- **`sanitizeRepoRelPath`**: 先頭 `/`・`..`・制御文字を拒否する repo 相対パス検証（GraphQL
  `path` 由来の値を `changedFiles` 突き合わせに使う前に通す）。

`resolveProof`（`{ head, pushHead, files }`）は **プロセス内限定**で保持し、状態ファイルへは
永続化しない。resume 直後は必ず空から再測定するため、resume 直後の 1 ラウンドは (b) が
不成立になり得るが、これは `lastRoundPushed` の resume 時初期値 `false` と同じ fail-closed
方針であり、cross-resume の状態不整合を構造的に排除する（何が壊れうるかを検証する対象自体を
無くす）。

**fix プロンプトへの伝達**: `fixPrompt` の手順 5 は (a) push 成功時は「自分が修正対応した
スレッド」を resolve、(b) push なしラウンドは **ホストが渡した許可リスト
（`permittedNoPushResolveIds`）のみ** resolve可（空なら resolve 禁止）と明記する。fix 自身の
`git fetch` + `merge-base --is-ancestor` による確認・ファイル内容の反映確認による代替経路は
指示しない（自前確認による対象拡大の禁止を明記）。

**受理側フィルタ**: `runMergeLoop` は `pushed: false` ラウンドで fix が申告した
`resolvedThreadIds` を、その時点の `permittedNoPushResolveIds` との積のみ「検証済み resolve」
として `countNewlyResolvedThreads`（noPushRounds 進捗計上）・`resolvedThreadsLogLine`（成功
ログ）へ渡す。リスト外の申告は警告ログのみに留め、進捗計上・成功記録から除外する（fix が
プロンプト指示を守らずリスト外を申告しても、host 側の記録・判定は汚染されない）。

**(b) 経路の恒久無効化（2026-08-21）**:

観測エージェント（monitor）が未信頼テキストを読む点は上述のとおりで、注入されたレビュー
本文の影響を受けた monitor が虚偽の `compareStatus: ahead` と都合の良い `changedFiles` を
返せば、ホストはそれをそのまま実測値として信用し許可対象が広がり得る（`sanitizeSha` /
enum / `sanitizeRepoRelPath` はいずれも「値の形式」しか検証せず「値の真偽」は検証しない）。
`lastRoundPushed`・境界 (c)（許可判定は monitor 自身が返す未解決一覧に限定）・fix 自身の
「修正対応した」という判断・次周回 monitor の独立再検出という多重防御だけでは、host が
`gh api compare` を自ら実行して裏取りできない（Workflow ランタイムに直接シェル実行手段が
ない）という構造的制約を埋め合わせられないと判断し、**`computePermittedNoPushResolveIds`
は proofState の内容に関わらず常に空リストを返す**（fail-closed）。(b) 経路
（push なしラウンドでの resolve）は現在**恒久的に不成立**であり、resolve が成立するのは
(a)（当該ラウンドの push が成功した場合の自己修正スレッド resolve）のみである。
`applyResolveProofObservation` による状態遷移（`resolveProof.pushHead` / `files` の算出）
自体は維持しているが、その出力は `computePermittedNoPushResolveIds` で使われないため
実質的に不使用である。未信頼テキストを一切読まない専用の proof エージェント
（merge-verify と同型の新設）が本来の強い設計だが、`implement-issue-tree.js` のバイト
予算制約により見送りが継続しており、follow-up 課題として残る。

**旧残存リスク（(b) 恒久無効化により現在は非該当。設計判断の記録として残す）**:

- path 一致は「そのファイルを変更した push があった」ことの上界であり「その変更が当該
  指摘を実際に修正した」ことの証明ではない（`変更した ≠ 修正した`）。上記 (2)(3)(4) が
  同様に補う。
- 観測間（monitor 呼び出しの間）に第三者が push すると `ahead` 連鎖が壊れず誤って files
  集合が広がり得るが、これは単一 writer（本ワークフロー）が対象ブランチを専有する運用を
  前提とした残存リスクであり、path 対応それ自体を無効化するものではない。
