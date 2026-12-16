# Step 4 フェンスのコメント（1/3）: 事前検証と契約範囲の復元関数

これは SKILL.md の「Step 4」の旧フェンスから外したコメントを、1 行も変えずに移したものである。旧フェンスのコードは同梱の `scripts/skills-lock-update.sh` へ統合し、SKILL.md の Step 4 はそのスクリプトを呼ぶだけになった。
各節の見出しは「原文 N-M 行」（旧フェンス内の行番号）と「直後」（そのコメントの直後にあるコード行）を持つ。スクリプトで気になるコードの行を、見出しの「直後」で grep して該当節だけを読む。全文を最初から読まない。

範囲: 原文 1-438 行。実行前の検証（clean ガード・python3・メイン worktree・許可先の実体・skills-lock.json の実体）、checker の承認と実行（`run_checker`）、`outside_state`、`PRE_SYNC_TREE`、`restore_contract_scope`、`verify_outside_and_checker` を扱う。

### Step 4 原文 1-2 行 / 直後: if [[ -n "$(git status --porcelain -- ".agents/skills/${SKILL_NAME}/")" ]]; then

```text
# 当該スキルの install ツリーに未コミット変更があれば npx が上書きするため skip
# git diff 系は untracked を検出しないため porcelain を使う（未追跡 WIP も保護対象）
```

### Step 4 原文 8-10 行 / 直後: if ! command -v python3 >/dev/null 2>&1; then

```text
# python3 必須（状態署名・復元処理が使う）。無いと npx 実行後の検査・復元の途中で
# command-not-found になり fail-open するため、環境全体の条件として npx 実行前に
# exit 1 でループ全体を停止する（fail-closed。skip しない。残置なし）。
```

### Step 4 原文 16-23 行 / 直後: if ! GIT_DIR_ABS="$(git rev-parse --absolute-git-dir)" \

```text
# linked worktree の実行拒否。実 Git ディレクトリ（.git/worktrees/<name>/ と common dir 側の
# refs・logs・config・objects）が作業ツリー外にあり、状態署名の走査（path_state .）にも
# index_state_signature にも入らないため、npx が git update-ref 等で共有リポジトリを
# 改変しても検出できない。メイン worktree でのみ成立する「--absolute-git-dir と
# --git-common-dir の一致」で判定し、不一致は npx 未実行のまま exit 1 で拒否する。
# --git-common-dir は相対パスを返し得る（--path-format=absolute は git 2.31+ のため使わない）
# ので cd + pwd -P で物理パスへ正規化してから比較する。解決・正規化の失敗も「メインと
# 確認できない」として中止する（リポジトリ全体の条件のため skip ではなくループ全体を停止）。
```

### Step 4 原文 36-41 行 / 直後: if ! TOPLEVEL_RAW="$(git rev-parse --show-toplevel)" \

```text
# git-dir と common-dir の一致は linked worktree を除外するだけで、実 Git ディレクトリが
# 作業ツリー直下にあることまでは保証しない（git clone --separate-git-dir・submodule
# checkout・.git が symlink の構成では、両者が一致したまま実体が作業ツリー外にあり、
# 署名の走査から外れる）。そこで toplevel を同じ手法（cd + pwd -P）で物理パス化し、
# (1) GIT_DIR_PHYS が <toplevel>/.git と厳密一致、(2) <toplevel>/.git が symlink でも
# gitfile でもなく directory、の両方を要求する。不成立は npx 未実行のまま中止する。
```

### Step 4 原文 54-57 行 / 直後: if ! CWD_PHYS="$(pwd -P)"; then

```text
# カレントディレクトリが作業ツリールートであることの検証: repo_state_signature は
# path_state の起点を「.」（cwd）にするため、サブディレクトリから実行すると .git
# （hooks・refs・config・objects）が走査対象から外れる。pwd -P を toplevel と同じ手法で
# 物理パス化し、厳密一致しない場合は npx 未実行のまま中止する。
```

### Step 4 原文 67-74 行 / 直後: for SCOPE_PATH_COMPONENT in ".agents" ".agents/skills" ".agents/skills/${SKILL_NAME}"; do

