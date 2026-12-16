# Step 4 フェンスのコメント（2/3）: 固定版・状態署名・ignored の復元・リバート

これは SKILL.md の「Step 4」の旧フェンスから外したコメントを、1 行も変えずに移したものである。旧フェンスのコードは同梱の `scripts/skills-lock-update.sh` へ統合し、SKILL.md の Step 4 はそのスクリプトを呼ぶだけになった。
各節の見出しは「原文 N-M 行」（旧フェンス内の行番号）と「直後」（そのコメントの直後にあるコード行）を持つ。スクリプトで気になるコードの行を、見出しの「直後」で grep して該当節だけを読む。全文を最初から読まない。

範囲: 原文 445-1135 行。`SKILLS_CLI_VERSION`、`path_state`、`REPO_SIG_OMITS`、`SKILL_DIR_SIG_SPEC`、`index_state_signature`、`filter_out_of_scope`、`remove_new_ignored_in_scope`、`restore_preexisting_ignored`、`contract_worktree_backup`、`revert_in_scope`、`verify_scope_path_after_run`、`verify_lock_file_after_run` を扱う。

### Step 4 原文 445-448 行 / 直後: local outside_now

```text
    # outside_state の失敗は「変化なしと確認できない」であって「変化なし」ではないため、
    # 戻り値を明示的に検査する（[[ ]] の条件式内で `$(outside_state)` を直接使うと失敗が
    # 握り潰され空文字列同士の比較に落ちる。関数自体が一意なエラーマーカーを返す設計なので
    # この比較でも安全側に倒れるが、戻り値も見て二重に fail-closed を担保する）。
```

### Step 4 原文 464-465 行 / 直後: run_checker || pre_check_rc=$?

```text
  # 実行対象は worktree のファイルではなく、承認済み blob を毎回再検証してから取り出す
  # CHECKER_EXEC（run_checker）
```

### Step 4 原文 487-490 行 / 直後: SKILLS_CLI_VERSION="1.5.22"   # scripts/skills-lock-update.sh と同一値。更新手順は下記節を参照

```text
# skills CLI (vercel-labs/skills) は固定版でのみ実行する（未固定 npx はレジストリ
# 最新版の無検証即時実行になり、差分確認・承認より前に走る supply chain 経路になる）。
# 1つ目の --yes は npx 自体のインストール確認プロンプトのスキップ、末尾の --yes は
# skills CLI へ渡す確認プロンプトのスキップで、別物（位置で区別される）。
```

### Step 4 原文 493-523 行 / 直後: path_state() {

```text
# 作業ツリーの状態シグネチャ（種別 + パーミッション + 内容）を1行で返す。
# 第1引数のパスを起点に、通常ファイルは内容の sha256、シンボリックリンクは
# リンク先文字列の sha256（リンク先の解決はしない）、ディレクトリ・gitlink は
# 自身の mode に加えて配下全エントリ（サブディレクトリの mode・ディレクトリ向け
# symlink のリンク先と mode・ファイルの mode と内容ハッシュ）をバイト列ソートで
# 決定的に再帰集約した sha256 を返す。存在しないパスは "MISSING"（それ自体が
# 1つの状態であり、エラーではない）。第2引数以降で走査の除外を指定できる:
#   prune:<rel> — 起点からの相対パス <rel> をエントリごと走査から除外する。
#                 パス区切りをまたがない per-segment glob（fnmatch）を使える
#                 （例: .git/MERGE_* は .git 直下にのみ一致し .git/hooks/ 配下の
#                 同名ファイルには一致しない）。npx が書き換えてよいスコープ内と、
#                 .git のうち通常の git 操作で変動し得る領域の限定除外に使う
#   prune-under:<rel> — <rel> 自身のメタデータ（種別・mode・symlink のリンク先）は
#                 記録するが、配下へは降下せず記録もしない（完全一致のみで glob
#                 不可）。既存の許可先ディレクトリに使う: 配下（npx の正当な書き込み
#                 先）は除外しつつ、要素自身のディレクトリ→symlink 置換・chmod は
#                 前後シグネチャの不一致として検出する（エントリごと prune すると
#                 npx 実行中の symlink 置換が署名に現れない）
#   omit:<rel>  — <rel> 自身のメタデータ（存在・mode）は記録しないが配下は走査する
#                 （実行前に存在しなかった親ディレクトリを npx が正当に新規作成する
#                 ケースの許容に使う。完全一致のみで glob 不可）
#
# status 由来のパスだけをシグネチャ化する方式は、porcelain に現れない変化（配下ファイルの
# 内容上書き・ディレクトリと dirlink の変更・chmod）を見逃す。git はディレクトリの mode を
# 追跡しないため、スコープ外ディレクトリの chmod は status の前後どちらにも現れず原理的に
# 検出できない。そのためリポジトリルート全体（.git のうち git 操作で変動し得る領域のみ
# 除外。.git/config・.git/hooks/ 等の永続メタデータは署名対象）と .gitignore 対象も走査する
# （作業ツリーが小さいため前後 2 回の全走査・全ハッシュは問題ない）。stat コマンドの出力
# 書式は BSD/GNU で異なるため python3 の os.lstat に統一する。取得エラー（lstat・open・
# 走査失敗）は「読めなかっただけ」を「変化なし」と誤認する fail-open 経路になるため、
# 握り潰さず即座に非ゼロ終了して呼び出し側で fail-closed に扱う。
```

