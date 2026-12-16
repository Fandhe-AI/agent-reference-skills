# 状態ファイル読込の内容照合と PR 照合

本書は [recovery.md](../recovery.md)（索引）から分けた主題別ファイル。状態ファイル読込の内容照合と PR 照合を置く。他のファイルの節を指すときはファイル名と節名で書く。

### 状態ファイル読込の内容照合と PR 照合

`state:load` が大きな状態ファイルをツール出力のプレビューでしか読めず、残りの items を推測で
埋めて返す事故があった（PR 番号を issue 番号からの連番で捏造し、件数は実ファイルと一致）。
件数や型の検査では検出できないため、読込結果は内容で照合する。

- 別コンテキストの `state:load-verify` が、`scripts/state.sh verify`（読み取り専用）を実行し、項目ごとの
  `jq -jcS '.items[$k]'`（`note` 欄を除いた射影。Issue #878: 書き込み専用の長い自由文を読込エージェントに書き写させない。ホストも同じ射影で再計算し、読込側が note を返しても捨てる）。再開時に復元して使う `lastUnresolvedInfo`・`outOfScopeLog`・`lastUnresolvedComments` の自由文は射影から外せないため、書くときに上限を掛ける（`lastUnresolvedInfo` と `outOfScopeLog` の各行は 300 文字、コメントの `text` は 200 文字。文字単位）。上限を入れる前に書かれた長い値は書き直されるまで残り、その項目は照合に落ち得る（その場合は状態ファイルの該当欄を短い文に手で置き換える）の sha256 を封筒 `{nonce, payload, sha256}` で返す（Issue #603 計画 C の P5。
  かつては同じ計算のコマンドをプロンプトに埋め込み、エージェントが書き写して実行していた）。1 回 100 件の
  ページで、ホストが全ページを順に取る。このエージェントには読込結果を渡さない（鸚鵡返し・結託を防ぐ）
- ホストは読込結果の各項目を `jq -jcS` と同じ正規形へ直列化し、純 JS の sha256 で再計算する。
  一致した項目だけを採用する（`verifyLoadedItems`）
- スクリプトは実ファイルの数値キー一覧の sha256（`keysSha256`）と件数（`keysCount`）も計算して封筒の
  全ページに載せる。ホストは全ページの `entries`（`[{k, h}]`）から `hashes` を組み立て、そのキー一覧から
  同じ正規形を作って照合し、件数も突き合わせて、両エージェントが同じ項目を読み落とした場合や件数を
  合わせた捏造を検出する。封筒の nonce・sha256・入力（ファイルとページ）もホストが照合するため、転記の
  誤り・別の呼び出し（ラン開始時と終了時の再読込を含む）の封筒の流用・別のページの観測は受理されない
  （sha256 を自分で計算できる悪意あるエージェントの偽装は検出できない。残余リスク）。壊れた・読めない
  ファイル（シンボリックリンク・`.items` や高水位の型違いを含む）はスクリプトが `error` として返し（`nofile` にしない）、ホストは sonnet へ回さず停止する。項目が 5000 件（50 ページ）を超える
  ファイルも、1 ページ目の直後に専用の文で停止する（再実行・退避では解消しない）
- `state:load` が件数を読み切らず先頭 5 件で止まる事故があった（Issue #535）。読込側へ終了条件を
  負わせず、`check.hashes`（実ファイルのキー集合の正本）に対し未返却・不一致のキーをホストが
  特定し、ホストが組み立てた `jq -c --argjson k '[...]'` を実行する `state:load-fill` で 5 件ずつ
  再取得する（塊は並列・最大 2 巡）。キーは数値表記のみを `JSON.stringify` で埋め込み、
  要求したキーの項目だけを受理し、取得分も同じハッシュ照合を通す。2 巡後も採用できない
  キーは従来どおり `state-unverified` で止め、ログに残存キーを出す
- 照合自体が成立しない（`state:load-verify` が haiku / sonnet とも不成立、既存のはずのファイルを
  検証側が見つけられない、またはキー一覧の sha256 が一致しない）場合はランを停止する（着手 0 件）。そのまま再実行し、
  解消しなければ状態ファイルを退避して内容を確認する。ファイルが無く新規作成した場合だけは
  状態なしで続行する
- 照合が成立し、読込側・検証側のキー集合の和のうち採用できなかった issue（不一致・検証側の
  ハッシュ欠落・読込側だけにあるキーを含む）は `state-unverified` として
  `blocked`（halt 非カウント）で止め、新規の実装・PR 作成をさせない（依存する後続も止まる）。
  実装手順 0b の既存 PR 検出は open PR の検索に依存し、MERGED / CLOSED の PR や検索に掛からない
  PR を拾えないため、重複防止をそれだけに委ねない。状態ファイル自体は書き換えない