```text
# 許可先経路の実体検証。スコープ外検査は .agents/skills/${SKILL_NAME} を「パス文字列」で
# 走査除外するため、経路上の要素が実行前から symlink だと、npx がリンク先（リポジトリ外を
# 含む）へ書いた内容がどの検査にも現れない。npx 実行前に各要素を lstat し、存在する要素は
# 実体のディレクトリであることを要求する（symlink・非ディレクトリは中止。存在しない要素は
# 初回インストールの新規作成として許容。後段の REPO_SIG_OMITS の条件付き omit と同じ基準）。
# レイアウト異常は人間の確認を要するため、skip ではなくループ全体を停止する。開始時点のみの
# 保証（TOCTOU）で、実行中の置換は prune-under の署名と verify_scope_path_after_run が
# 受け持つ。
```

### Step 4 原文 86-91 行 / 直後: if [[ -L "skills-lock.json" ]]; then

```text
# skills-lock.json の実体検証。署名の prune と porcelain フィルタの双方が「パス文字列」で
# 除外するため、実行前から外向き symlink だと npx のリンク先への書き込みがどの検査にも
# 現れない。存在する場合は lstat で regular file を要求する（不存在は初回生成として許容。
# -f は symlink を辿るため -L で先に排除する）。異常は人間の確認を要するためループ全体を
# 停止する。開始時点のみの保証（TOCTOU）で、実行中の置換は verify_lock_file_after_run が
# 受け持つ。
```

### Step 4 原文 101-109 行 / 直後: LOCAL_PATCH_GUARD=false

```text
# 消費側リポジトリが vendored skill へ commit 済み local patch を適用している場合
# (台帳: .agents/skills/LOCAL-PATCHES.md)、commit 済み patch は上の clean ガードを
# 通過してしまうため、npx より前に repository-owned checker(check mode)を必須にする。
# checker 非 0、および台帳があるのに checker が無い状態は、fail-closed で npx を
# 実行しない(同期を開始しない)。LOCAL_PATCH_GUARD は checker の存在確認より後の
# 全失敗経路で restore_contract_scope 呼び出しの条件に使う sticky フラグで、
# scripts/skills-lock-update.sh と同じ変数名・同じ用途。存在確認を毎回やり直すと、
# npx や checker 自身がそのパスを消した場合に「checker は存在した」を見失い、契約範囲の
# 復元が働かなくなる。
```

### Step 4 原文 113-129 行 / 直後: if [[ -L scripts/check-skill-local-patches.sh ]]; then

```text
  # checker は導入先リポジトリが配置する実行可能コードであり、「存在するだけ」で実行しては
  # ならない(未信頼な checkout・未レビュー PR の任意コードが、差分提示・承認より前に
  # ユーザー権限で走る経路になる)。実行前に次のすべてを満たすことを確認する(fail-closed):
  #   (1) worktree の checker が symlink ではない regular file である(git hash-object は
  #       symlink のリンク先内容を読むため、-L を先に拒否しないと「HEAD と同内容の外部
  #       ファイルへの symlink」が (2) の一致検証をすり抜ける)
  #   (2) HEAD に commit 済みで、worktree の内容が HEAD の blob と一致する
  #       (未追跡・未コミット変更の checker は拒否 = レビューを経ていないコードを実行しない)
  #   (3) HEAD 側のエントリ mode が 100644 / 100755 の regular file である
  #       (120000 = symlink エントリの blob はリンク先文字列であり、実行対象にできない)
  #   (4) ユーザーへ由来と内容を提示し、この blob hash に対する実行の明示承認を得ている
  #       (承認は hash 単位で本フロー全体に有効。内容が変われば再承認。
  #        提示: git log -1 -- scripts/check-skill-local-patches.sh /
  #              git show HEAD:scripts/check-skill-local-patches.sh)
  # 実行は worktree のファイルではなく、承認済み HEAD blob を取り出した一時ファイル
  # (CHECKER_EXEC)に対して行う。hash 確認後〜bash 実行の間に worktree の checker を
  # 差し替える TOCTOU 経路を、実行対象を承認済み blob へ固定することで断つ
```