### Step 4 原文 669-699 行 / 直後: REPO_SIG_OMITS=()

```text
# リポジトリルート全体の状態シグネチャ（スコープ外書き込み検出の実体）。
# 除外は次の 3 種のみ:
#   - スコープ内 — skills-lock.json / .agents/skills/${SKILL_NAME}（npx の正当な書き込み先）。
#     許可先ディレクトリ自身の除外方法は SKILL_DIR_SIG_SPEC（npx 実行前に一度だけ確定）で
#     切り替える: 既存なら prune-under（配下のみ除外・要素自身は署名）にして、実行中の
#     外向き symlink への置換を前後不一致として検出する（事前の lstat 検査は開始時点しか
#     見ない）。実行前に不存在（初回インストール）の場合のみ prune（エントリごと除外）に
#     して正当な新規作成を誤検知にしない — この場合の symlink 化は npx 実行後の
#     verify_scope_path_after_run が fail-closed で拒否する
#   - .git のうち、このフロー自身が前後スナップショット間に実行する git コマンドで
#     変動し得る領域のみ — 間に走る git 操作は `git status --porcelain -z -uall`
#     （実行後スナップショット取得）だけで、触るのは index の stat cache（.git/index）と
#     その一時 lock（.git/index.lock）のみ。リバート用の git checkout / git clean は
#     実行後シグネチャ取得より後の失敗経路でしか呼ばれないため署名比較に影響しない。
#     objects・refs・packed-refs・HEAD・logs・worktrees 等は prune しない（npx の履歴・
#     参照の改変でスコープ外検査を迂回できてしまうため）。lock の prune を `.git/*.lock` の
#     ワイルドカードにすると npx が残した永続 lock（.git/config.lock・.git/HEAD.lock 等）
#     まで漏れるため、.git/index.lock だけを完全一致で prune する。
#     prune した .git/index の背後の論理状態改変は index_state_signature（下記）の前後比較が
#     受け持つ。代償として、同期実行中の並行 git 操作（他 worktree 含む）はシグネチャ不一致
#     （誤検知）として停止し得る（注意事項に明記。fail-closed 側に倒す設計判断）
#   - REPO_SIG_OMITS — 実行前に存在しなかった場合の .agents / .agents/skills
#     （npx 実行前スナップショットの直前に一度だけ確定する）。既存なら omit せず通常どおり
#     署名するため chmod・ディレクトリ→symlink 置換は検出される。不存在だった場合のみ omit
#     して初回インストールの正当な親作成を誤検知にしない（omit でも配下の走査は継続する
#     ため、同居する他スキルのツリーは引き続き保護される）
#
# REPO_SIG_OMITS は前後 2 回の呼び出しで同一でなければならない（実行後の存在有無で
# 再判定すると、初回インストールの正当な新規作成が前後不一致＝誤検知になる）。
# 空配列の "${arr[@]}" 展開は bash 3.2 の set -u で unbound になるため
# ${arr[@]+...} 形式で参照する。
```

### Step 4 原文 701-703 行 / 直後: SKILL_DIR_SIG_SPEC="prune-under:.agents/skills/${SKILL_NAME}"

```text
# 既定は prune-under（既存許可先向け）。初回インストール（実行前に不存在）の場合のみ
# npx 実行前の判定ブロックで prune へ切り替える。前後 2 回の呼び出しで同一で
# なければならない（REPO_SIG_OMITS と同じ理由）。
```

### Step 4 原文 706-716 行 / 直後: index_state_signature() {

```text
# index の論理状態のシグネチャ。.git/index はファイルとしては prune せざるを得ない
# （このフロー自身の git status が stat cache を正当に更新するため）が、その背後で
# npx がエントリの追加・削除・blob 差し替えや skip-worktree / assume-unchanged
# ビットの付与を行っても検出できなくなる（skip-worktree を立てられると、以後その
# tracked ファイルの変更が git status から恒久的に隠れる）。
# stat cache と独立な論理状態 — `git ls-files --stage`（mode・object・stage・パス）と
# `git ls-files -v`（状態タグ。skip-worktree は S、assume-unchanged は小文字）— を
# sha256 へまとめ、repo_state_signature の出力へ連結して前後比較する。git status の
# stat cache 更新はどちらの出力も変えないため、このフロー自身に起因する誤検知はない。
# 取得失敗は「変化なしと確認できない」ため非ゼロで返し、呼び出し側の fail-closed
# （sentinel 比較）へ倒す。
```

### Step 4 原文 738-747 行 / 直後: filter_out_of_scope() {

```text
# git status --porcelain -z の1レコード（"XY PATH\0"）からスコープ内
# （skills-lock.json / .agents/skills/${SKILL_NAME}/ 配下）を除いたレコードだけを
# outfile へ NUL 区切りで書き出す。検出の主体はリポジトリ全体の状態シグネチャ
# （repo_state_signature）であり、このレコード列は status レベルの前後比較と、
# 検出時の報告（どのパスが git status 上で変化したか）に使う。ディレクトリの
# chmod 等 status に現れない変化はこの一覧に載らず、シグネチャ不一致としてのみ
# 検出される。固定長プレフィックス（ステータス2文字+空白1文字=3文字）を
# 切り落としてパスを取り出すため、C-quote（改行等を含むパスのダブルクォート化）の
# 影響を受けない（-z 出力は raw byte のパスであり、path をそのままファイルアクセス
# に使ってよい）。
```

### Step 4 原文 760-772 行 / 直後: remove_new_ignored_in_scope() {

```text
# npx が新規作成した .gitignore 対象ファイルのみを許可先配下から削除する
# （revert_in_scope の補助）。`git clean -fdx` は npx 実行前から許可先配下に存在した
# ignored ファイル（.DS_Store 等）まで削除してしまうため使わない。実行前インベントリ
# （SCOPE_INVENTORY_FILE。find -print0 の NUL 区切り全ファイル一覧）に存在しないパスに
# 限り、許可先配下であることを再検証したうえで個別削除する。実行前から存在した ignored
# ファイルは内容が書き換えられていても削除しない（保全。変更・削除の検出と復元は
# restore_preexisting_ignored が実行前バックアップとの比較で行う）。パス名に
# スペース・改行を含み得る前提で、一覧の受け渡しは全経路 NUL 区切りで行う。
# npx が新規作成した「ignored ファイルのみを含む空ディレクトリ」は best-effort で
# 残り得るが、ファイル残置と異なり後続処理の誤認を生まないため許容する。
# ls-files の出力は pipe ではなく一時ファイルで python3 へ渡す（ヒアドキュメントで
# プログラムを与える python3 は stdin をヒアドキュメントに占有されるため、pipe との
# 併用ができない — 併用すると読み手のいない pipe への書き込みで SIGPIPE になる）。
```

### Step 4 原文 809-822 行 / 直後: restore_preexisting_ignored() {

```text
# 実行前から許可先配下に存在した ignored ファイル（.DS_Store 等）を、npx 実行前の
# バックアップ（IGNORED_BACKUP_DIR。相対パス構造・mode を保持）と比較し、変化
# （内容・mode・種別の変更、削除）があればバックアップから復元する。ignored ファイルは
# 同期対象外で npx が変更してよい理由がないため、検出したら復元して警告する（処理自体は
# 継続してよい契約。復元の失敗のみ呼び出し側で非ゼロ終了へ倒す）。許可先配下は
# repo_state_signature の prune-under で署名から除外されるため、この変化はシグネチャ
# 比較では検出できず、バックアップとの直接比較だけが検出手段になる。
# 事前の symlink 走査（npx 実行前）により対象は regular file のみである前提。
# 復元先が npx により symlink 化されている可能性に備え、書き込み前に unlink し、
# 親ディレクトリの realpath が許可先内に収まることを検証する（リンク先への書き込み防止）。
# 親ディレクトリの再作成は make_parent_dirs（存在する最深の祖先の containment 検証 +
# 1 階層ずつの lstat 付き os.mkdir）で行い、os.makedirs が中間 symlink を辿って
# リポジトリ外へディレクトリを作る経路を残さない。mode 比較を含むため、stat の出力書式差
# （BSD/GNU）を避けて python3 の os.lstat に統一する。
```

### Step 4 原文 824-824 行 / restore_preexisting_ignored / 直後: [[ -s "${IGNORED_BASELINE_FILE}" ]] || return 0

```text
  # バックアップ対象が無ければ（初回インストール・既存 ignored なし）何もしない。
```

### Step 4 原文 935-970 行 / 直後: contract_worktree_backup() {

```text
# スコープ内（skills-lock.json / .agents/skills/${SKILL_NAME}/）の変更をリバートする。
# npx 失敗・スコープ外検出・実行後 git status 取得失敗のすべての異常終端経路が共有する
# （どの異常経路でも生成済みのスコープ内変更を残置しない契約）。
# 2つのパスを1つの `git checkout --` に渡すとアトミックに扱われ、一方が「追跡対象なし」
# （初回具現化・untracked のみの書き込み時）で pathspec エラーになるともう一方
# （skills-lock.json）も復元されないため、必ず1コマンド1パスで分離する。git clean は
# ディレクトリが存在しない場合に非ゼロ終了するため、存在確認してから呼ぶ（set -e 下で
# 無条件に呼ぶと呼び出し元の案内メッセージより先に停止し得る）。.gitignore 対象の残置
# （Issue #413）は -fdx ではなく remove_new_ignored_in_scope（実行前インベントリとの
# 突き合わせ）で解消する（既存 ignored ファイルの巻き添え削除防止）。
# SCOPE_PATH_COMPROMISED=1（verify_scope_path_after_run が許可先経路の symlink 化・
# 非ディレクトリ化を検出、または実行後の配下 symlink 走査が検出）では、checkout・clean・ignored 削除のパス走査がリンク先（リポジトリ外を
# 含む）へ向かい得るため、skills-lock.json の復元のみ行い、許可先配下への削除系操作は
# 一切行わず案内に留める（fail-closed）。
# LOCK_FILE_COMPROMISED=1（skills-lock.json が npx 実行中に symlink へ置換）では、素の
# git checkout がリンク先へ書き込み得るため、先に rm で symlink 自体を除去（リンク先は
# 辿らない）してから checkout で regular file として書き戻す。symlink 以外の想定外実体
# （ディレクトリ等）は rm -f で除去できず checkout も安全に働かないため、一切触らず手動
# 復旧を案内する。
# SKILL_NAME はループの現在値を呼び出し時に参照する。
# 第1引数（既定 0）を 1 にすると git clean -fd / remove_new_ignored_in_scope を一切実行
# しない「非破壊モード」になる。preview_untracked の git ls-files 失敗時など未追跡集合を
# 安全に列挙できなかった状態で git clean -fd すると、checker / npx が作成した「唯一の
# コピーであり得る」未追跡ファイルをバックアップなしで削除してしまうため。checkout
# （tracked のみが対象）と restore_preexisting_ignored（実行前に確定済みの一覧を使うため
# 安全）はこのモードでも実行する。
#
# Issue #422: 未追跡集合の「列挙自体」（git ls-files --others 等）が失敗し、1 件も
# 退避できていない（＝何が未退避か分からない）モードに限り、checkout が上書きし得る
# worktree の現状を git 非依存の cp でまるごと保全してから tracked の checkout を
# 行えるようにするための下ごしらえ。壊れている git には頼らず、ファイルシステム操作
# （cp -p / cp -RP）のみで skills-lock.json と .agents/skills/${SKILL_NAME}/ を
# mktemp -d 先へ複製する。呼び出し元（revert_in_scope）は、この関数が成功した場合に
# 限り checkout を実行し、失敗した場合は checkout ごと丸ごとスキップする
# （fail-closed。cp が失敗した状態で checkout すると、退避されていない worktree
# 内容が無音に上書きされ得るため）。
```

### Step 4 原文 980-983 行 / contract_worktree_backup / 直後: echo "エラー: skills-lock.json がシンボリックリンクのため保全できません。" >&2

```text
      # symlink はリンク先（リポジトリ外を含む）を辿らないよう対象外にする
      # （SCOPE_PATH_COMPROMISED / LOCK_FILE_COMPROMISED と同じ fail-closed 判断。
      # 呼び出し元はこれらのフラグが 0 のときのみこの関数を呼ぶため通常到達しないが、
      # 二重の防御として保持する）。
```

### Step 4 原文 995-996 行 / contract_worktree_backup / 直後: if ! mkdir -p "${dir}/.agents/skills"; then

```text
      # -RP: シンボリックリンクを辿らずリンク自体を複製する（配下に symlink が
      # 混在していてもリンク先へは書き込み・読み取りしない）
```

### Step 4 原文 1008-1009 行 / contract_worktree_backup / 直後: if [[ -z "$(find "${dir}" -mindepth 1 -print -quit 2>/dev/null)" ]]; then

```text
  # 部分コピーが残っている場合はデータ保全を優先し、削除せず退避先を保全する。
  # 何もコピーされていない（空のまま）場合のみ退避先ディレクトリを掃除する。
```

### Step 4 原文 1020-1025 行 / revert_in_scope / 直後: REVERT_IN_SCOPE_SKIPPED=0

```text
  # 呼び出し元が「実際に checkout / clean が走ったか」を判定できるよう、この呼び出し内で
  # 保全のため checkout・clean・復元をスキップした場合のみ 1 を立てる（Issue #418 系）。post-npx の呼び出し
  # 元がこの値を見ずに「スコープ内の変更はリバートしました」と無条件表示すると、worktree に
  # 未退避の変更が残っているのに復元済みと誤認させる。個別の原因フラグの寄せ集めで表示分岐
  # すると SCOPE_PATH_COMPROMISED 経路のような変種を取りこぼすため、スキップの有無は
  # この単一フラグへ一元化する。呼び出しごとに 0 へ戻す。
```

### Step 4 原文 1028-1043 行 / revert_in_scope / 直後: if [[ "${CONTRACT_UNTRACKED_ENUM_FAILED:-0}" -eq 1 \

```text
    # restore_contract_scope が契約範囲内の未追跡ファイル退避に失敗し、fail-closed で
    # index のみ復元（worktree は意図的に未復元）へ降格した直後の呼び出し。ここで通常
    # どおり `git checkout -- <契約パス>` を実行すると、その index（すでに PRE_SYNC_TREE
    # へ戻されている）を worktree へ書き戻し、restore_contract_scope が守ろうとした未退避の
    # worktree 内容（checker / npx が作成した唯一のコピーであり得る）を無音に上書きして
    # しまう（Issue #418）。既存 ignored の復元だけは untracked backup の失敗と無関係
    # （別のバックアップ機構）のため、このブロックの外側で従来どおり実行する。
    #
    # Issue #422: ただし「未追跡集合の列挙自体」が失敗し 1 件も退避できていないモード
    # （個別 mv 失敗と異なり、何が未退避か分からないだけで worktree の現状自体は破損して
    # いない）に限り、checkout 前に git 非依存の cp で worktree をまるごと保全できれば、
    # tracked 分（skills-lock.json / .agents/skills 配下）の checkout は行ってよい。
    # これにより checker が無いリポジトリ（preview_untracked ケース7）と同じ「tracked は
    # リバートされる」挙動に揃える。妥協検出（SCOPE_PATH_COMPROMISED /
    # LOCK_FILE_COMPROMISED）がある場合は、checkout 先のパス自体の信頼性が崩れているため、
    # この救済経路には進まない。
```

### Step 4 原文 1048-1050 行 / revert_in_scope / 直後: git checkout -- skills-lock.json 2>/dev/null || true

```text
      # 1 コマンド 1 パスで分離する理由は他の checkout 呼び出しと同じ
      # （revert_in_scope 冒頭のコメント参照）。git clean は未追跡集合が依然
      # 不明なままのため、この経路でも実行しない。
```

### Step 4 原文 1065-1065 行 / revert_in_scope / 直後: REVERT_IN_SCOPE_SKIPPED=1

```text
        # skills-lock.json の復元をスキップしたため完全復元ではない
```

### Step 4 原文 1074-1075 行 / revert_in_scope / 直後: IGNORED_BACKUP_KEEP=1

```text
      # symlink 越しの走査を避けるため既存 ignored の復元も行わない。復元素材を
      # 失わないよう、バックアップ dir は削除せず保全して手動復旧に委ねる。
```

### Step 4 原文 1078-1079 行 / revert_in_scope / 直後: REVERT_IN_SCOPE_SKIPPED=1

```text
      # この経路は CONTRACT_UNTRACKED_BACKUP_FAILED が 0 のまま checkout・clean を
      # スキップして return するため、ここでも必ず立てる
```

### Step 4 原文 1086-1086 行 / revert_in_scope / 直後: REVERT_IN_SCOPE_SKIPPED=1

```text
      # git clean をスキップし未追跡が残り得るため完全復元ではない
```

### Step 4 原文 1093-1097 行 / revert_in_scope / 直後: if ! restore_preexisting_ignored; then

```text
  # 既存 ignored の変更・削除はここでバックアップから戻す（checkout / clean /
  # remove_new_ignored_in_scope はいずれも既存 ignored に触れないため、この復元が
  # 唯一の回復経路）。復元自体が失敗した場合はバックアップ dir を保全して案内し、
  # IGNORED_RESTORE_FAILED で呼び出し元へ伝える（手動復旧を要するため、npx 失敗
  # 経路でも skip（continue）せずループ全体を exit 1 で停止させる）。
```

### Step 4 原文 1101-1104 行 / revert_in_scope / 直後: REVERT_IN_SCOPE_SKIPPED=1

```text
    # 復元失敗もフラグ契約の「復元をスキップした（完全実行できなかった）経路」に含まれる。
    # ここで立てないと status 取得失敗の呼び出し元が、既存 ignored が未復元のまま「変更は
    # リバートしました」と表示してしまう（IGNORED_RESTORE_FAILED はループ停止の判定用で、
    # 表示分岐はこの単一フラグに一元化する）
```

### Step 4 原文 1110-1115 行 / 直後: verify_scope_path_after_run() {

```text
# npx 実行後の許可先経路の再検証（TOCTOU）。事前の lstat 検査は開始時点しか見ないため、
# 実行中に許可先（またはその親）が外向き symlink へ置換された・初回インストールで .agents
# 自体が symlink として作られたケースは、事後に全パス要素を再度 lstat しなければ検出
# できない（存在する要素はすべて実体のディレクトリであること。違反は fail-closed）。
# 既存許可先の置換は prune-under の署名不一致でも検出されるため、この関数は原因特定と、
# prune でシグネチャに現れない初回インストールの防御を担う。
```

### Step 4 原文 1131-1135 行 / 直後: verify_lock_file_after_run() {

```text
# npx 実行後の skills-lock.json の実体再検証（TOCTOU）。skills-lock.json は署名の prune と
# porcelain フィルタの双方からパスで除外されるため、npx が実行中に外向き symlink へ置換して
# リンク先へ書き込んでもどの検査にも現れない。実行後に lstat し、存在するのに regular file
# でなければ fail-closed で拒否する（事前検証時の不存在→生成のケースも regular file で
# あることを要求する。実行後の不存在は改変ではなく npx の書き込み不発のため不問とする）。
```