- 検証側にハッシュが無いことは「実ファイルに無い」証明にならない（取りこぼしと捏造を区別
  できない）ため、読込側だけにあるキーも状態なしにはしない
- 高水位（容量予約）は検証側（`state.sh verify` の封筒）の値を採り、読込側の書き写しは使わない
  （0 へ置き換えて続行すると、過去の実測に基づく容量予約を失い並列着手時に容量を過小評価するため。
  読込側との一致を停止条件にすると、読込側が 0 / 0 と返しただけで正しい状態ファイルでも毎回止まる）
- ラン開始時・末尾の孤立 worktree の記録・削除は、全項目を照合できた場合だけ行う
- 依存ブロック・未着手で `blocked` にする項目でも、`state-unverified` や branch が別 issue の
  命名の項目は保存済み `pr` を 0 でクリアしない（次回の照合で止めるため。`prClearPatch`）

monitoring 再開の前に、`pr-bind:#N` が保存済み PR の `state` / `headRefName` /
`baseRefName` / `isCrossRepository` / `closingIssuesReferences` を取得し、ホストが照合する
（`prBindingProblem`）。PR が実在し、fork からの PR でなく、base が `args.branch` で、期待ブランチが本 issue の命名で `headRefName` と一致し、
`closingIssuesReferences` が空か本 issue を含む場合だけ再開する。これら 4 項目（`headRefName` / `baseRefName` / `isCrossRepository` / `closingIssues`）は `MERGE_VERIFY_SCHEMA` の必須項目で、取得失敗時は照合が必ず不成立になる値（空文字 / `true` / `[-1]`）を返させる（空配列は「紐付け無し」の正当値で、失敗値にしない）。一致しない場合も、`gh` の一時的な
失敗で照合できない場合も、再開も close も通常の実装（Recover・新規 PR 作成）もせず、状態ファイルを
書き換えないまま `state-unverified` の `blocked`（halt 非カウント）で終える（MERGED / CLOSED の
既存 PR は open PR の検索に掛からず、通常の実装へ進むと再実装・重複 PR になり得るため。元の再開情報の
まま人が確認して再試行できる）。主な判別は `headRefName` が担う（`closingIssuesReferences` は
PR 本文から導出され鸚鵡返しされ得るため補助条件に留める）。pr-create が報告した新規 PR も、
Merge ループへ渡す前に同じ照合を通し、不一致なら `blocked` で終端する（PR 番号は照合中のクラッシュで
失わないよう照合より先に、再開用の `pr` ではなく `unverifiedPr` として保存し、照合が通れば `pr` へ
昇格させる。この保存は成否を確認して 1 回だけ再試行し、それでも失敗したら照合へ進まず、番号と手動
確認の要否を結果に英語で残して `state-unverified` で終える。次回ランは `unverifiedPr` を照合し、
成立すればその番号で monitoring を再開して `pr` へ昇格させ、不成立なら `state-unverified` で止めて
新規の実装・PR 作成をさせない）。monitor が手順 1 の照合不成立を返した場合
（`blockedReason: "unbound"`）も、状態ファイルを書き換えずに `state-unverified` の `blocked` で終える。`state-unverified` で止めた issue の保存済み `pr` は、前提完了プローブの
ホスト既知 PR に渡さない（照合できない MERGED PR を根拠に前提を完了扱いにしない。人手で issue が
CLOSED になった場合の遷移は従来どおり）。前提完了プローブの MERGED 受理には、PR 番号の一致に加え `prBindingProblem` と同じ結び付け照合（実在・同一リポジトリ・base・headRefName 完全一致・closingIssues。期待ブランチはホスト決定の `knownBranchByIssue` → 状態ファイルの `branch` で、エージェントへ渡さない）が必要で、不成立は MERGED とせず issue CLOSED 判定へ落とす（Issue #533）。opt-in 前の MERGED 確認で
照合が不一致の場合も `blocked` で終端する。merge-verify による
merged（`already-merged` を含む）の受理にも同じ照合を課し、monitor・merge-exec の手順 1 にも同じ
照合を指示する。再開判定（`isActiveMonitoring`）は、保存済みブランチがその issue の命名
（`<type>/<N>-`）であることも要求する。保存済みブランチが別 issue の命名のエントリも、
`runImplement` の冒頭で同じく状態を書き換えずに `state-unverified` の `blocked` で終え、Recover・
再開の対象にしない（メモリ上だけ捨てると、マージ更新の `updateState` で別 issue の `pr` / `worktree`
が新しい branch と組み合わさって状態ファイルに残るため）。

