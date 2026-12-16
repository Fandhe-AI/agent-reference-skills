本書は [script-trust-model.md](script-trust-model.md)（索引）から分けた。文中の「上の」「末尾の」「次々節」などの位置を示す語と節名は分割前の 1 ファイルでの位置関係を指す。節の所在は索引で引く。

## 第 7 弾: worktree の破棄・掃除（`worktree-remove.sh`）

### 位置づけ: 確認と削除を同じプロセスで行う

掃除プロンプト（merged・置き換え・Recover の continue / discard）と最終スイープは、登録の確認・lock の扱い・汚れの確認・`git worktree remove`・ブランチ削除を `scripts/worktree-remove.sh`（判断は `lib/worktree-remove-lib.sh` の純関数）の 1 回の呼び出しに置き換え、**確認した状態のまま同じプロセスで削除する**（Issue #603 第 7 弾。別エージェントの `verifyDiscardSafety` と `DISCARD_SAFETY_SCHEMA` は廃止）。`wipCommitted` の自己申告ゲートはホストに残る。

封筒は使わない。ホストが読む値は掃除エージェントの返却値（`ok`）に `retained`（worktree が残ったか）と `branchSha` を足したもので、削除の可否はスクリプトの中で閉じる（結果の値をマージ・push・設定変更の判定に採用しない）。ホストは `retained` が真のパスを「削除成功」に数えず（残置バイトの実測から外さない）、スイープの `removed` は候補集合と突き合わせて候補にないパスを数えない。

### モード

| モード | 使う場面 | 汚れ | submodule | ブランチ |
|--------|----------|------|-----------|----------|
| `superseded` | マージ済み・置き換え済み（fix の旧 worktree）・最終スイープ | 汚れていても `--force` で消す（件数を結果に記録） | 未記録の変更（追跡の変更・未追跡・新コミット）があれば保持 | 触れない |
| `discard` | Recover の continue / discard | 汚れていれば保持。`--force` は使わない | 初期化済み（`submodule status` の先頭が `-` でない・または worktree 専用の `modules` に残りがある）なら保持 | `--branch` があれば、worktree が無くなったあとでだけ消す。消す前の先頭 sha を結果に出す。base と同名は消さない |
| `ephemeral` | merged 確定後の review・pr-create の worktree（パスはエージェントの自己申告） | 汚れていれば保持。`--force` は使わない | 初期化済みなら保持 | 触れない。detached で `--head` と HEAD が一致するときだけ消す |
| `sweep` | ラン終了時 | `superseded` と同じ規則を候補ごとに適用 | 同左 | 触れない |

