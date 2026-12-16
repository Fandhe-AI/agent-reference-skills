# opt-in テスト記録不足による blocked からの復旧とツリー取得の切り分け

本書は [recovery.md](../recovery.md)（索引）から分けた主題別ファイル。opt-in テスト記録不足による blocked からの復旧・ツリー取得で止まったときの切り分け・状態ファイルについてを置く。他のファイルの節を指すときはファイル名と節名で書く。

### opt-in テスト記録不足による blocked からの復旧（Issue #495 → PR #503 3 巡目で HEAD sha 束縛）

イシュー本文で opt-in テストを宣言している場合、マージ前ゲートが PR 本文の pass 記録不足を理由に
`blocked`（`blockedReason: quality`）で停止することがある（新規マージ経路のみ。回復専用経路では
このゲートは起動しない）。終端理由には不足しているコマンド一覧が記録される。

マーカー行は **現在の HEAD sha に束縛された記録だけがカウントされる**（`<!-- optin-test-record:
<40 桁 sha> <pass|fail|not-run> <コマンド> -->`）。base 取り込み・別の push で HEAD が変わった
後は、それより前に書かれた記録（古い sha のもの）は自動的に「存在しないもの」として扱われる
ため、**PR 本文を書き換えるときは必ず現在の HEAD の sha で書く**。古い sha のまま `pass` へ
書き換えても、マージ前ゲートの grep はどの行にも一致せず不合格のまま停止する。

復旧手順:

1. 対象 PR のブランチを手元で checkout し、終端理由に挙げられたコマンドを実際に実行する。
2. `git rev-parse HEAD` で現在の HEAD sha（PR の `headRefOid` と同一のはず。`gh pr view <N>
   --json headRefOid` で突き合わせて確認するとよい）を控える。
3. PR 本文の「## opt-in テスト実行記録」節にある該当マーカー行を、手順 2 の sha と実行結果に
   合わせて `<!-- optin-test-record: <手順 2 の sha> pass <コマンド> -->` へ書き換える
   （直上の人間可読行 `- opt-in テスト結果: <コマンド> => <result>` も合わせて pass へ直す。
   `gh pr edit <N> --body-file` 等で更新する。書式は SKILL.md「opt-in テストの宣言」節参照。
   古い sha のマーカー行は残っていても実害はない — 現在の HEAD と一致しないため無視されるだけ
   だが、本文の可読性のため削除してもよい）。
4. 同じ `args` で再実行する（`monitoring` 再開から継続し、マージ前ゲートが更新済みの pass 記録を
   確認して継続する）。

**PR 本文の更新だけでは不十分な場合**: 終端理由が「post-push fix の
実測」に基づく不合格（状態ファイルの当該イシューエントリに `optinFixState.attempted: true` があり
`runs` に非 pass が残っている、または `unbound: true` の場合。これを **latch** と呼ぶ）は、
`combineOptinRecordGate` が状態ファイルの永続化済み実測を PR 本文の pass マーカーより優先する。
ただしこれは `optinFixState.headSha` が現在の HEAD の headRefOid と**一致する場合、または
`unbound: true` の場合のみ**働く。

**latch は設計上意図した fail-closed であり、手順 1〜4（PR 本文の書き換え）や再実行だけでは
解除されない。**
ホストは fix エージェントの自己申告テスト実行を直接観測できないため、latch を自己申告のみで
自動解除する経路は用意していない（SHA 一致は実行の証明にならないため。詳細は `../automerge-design/optin-record-gate.md`「opt-in 記録 latch は
fail-closed で停止する」節を参照）。latch が原因で `blocked` のまま止まっている場合の解消方法は
次の 2 つに限られる:

1. **宣言テストが実際に pass する新しいコミットを push する。** Merge ループの post-push fix が
   宣言済み opt-in テストを再実行して pass し、push が成立すれば、新 HEAD の sha に束縛された
   pass 記録へ `optinFixState` が自動的に置き換わり、latch は新 HEAD で解消する（既存経路。
   人間の介入は「テストを実際に pass させて push する」ことのみで、状態ファイルの編集は不要）。
2. **人間が内容を確認したうえで GitHub 上で手動マージする。** 手動マージ後に同じ args で
   再実行すると、次回実行は opt-in ゲートより前の独立確認によりマージ済みを検出し、opt-in
   ゲートで再度 `blocked` にはならず、イシュークローズ確認まで自動的に完了する（Issue #509）。