`blockedReason` は状態ファイルへ永続化されるフィールドではない。
`isActiveMonitoring()` は `status`（`'monitoring'` または `'blocked'`）と `pr > 0` と `branch`
の妥当性（issue の命名一致を含む）のみで再開判定しており、`blockedReason` を読まない。同一ラン内のメモリ上変数として
note・ログ文言の合成にのみ使われる。

**Recover の判断軸は Review とは別**である。Review は「正しいか・マージできるか」を判定するのに対し、Recover は「この途中作業から継続するのが妥当か」を判断する。動かない・未完成でも方向が妥当なら continue（残りは Implement が完成させる）。未 commit 変更は WIP commit として branch へ退避してから worktree を削除するため、continue / discard どちらの経路でもデータを失わない。worktree の削除は continue / discard いずれでも退避完了を申告・実測の 2 段で検証してから行う（Step 2 の削除ゲート参照）。

Recover の機械的な部分 — 対象ブランチの解決・WIP commit（フックを通す。`--no-verify` なし）・`origin/<base>` の取得・base との差分の有無 — は `scripts/recover-prep.sh`（`run-verified.sh` 経由。Issue #603 第 9 弾）が決定的に行い、Recover エージェントは結果の行 `RECOVER_PREP_RESULT {…}` の `branch`・`worktreeMissing`・`wipCommitted` を返却へ写して、継続か破棄かの判断と回復ブリーフの作成だけを行う。退避完了（`wipCommitted: true`）の根拠はコミットの終了コードではなく、コミット後の同じ観測（`git -c core.excludesFile= status --porcelain=v2 -uall --ignore-submodules=none`）が空であること。フックの拒否・フックによる書き換え・submodule 内の未コミットの変更・入れ子の git リポジトリ・コンフリクト中・観測不能は `false` で、`failed` で保全される。メイン worktree・未登録のパス・git がそのパス自身を指さない worktree・detached HEAD・base と同名の HEAD は対象を確定せず（`resolved: false`）、何も書かない。base の取得に失敗したときの差分は `unknown`（空とは見なさない）。詳細は `../script-trust-recover.md` の第 9 弾。

**detached の worktree に残った子孫コミット（Issue #731）**: Review の fix が detached HEAD にコミットしたままブランチの ref へ反映されずに終わると、live の worktree が detached になり、対象ブランチを HEAD から確定できない。`recover-prep.sh` は、状態ファイルのブランチ先端が worktree の HEAD の祖先（または同一）で、そのブランチをどの worktree も checkout しておらず、マージ等の途中でもないときだけ、旧値つきの `git update-ref` でブランチを HEAD まで fast-forward し、HEAD の旧値（oid）を指定した `git update-ref --no-deref --stdin` の `symref-update` と付け直し先ブランチ先端（`refs/heads/<branch>` が観測した HEAD の oid のまま）の `verify`（同じ 1 トランザクションで、間に積まれたコミットや競合したブランチ先端の移動があれば全体が拒否され detached のまま保全する。git 2.51 未満では失敗して保全）で worktree をそのブランチへ付け直してから通常の live として進める（結果の行の `detached:"attached"`）。分岐・先行・使用中・途中状態・記録なし・ref の更新失敗は従来どおり `resolved:false`・`reason:detached` で保全する（`detached` に理由の語が入る）。付け直しのあとは `worktree-remove.sh --expect-branch` の照合が通るので、継続・破棄とも自動で進む。

**実装 worktree は detached で終わる**: Implement（新規・回復）は、コミットを積み、追跡ファイルに未コミットの変更が無いこと（`git status --porcelain --untracked-files=no` が空）を確かめたあと `git checkout --detach` でブランチを worktree から外して終了する。Review の fix は隔離された別 worktree で動き、自分の worktree の外へ `git -C`・`cd` で触れられない。fix（push 前）は `git checkout --detach <branch>` で取得し、作業・コミットも detached HEAD で行う（途中の出口で失敗してもブランチを握らない）。コミット後の先端更新だけ、修正後の HEAD を `<new>` として控え、`git checkout --no-guess <branch>`（使用中で拒否されたら detached のまま `commitFailed`）→ `git merge --ff-only <new>` → `git rev-parse refs/heads/<branch>` が `<new>` と一致するかの確認 → 成否にかかわらず直ちに `git checkout --detach <new>` と `git rev-parse --abbrev-ref HEAD` が `HEAD` であることの確認、の順で行う（ブランチへ付いている区間はこの数コマンドだけ。隔離 worktree のガードは `refs/heads/*` を直接書き換える `git update-ref`・`git branch -f` を拒否するが、`git checkout`・`git merge --ff-only` は拒否しない。Issue #878）。ff できない・一致しない・detach できないときは `commitFailed`（summary に理由と `<new>`）。このため Review 以降の状態の `worktree` は最初から detached で、中断後の再実行は上の付け直し（Issue #731）を通る（git 2.51 未満では付け直せず保全になる）。実体を手で消した detached の登録は `prunable-detached` として保全側に倒れる（`worktree-sweep-recover.md` の「実体の無い登録と全体の prune」の段落）。実装が detach を忘れて fix が中止したときは、ホストが旧 worktree（ブランチ上）を `--expect-branch` つきで片づけ、次の実行で Recover が fix の worktree を引き取る。