- **`ephemeral` は自己申告のパスを縛る削除モード**: 別イシューの並列実装中の worktree を誤って消さないよう、削除と同じプロセスで次を全部確かめる。`symbolic-ref -q HEAD` の終了コードが 1（detached。0 はブランチ上で `retained-branch`、それ以外は観測不能で `retained-unobservable`）、HEAD のコミットが `--head` と一致（違えば `retained-head-mismatch`）、汚れなし・初期化済み submodule なし（`--force` なし）、登録済み・メイン worktree でもカレントの中でもない、lock は `superseded` と同じ規則（Claude Code の形で pid が死んでいるときだけ外す）。保護パス（`--exclude`・複数可。ホストが他イシューの状態・台帳・開始時の残置・現行の実装 worktree・メインから集める）は、`--path` と字面の正規形だけでなく実体のパス（祖先のシンボリックリンクを解決した形）でも照合し、一致すれば `retained-protected`（ホストの字面の照合は別名を見分けられないため、削除するプロセスで確かめる）。実体の無いブランチ上の登録は全条件を確かめられないので消さず `retained-branch`。ブランチ上は sha が一致しても保持する（実装 worktree は常にブランチ上）。保持は非致命（exit 0・結果の行あり・`ok: false`・`retained: true`）。複合の不備の語は main・cwd > locked > 実体なしの detached・branch > broken・unobservable・dirty・submodule > branch > head-mismatch の順。残るリスク: detached の worktree を消すと HEAD の reflog が消えるため、`--head` はホストが自分で観測した値（マージ済み PR の head 等）だけを渡す契約で、エージェントの自己申告の sha を渡してはならない。
- **汚れの確認は `git -C <worktree> -c core.excludesFile= status --porcelain=v2 -uall --ignore-submodules=none`**。利用者の `status.showUntrackedFiles=no` や `diff.ignoreSubmodules=all` に左右されない形で、素の `git status --porcelain` が空でも未追跡が残り、`--force` なしの `git worktree remove` もその未追跡を黙って消す（実測 git 2.54）。`-c core.excludesFile=`（空値）で、利用者のグローバルの除外ファイル（`core.excludesFile` の設定先と、未設定のときの既定 `~/.config/git/ignore`）を外す: そこに載せた `.env` や `*.secret` などの未追跡ファイルは、素の status では見えないが、削除すれば失われるため汚れに数える（`--ignored` は見ない: `node_modules`・`dist` のような再生成できる物で常に保持になるのを避ける）。リポジトリの `.gitignore` と `.git/info/exclude` に載った ignore 対象（`node_modules`・`dist` 等）は従来どおり汚れに数えず、中身ごと消える。**この判断で残る限界**: リポジトリの `.gitignore` に載ったファイル（たとえばコミットしない `.env` をリポジトリ側で無視している場合）・`skip-worktree` / `assume-unchanged` を付けた追跡ファイルの変更・どのブランチからも辿れない detached HEAD のみのコミットは、汚れとして見えず（または保持の対象にならず）、消える。`git -C` の対象が worktree 自身であること（`rev-parse --show-toplevel` の実体の一致）を確かめ、`.git` が壊れて git が親の repo を見る場合は汚れを確認できなかった（-1）として保持する。
- **lock は Claude Code の形で、lock した側が死んでいるときだけ外す**。形は `claude agent|session <名前> (pid N)` と `claude agent|session <名前> (pid N start <LC_ALL=C TZ=UTC ps -o lstart= の出力>)`（書式の例: `claude agent agent-0123456789abcdef0 (pid 12345 start Mon Jan  1 00:00:00 2026)`。Claude Code 側の照合は `/^claude (?:agent|session) .{1,255} \(pid (\d{1,10})(?: start (.{1,255}))?\)$/` で、スクリプトの解析も同じ範囲に揃えた）。死んでいる = 死亡を**肯定的に**確定できた（観測のうち少なくとも 1 つが「存在しない」と言い、どれも「存在する」と言わない。観測は `kill -0`〔`LC_ALL=C` のエラーが `No such process` = 無い、成功・`Operation not permitted`〔EPERM〕= ある、それ以外 = 判定不能〕、`ps -p`〔自分の pid が見える自己確認が通ったうえで終了コード 1・出力空 = 無い。ps が無い・失敗・自己確認が通らないときは根拠にしない〕、`/proc/<pid>`〔`/proc/self` が見える環境でだけ、無ければ無い〕。判定は `lib/worktree-remove-lib.sh` の `wr_pid_state`〔alive / dead / unknown。unknown は保持〕）、または `start` があって現在のプロセスの `LC_ALL=C TZ=UTC ps -o lstart= -p N` と一致しない（pid の再利用。比較は空白の連なりを畳んで行う）。開始時刻の `ps` が無い・失敗した・出力が空のとき、および生死の観測がすべて判定不能（EPERM のみ・ps が使えず /proc も無い・未知の kill のエラー）のときは、観測できないので生存扱い（保持）に倒す。**この pid は agent ごとではなく、セッション（メインの `claude` プロセス）の pid** なので、同じセッションの中から実行すると lock は常に生存と判定されて保持になる（外れるのは、そのセッションが終わったあとの実行だけ）。それ以外の形の lock（利用者が手で付けたもの・理由なし・`start` が空など形が違うもの）は外さず、`retained-locked` として保持する。
- **メイン worktree（`git worktree list --porcelain` の先頭エントリ・実体のパスの一致）、登録されていないパス、カレントがその中にあるパスは消さない**。`rm -rf` は持たない（消せなかったものは次回のスイープか手動に任せる）。
- **ブランチ削除は `git branch -D -- "${branch}"` の 1 形**。worktree が残っている間は消さない（`keep`）。削除後の `git reflog --all` に WIP コミットは残らない（gc までの到達不能オブジェクトとして残るだけ）。復元の手がかりは結果の `branchSha` で、ホストはそれをログに残す（40 桁の 16 進だけを受け入れる）。
- **結果語の `main` と `cwd`**: `main` はメイン worktree を指していたとき、`cwd` はカレントディレクトリが対象の worktree の中にあったとき（消さない）。どちらも `ok: false`・`retained: true` だが、原因が違うので語を分けた（ホストが読むのは `retained` だけで、語の分類はしない）。`branchSha` は、ブランチの削除に失敗したとき（`branch: failed`）は空にする（「削除前の先頭 sha」ではなく「消えずに残った先頭」なので、復元の手がかりとして出さない）。
- ok の定義: `superseded` は worktree が残っても非致命（`retained: true` で区別する。メイン worktree を指していた場合・カレントがその中だった場合だけ異常で `ok: false`）。`discard` は worktree が無くなり、ブランチも（指定があれば）消えた（または元から無い・base と同名）ときだけ `ok: true`。保持は `ok: false`・`retained: true`・StructuredOutput は返っているので、ホストの終端は `blocked` ではなく `failed`（旧「安全確認が dirty → 保全して failed」と同じ）。