### Step 4 原文 149-150 行 / 直後: if [[ "${CHECKER_APPROVED_HASH:-}" != "${CHECKER_HASH}" ]]; then

```text
  # ユーザー承認(上記 (4))を得たら、承認された hash を CHECKER_APPROVED_HASH に設定する。
  # 承認は変数の設定によってのみ成立し、未設定・不一致のまま checker を実行する経路は無い
```

### Step 4 原文 155-158 行 / 直後: CHECKER_EXEC="$(mktemp)"

```text
  # 承認済み HEAD blob を一時ファイルへ取り出す。以後の checker 実行(同期前 check /
  # Step 5.5 の apply・最終 check)はすべてこのファイルを使い、worktree の checker は
  # 実行しない。取り出し失敗のまま進むと空ファイルの bash 実行(exit 0 の no-op)が
  # 「検証成功」に化けるため fail-closed で停止する
```

### Step 4 原文 166-175 行 / 直後: run_checker() {

```text
  # checker を実行する唯一の経路。CHECKER_EXEC はただの一時ファイルで、直前の実行（特に
  # apply は checker 自身のコードを実行するため自己書換えも可能）による置換・改変〔TOCTOU〕が
  # 検証されないまま次の実行へ紛れ込み得る。呼び出しごとに `git hash-object` で再検証し、
  # 不一致・不在なら承認済み blob から無条件に書き直してから実行する。検証と実行を 1 関数に
  # 閉じ込め、呼び出し箇所（同期前 check・Step 5.5 の apply・最終検証）が増えても検証漏れが
  # 起きないようにする。Step 5.5 で shell セッションが切れて本関数が失われている場合は、
  # 他の Step 4 定義関数（outside_state 等）と同様にこの定義を再実行してから使う。戻り値:
  # 「取り出し・検証自体の失敗」は CHECKER_RUN_VERIFY_FAILED=1 を立ててから非ゼロを返し、
  # 「checker が実行された結果の非ゼロ終了」と区別できるようにする（checker 自身の exit code と
  # 衝突しない専用シグナル）。
```

### Step 4 原文 180-182 行 / 直後: [[ -z "${CHECKER_EXEC:-}" ]] || rm -f "${CHECKER_EXEC}"

```text
      # 置換前の一時ファイルを明示的に削除してから再代入する（再代入だけだと旧一時ファイルが
      # /tmp に残る。checker の apply による自己書換えという通常ケースでもこの分岐は毎回
      # 通るため、mktemp の直前に確実に削除する）。
```

### Step 4 原文 196-200 行 / 直後: LOCAL_PATCHES_STATUS="$(git status --porcelain -- scripts/local-patches/)"

```text
  # durable patch 置き場は承認時に directory ごと stage し、却下時に index からの復元 +
  # git clean の対象になるため、未 stage の WIP・未追跡ファイルが残っていると巻き込まれて
  # 失われる。staged のみの変更(= 本ループ内で承認済みに積み上がった分)は許容する。
  # producer(git status)を grep -q へ直接 pipe すると、-q の早期終了による SIGPIPE で
  # pipefail 下のパイプラインが偽になり WIP を見逃し得るため、一旦変数へ取得してから判定する
```

### Step 4 原文 206-219 行 / 直後: OUTSIDE_PATHSPEC=(. ":(exclude)skills-lock.json" ":(exclude).agents/skills/${SKILL_NAME}" ":(exclude…