**使用中ブランチの解放（Issue #755）**: 作業ブランチを握ったままの worktree が残ると（Implement が detach を実行しなかった・過去の中断状態など）、fix はブランチへ付けられず `commitFailed` になり、Recover も `detached: in-use` で確定できない。同一セッション内では lock の pid（セッションのプロセス）が常に生きているため、`worktree-remove.sh` は `retained-locked` で保持し、削除で解消することもできない。そこで `recover-prep.sh` は、握り手が次の条件をすべて満たすときだけ、握り手の HEAD を先端のコミットへ detached にして（握り手の git ディレクトリの `HEAD.lock` を排他作成した下で、HEAD の symref が対象ブランチのままか・先端と一致するかを確かめて rename で確定する。git の `update-ref --stdin` は同じ HEAD を `symref-verify` と更新の 1 トランザクションに入れられないため、git 自身の更新と同じロックで確認と書き込みの間の切り替えを排除する。files ref バックエンド以外・ロックが取れない場合は書かず保全。コミットも index・作業ツリーも動かない非破壊の操作）ブランチを解放する。(1) メイン worktree でも回復対象自身でもない、(2) lock の理由が Claude Code の worktree の形（`claude agent|session … (pid N)`。**lock の pid が終了済み、またはこのスクリプトの祖先プロセス = このランのセッションのときだけ**。稼働中の別セッションの worktree は clean な瞬間でも解放しない〔解放後のコミットがその detached HEAD に積まれるため〕。所有を確認できなければ保全）、(3) 汚れが無い、(4) HEAD が先端と一致する、(5) マージ等の途中でない、(6) ブランチ先端が付け直す HEAD の祖先または同一（分岐なら握り手にも触れない）。1 件でも資格の無い握り手（lock の無い利用者の worktree・手動の lock・汚れ・途中状態・メイン worktree）があれば何も書かず、従来どおり `detached: in-use` のまま保全する。解放された握り手は先端のコミットに detached で残り（失われるコミットは無い）、後始末は sweep と次ランの `worktree-remove.sh` が担う。解放に成功すると続けて通常の付け直し（上の Issue #731）へ進み `attached` になる。
ホストは最初の Review fix の前（`fixCount === 0` のときだけ）に、非隔離の機械的 agent（`free:#N`）で `recover-prep.sh --mode free` を 1 回実行して同じ解放を試みる。結果は助言的で、失敗・例外でも fix は起動する（握り手が残れば従来どおり `commitFailed` となり、次回の Recover が上の手順で回収する）。

**commitFailed 終端の報告（Issue #743）**: Review の fix が `commitFailed` で終わるとき、状態の書込みに失敗した場合は状態の worktree が旧のまま残り（fix コミットは新しい detached worktree にしかない）、旧 worktree の削除を確認できなかった場合（lock・未コミット変更・初期化済み submodule 等）はブランチが旧に checkout されたまま残る。どちらも警告ログと実行結果の失敗記録（reason）に「新・旧 worktree のパス・ブランチ・HEAD（fix の summary にあれば）」が出る（状態ファイルの note には入らない）。書込み失敗では旧 worktree の後始末も行われないため、書込み失敗と旧 worktree 保持は同時に起き得て、警告には両方が併記される。旧 worktree が保持されているとき（書込み失敗との併記を含む）は、状態の `worktree` を新パスへ書き換えて再実行してはならない（旧がブランチを使用中のため Recover が fix コミットを取り込めない）。先に旧 worktree を確認して `worktree-remove.sh` の確認つき経路で片づけ、そのうえで（書込み失敗なら状態の `worktree` を新パスへ直してから）同じ args で再実行する（Recover が新を引き取る）。

状態ファイルの `worktree` フィールドには実装エージェントが動作した worktree の絶対パスが記録される。Recover phase はこのフィールドと `git worktree list --porcelain` を使って残骸を特定する（`recover-prep.sh` が一覧との照合まで行う）。