### `ephemeral` モードが防ぐもの・防がないもの

**防ぐもの**

- インジェクション等で、並列実装中の別イシューの worktree のパスを返させて消させること。実装 worktree は常にブランチ上なので `retained-branch` になり、ほかのイシューの状態・台帳・開始時の残置・引き継ぎ・現行の実装・メインは `--exclude` で字面と実体のパスの両方で照合する（`retained-protected`）。
- 未コミットの変更・初期化済み submodule の喪失（`--force` なしで保持）。
- 生きている lock を持つ worktree の削除（lock の規則。lock が外れていれば削除でき、外れていなければ保持される）。
- 照合していない sha での削除。`--head` はホストが merge-gate の封筒と merge-verify で裏付けた head だけで、checks 封筒の head・申告値は使わない。
- ホストの選定から削除までの間の状態の変化（同じプロセスで確かめる）。
- 状態ファイルの照合が不成立のまま削除すること（見送る）。

**防がないもの**

- `--exclude` に載らない第三者の worktree（人が手で作ったもの・別のランのもの）が、detached・clean で HEAD がマージ済み head と一致し、エージェントがそのパスを返した場合は消える。
- detached の worktree を消すと、その HEAD の reflog が消える。
- リポジトリの `.gitignore`・`.git/info/exclude` に載ったファイル（無視している `.env` など）と `skip-worktree` / `assume-unchanged` の変更は汚れに見えず、消える（`superseded`・`discard` と同じ限界。上の「汚れの確認」の箇条を参照）。
- 引用できない保護パス（`isWorktreeQuotable` を通らない値）は `--exclude` に渡せない。ホスト側の選定では除外しているが、スクリプト側の実体のパスでの照合には載らない。
- 別ホストと共有する worktree は想定しない（pid 判定の前提と同じ）。

**削除しないもの（容量は回収されない）**: HEAD がマージ済み head と違うもの（前のラウンドの review・base 取り込みの前の review・base 取り込みを挟んだ pr-create。`retained-head-mismatch`）、`retained-dirty`・`retained-submodule`・`retained-locked`、`autoMerge: false` の経路、前のランの分、`fix-terminal`・`base-merge`。これらは残置の件数・バイトに数え続ける（fail-closed）。

### 静的ガード

`script-static-guard` は `git worktree remove` / `unlock` を `git push` と同じ**行単位の許可形**で扱う: `git -c core.fsmonitor=false worktree remove -- "${path}"`・`git -c core.fsmonitor=false worktree remove --force -- "${path}"`・`git -c core.fsmonitor=false worktree unlock -- "${path}"`（後ろに `>/dev/null 2>&1 || rc=$?`。`-c core.fsmonitor=false` は下の「付属 worktree の中の git の照合」の補助策で、欠けた形・値の違う形・別の `-c` を足した形は拒否する）だけを許し、`git worktree move` は常に拒否する。`git branch` の削除・上書き・改名（`-d` / `-D` / `-f` / `-M` / `-m` / `-C` / `--delete` / `--force` / `--move`。短縮の連結・長いオプションの省略形・引用符つきを含む）は禁止し、`git branch -D -- "${branch}"` の 1 形だけ許す。`git update-ref` は `git branch` の検査をすり抜ける経路なので、`base-merge.sh` と `pr-push.sh` が作業用 ref を片付ける `git update-ref -d "${base_ref}"` / `"${branch_ref}"` の 2 形（変数は `refs/worktree/…` の固定値だけを持つことを専用テストが固定）以外を拒否する。テストが固定する事実: 許可形が `worktree-remove.sh` にしか無く決まった行（remove 2 形・unlock 1 形・branch -D 1 形）だけが存在すること、`rm` の再帰削除の禁止、`worktree-remove.sh` に `rm`・`git clean`・`git reset`・`git checkout`・`git stash` が無いこと。除外リストと `merge-guard-hook.sh` は変えていない。