```text
  # 契約範囲(skills-lock.json / 当該スキル / durable patch)外の状態 digest。worktree 側は
  # 「HEAD を基底にした一時 index へ範囲外のみ git add -A」した tree hash で捉える
  # (未追跡・削除を含む全ファイルが実 blob hash で比較され、diff の表示文字列に依存しない
  # = dirty なバイナリの上書きも検出する。範囲内は HEAD のまま固定されるため同期による
  # 正当な変更では digest が動かない)。index 側は ls-files -s の blob hash で捉える。
  # 基準(PRE_OUTSIDE)は checker の初回実行(同期前 check)より前に取得する。check の後に
  # 取得すると、check mode が行った範囲外変更が基準へ取り込まれ検出できなくなる。
  #
  # 【検出範囲の限界(重要)】この digest は Git が追跡・列挙できる対象(非 ignore の
  # worktree / index)に限られる。.gitignore 対象・.git/ 配下(config・hooks 等)・
  # リポジトリ外への書き込みは検出できない。同一権限で任意コードを実行した後の
  # tree 比較は書き込み制限の「保証」にはならず、信頼アンカーはあくまで実行前の
  # ユーザーによる checker 内容レビュー + blob hash 承認である。本検証はその上に
  # 重ねる best-effort の追加防御(defense-in-depth)として扱うこと
```

### Step 4 原文 221-235 行 / 直後: outside_state() {

```text
  # 内部コマンド（git read-tree / git add / git write-tree / git ls-files / git
  # hash-object）はいずれも `local` 代入・`$(...)` 経由で呼ぶため、失敗しても
  # `set -e` が必ずこの関数の呼び出し元（`$(outside_state)` を `[[ ]]` の条件式内で
  # 使う verify_outside_and_checker 等）まで伝播するとは限らない（`[[ ]]` の条件式は
  # errexit の伝播対象外であり、非ゼロ終了は握り潰されて文字列比較にしか使われない）。
  # 空 digest 同士が偶然一致すると「契約範囲外の変更なし」と誤判定し得るため、失敗時は
  # 他の呼び出し・他の成功時 digest と絶対に一致しない一意なエラーマーカーを出力した
  # うえで明示的に非ゼロを返す。PID（$BASHPID。呼び出しごとに新しいサブシェルが fork
  # されるため重複しない）とナノ秒時刻を組み合わせ、date が使えない環境向けに $RANDOM を
  # 二重フォールバックにする。
  # git ls-files | git hash-object のような素のパイプラインは、このフェンスが pipefail を
  # 有効化していない限り末尾コマンドの終了状態しか見ない。git ls-files だけが失敗しても
  # 空 stdin が正常に hash 化されて rc=0 のままになり、上の fail-closed 分岐を通らない。
  # そのためパイプラインを使わず、producer（git ls-files）の出力を一時ファイルへ書き出して
  # から終了コードを個別に検査し、その後 git hash-object をファイル入力で実行する。
```

### Step 4 原文 272-275 行 / 直後: PRE_SYNC_TREE="$(git write-tree)"

```text
  # checker の「初回実行より前」に index snapshot を取得する。同期前 check(check mode)も
  # 契約上、契約範囲(当該スキル / skills-lock.json / durable patch)を変更・stage し得るため、
  # すべての失敗経路(pre-check 失敗・検証失敗・npx 失敗・Step 5.5 の apply / 最終 check 失敗)と
  # Step 6 の却下で、この snapshot で契約範囲全体を同期開始前へ戻す
```

### Step 4 原文 279-288 行 / 直後: restore_contract_scope() {

```text
  # 契約範囲を同期開始前へ戻す共通処理。部分変更(checker の stage 含む)を残して終了しない。
  # 復元は git restore の pathspec で契約パスに限定し、範囲外 path の index・worktree には
  # 一切触れない(index 全体を git read-tree で書き換えると、verify_outside_and_checker が
  # 案内する「範囲外は git restore --staged -- <path> で手動復旧」自体が誤りになる)。
  # git restore は no-overlay が既定のため、同期開始前 tree に無い tracked ファイルは契約
  # パス内に限り index・worktree から取り除かれる。契約範囲内の未追跡ファイルは git clean
  # で即削除せず一時ディレクトリへ退避する(checker が契約ディレクトリ内へ移動・新規作成
  # したファイルの唯一のコピーであり得るため、削除はデータ喪失になる。退避先を案内し、
  # 削除の判断は人間へ委ねる)。退避自体に失敗した場合は worktree 復元を行わず index のみへ
  # 降格して fail-closed で停止する(Issue #418)
```

### Step 4 原文 292-299 行 / 直後: local backup_failed=0 failed_paths=()