**状態ファイルの `optinFixState` を削除する・`attempted: false` へ書き換える等で latch を
迂回する手順は存在しない（意図的に用意していない。安全弁の迂回になるため）。** `headSha` が
現在の HEAD と一致しない（base 取り込み等で HEAD がさらに進んだ・latch ではない通常の陳腐化）
場合はこの実測は無視されるため、latch には該当せず手順 1〜4 のみで解消する。

宣言そのものが `args.optinTestCommands`（承認一覧）に無いか許可形式外（
先頭トークンが許可ランナー外・シェルメタ文字を含む等）で `blocked` になった場合は、実装は
一切起動していない。イシュー本文の `<!-- optin-tests: ... -->` マーカーを `args.optinTestCommands`
のいずれかと正規化後に文字列完全一致する値へ修正するか、`args.optinTestCommands` へ当該
コマンドを追加してから同じ `args` で再実行する（SKILL.md「opt-in テストの宣言」節参照）。
`args.optinTestCommands` の要素自体が許可形式外の場合はラン起動時にエラーで停止するため
（実装は起動しない）、`args.optinTestCommands` の当該要素を修正してから再実行する。

### ツリー取得で止まったときの切り分け

ツリー取得（`fetch-tree.sh` の封筒を取得エージェントが返す経路）で止まったときに、どの返却のどの欄が違うかを自分で確かめる手順。

**前提。** 取得エージェント（`plan:issue-tree` / `plan:issue-tree-retry`）は、封筒の `pages` が 2 以上なら TSV 行を出さない。このとき `nodes: []` が正しい返却である。ノードはホストが別に起動するページ読みのエージェント（`plan:issue-tree-page-<P>`。取り直しは `-retry`）が返す。したがって「取得エージェントが空で返した」は原因ではない。

**停止の文面。**

| 文面 | 意味 |
|------|------|
| ツリー取得の封筒の欄が合わない: 封筒に <欄> が無い（転記漏れ） | ルート取得で封筒の欄が欠けた（封筒の必須欄を検査する版から出る。それより前の版では下の `sha256` に見える） |
| ページ P: ツリー取得のページの封筒の欄が合わない: ページの封筒に無い欄が足された（…）／ページの封筒に <欄> が無い（転記漏れ） | ページ読みが `dir`・`pages` など 7 欄以外を足した、または欄を落とした。1 回だけ取り直し、2 回目も同じなら停止する（Issue #1020） |
| ツリー取得の封筒が不正（封筒の 1 行 JSON（envelopeJson）が…） | `envelopeJson` が空・JSON でない・形が違う（取得の返却を `envelopeJson` で受ける版から出る） |
| （試行 N）ツリー取得の検査値が一致しない（<理由>） | ルート取得の検査失敗。ページ読みは「（ページ P・試行 N）」が付く。1 回だけ取り直し、2 回目も落ちたら停止する |
| ツリー取得のページを連結した結果が検査値と一致しない（<理由>） | 各ページの照合を通ったあとの全体照合での失敗。取り直さない |
| fetch-tree.sh が失敗（exit N: …） | スクリプト自身の失敗。終了コードは `../script-trust-tree-human.md` の「ツリー取得」節を参照 |
| fetch-tree.sh が失敗（exit 4: …）で標準エラーに「--dir に tree.tsv 以外の項目が N 件ある」 | ページ取得役が `--dir` の一時ディレクトリへ作業ファイルを書いた（Issue #1019）。検証は緩めず、そのディレクトリは `--release` でも片づかない。同じ `args` で `treeFetchEpoch` を前回より大きくして再開する（新しいディレクトリが作られる）。残ったディレクトリは OS の一時領域の掃除に任せる。ホストのログに「片づけられず残った（<dir>）」の警告が出る |

**理由の対応表。**

| 理由 | 何が違うか | 主な原因 |
|------|-----------|---------|
| `sha256` | 封筒の `sha256` が `nonce` と payload から計算し直した値と合わない | payload の欄の欠落・値の書き換え・`sha256` の写し誤り。ページ読みでは 7 欄の欠落もここに出る |
| `digest` | `structSha256`・`taskIdSha256`・`optinSha256` のどれかが `nodes` から計算し直した値と違う | 構造 5 欄・title 先頭のタスク ID・optinTests の書き写し誤り。title だけの違いは停止せず警告で続行する。連結後の `digest` は `tree.tsv` が読み出しの途中で変わったことを指す |
| `count` | `payload.count` と `nodes` の件数が違う | 行の脱落・追加。連結後の `count` はページの読み飛ばしを指す |
| `missing` | `nonce`・`payload`・`sha256` の形が不完全 | ページ読みの返却で起きる |
| `nonce` | 別の呼び出しの封筒を返した | 封筒の流用 |
| `input` | 別の入力の出力を返した | ルート・リポジトリ・ページ番号・`tsvSha256` が違う呼び出しの出力 |