### 既知の挙動（旧プロンプトとの差）

- **continue は discard と同じ `--mode discard`**: 初期化済み submodule や生きている agent の lock でも保持し、`failed` で保全する（保持 → `failed` の分岐は不変）。submodule を `update --init` する運用のリポジトリでは、continue が通らず手動の対処が要り得る。
- **sweep は状態ファイルの形（ちょうど 1 個の JSON 値で、`.items` がオブジェクト）を先に確かめる**。`jq` は空ファイル・空白だけの入力でも 0 終了するため、確かめないと保持対象が空のままスイープが進み `--force` で消し得る。形が違えば何も消さず `state-unreadable` で終わる。
- **discard で保持した（または結果が読めなかった）worktree は、ホストのメモリ上でも最終スイープの候補から外す**（`sweepHeldPaths`）。状態ファイルの保持対象（`failed` / `blocked` / `monitoring` が記録した worktree）は書き戻しの成否に依存し、continue / discard は先に `.worktree` を空にするため、failed の書き戻しが失敗すると保持対象から外れ、スイープが superseded の規則で `--force` 削除し得る。対策は二つ: (a) discard で `.worktree` を空にする更新を JSON マージに含めず、掃除エージェントの手順 2（worktree が無くなったときだけ空にする）に任せる、(b) 削除を確認できなかったパス（保持・結果なし・例外）を `sweepHeldPaths` に入れる（同じパスへの後の superseded の試みはその結果に従う）。
- **superseded の保持は非致命で、状態ファイルの `.worktree` は保持したパスを指したまま残る**（クリアは worktree が無くなったときだけ）。回収は最終スイープか手動で、保持の理由（lock・初期化済み submodule・照合の不一致・削除の失敗）はホストのログに出る。
- **`git worktree list --porcelain` の `locked` 行が出ない版の git では、lock された worktree を lock なしと読み**、`git worktree remove` が lock を理由に拒否して `failed`（保持）に倒れる（unlock は決して行わない）。どの版から `locked` が出るかは未確認で、実測は git 2.54 のみ。`/proc/<pid>` の確認は Linux 限定（macOS は `kill -0` と `ps -p`）。macOS で `ps` が使えず `kill -0` も判定不能な場合は死亡を確定できないので保持になる。
- **保持した worktree は残置の台帳（`ephemeralWorktrees`）へ事後に載せる**。台帳の不変条件は「台帳（+ ラン開始時の観測）は、物理的に存在しうる worktree を重複なく 1 件ずつ数える」。掃除の結果が「消えたと確認できない」（`retained` が真・結果なし・例外・状態マージ失敗による掃除スキップ）ときは、種別を問わず kind `retained` で載せ、バイトの再測定の対象に入れる。台帳・ラン開始時の観測・削除確認済みに既にあるパスは二重計上しない。載せた分（`retained`・`replacement`）は予約（`EPHEMERAL_KIND_MAX`）の差し引き（`recordedByIssue`・`LEDGER_ONLY_KINDS`）に数えない。予約は変えない: 正常に終わった fix の旧 worktree は通常 lock されておらず消えるので、保持は稀（実行中のエージェントの worktree・クラッシュで lock が残り pid が unknown・初期化済み submodule）で、全イシューの予約に積むと着手を無用に絞る。後から消えても台帳の件数は戻さない（過大側 = fail-closed）。唯一の例外は merged 確定時の review・pr-create の削除で、`worktree-remove.sh remove --mode ephemeral` が消えたと確認したパスだけ、台帳のエントリに `removed` の印を付けて件数とバイト（基準以降の分の予約）から外す（台帳は追記専用のまま。予約の差し引き・空き容量の未測定の増分は変えない）。`--head` に渡すのは新規マージを merge-gate の封筒と merge-verify の独立観測で裏付けた head だけで、checks 封筒の head（鍵なしで monitor が作れる）・エージェントの申告値・ほかのイシューの状態に記録されたパスは渡さない。head を裏付けられない（already-merged の回復など）ときは削除しない。マージ済み head と違う先端の review・pr-create（fix・base 取り込みの前のもの）は保持される（台帳に残り手動）。パスでない値（`(検証不可: …)`）は `--exclude` に引用できないので渡さず、削除の対象にもしない。
  - **置換（fix。旧を消して新しい worktree に置き換える経路。呼び出し側が `options.replacementWorktree` に新パスを渡す）の計上は純関数 `planReplacementAccounting`（適用は `applyReplacementAccounting`）の 1 か所に集める**（Issue #624）。置換 1 回で物理的に増える本数は、旧が消えたことを確認できれば 0、確認できなければ 1。旧が消えたときは、旧が「数えられている」（判定は `isWorktreeCounted` 1 つ。台帳・ラン開始時の観測・`slotInheritedPaths` のどれか）なら件数を動かさず、新をバイトの測定対象（`slotInheritedPaths`）にだけ入れる（新パス不明なら `slotUnknownLiveCount` を増やし、バイトの再測定は物理一覧へ回す）。
  - 対応表: 旧が消えた・計上済み → 件数 0・新は測定対象へ / 旧が消えた・未計上 → 新を kind `replacement` で 1 件 / 旧が保持され計上済み → 新の 1 件 / 旧が保持され未計上 → 旧（`retained`）と新の 2 件 / 旧のパスが空（掃除を試みず、旧は消せていないものとして扱う）→ 新の 1 件。連続した fix でも台帳の件数は物理の本数を下回らない。
  - 引き継ぎ済みの新が後で `replacementWorktree` 無しの掃除に保持された場合は、台帳の 1 件が数えているので載せず、ラン終了時の「保持した worktree」の案内にだけ出す（`slotRetainedPaths`）。`replacement` は状態ファイルが追跡中の現行の実装 worktree なので、使い捨ての案内にも孤立スキャンの除外集合にも入れない（出すと未マージの成果の誤削除を誘う）。置換の呼び出しは fix の 2 経路（Review ループ・Merge ループ）と fallback の旧 worktree の掃除。置換で台帳の件数が増えないときは `remeasureResidualBytesIfDue` の契機にならないが、新規着手の直前は `remeasureResidualBytesNow` を直接呼ぶので、引き継いだ新のパスはそこで測る。
  - 最終スイープで消せなかった候補・スイープが例外で終わったときの候補は `retained` で載せる（消せた候補は削除確認済みにして測定の対象から外す）。ラン終了時の案内は、`retained`（汚れ `retained-dirty`・lock `retained-locked`・submodule の変更 `retained-submodule` のいずれかで消さなかったもの。中身を確認してから手動で対処）を使い捨て（`git worktree remove` で手動削除してよい）と別の見出しにする。返却値は `ephemeralWorktrees`（使い捨て）と `retainedWorktrees`（保持）に分ける。