```text
    # 退避(mkdir -p / mv)自体の失敗を検査するためのフラグ。呼び出し文は全箇所
    # `restore_contract_scope || true` の形であり、bash の仕様上 `||` の右辺・左辺の
    # コマンド文脈で呼ばれた関数内では set -e が抑止される(この関数内の mkdir/mv の
    # 失敗は自動では中断にならない)。検査なしに git restore --worktree へ進むと、
    # checker が未追跡化・新規作成した「唯一のコピー」が退避されないまま PRE_SYNC_TREE の
    # 内容で無音に上書きされ、データ喪失になる(Issue #418)。退避対象を 1 件ずつ処理し、
    # 失敗があれば worktree 復元を行わず index のみへ降格する
    # (revert_in_scope の非破壊モードと同じ判断)
```

### Step 4 原文 301-306 行 / 直後: local enum_failed=0

```text
    # backup_failed のうち「列挙自体（mktemp / git ls-files / mktemp -d）が失敗し 1 件も
    # 退避していない」モードだけを区別するフラグ(Issue #422)。個別ファイルの mv 失敗
    # （enum_failed=0 のまま backup_failed=1）と異なり、未追跡集合が不明なため git clean は
    # 行えないが、worktree の現状自体は壊れていないため revert_in_scope が cp 退避を挟んで
    # tracked の checkout を救済できる（revert_in_scope 側の CONTRACT_UNTRACKED_ENUM_FAILED
    # 分岐参照）
```

### Step 4 原文 308-311 行 / 直後: if [[ "${SCOPE_PATH_COMPROMISED:-0}" -ne 0 || "${LOCK_FILE_COMPROMISED:-0}" -ne 0 ]]; then

```text
    # npx 実行後検証が許可先経路・skills-lock.json の妥協(symlink 化等)を検出している場合、
    # worktree への書き込み・未追跡退避のパス走査がリンク先(リポジトリ外を含む)へ向かい得る
    # ため index のみ復元する(worktree 側は revert_in_scope が手動復旧を案内済み)。
    # 妥協フラグは npx 実行後にのみ設定されるため、それ以前の失敗経路では既定 0 で参照する
```

### Step 4 原文 321-323 行 / 直後: if [[ "${backup_failed}" -eq 0 ]] \

```text
      # skills-lock.json も退避対象に含める。通常は tracked のため列挙されないが、checker が
      # git rm --cached 等で未追跡化して内容変更した後に失敗すると、退避なしの git restore が
      # その唯一の内容を上書きしてしまう
```

### Step 4 原文 326-328 行 / 直後: echo "エラー: 契約範囲内の未追跡ファイル列挙に失敗しました。退避の完全性を確認できないため index のみ復元します。"

```text
        # 列挙自体が失敗した場合、退避の完全性を確認できないまま worktree 復元へ
        # 進むと未列挙の未追跡ファイルが無音に上書きされ得るため、警告に留めず
        # 失敗として扱う(revert_in_scope 導入時と同じ fail-closed 判断)
```

### Step 4 原文 344-346 行 / 直後: backup_failed=1

```text
            # 退避に失敗したファイルはスキップし、残りのファイルの退避は継続する
            # (保全できるコピーを最大化する)。1 件でも失敗すれば worktree 復元は
            # 行わない
```

### Step 4 原文 358-361 行 / 直後: rmdir "${CONTRACT_UNTRACKED_BACKUP_DIR}" 2>/dev/null || true

```text
        # backup_failed=1 かつ moved=0(退避先ディレクトリ作成には成功したが最初のファイルの
        # mkdir/mv で失敗した)場合も、空のまま残る退避先ディレクトリを掃除する。
        # CONTRACT_UNTRACKED_BACKUP_DIR は mktemp -d 自体が失敗した経路では未設定のままの
        # ため、set -u 下の unbound variable エラーを避けて -n で存在確認してから参照する
```

### Step 4 原文 365-366 行 / 直後: restore_targets=(--staged)

```text
        # 退避の完全性を確認できない以上、worktree への git restore は行わない
        # (未退避の唯一のコピーを上書きするおそれがあるため)。index のみ復元へ降格する
```