型の理由（`形式（#N）`）は封筒の照合より前の型検査で出る。

**確かめ方。**

1. ジャーナルで返却の欄名を見る。ジャーナルは Workflow を起動したセッションの `subagents/workflows/<runId>/journal.jsonl` にある。`result` 行には label が無いので、同じ `key` を持つ `started` 行の label と結ぶ（`-s` が要る）。

   ```bash
   jq -sc '(map(select(.type=="started") | {(.key): {label, agentId}}) | add // {}) as $s | .[] | select(.type=="result" and (($s[.key].label // "") | startswith("plan:issue-tree"))) | .result as $r | {label: $s[.key].label, agentId: $s[.key].agentId, failure: (($r | type) == "object" and ($r.failure // "") != ""), nodes: ($r.nodes? | if type == "array" then length else null end), form: (if ($r | type) != "object" then "none" elif $r | has("envelopeJson") then "envelopeJson" elif $r | has("payload") then "payload" else "other" end), payloadKeys: ((if ($r.envelopeJson? | type) == "string" then ($r.envelopeJson | try fromjson catch null | .payload?) else $r.payload? end) | if type == "object" then keys else null end)}' 'subagents/workflows/<runId>/journal.jsonl'
   ```

   - `form` が `envelopeJson` なら `envelopeJson` を返す版の取得の返却、`payload` なら旧版の取得かページ読みの返却。`failure: true` はスクリプト失敗の申告。
   - `nodes` の件数と `payloadKeys` を `fetch-tree.sh` の封筒の欄と比べる。1 ページの取得は 8 欄（`count`・`inputSha256`・`nodesSha256`・`optinSha256`・`pages`・`repo`・`structSha256`・`taskIdSha256`）、ページ経路の取得は上の 8 欄に `dir`・`tsvSha256` を足した 10 欄、ページ読み（`--page`）は 7 欄（`count`・`inputSha256`・`nodesSha256`・`optinSha256`・`page`・`structSha256`・`taskIdSha256`）。
   - label は前方一致なので `-retry`・`-page-<P>`・`-release` の行も出る（`-release` は `form: other`）。label で読み分ける。
2. 取得エージェントの transcript（同じディレクトリの `agent-<agentId>.jsonl`。agentId は手順 1 の出力）で、Bash の出力（標準出力の最終行の封筒）の payload と、StructuredOutput の入力（`envelopeJson` か `payload`）を手で比べる。Bash の出力に欄があり StructuredOutput に無ければ、エージェントの転記漏れである。Bash の出力の時点で欄が無ければ、スクリプトとホスト（生成物）の版ずれを疑う。
3. resume の再生を再確認と取り違えない。同じ args の `resumeFromRunId` は取得エージェントの返却をジャーナルから再生するので、通知の `subagent_tokens 0` は原因の再確認にならない。取得を呼び直すには `args.treeFetchEpoch` を前回より大きい整数にして再開するか、新しいランで起動する（[args-reference/covered-checks.md](../args-reference/covered-checks.md) の `treeFetchEpoch` 節）。

封筒の欄の転記漏れは確率的に起きる（版・モデルで変わる）。1 回目で落ちても取り直しで通ることがあり、2 回続けば停止する。取り直しで通ったことを理由に検査を緩めない。

**注意。** 上の jq は欄名・件数・真偽だけを出し、値（title・`dir`・nonce・sha256）は出さない。ジャーナルと transcript にはイシューの title などの非信頼データと nonce が入るので、Issue や PR へ貼るのは欄名だけにする。ジャーナルの形式（`started` / `result` 行と `key` による対応）は Workflow ランタイムの版に依存する。検査値の意味と限界は [script-trust-model.md](../script-trust-model.md) を参照。

### 状態ファイルについて

- パス: `_/issue-trees/<親イシュー番号>.json`（メインリポルート相対）
- `_/` は git 管理外のローカルディレクトリ（`.gitignore` 対象）であり、状態ファイルは git にコミットされない
- 同一セッション内での再開は Workflow ツールの `resumeFromRunId` パラメータも利用できる（Workflow ツールが journal から自動再開する）
  - ツリー取得の検査で止まった run は、同じ args では取得の返却が再生されて同じ理由で止まる。`args.treeFetchEpoch` を前回より大きい整数にして再開すると取得だけを呼び直す（[args-reference/covered-checks.md](../args-reference/covered-checks.md) の `treeFetchEpoch` 節）
- サンプル: `skills/implement-issue-tree/sample/state-example.json` を参照