- 新しい lib を足すと **全スクリプトのハッシュが変わる**（`run-verified.sh` は lib 全体をハッシュに含める）。別のスクリプトを並行して変更している作業は `SCRIPT_SHA256` の表・生成物・`script-static-guard.test.mjs` で競合するので、後からマージする側は再ビルドが要る。

### この弾の検証範囲

テストが固定している事実: 判断の表、実 git のサンドボックス（clean・追跡変更・staged・未追跡・入れ子の独立 repo・ignore のみ・`showUntrackedFiles=no`・グローバルの除外ファイル・`ignoreSubmodules` 設定・submodule の各状態・lock〔生存 pid / 死んだ pid / `start` の一致・不一致〔pid の再利用〕・`ps` の失敗・EPERM・`kill -0` の判定不能・`session` 形 / 他形式〕・実体なし・メイン worktree・未登録パス・`.git` 破損・空白を含むパス・ブランチの 5 状態・引数の誤り・sweep の保持照合と状態ファイルを読めない場合）を bash 3.2 と 5 で、ホスト配線（モード・引数の組み立て・`retained` の扱い・Recover の分岐・discard で保持したパスがスイープの候補に入らないこと）、変異（危険側 50 件）。**実ランの隔離 worktree からの `run-verified.sh` 経由の起動は未検証**で、`ps -p` / `kill -0` による pid の生死判定は同一ホストの agent を前提にする（別ホストの worktree を共有するランは想定しない）。