### Step 4 原文 378-384 行 / 直後: CONTRACT_UNTRACKED_BACKUP_FAILED="${backup_failed}"

```text
    # revert_in_scope（この関数の直後に必ず呼ばれる）が backup_failed を検知できるよう
    # global へも反映する。backup_failed=1 のとき restore_targets は (--staged) へ降格して
    # worktree には触れないが、`git restore --staged` 自体は tracked な契約パスの index を
    # PRE_SYNC_TREE へ戻すため、この後 revert_in_scope が無条件に `git checkout -- <契約パス>`
    # を実行すると、その index を worktree へ書き戻して未退避の worktree 内容を上書きして
    # しまう。revert_in_scope 側でこの global を見て checkout / clean を丸ごとスキップし、
    # 退避が失敗した worktree を意図的に未復元のまま残す。
```

### Step 4 原文 387-392 行 / 直後: git restore "${restore_targets[@]}" --source="${PRE_SYNC_TREE}" -- skills-lock.json 2>/dev/null || t…

```text
    # 複数パスを 1 コマンドへ渡すと pathspec 不一致 1 件で全体が失敗するため 1 コマンド
    # 1 パスで分離する。pathspec は index に対しても照合されるため、PRE_SYNC_TREE 取得後に
    # 新規作成・stage されたファイルは tree に無くても no-overlay で index(・worktree)から
    # 取り除かれる(実測済み)。pathspec 不一致(tree にも index にも無い)は復元対象なしを
    # 意味するため許容するが、真の失敗(権限エラー等)と区別が付かないため、成功可否は
    # コマンドの終了コードではなく下の復元後検証で fail-closed に判定する
```

### Step 4 原文 396-403 行 / 直後: local verify_ok=1

```text
    # 復元後検証(fail-closed): 契約パスの index が PRE_SYNC_TREE と一致し、worktree 復元
    # モードでは worktree 側も PRE_SYNC_TREE と一致し未追跡も残っていない(未追跡は上で
    # 退避済み)ことを実測してから成功を表示する。pathspec miss や restore の失敗を
    # 「復元対象なし」として成功扱いすると、新規 staged ファイルの残留(Step 7 の git add
    # への混入経路)を見逃すため。worktree 側の判定基準は HEAD ではなく PRE_SYNC_TREE:
    # HEAD 基準の git status --porcelain を使うと、同期前から存在した正当な staged 変更
    # (scripts/local-patches/ で許容している「staged のみの変更」)が復元完了後も常に
    # 非空として現れ、PRE_SYNC_TREE と完全一致した正しい復元を誤報してしまう
```

### Step 4 原文 406-408 行 / 直後: verify_ok=0

```text
      # 退避に失敗している以上、index 側が PRE_SYNC_TREE と一致していても
      # 「復元完了」ではない(worktree は意図的に未復元のまま残しているため)。
      # 無条件の成功メッセージを出さず、常に fail-closed の非ゼロで終了する
```

### Step 4 原文 422-427 行 / 直後: return 1

```text
      # 呼び出し元が失敗を検知できるよう非ゼロを返す（echo だけで成功扱いだと、呼び出し元が
      # fail-closed に分岐できない）。呼び出し文は `restore_contract_scope || true` の形で
      # この非ゼロを吸収し、set -e/pipefail の下で呼び出し文自体が呼び出し元の
      # revert_in_scope・案内 echo をスキップして異常終了する（cleanup 欠落）ことを防ぐ。
      # 継続後の可否判定が必要な呼び出し元（Step 4 npx 失敗経路）は戻り値を明示的に
      # 変数へ拾う。
```

### Step 4 原文 435-438 行 / 直後: verify_outside_and_checker() {

```text
  # checker の「すべての」実行(同期前 check / Step 5.5 の apply・最終 check)の直後に、
  # 実行結果に関わらず範囲外 digest と checker 自身の blob hash を再検証する。範囲外を
  # 書き換えて非 0 終了するケース・checker 自身を未承認コードへ置換するケースを、次の
  # 実行より前に fail-closed で検出するため
```
