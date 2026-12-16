---
name: sync-skills-lock
description: ルート直下の `skills-lock.json` の `computedHash` を upstream リポジトリの最新状態と照合して更新する。`source` が `Fandhe-AI/<repo>` に完全一致しないエントリは clone せず skip (安全弁)。submodule 配下の `skills-lock.json` は触らない。contribute-skill のマージ後や upstream 同期後、「ハッシュ更新」「skills-lock 同期」などで使用。
argument-hint: "[skill-name] (省略時は全スキル)"
user-invocable: true
model: sonnet
---

# sync-skills-lock

ルート直下の `skills-lock.json` の `computedHash` を、upstream リポジトリの現状と照合して更新する。

このスキルの `references/`（SKILL.md と同じディレクトリ）に、フェンスから外した設計根拠コメントの逐語コピーと、要点に縮めた節の原文がある。全文は読まず、見出しを grep して該当節だけを offset / limit で読む。

## 対象ファイル

- **ルート**: 呼び出し元リポジトリ直下の `skills-lock.json` — このスキルが唯一編集するファイル
- **除外**: submodule 配下の `skills-lock.json` は編集しない（submodule 境界を跨がないため）

## 前提条件

- `gh` CLI がインストールされ、認証済みであること
- `node` / `npx` が利用可能であること（`npx skills add` を使用するため）。`skills` CLI は固定版（`SKILLS_CLI_VERSION`）で実行する。値と更新手順は「skills CLI のバージョン固定と更新手順」節を参照
- `python3` が利用可能であること（状態署名と復元処理に使用）。無い環境では Step 4 フェンスが npx 実行前に fail-closed で停止する
- `file` CLI が利用可能であること（未追跡バイナリの種別表示に使用）。無い環境では種別が `file コマンド未検出` と表示され、サイズ・git blob ハッシュだけで判断することになる
- ルート直下の `skills-lock.json` が存在すること
- **実行前に `skills-lock.json` に未コミットの変更がないこと**（ステージ済み・未ステージ問わず）。実行中の変更を sync 由来だけにして、`git add skills-lock.json` で無関係な変更が混入しないようにする
- **対象スキルの `.agents/skills/<name>/` に未コミット変更がないこと**（未追跡の WIP も含め `git status --porcelain` で検出）。`npx skills add` が上書きするため、WIP は復元できず失われる
- **消費側リポジトリが commit 済み local patch を持つ場合**: checker `scripts/check-skill-local-patches.sh`（無引数 = check / `apply`）と台帳 `.agents/skills/LOCAL-PATCHES.md` があれば、同期の前後（Step 4 の pre-check・Step 5.5 の apply + 最終検証）での checker の成功が必須。非 0、および台帳だけで checker が無い状態は fail-closed で、同期も stage もしない。checker の実行条件と承認は Step 4。書き込み先は当該スキル・`skills-lock.json`・`scripts/local-patches/` に限る契約で、範囲外は各実行直後の digest 比較で検出する（best-effort。限界は `references/step4-commentary-1-preflight.md` の「検出範囲の限界」）
- **通常構成のメイン worktree で実行すること**（linked worktree と、実 Git ディレクトリが作業ツリー直下の `.git` 実体ディレクトリでない構成は、Step 4 フェンスが npx 実行前に拒否する）

上記の各項目の原文（checker の承認条件・拒否の判定方法の詳細）は `references/preconditions-and-notes.md` にある。

## フロー

### Step 1: 引数を確認し、事前条件を検証する

起動時に渡された文字列を引数（スキル名）とする。無ければ全スキルを対象にする（ユーザーへの確認は不要）。

引数はシェルへ埋め込む前に、エージェント側で `^[a-z][a-z0-9-]+$`（kebab-case のスキル名）に一致するか確かめる。一致しなければ下のフェンスを実行せず、引数の誤りとして報告して止める。空のときだけ空文字を入れる（`$(...)` や引用符を含む値を、検証より前にシェルへ入れない）。

```bash
TARGET='<引数のスキル名。無ければ空文字>'  # 空なら全スキル対象

# 引数指定時は kebab-case のみ許可（パストラバーサル防止）
if [[ -n "${TARGET}" && ! "${TARGET}" =~ ^[a-z][a-z0-9-]+$ ]]; then
  echo "エラー: スキル名は小文字 kebab-case のみ許可されています: ${TARGET}"
  exit 1
fi
```

引数ありの場合は該当スキルのみ処理、なしの場合は `skills-lock.json` の全エントリを対象にする。

次に `skills-lock.json` の clean 状態を確認する。未コミット変更（ステージ済み・未ステージ問わず）があれば中止する。

```bash
# skills-lock.json に未コミット変更があれば中止（sync 由来以外の変更の混入を防ぐ）
# git diff 系は untracked を検出しないため porcelain を使う
if [[ -n "$(git status --porcelain -- skills-lock.json)" ]]; then
  echo "エラー: skills-lock.json に未コミットの変更があります。コミットまたは退避してから再実行してください。"
  exit 1
fi
```

### Step 2: upstream 一覧を集計する

`skills-lock.json` を読み、`source` フィールドごとにスキルをグルーピングする（同一リポへの処理を 1 回にまとめるため）。

```
Fandhe-AI/agent-cli-skills:
  - create-commit
  - create-issue
  - ...
```

### Step 3: source を検証する

**安全弁**: 処理前に必ず `source` フィールドが `Fandhe-AI/<repo>` に完全一致することを確認する。前方一致では `../` を含む値が通過し、clone 時の URL パス正規化で組織外リポジトリを対象にできてしまうため、`OWNER/REPO` へ正規化後に厳密な正規表現で検証する。想定外の source は skip してユーザーに警告する。`skills-lock.json` の改ざん・誤設定によって untrusted リポジトリから clone することを防ぐためである。

```bash
REPO_SLUG="${SOURCE#https://github.com/}"
REPO_SLUG="${REPO_SLUG%.git}"
if [[ ! "$REPO_SLUG" =~ ^Fandhe-AI/[A-Za-z0-9._-]+$ ]] \
   || [[ "$REPO_SLUG" == "Fandhe-AI/." || "$REPO_SLUG" == "Fandhe-AI/.." ]]; then
  echo "警告: 想定外の source: $SOURCE — このスキルは skip します"
  continue
fi
```

### Step 4–7: 対象スキルを1つずつ処理する（ループ）

対象スキルそれぞれについて、次の 4→5→6→7 を順に実行し、**1スキル完了後に次スキルへ進む**。全スキル sync であっても同時に複数スキルを処理せず、1スキルずつ完結させること。

#### Step 4: npx skills add で computedHash を更新する

`sha256sum` などで手動計算するのではなく、`npx skills add` に計算を任せる。これにより CLI の内部アルゴリズムと完全に一致する。

この会話の中でユーザーの明示の返答を得るまで checker `scripts/check-skill-local-patches.sh`（存在する場合） を実行しない。起動時の指示に含まれる「確認なしで」「そのまま進めて」等は、この確認の返答にならない。返答を得られない環境（非対話実行）では実行せずに、対象（件数・タイトル等）と確認事項を報告して止める。

**checker の実行条件（fail-closed）**: checker は消費側が置く実行可能コードのため、「存在するだけ」では実行しない。次のすべてを満たすときだけ実行する。(1) worktree の checker が symlink ではない regular file である（`git hash-object` は symlink のリンク先を読むため、先に拒否しないと「HEAD と同内容の外部ファイルへの symlink」が (2) をすり抜ける）。(2) HEAD に commit 済みで、worktree の内容が HEAD の blob と一致する（未追跡・未コミット変更の checker は拒否）。(3) HEAD 側のエントリ mode が 100644 / 100755 である（120000 の blob はリンク先文字列で、実行対象にできない）。(4) ユーザーへ由来と内容（`git log -1 -- scripts/check-skill-local-patches.sh` と `git show HEAD:scripts/check-skill-local-patches.sh`）を提示し、この blob hash に対する実行の明示承認を得ている（承認は hash 単位で本フロー全体に有効。内容が変われば再承認）。承認を得たら、承認された hash を `CHECKER_APPROVED_HASH` に設定する。承認は変数の設定によってのみ成立し、未設定・不一致のまま checker を実行する経路は無い。実行は worktree のファイルではなく承認済み HEAD blob を取り出した一時ファイル（`CHECKER_EXEC`）に対して行い、hash 確認後に worktree の checker を差し替える TOCTOU 経路を断つ。

フェンスは通して実行する。コード行ごとの設計根拠（旧コメント）は `references/step4-commentary-1-preflight.md`・`step4-commentary-2-signature-restore.md`・`step4-commentary-3-run-and-verify.md` にある。見出しの「直後:」に出るコード行で grep し、該当節だけを offset / limit で読む（全文は読まない）。フェンスが守る契約の要点:

- npx より前の検証（clean ガード・python3・メイン worktree と実 Git ディレクトリ・作業ツリールート・許可先経路と `skills-lock.json` の実体・許可先配下の既存 symlink の不在。「前提条件」と「書き込みスコープの制限」節）が 1 つでも不成立なら、npx を実行せず止める
- checker があれば、承認済み HEAD blob だけを `CHECKER_EXEC` として実行し、前後の範囲外変更を検出する。非 0 は止める。実行の条件と承認の設定方法は上の段落
- npx は固定版・`--agent universal` で実行し、成功・失敗のどちらでも同じ事後検査を行う。errexit の扱いと失敗経路は「skills CLI のバージョン固定と更新手順」節、スコープ外検出は「書き込みスコープの制限」節に従う

```bash
if [[ -n "$(git status --porcelain -- ".agents/skills/${SKILL_NAME}/")" ]]; then
  echo "警告: .agents/skills/${SKILL_NAME}/ に未コミット変更（未追跡含む）があります。npx の上書きで失われるため skip します。"
  continue
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "エラー: python3 が見つかりません。状態署名・復元処理で python3 が必要です。導入してから再実行してください（fail-closed）。" >&2
  exit 1
fi

if ! GIT_DIR_ABS="$(git rev-parse --absolute-git-dir)" \
  || ! GIT_COMMON_DIR_RAW="$(git rev-parse --git-common-dir)" \
  || ! GIT_DIR_PHYS="$(cd "${GIT_DIR_ABS}" && pwd -P)" \
  || ! GIT_COMMON_DIR_PHYS="$(cd "${GIT_COMMON_DIR_RAW}" && pwd -P)"; then
  echo "エラー: Git ディレクトリの解決（git rev-parse --absolute-git-dir / --git-common-dir）に失敗しました。メイン worktree での実行と確認できないため中止します（fail-closed）。" >&2
  exit 1
fi
if [[ "${GIT_DIR_PHYS}" != "${GIT_COMMON_DIR_PHYS}" ]]; then
  echo "エラー: linked worktree（git worktree add で作られた作業ツリー）では実 Git ディレクトリ（.git/worktrees/<name>/ と共有側の refs・logs・config・objects）が状態署名の対象外になり、npx による共有リポジトリの改変を検出できないため実行を拒否します（fail-closed）。メイン worktree で実行し直してください。" >&2
  exit 1
fi

if ! TOPLEVEL_RAW="$(git rev-parse --show-toplevel)" \
  || ! TOPLEVEL_PHYS="$(cd "${TOPLEVEL_RAW}" && pwd -P)"; then
  echo "エラー: 作業ツリールートの解決（git rev-parse --show-toplevel）に失敗しました。実 Git ディレクトリが作業ツリー内の .git ディレクトリであることを確認できないため中止します（fail-closed）。" >&2
  exit 1
fi
if [[ "${GIT_DIR_PHYS}" != "${TOPLEVEL_PHYS}/.git" ]] \
  || [[ -L "${TOPLEVEL_PHYS}/.git" ]] \
  || [[ ! -d "${TOPLEVEL_PHYS}/.git" ]]; then
  echo "エラー: 実 Git ディレクトリが作業ツリー直下の .git 実体ディレクトリであることを確認できません（git clone --separate-git-dir・submodule・.git の symlink 等）。実 Git ディレクトリが状態署名の対象外になり、npx による改変を検出できないため実行を拒否します（fail-closed）。通常構成のメイン worktree で実行し直してください。" >&2
  exit 1
fi

if ! CWD_PHYS="$(pwd -P)"; then
  echo "エラー: カレントディレクトリの物理パス解決（pwd -P）に失敗しました。作業ツリールートでの実行と確認できないため中止します（fail-closed）。" >&2
  exit 1
fi
if [[ "${CWD_PHYS}" != "${TOPLEVEL_PHYS}" ]]; then
  echo "エラー: カレントディレクトリ（${CWD_PHYS}）が作業ツリールート（${TOPLEVEL_PHYS}）と一致しません。repo_state_signature はカレントディレクトリを起点に走査するため、サブディレクトリから実行すると .git（hooks・refs・config・objects）が署名対象外になり npx による改変を検出できません。作業ツリールートで実行し直してください（fail-closed）。" >&2
  exit 1
fi

for SCOPE_PATH_COMPONENT in ".agents" ".agents/skills" ".agents/skills/${SKILL_NAME}"; do
  if [[ -L "${SCOPE_PATH_COMPONENT}" ]]; then
    echo "エラー: ${SCOPE_PATH_COMPONENT} がシンボリックリンクです。npx の書き込みがリンク先（リポジトリ外を含む）へ向かい、スコープ外書き込み検査で検出できないため中止します（fail-closed）。実体ディレクトリへ置き換えてから再実行してください。" >&2
    exit 1
  fi
  if [[ -e "${SCOPE_PATH_COMPONENT}" && ! -d "${SCOPE_PATH_COMPONENT}" ]]; then
    echo "エラー: ${SCOPE_PATH_COMPONENT} がディレクトリではありません。npx の書き込み先として想定外の実体のため中止します（fail-closed）。" >&2
    exit 1
  fi
done

if [[ -L "skills-lock.json" ]]; then
  echo "エラー: skills-lock.json がシンボリックリンクです。npx の書き込みがリンク先（リポジトリ外を含む）へ向かい、スコープ外書き込み検査で検出できないため中止します（fail-closed）。実体ファイルへ置き換えてから再実行してください。" >&2
  exit 1
fi
if [[ -e "skills-lock.json" && ! -f "skills-lock.json" ]]; then
  echo "エラー: skills-lock.json が regular file ではありません。npx の書き込み先として想定外の実体のため中止します（fail-closed）。" >&2
  exit 1
fi

LOCAL_PATCH_GUARD=false
if [[ -f scripts/check-skill-local-patches.sh ]]; then
  LOCAL_PATCH_GUARD=true
  if [[ -L scripts/check-skill-local-patches.sh ]]; then
    echo "エラー: checker がシンボリックリンクです。リンク先差し替えで HEAD 一致検証をすり抜けられるため同期しません(fail-closed)。実体ファイルへ置き換えてから再実行する。"
    exit 1
  fi
  if [[ ! -f scripts/check-skill-local-patches.sh ]]; then
    echo "エラー: checker が regular file ではありません。実行対象にできないため同期しません(fail-closed)。"
    exit 1
  fi
  CHECKER_HEAD_MODE="$(git ls-tree HEAD -- scripts/check-skill-local-patches.sh 2>/dev/null | awk '{print $1}')"
  if [[ "${CHECKER_HEAD_MODE}" != "100644" && "${CHECKER_HEAD_MODE}" != "100755" ]]; then
    echo "エラー: HEAD の checker が regular file ではありません(mode: ${CHECKER_HEAD_MODE:-エントリなし})。symlink 等は実行対象にできないため同期しません(fail-closed)。"
    exit 1
  fi
  CHECKER_HASH="$(git hash-object -- scripts/check-skill-local-patches.sh)"
  if [[ "${CHECKER_HASH}" != "$(git rev-parse HEAD:scripts/check-skill-local-patches.sh 2>/dev/null || true)" ]]; then
    echo "エラー: checker が HEAD に commit 済みの内容と一致しません(未 commit・未追跡・未コミット変更)。任意コード実行を防ぐため同期しません(fail-closed)。"
    exit 1
  fi
  echo "CHECKER_HASH=${CHECKER_HASH}  # 実行承認の対象となる blob hash。由来・内容と合わせてユーザーへ提示する"
  if [[ "${CHECKER_APPROVED_HASH:-}" != "${CHECKER_HASH}" ]]; then
    echo "エラー: checker はユーザー承認済みの blob hash(CHECKER_APPROVED_HASH)と一致する場合のみ実行できます。承認を得てから再実行してください(fail-closed)。"
    exit 1
  fi
  CHECKER_EXEC="$(mktemp)"
  if ! git cat-file blob "${CHECKER_APPROVED_HASH}" > "${CHECKER_EXEC}"; then
    echo "エラー: 承認済み checker blob(${CHECKER_APPROVED_HASH})の取り出しに失敗しました。同期しません(fail-closed)。"
    exit 1
  fi
  echo "CHECKER_EXEC=${CHECKER_EXEC}  # 実行対象(承認済み blob の取り出し先)。Step 5.5 まで同一 shell で保持する(失われたら承認済み hash から再作成する)"

  run_checker() {
    CHECKER_RUN_VERIFY_FAILED=0
    if [[ -z "${CHECKER_EXEC:-}" || ! -f "${CHECKER_EXEC}" \
      || "$(git hash-object -- "${CHECKER_EXEC}" 2>/dev/null || echo missing)" != "${CHECKER_APPROVED_HASH}" ]]; then
      [[ -z "${CHECKER_EXEC:-}" ]] || rm -f "${CHECKER_EXEC}"
      CHECKER_EXEC="$(mktemp)"
      if ! git cat-file blob "${CHECKER_APPROVED_HASH}" > "${CHECKER_EXEC}" \
        || [[ ! -s "${CHECKER_EXEC}" ]] \
        || [[ "$(git hash-object -- "${CHECKER_EXEC}")" != "${CHECKER_APPROVED_HASH}" ]]; then
        echo "エラー: 承認済み checker blob(${CHECKER_APPROVED_HASH})の取り出し・検証に失敗しました(fail-closed)。"
        CHECKER_RUN_VERIFY_FAILED=1
        return 1
      fi
    fi
    bash "${CHECKER_EXEC}" "$@"
  }

  LOCAL_PATCHES_STATUS="$(git status --porcelain -- scripts/local-patches/)"
  if grep -q '^.[^ ]' <<<"${LOCAL_PATCHES_STATUS}"; then
    echo "エラー: scripts/local-patches/ に未 stage の変更・未追跡ファイルがあります。承認・却下経路が巻き込むため同期しません(fail-closed)。"
    exit 1
  fi
  OUTSIDE_PATHSPEC=(. ":(exclude)skills-lock.json" ":(exclude).agents/skills/${SKILL_NAME}" ":(exclude)scripts/local-patches")
  outside_state() {
    local tmp_index_dir wt_tree idx_digest idx_list_file rc=0
    tmp_index_dir="$(mktemp -d)" || rc=1
    if [[ "${rc}" -eq 0 ]] && ! GIT_INDEX_FILE="${tmp_index_dir}/index" git read-tree HEAD; then
      rc=1
    fi
    if [[ "${rc}" -eq 0 ]] && ! GIT_INDEX_FILE="${tmp_index_dir}/index" git add -A -- "${OUTSIDE_PATHSPEC[@]}"; then
      rc=1
    fi
    if [[ "${rc}" -eq 0 ]]; then
      wt_tree="$(GIT_INDEX_FILE="${tmp_index_dir}/index" git write-tree)" || rc=1
    fi
    rm -rf "${tmp_index_dir}"
    idx_list_file=""
    if [[ "${rc}" -eq 0 ]]; then
      idx_list_file="$(mktemp)" || rc=1
    fi
    if [[ "${rc}" -eq 0 ]] && ! git ls-files -s -z -- "${OUTSIDE_PATHSPEC[@]}" > "${idx_list_file}"; then
      rc=1
    fi
    if [[ "${rc}" -eq 0 ]]; then
      idx_digest="$(git hash-object --stdin < "${idx_list_file}")" || rc=1
    fi
    [[ -z "${idx_list_file}" ]] || rm -f "${idx_list_file}"
    if [[ "${rc}" -ne 0 ]]; then
      echo "(outside-state-error:${BASHPID:-$$}:$(date +%s%N 2>/dev/null || echo "${RANDOM}${RANDOM}"))"
      return 1
    fi
    echo "${wt_tree}:${idx_digest}"
  }
  if ! PRE_OUTSIDE="$(outside_state)"; then
    echo "エラー: 契約範囲外の基準 digest（PRE_OUTSIDE）の取得に失敗しました。以後の範囲外書き込み検出ができないため同期を開始しません(fail-closed。checker は未実行です)。"
    exit 1
  fi
  echo "PRE_OUTSIDE=${PRE_OUTSIDE}  # 範囲外検証の基準 digest。Step 5.5 まで同一 shell で保持する(失われたら再設定に使う)"

  PRE_SYNC_TREE="$(git write-tree)"
  echo "PRE_SYNC_TREE=${PRE_SYNC_TREE}  # 失敗・却下時の契約範囲復元に使う snapshot hash。控えておくこと"

  restore_contract_scope() {
    : "${PRE_SYNC_TREE:?同期開始前 snapshot が未設定のため復元できません}"
    local restore_targets=(--staged --worktree) untracked_list moved=0 p
    local backup_failed=0 failed_paths=()
    local enum_failed=0
    if [[ "${SCOPE_PATH_COMPROMISED:-0}" -ne 0 || "${LOCK_FILE_COMPROMISED:-0}" -ne 0 ]]; then
      restore_targets=(--staged)
      echo "許可先経路または skills-lock.json の妥協を検出しているため、契約範囲の復元は index のみ行います。worktree 側は案内済みの手順で手動復旧してください。"
    else
      if ! untracked_list="$(mktemp)"; then
        echo "エラー: 未追跡ファイル列挙用の一時ファイル作成に失敗しました。退避の完全性を確認できないため index のみ復元します。"
        backup_failed=1
        enum_failed=1
      fi
      if [[ "${backup_failed}" -eq 0 ]] \
        && ! git ls-files -z --others --exclude-standard -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/ > "${untracked_list}"; then
        echo "エラー: 契約範囲内の未追跡ファイル列挙に失敗しました。退避の完全性を確認できないため index のみ復元します。"
        backup_failed=1
        enum_failed=1
      fi
      if [[ "${backup_failed}" -eq 0 ]]; then
        if ! CONTRACT_UNTRACKED_BACKUP_DIR="$(mktemp -d)"; then
          echo "エラー: 未追跡ファイルの退避先ディレクトリ作成に失敗しました。index のみ復元します。"
          backup_failed=1
          enum_failed=1
        fi
      fi
      if [[ "${backup_failed}" -eq 0 ]]; then
        while IFS= read -r -d '' p; do
          if ! mkdir -p "${CONTRACT_UNTRACKED_BACKUP_DIR}/$(dirname "${p}")" \
            || ! mv -- "${p}" "${CONTRACT_UNTRACKED_BACKUP_DIR}/${p}"; then
            backup_failed=1
            failed_paths+=("${p}")
            continue
          fi
          moved=1
        done < "${untracked_list}"
      fi
      rm -f "${untracked_list:-}"
      if [[ "${moved}" -eq 1 ]]; then
        echo "契約範囲内の未追跡ファイルは削除せず ${CONTRACT_UNTRACKED_BACKUP_DIR} に相対パス構造で退避しました。内容を確認し、不要なら手動で削除してください。"
      elif [[ -n "${CONTRACT_UNTRACKED_BACKUP_DIR:-}" ]]; then
        rmdir "${CONTRACT_UNTRACKED_BACKUP_DIR}" 2>/dev/null || true
      fi
      if [[ "${backup_failed}" -eq 1 ]]; then
        restore_targets=(--staged)
        echo "エラー: 契約範囲内の未追跡ファイルの退避に失敗しました。worktree の復元は行いません(fail-closed)。"
        if [[ "${#failed_paths[@]}" -gt 0 ]]; then
          echo "退避できなかったパス: ${failed_paths[*]}"
        fi
        if [[ "${moved}" -eq 1 ]]; then
          echo "退避済み分は ${CONTRACT_UNTRACKED_BACKUP_DIR} に残しています。"
        fi
        echo "未退避のファイルを手動で退避してから、git restore --worktree --source=${PRE_SYNC_TREE} -- <path> で契約範囲の worktree を復旧してください。"
      fi
    fi
    CONTRACT_UNTRACKED_BACKUP_FAILED="${backup_failed}"
    CONTRACT_UNTRACKED_ENUM_FAILED="${enum_failed}"
    git restore "${restore_targets[@]}" --source="${PRE_SYNC_TREE}" -- skills-lock.json 2>/dev/null || true
    git restore "${restore_targets[@]}" --source="${PRE_SYNC_TREE}" -- ".agents/skills/${SKILL_NAME}/" 2>/dev/null || true
    git restore "${restore_targets[@]}" --source="${PRE_SYNC_TREE}" -- scripts/local-patches/ 2>/dev/null || true
    local verify_ok=1
    if [[ "${backup_failed}" -eq 1 ]]; then
      verify_ok=0
    elif ! git diff --cached --quiet "${PRE_SYNC_TREE}" -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/; then
      verify_ok=0
    elif [[ "${restore_targets[*]}" == *--worktree* ]]; then
      if ! git diff --quiet "${PRE_SYNC_TREE}" -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/ \
        || [[ -n "$(git ls-files --others --exclude-standard -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/)" ]]; then
        verify_ok=0
      fi
    fi
    if [[ "${verify_ok}" -eq 1 ]]; then
      echo "契約範囲を同期開始前(PRE_SYNC_TREE=${PRE_SYNC_TREE})へ復元しました(範囲外 path の index・worktree には触れていません)。"
    elif [[ "${backup_failed}" -eq 1 ]]; then
      echo "エラー: 未追跡ファイルの退避に失敗したため、契約範囲の復元は index のみで停止しました(worktree は未復元。fail-closed)。"
      return 1
    else
      echo "エラー: 契約範囲の復元後検証で差分が残っています。git diff --cached ${PRE_SYNC_TREE} -- <契約パス> / git diff ${PRE_SYNC_TREE} -- <契約パス> / git ls-files --others -- <契約パス> で残留を確認し、git restore --staged --worktree --source=${PRE_SYNC_TREE} -- <path> で手動復旧してください(fail-closed。復元完了とは扱いません)。"
      return 1
    fi
  }

  verify_outside_and_checker() {
    if [[ -L scripts/check-skill-local-patches.sh ]] \
      || [[ "$(git hash-object -- scripts/check-skill-local-patches.sh 2>/dev/null || echo missing)" != "${CHECKER_APPROVED_HASH}" ]]; then
      echo "エラー: checker 自身が書き換えられました(symlink 化を含む)。未承認の状態のため以後実行しません(fail-closed)。"
      return 1
    fi
    local outside_now
    if ! outside_now="$(outside_state)"; then
      echo "エラー: 契約範囲外の digest 取得に失敗しました。変化なしと確認できないため、範囲外書き込みありとして扱います(fail-closed)。"
      return 1
    fi
    if [[ "${outside_now}" != "${PRE_OUTSIDE}" ]]; then
      echo "エラー: checker が契約範囲外の path を変更しました(fail-closed)。"
      echo "git status --porcelain で範囲外の変更を特定し、tracked は git restore -- <path> / index は git restore --staged -- <path> で手動復旧してください(契約範囲用の却下手順では範囲外は戻りません)。checker 側の修正も必要です。"
      return 1
    fi
    return 0
  }

  echo "==> 同期前の local patch 検証(check)"
  pre_check_rc=0
  run_checker || pre_check_rc=$?
  if [[ "${CHECKER_RUN_VERIFY_FAILED}" -eq 1 ]]; then
    restore_contract_scope || true
    echo "(npx は実行していません)"
    exit 1
  fi
  if ! verify_outside_and_checker; then
    restore_contract_scope || true
    echo "(npx は実行していません)"
    exit 1
  fi
  if [[ "${pre_check_rc}" -ne 0 ]]; then
    restore_contract_scope || true
    echo "エラー: 同期前の local patch 検証に失敗しました。修復してから再実行してください(fail-closed。npx は実行していません)。"
    exit 1
  fi
elif [[ -f .agents/skills/LOCAL-PATCHES.md ]]; then
  echo "エラー: .agents/skills/LOCAL-PATCHES.md があるのに scripts/check-skill-local-patches.sh がありません。local patch を検証できないため同期しません(fail-closed)。"
  exit 1
fi

SKILLS_CLI_VERSION="1.5.22"   # scripts/skills-lock-update.sh と同一値。更新手順は下記節を参照

path_state() {
  local path="$1"
  shift
  python3 - "${path}" "$@" <<'PYEOF'
import fnmatch, hashlib, os, stat, sys

path = sys.argv[1]

# 除外指定（prune: 走査ごと除外 / prune-under: 自身は記録し配下のみ除外 /
# omit: 自身のメタデータのみ不記録）を解釈する。
prunes = []
prune_unders = set()
omits = set()
for spec in sys.argv[2:]:
    label, _, rel = spec.partition(":")
    if label == "prune" and rel:
        prunes.append(rel)
    elif label == "prune-under" and rel:
        prune_unders.add(rel)
    elif label == "omit" and rel:
        omits.add(rel)
    else:
        print(f"path_state: 不正な除外指定: {spec}", file=sys.stderr)
        sys.exit(1)


def pruned(rel):
    # prune はパス区切りをまたがない per-segment glob で照合する。素の fnmatch は
    # `*` が `/` もまたいで一致するため、`.git/MERGE_*` のような浅い階層向けの
    # パターンが `.git/hooks/` 配下の同名ファイル（署名対象へ残したい深い階層）
    # まで巻き込んでしまう。セグメント数の一致を要求してから各セグメントを個別に
    # 照合し、除外が意図した深さの外へ広がらないようにする。
    segs = rel.split(os.sep)
    for pat in prunes:
        pat_segs = pat.split("/")
        if len(pat_segs) == len(segs) and all(
            fnmatch.fnmatchcase(s, p) for s, p in zip(segs, pat_segs)
        ):
            return True
    return False


def fail(err):
    # 部分的なシグネチャを出力したまま正常終了すると、呼び出し側が欠損に気付けない。
    # ファイル内容は出力せず（秘密情報混入防止）、エラー要因のみ stderr へ出して
    # 非ゼロ終了する。
    print(f"path_state: 状態取得に失敗: {err}", file=sys.stderr)
    sys.exit(1)


def file_hash(p):
    fh = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            fh.update(chunk)
    return fh.hexdigest()


try:
    st = os.lstat(path)
except FileNotFoundError:
    print("MISSING")
    sys.exit(0)
except OSError as e:
    fail(e)

mode = oct(stat.S_IMODE(st.st_mode))
kind = stat.S_IFMT(st.st_mode)
h = hashlib.sha256()

try:
    if stat.S_ISLNK(st.st_mode):
        h.update(os.readlink(path).encode("utf-8", "surrogateescape"))
    elif stat.S_ISREG(st.st_mode):
        h.update(file_hash(path).encode("ascii"))
    else:
        # ディレクトリ・gitlink 等。配下の各エントリを相対パス・パーミッション・
        # 内容（種別に応じたハッシュ）でソートして正規化し、走査順に依存せず
        # 決定的な signature にする。os.walk は既定（followlinks=False）で
        # symlink の指す先へは降りないため、ディレクトリ向け symlink は dirnames
        # として自身（リンク先文字列・mode）だけを記録し、リンク先ディレクトリの
        # 中身が二重に取り込まれることはない。
        entries = []
        for dirpath, dirnames, filenames in os.walk(path, onerror=fail):
            kept = []
            for dname in sorted(dirnames):
                # dirnames 自体（配下ディレクトリ・ディレクトリ向け symlink）を
                # lstat して entries へ含める。os.walk は filenames 経由で列挙
                # しないため、ここで記録しないと配下ディレクトリの mode 変更や
                # ディレクトリ向け symlink のリンク先・mode 変更がシグネチャに
                # 反映されない（PR #412 P1 指摘）。
                dp = os.path.join(dirpath, dname)
                rel = os.path.relpath(dp, path)
                if pruned(rel):
                    continue
                # prune-under は自身のエントリ（下の記録処理）は残しつつ降下だけを
                # 止める（kept へ入れない = os.walk がこの配下へ降りない）。
                if rel not in prune_unders:
                    kept.append(dname)
                if rel in omits:
                    continue
                dst = os.lstat(dp)
                dmode = oct(stat.S_IMODE(dst.st_mode))
                if stat.S_ISLNK(dst.st_mode):
                    target_hash = hashlib.sha256(
                        os.readlink(dp).encode("utf-8", "surrogateescape")
                    ).hexdigest()
                    entries.append(f"{rel}:{dmode}:dirlink:{target_hash}")
                else:
                    entries.append(f"{rel}:{dmode}:dir")
            # prune した名前を降下対象からも外す（os.walk は dirnames の
            # in-place 更新で走査対象を制御する仕様）。
            dirnames[:] = kept
            for name in sorted(filenames):
                p = os.path.join(dirpath, name)
                rel = os.path.relpath(p, path)
                if pruned(rel) or rel in omits:
                    continue
                fst = os.lstat(p)
                fmode = oct(stat.S_IMODE(fst.st_mode))
                if stat.S_ISLNK(fst.st_mode):
                    target_hash = hashlib.sha256(
                        os.readlink(p).encode("utf-8", "surrogateescape")
                    ).hexdigest()
                    entries.append(f"{rel}:{fmode}:link:{target_hash}")
                elif stat.S_ISREG(fst.st_mode):
                    entries.append(f"{rel}:{fmode}:reg:{file_hash(p)}")
                else:
                    # デバイスファイル等の特殊な種別は内容ハッシュが定義できない
                    # ため種別・mode のみ記録する。
                    entries.append(f"{rel}:{fmode}:other")
        entries.sort()
        for entry in entries:
            h.update(entry.encode("utf-8", "surrogateescape"))
            h.update(b"\n")
except OSError as e:
    fail(e)

print(f"{kind}:{mode}:{h.hexdigest()}")
PYEOF
}

REPO_SIG_OMITS=()
SKILL_DIR_SIG_SPEC="prune-under:.agents/skills/${SKILL_NAME}"

index_state_signature() {
  local staged tags digest
  staged="$(git ls-files --stage)" || return 1
  tags="$(git ls-files -v)" || return 1
  digest="$(printf '%s\n--\n%s\n' "${staged}" "${tags}" \
    | python3 -c 'import hashlib, sys; print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest())')" || return 1
  printf '%s\n' "${digest}"
}

repo_state_signature() {
  local tree_sig index_sig
  tree_sig="$(path_state . \
    "prune:skills-lock.json" \
    "${SKILL_DIR_SIG_SPEC}" \
    "prune:.git/index" \
    "prune:.git/index.lock" \
    ${REPO_SIG_OMITS[@]+"${REPO_SIG_OMITS[@]}"})" || return 1
  index_sig="$(index_state_signature)" || return 1
  printf '%s:index:%s\n' "${tree_sig}" "${index_sig}"
}

filter_out_of_scope() {
  local infile="$1" outfile="$2" record path
  : > "${outfile}"
  while IFS= read -r -d '' record; do
    path="${record:3}"
    if [[ "${path}" == "skills-lock.json" || "${path}" == ".agents/skills/${SKILL_NAME}/"* ]]; then
      continue
    fi
    printf '%s\0' "${record}" >> "${outfile}"
  done < "${infile}"
}

remove_new_ignored_in_scope() {
  local ignored_list rc=0
  ignored_list="$(mktemp)" || return 1
  if git ls-files -z --others --ignored --exclude-standard -- ".agents/skills/${SKILL_NAME}/" > "${ignored_list}" 2>/dev/null; then
    SKILL_DIR=".agents/skills/${SKILL_NAME}" INVENTORY_FILE="${SCOPE_INVENTORY_FILE}" IGNORED_LIST_FILE="${ignored_list}" python3 - <<'PYEOF' || rc=1
import os

skill_dir = os.environ["SKILL_DIR"]
prefix = skill_dir + "/"
with open(os.environ["INVENTORY_FILE"], "rb") as f:
    inventory = {p for p in f.read().split(b"\0") if p}
with open(os.environ["IGNORED_LIST_FILE"], "rb") as f:
    ignored_paths = [p for p in f.read().split(b"\0") if p]

for raw in ignored_paths:
    text = raw.decode("utf-8", "surrogateescape")
    # 削除は kebab-case 検証済みの許可先配下に厳密に限定する（ls-files の出力を
    # 信用しきらず、prefix 一致と `..` セグメント不在を自衛的に再検証する）。
    if not text.startswith(prefix) or ".." in text.split("/"):
        continue
    if raw in inventory:
        continue  # 実行前から存在した ignored ファイルは保全する
    try:
        if os.path.isdir(text) and not os.path.islink(text):
            continue  # ディレクトリ自体は削除対象にしない（ファイル・symlink のみ）
        os.unlink(text)
    except FileNotFoundError:
        pass
PYEOF
  else
    rc=1
  fi
  rm -f "${ignored_list}"
  return "${rc}"
}

restore_preexisting_ignored() {
  [[ -s "${IGNORED_BASELINE_FILE}" ]] || return 0
  SKILL_DIR=".agents/skills/${SKILL_NAME}" IGNORED_BACKUP_DIR="${IGNORED_BACKUP_DIR}" IGNORED_BASELINE_FILE="${IGNORED_BASELINE_FILE}" python3 - <<'PYEOF'
import os, shutil, stat, sys

skill_dir = os.environ["SKILL_DIR"]
prefix = skill_dir + "/"
backup_dir = os.environ["IGNORED_BACKUP_DIR"]
root = os.path.realpath(skill_dir)


def fail(msg):
    # 復元に失敗したまま正常終了すると、破壊された既存 ignored ファイルが
    # 「復元済み」として扱われてしまうため、必ず非ゼロ終了して呼び出し側で
    # fail-closed（バックアップ dir の保全 + 手動復旧の案内）に扱わせる。
    print(f"restore_preexisting_ignored: {msg}", file=sys.stderr)
    sys.exit(1)


def make_parent_dirs(parent):
    # os.makedirs を先に呼ぶと、中間ディレクトリが外向き symlink へ置換されて
    # いた場合にリンク先（リポジトリ外）へディレクトリを作ってしまう — 作成
    # 自体がスコープ逸脱であり、後段の containment チェックで停止しても外側の
    # dir は残る（PR #412 Medium のレビュー指摘）。そこで先に「存在する最深の祖先」
    # の realpath が許可先の内側か、許可先へ至る素の経路上（root の祖先）にある
    # ことを検証し、さらに作成は 1 階層ずつ lstat で symlink・非ディレクトリで
    # ないことを確認しながら os.mkdir で行う（symlink を辿る経路を残さない。
    # 実行後の配下 symlink 走査が先に停止させるため通常は到達しない防御多層）。
    anc = parent
    while anc and not os.path.lexists(anc):
        anc = os.path.dirname(anc)
    if anc:
        real_anc = os.path.realpath(anc)
        if not (
            real_anc == root
            or real_anc.startswith(root + os.sep)
            or root.startswith(real_anc + os.sep)
        ):
            fail(f"復元先の祖先が許可先の外を指しています: {parent}")
    cur = ""
    for part in parent.split(os.sep):
        cur = os.path.join(cur, part) if cur else part
        try:
            cst = os.lstat(cur)
        except FileNotFoundError:
            os.mkdir(cur)
            continue
        if not stat.S_ISDIR(cst.st_mode):
            fail(f"復元先の中間経路がディレクトリではありません（symlink 等）: {cur}")


with open(os.environ["IGNORED_BASELINE_FILE"], "rb") as f:
    paths = [p for p in f.read().split(b"\0") if p]

for raw in paths:
    text = raw.decode("utf-8", "surrogateescape")
    # 復元は kebab-case 検証済みの許可先配下に厳密に限定する（自前で列挙した
    # 一覧でも、prefix 一致と `..` セグメント不在を自衛的に再検証する）。
    if not text.startswith(prefix) or ".." in text.split("/"):
        continue
    backup = os.path.join(backup_dir, text)
    try:
        bst = os.lstat(backup)
        changed = False
        reason = ""
        try:
            cst = os.lstat(text)
            if not stat.S_ISREG(cst.st_mode):
                changed, reason = True, "種別が変化"
            elif stat.S_IMODE(cst.st_mode) != stat.S_IMODE(bst.st_mode):
                changed, reason = True, "mode が変化"
            else:
                with open(backup, "rb") as f1, open(text, "rb") as f2:
                    while True:
                        c1 = f1.read(1 << 20)
                        c2 = f2.read(1 << 20)
                        if c1 != c2:
                            changed, reason = True, "内容が変化"
                            break
                        if not c1:
                            break
        except FileNotFoundError:
            changed, reason = True, "削除されていた"
        if not changed:
            continue
        parent = os.path.dirname(text)
        if parent:
            make_parent_dirs(parent)
            real_parent = os.path.realpath(parent)
            # 親ディレクトリが symlink 化されているとリンク先（リポジトリ外を
            # 含む）へ書き込んでしまうため、realpath の包含を検証してから書く。
            if real_parent != root and not real_parent.startswith(root + os.sep):
                fail(f"復元先の親ディレクトリが許可先の外を指しています: {text}")
        try:
            # 復元先自体が symlink 化されていた場合にリンク先へ書かないよう、
            # 既存エントリを外してから regular file として書き戻す。
            os.unlink(text)
        except FileNotFoundError:
            pass
        shutil.copyfile(backup, text)
        os.chmod(text, stat.S_IMODE(bst.st_mode))
        print(
            f"警告: npx が実行前から存在した ignored ファイルを変更したため"
            f"（{reason}）、バックアップから復元しました: {text}",
            file=sys.stderr,
        )
    except OSError as e:
        fail(f"{text} の復元に失敗: {e}")
PYEOF
}

contract_worktree_backup() {
  local dir
  if ! dir="$(mktemp -d)"; then
    echo "エラー: worktree 保全用の退避先ディレクトリ作成に失敗しました。" >&2
    return 1
  fi
  local ok=1
  if [[ -e "skills-lock.json" ]]; then
    if [[ -L "skills-lock.json" ]]; then
      echo "エラー: skills-lock.json がシンボリックリンクのため保全できません。" >&2
      ok=0
    elif [[ -f "skills-lock.json" ]]; then
      cp -p -- "skills-lock.json" "${dir}/skills-lock.json" || ok=0
    fi
  fi
  if [[ "${ok}" -eq 1 && -e ".agents/skills/${SKILL_NAME}" ]]; then
    if [[ -L ".agents/skills/${SKILL_NAME}" ]]; then
      echo "エラー: .agents/skills/${SKILL_NAME}/ がシンボリックリンクのため保全できません。" >&2
      ok=0
    elif [[ -d ".agents/skills/${SKILL_NAME}" ]]; then
      if ! mkdir -p "${dir}/.agents/skills"; then
        ok=0
      elif ! cp -RP -- ".agents/skills/${SKILL_NAME}" "${dir}/.agents/skills/${SKILL_NAME}"; then
        ok=0
      fi
    fi
  fi
  if [[ "${ok}" -eq 1 ]]; then
    CONTRACT_WORKTREE_BACKUP_DIR="${dir}"
    return 0
  fi
  if [[ -z "$(find "${dir}" -mindepth 1 -print -quit 2>/dev/null)" ]]; then
    rmdir "${dir}" 2>/dev/null || true
  else
    echo "エラー: worktree の保全が一部失敗しましたが、退避できた分は ${dir} に残しています。" >&2
  fi
  return 1
}

revert_in_scope() {
  local skip_clean="${1:-0}"
  REVERT_IN_SCOPE_SKIPPED=0
  if [[ "${CONTRACT_UNTRACKED_BACKUP_FAILED:-0}" -eq 1 ]]; then
    if [[ "${CONTRACT_UNTRACKED_ENUM_FAILED:-0}" -eq 1 \
      && "${SCOPE_PATH_COMPROMISED:-0}" -eq 0 \
      && "${LOCK_FILE_COMPROMISED:-0}" -eq 0 ]] \
      && contract_worktree_backup; then
      git checkout -- skills-lock.json 2>/dev/null || true
      git checkout -- ".agents/skills/${SKILL_NAME}/" 2>/dev/null || true
      echo "警告: 契約範囲内の未追跡ファイル列挙が失敗したため、checkout 前の worktree 内容を ${CONTRACT_WORKTREE_BACKUP_DIR} へ複製してから skills-lock.json / .agents/skills/${SKILL_NAME}/ の tracked 分のみ checkout しました（git clean は実行していません）。git status --porcelain -- skills-lock.json \".agents/skills/${SKILL_NAME}/\" で残留未追跡を確認し、必要なら手動で後始末してください（fail-closed。完全復元ではありません）。" >&2
    else
      echo "警告: 契約範囲内の未追跡ファイル退避が失敗したため、skills-lock.json / .agents/skills/${SKILL_NAME}/ の checkout・git clean は行いません（index のみ復元済みの worktree を上書きしないための保全）。git status --porcelain -- skills-lock.json \".agents/skills/${SKILL_NAME}/\" で内容を確認し、必要なら手動で復旧してください（fail-closed）。" >&2
    fi
    REVERT_IN_SCOPE_SKIPPED=1
  else
    if [[ "${LOCK_FILE_COMPROMISED}" -ne 0 ]]; then
      if [[ -L "skills-lock.json" ]]; then
        rm -f skills-lock.json
        git checkout -- skills-lock.json 2>/dev/null || true
      elif [[ -e "skills-lock.json" && ! -f "skills-lock.json" ]]; then
        echo "警告: skills-lock.json が想定外の実体（ディレクトリ等）に置換されているため自動復元しません。実体を確認・除去してから git checkout -- skills-lock.json で復元してください。" >&2
        REVERT_IN_SCOPE_SKIPPED=1
      else
        git checkout -- skills-lock.json 2>/dev/null || true
      fi
    else
      git checkout -- skills-lock.json 2>/dev/null || true
    fi
    if [[ "${SCOPE_PATH_COMPROMISED}" -ne 0 ]]; then
      IGNORED_BACKUP_KEEP=1
      echo "警告: 許可先経路またはその配下が symlink 等へ置換・作成されているため、.agents/skills/${SKILL_NAME}/ への checkout・git clean・ignored 削除・既存 ignored の復元は行いません（リンク先への削除・書き込みを避けるため）。symlink の指す先と許可先の内容を手動確認し、symlink を除去してから復旧してください。既存 ignored ファイルのバックアップは ${IGNORED_BACKUP_DIR} に相対パス構造で残っています。" >&2
      REVERT_IN_SCOPE_SKIPPED=1
      return 0
    fi
    git checkout -- ".agents/skills/${SKILL_NAME}/" 2>/dev/null || true
    if [[ "${skip_clean}" == "1" ]]; then
      echo "警告: 未追跡ファイル一覧を安全に取得できなかったため、.agents/skills/${SKILL_NAME}/ 配下の git clean は実行していません（checker / npx が作成した未追跡ファイルを誤って削除しないための保全。データ喪失防止を優先）。npx / checker による書き込み・未追跡ファイルが残っている可能性があるため、次を手動で確認してください: git status --porcelain -- \".agents/skills/${SKILL_NAME}/\"（内容を確認したうえで不要なもののみ git clean -fd \".agents/skills/${SKILL_NAME}/\" で削除する）。" >&2
      REVERT_IN_SCOPE_SKIPPED=1
    elif [[ -d ".agents/skills/${SKILL_NAME}/" ]]; then
      git clean -fd -- ".agents/skills/${SKILL_NAME}/" || true
      remove_new_ignored_in_scope || true
    fi
  fi
  if ! restore_preexisting_ignored; then
    IGNORED_RESTORE_FAILED=1
    IGNORED_BACKUP_KEEP=1
    REVERT_IN_SCOPE_SKIPPED=1
    echo "エラー: 実行前から存在した ignored ファイルの復元に失敗しました。バックアップは ${IGNORED_BACKUP_DIR} に相対パス構造で残っています。手動で復旧してください。" >&2
  fi
}

verify_scope_path_after_run() {
  local component
  for component in ".agents" ".agents/skills" ".agents/skills/${SKILL_NAME}"; do
    if [[ -L "${component}" ]]; then
      echo "エラー: npx 実行後の再検証で ${component} がシンボリックリンクになっています。npx が実行中に許可先を symlink へ置換し、リンク先（リポジトリ外を含む）へ書き込んだ可能性があります。リンク先の内容とリポジトリ外への書き込み有無を手動確認してください（fail-closed）。" >&2
      return 1
    fi
    if [[ -e "${component}" && ! -d "${component}" ]]; then
      echo "エラー: npx 実行後の再検証で ${component} がディレクトリではありません。npx の書き込み先として想定外の実体のため、手動確認が必要です（fail-closed）。" >&2
      return 1
    fi
  done
  return 0
}

verify_lock_file_after_run() {
  if [[ -L "skills-lock.json" ]]; then
    echo "エラー: npx 実行後の再検証で skills-lock.json がシンボリックリンクになっています。npx が実行中に置換し、リンク先（リポジトリ外を含む）へ書き込んだ可能性があります。リンク先の内容とリポジトリ外への書き込み有無を手動確認してください（fail-closed）。" >&2
    return 1
  fi
  if [[ -e "skills-lock.json" && ! -f "skills-lock.json" ]]; then
    echo "エラー: npx 実行後の再検証で skills-lock.json が regular file ではありません。npx の書き込み先として想定外の実体のため、手動確認が必要です（fail-closed）。" >&2
    return 1
  fi
  return 0
}

SNAP_BEFORE="$(mktemp)"
SNAP_AFTER="$(mktemp)"
SNAP_FILTERED_BEFORE="$(mktemp)"
SNAP_FILTERED_AFTER="$(mktemp)"
NPX_OUTPUT_FILE="$(mktemp)"
SCOPE_INVENTORY_FILE="$(mktemp)"
IGNORED_BASELINE_FILE="$(mktemp)"
IGNORED_BACKUP_DIR="$(mktemp -d)"
IGNORED_BACKUP_KEEP=0
IGNORED_RESTORE_FAILED=0

SCOPE_PATH_COMPROMISED=0
LOCK_FILE_COMPROMISED=0

if [[ -e ".agents/skills/${SKILL_NAME}" ]]; then
  if ! SCOPE_PREEXISTING_SYMLINKS="$(find ".agents/skills/${SKILL_NAME}" -type l)"; then
    echo "エラー: 許可先配下の symlink 走査（find）に失敗しました。リポジトリ外への書き込み経路が無いことを確認できないため中止します（fail-closed）。" >&2
    exit 1
  fi
  if [[ -n "${SCOPE_PREEXISTING_SYMLINKS}" ]]; then
    echo "エラー: 許可先（.agents/skills/${SKILL_NAME}）配下に既存のシンボリックリンクがあります。npx がリンクを辿ってリポジトリ外へ書き込んでも、配下を署名から除外している前後比較では検出できないため中止します（fail-closed）。以下を実体ファイルへ置き換えるか削除してから再実行してください:" >&2
    printf '%s\n' "${SCOPE_PREEXISTING_SYMLINKS}" >&2
    exit 1
  fi
  if ! find ".agents/skills/${SKILL_NAME}" -print0 > "${SCOPE_INVENTORY_FILE}"; then
    echo "エラー: npx 実行前の許可先インベントリ取得（find）に失敗しました。リバート時に既存 ignored ファイルを誤削除しないための基準を確保できないため中止します。" >&2
    exit 1
  fi
  if ! git ls-files -z --others --ignored --exclude-standard -- ".agents/skills/${SKILL_NAME}/" > "${IGNORED_BASELINE_FILE}"; then
    echo "エラー: npx 実行前の既存 ignored ファイル列挙（git ls-files）に失敗しました。上書き・削除からの復元素材を確保できないため中止します（fail-closed）。" >&2
    exit 1
  fi
  while IFS= read -r -d '' IGNORED_PATH; do
    if ! mkdir -p "${IGNORED_BACKUP_DIR}/${IGNORED_PATH%/*}" \
      || ! cp -p -- "${IGNORED_PATH}" "${IGNORED_BACKUP_DIR}/${IGNORED_PATH}"; then
      echo "エラー: 既存 ignored ファイルのバックアップに失敗しました: ${IGNORED_PATH} — 上書き・削除からの復元素材を確保できないため中止します（fail-closed）。" >&2
      exit 1
    fi
  done < "${IGNORED_BASELINE_FILE}"
fi

if ! git -c status.renames=false status --porcelain -z -uall > "${SNAP_BEFORE}"; then
  echo "エラー: npx 実行前の git status 取得に失敗しました。スコープ外書き込みの検出ができないため中止します。" >&2
  exit 1
fi

filter_out_of_scope "${SNAP_BEFORE}" "${SNAP_FILTERED_BEFORE}"

if [[ ! -e ".agents" && ! -L ".agents" ]]; then
  REPO_SIG_OMITS+=("omit:.agents")
fi
if [[ ! -e ".agents/skills" && ! -L ".agents/skills" ]]; then
  REPO_SIG_OMITS+=("omit:.agents/skills")
fi
if [[ ! -e ".agents/skills/${SKILL_NAME}" && ! -L ".agents/skills/${SKILL_NAME}" ]]; then
  SKILL_DIR_SIG_SPEC="prune:.agents/skills/${SKILL_NAME}"
fi

if ! REPO_STATE_BEFORE="$(repo_state_signature)"; then
  echo "エラー: npx 実行前の状態シグネチャ取得に失敗しました。スコープ外書き込みの検出ができないため中止します。" >&2
  exit 1
fi

case $- in *e*) ERREXIT_WAS_ON=1 ;; *) ERREXIT_WAS_ON=0 ;; esac
set +e
npx --yes "skills@${SKILLS_CLI_VERSION}" add "${SOURCE}" --skill "${SKILL_NAME}" --agent universal --yes 2>&1 | tee "${NPX_OUTPUT_FILE}"
PIPE_EXIT_SNAPSHOT=("${PIPESTATUS[@]}")
if [[ "${ERREXIT_WAS_ON}" -eq 1 ]]; then set -e; fi
NPX_STATUS="${PIPE_EXIT_SNAPSHOT[0]}"
TEE_STATUS="${PIPE_EXIT_SNAPSHOT[1]}"

if [[ "${TEE_STATUS}" -ne 0 ]]; then
  echo "警告: npx の出力を ${NPX_OUTPUT_FILE} へ保存する tee が失敗しました（終了コード ${TEE_STATUS}。ディスク容量不足等）。出力ファイルが不完全なため、npx 自体の終了コード（${NPX_STATUS}）に関わらず失敗として扱います。"
  NPX_STATUS=1
fi

if ! verify_scope_path_after_run; then
  SCOPE_PATH_COMPROMISED=1
  NPX_STATUS=1
fi

if ! verify_lock_file_after_run; then
  LOCK_FILE_COMPROMISED=1
  NPX_STATUS=1
fi

if [[ "${SCOPE_PATH_COMPROMISED}" -eq 0 && -d ".agents/skills/${SKILL_NAME}" ]]; then
  if ! SCOPE_POST_SYMLINKS="$(find ".agents/skills/${SKILL_NAME}" -type l)"; then
    echo "エラー: npx 実行後の許可先配下 symlink 走査（find）に失敗しました。リンク先（リポジトリ外を含む）への書き込み経路が無いことを確認できないため、許可先配下への自動復旧を行わず停止します（fail-closed）。" >&2
    SCOPE_PATH_COMPROMISED=1
    NPX_STATUS=1
  elif [[ -n "${SCOPE_POST_SYMLINKS}" ]]; then
    echo "エラー: npx が実行中に許可先（.agents/skills/${SKILL_NAME}）配下へシンボリックリンクを作成しました。リンク先（リポジトリ外を含む）へ書き込んだ可能性があり、symlink 越しの走査を避けるため許可先配下への自動復旧は行いません。リンク先の内容とリポジトリ外への書き込み有無を手動確認してください（fail-closed）:" >&2
    printf '%s\n' "${SCOPE_POST_SYMLINKS}" >&2
    SCOPE_PATH_COMPROMISED=1
    NPX_STATUS=1
  fi
fi

NPX_NOOP_DETECTED=0
if [[ "${NPX_STATUS}" -eq 0 && "${SCOPE_PATH_COMPROMISED}" -eq 0 ]] && grep -q "Invalid agents" "${NPX_OUTPUT_FILE}"; then
  echo "エラー: skills CLI が --agent universal を認識せず、何も実行していません（exit 0 の no-op）。SKILLS_CLI_VERSION 更新時は「skills CLI のバージョン固定と更新手順」節に従い universal の有効性を再確認してください。" >&2
  NPX_NOOP_DETECTED=1
  NPX_STATUS=1
fi

if [[ "${NPX_STATUS}" -ne 0 ]]; then
  if [[ "${NPX_NOOP_DETECTED}" -eq 0 && "${SCOPE_PATH_COMPROMISED}" -eq 0 && "${LOCK_FILE_COMPROMISED}" -eq 0 ]]; then
    echo "警告: skills@${SKILLS_CLI_VERSION} の実行が失敗しました（該当版の不存在・レジストリ障害・ダウンロード中断等、原因は問わない）。"
  fi
  git -c status.renames=false status --porcelain -z -uall > "${SNAP_AFTER}" || true
  filter_out_of_scope "${SNAP_AFTER}" "${SNAP_FILTERED_AFTER}"
  if ! REPO_STATE_AFTER="$(repo_state_signature)"; then
    echo "エラー: npx 実行後の状態シグネチャ取得に失敗しました。変化なしと確認できないため、スコープ外残置ありとして扱います（fail-closed）。" >&2
    REPO_STATE_AFTER="(signature-error)"
  fi
  NPX_STATUS_OUT_OF_SCOPE_DIRT=0
  if ! cmp -s "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" \
    || [[ "${REPO_STATE_BEFORE}" != "${REPO_STATE_AFTER}" ]]; then
    echo "エラー: 失敗した npx 実行がスコープ外へも書き込んだ可能性があります。以下を確認してください（削除はしていません）:" >&2
    while IFS= read -r -d '' rec; do printf '  %s\n' "${rec}" >&2; done < "${SNAP_FILTERED_AFTER}"
    echo "  （ディレクトリの chmod 等、git status に現れない変化は上記一覧に載りません。状態シグネチャの不一致として検出されています）" >&2
    NPX_STATUS_OUT_OF_SCOPE_DIRT=1
  fi
  CONTRACT_RESTORE_VERIFY_FAILED=0
  if [[ "${LOCAL_PATCH_GUARD}" == true ]]; then
    if ! restore_contract_scope; then
      CONTRACT_RESTORE_VERIFY_FAILED=1
    fi
  fi
  revert_in_scope
  rm -f "${SNAP_BEFORE}" "${SNAP_AFTER}" "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" "${NPX_OUTPUT_FILE}" "${SCOPE_INVENTORY_FILE}" "${IGNORED_BASELINE_FILE}"
  if [[ "${IGNORED_BACKUP_KEEP}" -eq 0 ]]; then rm -rf "${IGNORED_BACKUP_DIR}"; fi
  if [[ "${NPX_NOOP_DETECTED}" -eq 1 || "${SCOPE_PATH_COMPROMISED}" -eq 1 || "${LOCK_FILE_COMPROMISED}" -eq 1 || "${IGNORED_RESTORE_FAILED}" -eq 1 || "${NPX_STATUS_OUT_OF_SCOPE_DIRT}" -eq 1 || "${CONTRACT_RESTORE_VERIFY_FAILED}" -eq 1 ]]; then
    exit 1
  fi
  echo "警告: 固定版を外した再実行はせず、当該スキルの変更をリバートして skip します。"
  continue
fi

if ! git -c status.renames=false status --porcelain -z -uall > "${SNAP_AFTER}"; then
  echo "エラー: npx 実行後の git status 取得に失敗しました。porcelain レコードでの前後比較ができません。" >&2
  if REPO_STATE_AFTER="$(repo_state_signature)"; then
    if [[ "${REPO_STATE_BEFORE}" != "${REPO_STATE_AFTER}" ]]; then
      echo "エラー: スコープ外（skills-lock.json / .agents/skills/${SKILL_NAME}/ 以外）へも書き込まれた可能性があります（状態シグネチャ不一致）。git status / git diff で手動確認してください（削除はしていません）。" >&2
    fi
  else
    echo "エラー: 実行後の状態シグネチャ取得にも失敗しました。スコープ外残置の可能性を排除できません。git status / git diff で手動確認してください（fail-closed）。" >&2
  fi
  if [[ "${LOCAL_PATCH_GUARD}" == true ]]; then
    restore_contract_scope || true
  fi
  revert_in_scope
  if [[ "${REVERT_IN_SCOPE_SKIPPED:-0}" -ne 1 ]]; then
    echo "スコープ内（skills-lock.json / .agents/skills/${SKILL_NAME}/）の変更はリバートしました。" >&2
  fi
  rm -f "${SNAP_BEFORE}" "${SNAP_AFTER}" "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" "${NPX_OUTPUT_FILE}" "${SCOPE_INVENTORY_FILE}" "${IGNORED_BASELINE_FILE}"
  if [[ "${IGNORED_BACKUP_KEEP}" -eq 0 ]]; then rm -rf "${IGNORED_BACKUP_DIR}"; fi
  exit 1
fi

filter_out_of_scope "${SNAP_AFTER}" "${SNAP_FILTERED_AFTER}"

if ! REPO_STATE_AFTER="$(repo_state_signature)"; then
  echo "エラー: npx 実行後の状態シグネチャ取得に失敗しました。変化なしと確認できないため、スコープ外書き込みありとして扱います（fail-closed）。" >&2
  REPO_STATE_AFTER="(signature-error)"
fi

if ! cmp -s "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" \
  || [[ "${REPO_STATE_BEFORE}" != "${REPO_STATE_AFTER}" ]]; then
  echo "エラー: npx skills add がスコープ外（skills-lock.json / .agents/skills/${SKILL_NAME}/ 以外）へ書き込みました。" >&2
  echo "==> 実行前のスコープ外状態:" >&2
  while IFS= read -r -d '' rec; do printf '  %s\n' "${rec}" >&2; done < "${SNAP_FILTERED_BEFORE}"
  echo "==> 実行後のスコープ外状態:" >&2
  while IFS= read -r -d '' rec; do printf '  %s\n' "${rec}" >&2; done < "${SNAP_FILTERED_AFTER}"
  echo "（ディレクトリの chmod 等、git status に現れない変化は上記一覧に載りません。その場合は状態シグネチャの不一致として検出されています）" >&2
  echo "スコープ内（skills-lock.json / .agents/skills/${SKILL_NAME}/）の変更はこれからリバートします。" >&2
  echo "スコープ外は既存の WIP を巻き込む恐れがあるため自動リバートしません。" >&2
  echo "上記パスの内容を git status / git diff で確認し、必要なら手動で" >&2
  echo "  git checkout -- <path>   （変更前が clean だった追跡ファイルの場合）" >&2
  echo "  git clean -fd <path>     （変更前に存在しなかった未追跡ファイルの場合）" >&2
  echo "を実行してください。" >&2
  if [[ "${LOCAL_PATCH_GUARD}" == true ]]; then
    restore_contract_scope || true
  fi
  revert_in_scope
  rm -f "${SNAP_BEFORE}" "${SNAP_AFTER}" "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" "${NPX_OUTPUT_FILE}" "${SCOPE_INVENTORY_FILE}" "${IGNORED_BASELINE_FILE}"
  if [[ "${IGNORED_BACKUP_KEEP}" -eq 0 ]]; then rm -rf "${IGNORED_BACKUP_DIR}"; fi
  exit 1
fi

if ! restore_preexisting_ignored; then
  IGNORED_BACKUP_KEEP=1
  echo "エラー: 実行前から存在した ignored ファイルの復元に失敗しました。バックアップは ${IGNORED_BACKUP_DIR} に相対パス構造で残っています。手動で復旧してください。" >&2
  if [[ "${LOCAL_PATCH_GUARD}" == true ]]; then
    restore_contract_scope || true
  fi
  revert_in_scope
  rm -f "${SNAP_BEFORE}" "${SNAP_AFTER}" "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" "${NPX_OUTPUT_FILE}" "${SCOPE_INVENTORY_FILE}" "${IGNORED_BASELINE_FILE}"
  exit 1
fi

rm -f "${SNAP_BEFORE}" "${SNAP_AFTER}" "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" "${NPX_OUTPUT_FILE}" "${SCOPE_INVENTORY_FILE}" "${IGNORED_BASELINE_FILE}"
if [[ "${IGNORED_BACKUP_KEEP}" -eq 0 ]]; then rm -rf "${IGNORED_BACKUP_DIR}"; fi
```

`npx skills add` は以下を行う:

- upstream の最新スキルをダウンロード
- インストール先（`.agents/skills/<name>/`）を最新化
- `skills-lock.json` の `computedHash` を CLI 算出値で更新

**重要な副作用**: `npx skills add` はインストール済みファイルを最新の upstream 版で上書きする。upstream との同期が目的のため、これは意図した動作である。上記の per-skill clean ガードは `git status --porcelain` を使い、ステージ済み・未ステージ・**未追跡ファイルも含めて**検出する。WIP がある場合は npx 実行前に skip するため、未コミット編集の消失は防止される。

**注意**: clean ガードを通過したスキルについては、npx が即座に `skills-lock.json` と `.agents/skills/<name>/` を書き換える。ユーザー承認（Step 6）の前に変更が確定するため、承認しない場合は Step 6 の案内に従いリバートが必要。

**書き込みスコープの制限（`--agent universal`）**: 書き込みを `skills-lock.json` と `.agents/skills/<name>/` に限定し、実行前後の署名比較で検査する（「書き込みスコープの制限」節）。

#### Step 5: 当該スキルの差分を表示する

`git diff` は未追跡ファイルを表示しない。Step 4 の clean ガード（`git status --porcelain`）により
`npx skills add` 実行前の当該ディレクトリは必ず clean であるため、**upstream 側でファイルが増えた
ケースでは、その新規ファイルは例外なく未追跡になる**。tracked diff だけを見せて Step 6 の承認判断へ
進むと、その内容を一切確認しないまま承認できてしまうため、tracked 差分と未追跡ファイルの内容を分けて
両方提示する。

Step 5〜7 のフェンスのコメントは `references/step5-7-commentary.md` にある（見出しの Step 名と「直後:」のコード行で探す）。

```bash
git diff -- skills-lock.json ".agents/skills/${SKILL_NAME}/"

UNTRACKED_COUNT=0
UNTRACKED_LIST_FILE="$(mktemp)"
trap 'rm -f "${UNTRACKED_LIST_FILE}"' EXIT
if ! git ls-files -z --others --exclude-standard -- ".agents/skills/${SKILL_NAME}/" > "${UNTRACKED_LIST_FILE}"; then
  echo "エラー: git ls-files が失敗し、未追跡ファイルの一覧化を確認できません。中止します。" >&2
  if [[ "${LOCAL_PATCH_GUARD}" == true ]]; then
    restore_contract_scope || true
  fi
  revert_in_scope 1
  echo "エラー: 未追跡ファイルの一覧化ができなかったため、.agents/skills/${SKILL_NAME}/ 配下の破壊的な後始末（git clean -fd）はスキップしました。npx / checker の書き込み・未追跡ファイルが残っている可能性があります。git status --porcelain -- \".agents/skills/${SKILL_NAME}/\" で確認し、内容を確認したうえで不要なもののみ手動で git clean -fd \".agents/skills/${SKILL_NAME}/\" してください（fail-closed）。" >&2
  exit 1
fi
while IFS= read -r -d '' f; do
  if [[ "${UNTRACKED_COUNT}" -eq 0 ]]; then
    echo "==> 新規（未追跡）ファイル — 承認時に git add で取り込まれる集合:"
  fi
  UNTRACKED_COUNT=$((UNTRACKED_COUNT + 1))
  printf '%s\n' "--- ${f} ---"
  NUMSTAT="$(git diff --no-index --numstat -- /dev/null "${f}" 2>/dev/null || true)"
  if [[ "${NUMSTAT}" == -$'\t'-$'\t'* ]]; then
    FILE_SIZE="$(wc -c < "${f}" | tr -d '[:space:]')"
    if command -v file >/dev/null 2>&1; then
      FILE_TYPE="$(file -b -- "${f}" 2>/dev/null || echo "unknown")"
    else
      FILE_TYPE="file コマンド未検出"
    fi
    FILE_HASH="$(git hash-object -- "${f}")"
    OBJECT_FORMAT="$(git rev-parse --show-object-format 2>/dev/null || echo unknown)"
    printf '%s\n' "==> バイナリファイル（内容は表示されません）: type=${FILE_TYPE} size=${FILE_SIZE}bytes git-blob-hash(${OBJECT_FORMAT})=${FILE_HASH}"
  else
    git diff --no-index -- /dev/null "${f}" || true
  fi
done < "${UNTRACKED_LIST_FILE}"
if [[ "${UNTRACKED_COUNT}" -eq 0 ]]; then
  echo "==> 新規（未追跡）ファイル: なし"
fi
```

変更点を確認し、更新された `computedHash` の内容と未追跡ファイルの中身を合わせてユーザーに提示する。

**checker（`scripts/check-skill-local-patches.sh`）を持つリポジトリの場合**、この時点の diff は **raw な upstream 差分**であり、local patch はまだ再適用されていない(Step 5.5 の再適用後の最終 diff と混同しないこと)。

#### Step 5.5: local patch を再適用して最終検証する（checker を持つリポジトリのみ）

`npx skills add` の上書きで消費側リポジトリの local patch が worktree から消えているため、**stage より前に**再適用と最終検証を行う。checker（apply）は当該スキルディレクトリのほか durable patch（`scripts/local-patches/`）も変更・stage し得るため、(1) 却下・失敗時の厳密復元用に apply 前の index を snapshot し、(2) apply 後は変更集合が契約範囲（`skills-lock.json`・当該スキル・`scripts/local-patches/`）に収まることを機械検証する。すべて成功した場合のみ Step 6 以降へ進める。

Step 4 と同一のシェルセッションで実行する。セッションが切れて関数や変数が失われた場合は、`outside_state`・`verify_outside_and_checker`・`restore_contract_scope`・`run_checker`（いずれも Step 4 で定義）を Step 4 のとおり再定義し、`PRE_OUTSIDE`・`PRE_SYNC_TREE`・`CHECKER_APPROVED_HASH` には Step 4 が表示・承認した値を設定してから進む。値が不明なまま進まず、fail-closed で中止して Step 6 の却下手順で戻す。範囲外 digest の基準（`PRE_OUTSIDE`）と `PRE_SYNC_TREE` は取り直さない（取り直すと同期前 check 以降の変更が基準へ入り、「同期前へ戻す」契約に反する）。checker は各実行（同期前 check・apply・最終検証）の直前に `run_checker` が承認済み blob のハッシュを再検証してから実行する。

```bash
if [[ -f scripts/check-skill-local-patches.sh ]]; then
  : "${PRE_OUTSIDE:?Step 4 で表示された基準 digest を設定してから実行する}"
  : "${CHECKER_APPROVED_HASH:?ユーザー承認済みの checker blob hash を設定してから実行する}"

  : "${PRE_SYNC_TREE:?Step 4 で表示された同期開始前 snapshot を設定してから実行する}"

  apply_rc=0
  run_checker apply || apply_rc=$?
  if [[ "${CHECKER_RUN_VERIFY_FAILED}" -eq 1 ]]; then
    restore_contract_scope || true
    exit 1
  fi
  if ! verify_outside_and_checker; then
    restore_contract_scope || true
    exit 1
  fi
  if [[ "${apply_rc}" -ne 0 ]]; then
    echo "エラー: local patch の再適用に失敗しました。stage・commit へ進まないでください(fail-closed)。"
    restore_contract_scope || true
    exit 1
  fi

  check_rc=0
  run_checker || check_rc=$?
  if [[ "${CHECKER_RUN_VERIFY_FAILED}" -eq 1 ]]; then
    restore_contract_scope || true
    exit 1
  fi
  if ! verify_outside_and_checker; then
    restore_contract_scope || true
    exit 1
  fi
  if [[ "${check_rc}" -ne 0 ]]; then
    echo "エラー: 再適用後の最終検証に失敗しました。stage・commit へ進まないでください(fail-closed)。"
    restore_contract_scope || true
    exit 1
  fi
fi
```

いずれかが非 0 の場合は **fail-closed で停止**し、Step 6・7(承認・stage)へ進まない。**local patch が欠けた状態を承認済みとして stage してはならない**。すべての失敗分岐は `restore_contract_scope` が契約範囲(当該スキル・`skills-lock.json`・`scripts/local-patches/`)の index + worktree を同期開始前へ自動復元してから終了する(契約範囲内の未追跡ファイルは削除せず一時ディレクトリへ退避して案内する。退避自体に失敗した場合は worktree を復元せず index のみで停止する)。範囲外 path の破壊が報告された場合のみ、`verify_outside_and_checker` の案内に従って範囲外を手動復旧してから原因を調査する。

#### Step 6: ユーザーに当該スキルの承認を求める

差分がある場合のみ、ユーザーに「この更新を適用してよいか」を確認する。Step 5 のプレビュー
（`git ls-files --others --exclude-standard`）・本 Step の拒否（`git clean -fd`）・Step 7 の承認
（`git add`）は同じ集合（追跡ファイルの変更 + 非 ignore の未追跡ファイル）を対象とする。
`.gitignore` 対象はいずれの経路でも扱わない。承認が無く対話もできない場合は、却下と同じ手順（下記の `restore_contract_scope` 等の戻し手順）で契約範囲を戻してから、差分を報告して止める（`npx skills add` は本 Step より前に書き換え済みのため、戻さずに止めない）。

**checker を持つリポジトリの場合、承認の対象は Step 5.5 完了後の最終 diff**（upstream 更新 + local patch 再適用を含む commit 候補。durable patch `scripts/local-patches/` を含む）であり、次で確認する。`git diff HEAD` は未追跡ファイルを表示しないため、未追跡分は Step 5 と同じ手順（`git ls-files -z --others --exclude-standard` で列挙し、`git diff --no-index` / バイナリ判定で内容表示）を契約範囲の path に対して再実行し、tracked 差分と合わせて提示する:

```bash
git diff HEAD -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/
```

**却下された場合**は当該スキルのみ即座にリバートして**次スキルへ continue**する（全体を中止しない）。
ただし直後の検証でリバート未完了を検出した場合は、この skip 継続の対象外としてループ全体を
`exit 1` で停止する（fail-closed。未完了のまま次スキルへ進むと、残留した却下対象の変更が
次スキルの承認時に一緒に stage され得るため）:

```bash
git checkout -- skills-lock.json 2>/dev/null || true
git checkout -- ".agents/skills/${SKILL_NAME}/" 2>/dev/null || true
if ! LOCK_UNTRACKED_CHECK="$(git ls-files -z --others --exclude-standard -- skills-lock.json)"; then
  echo "エラー: skills-lock.json の未追跡判定(git ls-files)に失敗しました。空出力を「未追跡なし」と誤判定しないため停止します(fail-closed)。権限・index 異常等の原因を解消してから再実行してください。" >&2
  exit 1
fi
if [[ -n "${LOCK_UNTRACKED_CHECK}" ]]; then
  rm -f skills-lock.json
fi
if [[ -d ".agents/skills/${SKILL_NAME}" ]]; then
  git clean -fd -- ".agents/skills/${SKILL_NAME}/"
fi
if ! FINAL_STATUS_OUT="$(git status --porcelain -- ".agents/skills/${SKILL_NAME}/")"; then
  echo "エラー: ${SKILL_NAME} 配下の残留確認(git status)に失敗しました。空出力を「残留なし」と誤判定しないため停止します(fail-closed)。原因を解消してから再実行してください。" >&2
  exit 1
fi
if ! FINAL_LOCK_UNTRACKED_OUT="$(git ls-files -z --others --exclude-standard -- skills-lock.json)"; then
  echo "エラー: skills-lock.json の未追跡残留確認(git ls-files)に失敗しました。空出力を「残留なし」と誤判定しないため停止します(fail-closed)。原因を解消してから再実行してください。" >&2
  exit 1
fi
if [[ -n "${FINAL_STATUS_OUT}" ]] \
  || ! git diff --quiet -- skills-lock.json \
  || [[ -n "${FINAL_LOCK_UNTRACKED_OUT}" ]]; then
  echo "エラー: 却下リバートが完了していません（${SKILL_NAME} 配下の残留変更、または skills-lock.json の worktree 差分・未追跡残留）。git status を確認し、手動復旧してから再実行してください（fail-closed。次スキルへは進めません）。" >&2
  exit 1
fi
```

Step 4 の clean ガードにより `npx` 実行前の当該ディレクトリは clean（未追跡含む）であることが保証されているため、`git clean` で削除される未追跡ファイルは `npx` が作成したものに限られる。`git clean` の対象は kebab-case 検証済みの `${SKILL_NAME}` 配下のみに限定されており、リポジトリ全体には影響しない。

このリバートは「次スキルの `npx skills add` 実行前」に行うため、`skills-lock.json` から戻るのは当該スキル分のみである。`git checkout --` は HEAD ではなく index から復元するため、承認済みの他スキルの hash は index にも作業ツリーにも保持されており、影響を受けない。

`PRE_SYNC_TREE` は Step 4 が表示した値で、シェルを跨いで消えている場合は表示済みの値を代入してから実行する（未設定のまま復元しない）。npx・apply が新規作成した未追跡ファイルは `git clean` で削除せず一時ディレクトリへ退避する（checker が移動・新規作成した唯一のコピーであり得るため。退避先を確認し、不要と判断してから手動で削除する）。

**checker を持つリポジトリの却下は次を使う**（同期前 check・Step 5.5 の apply が当該スキルや durable patch の file を index へ stage している可能性があるため、`git checkout --`（index → worktree）だけでは戻らない。Step 4 で checker 初回実行より前に保存した `PRE_SYNC_TREE`（同期開始前の index snapshot）を source に、**契約パス限定**で index + worktree を復元する。npx 後に取得した snapshot を使ってはならない — 復元先が raw upstream 状態になり「同期前へ戻す」契約に反する。index 全体の `git read-tree` も使わない — 範囲外 path の index まで書き換わり、範囲外の手動復旧案内と矛盾する）:

```bash
: "${PRE_SYNC_TREE:?Step 4 の同期開始前 snapshot hash を設定してから実行する(未設定のまま復元しない)}"

if ! CONTRACT_UNTRACKED_BACKUP_DIR="$(mktemp -d)"; then
  echo "エラー: 未追跡ファイルの退避先ディレクトリ作成に失敗しました。復元の完全性を確認できないため、git restore には一切進みません(fail-closed)。原因を解消してから再実行してください。"
  exit 1
fi
if ! untracked_list="$(mktemp)"; then
  echo "エラー: 未追跡ファイル列挙用の一時ファイル作成に失敗しました。復元の完全性を確認できないため、git restore には一切進みません(fail-closed)。原因を解消してから再実行してください。"
  rmdir "${CONTRACT_UNTRACKED_BACKUP_DIR}" 2>/dev/null || true
  exit 1
fi
if ! git ls-files -z --others --exclude-standard -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/ > "${untracked_list}"; then
  echo "エラー: 契約範囲内の未追跡ファイル列挙に失敗しました。復元の完全性を確認できないため、git restore には一切進みません(fail-closed)。原因を解消してから再実行してください。"
  rm -f "${untracked_list}"
  rmdir "${CONTRACT_UNTRACKED_BACKUP_DIR}" 2>/dev/null || true
  exit 1
fi
backup_failed=0
failed_paths=()
moved=0
while IFS= read -r -d '' p; do
  if ! mkdir -p "${CONTRACT_UNTRACKED_BACKUP_DIR}/$(dirname "${p}")" \
    || ! mv -- "${p}" "${CONTRACT_UNTRACKED_BACKUP_DIR}/${p}"; then
    backup_failed=1
    failed_paths+=("${p}")
    continue
  fi
  moved=1
done < "${untracked_list}"
rm -f "${untracked_list}"
echo "未追跡ファイルの退避先: ${CONTRACT_UNTRACKED_BACKUP_DIR}"

restore_targets=(--staged --worktree)
if [[ "${backup_failed}" -eq 1 ]]; then
  restore_targets=(--staged)
  echo "エラー: 契約範囲内の未追跡ファイルの退避に失敗しました。worktree の復元は行いません(fail-closed)。"
  echo "退避できなかったパス: ${failed_paths[*]}"
  if [[ "${moved}" -eq 1 ]]; then
    echo "退避済み分は ${CONTRACT_UNTRACKED_BACKUP_DIR} に残しています。"
  fi
fi
git restore "${restore_targets[@]}" --source="${PRE_SYNC_TREE}" -- skills-lock.json 2>/dev/null || true
git restore "${restore_targets[@]}" --source="${PRE_SYNC_TREE}" -- ".agents/skills/${SKILL_NAME}/" 2>/dev/null || true
git restore "${restore_targets[@]}" --source="${PRE_SYNC_TREE}" -- scripts/local-patches/ 2>/dev/null || true

if [[ "${backup_failed}" -eq 1 ]]; then
  echo "エラー: 未追跡ファイルの退避に失敗したため、契約範囲の復元は index のみで停止しました(worktree は未復元)。未退避のファイルを手動で退避してから、git restore --worktree --source=${PRE_SYNC_TREE} -- <path> で契約範囲の worktree を復旧し、再実行してください(fail-closed。この却下は完了とは扱わず、ループ全体を停止します)。"
  exit 1
fi

if git diff --cached --quiet "${PRE_SYNC_TREE}" -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/ \
  && git diff --quiet "${PRE_SYNC_TREE}" -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/ \
  && [[ -z "$(git ls-files --others --exclude-standard -- skills-lock.json ".agents/skills/${SKILL_NAME}/" scripts/local-patches/)" ]]; then
  echo "復元完了(検証済み)"
else
  echo "エラー: 復元後検証で契約範囲に差分が残っています。git diff --cached ${PRE_SYNC_TREE} -- <契約パス> / git diff ${PRE_SYNC_TREE} -- <契約パス> / git ls-files --others -- <契約パス> で残留を確認し、git restore --staged --worktree --source=${PRE_SYNC_TREE} -- <path> で手動復旧してから再実行してください(fail-closed。この却下は完了とは扱わず、ループ全体を停止します)。"
  exit 1
fi
```

対象は kebab-case 検証済みの当該スキルディレクトリ配下・`skills-lock.json`・durable patch（`scripts/local-patches/`）のみで、承認済みの他スキルの stage にも範囲外 path の index にも影響しない。Step 4・5.5 の**失敗経路**では同じ復元を `restore_contract_scope` が自動実行するため、この手動フェンスはユーザー却下時にのみ使う。却下の復元後検証（上記フェンス）が失敗した場合は、この却下自体を完了扱いにせずループ全体を `exit 1` で停止する（「却下された場合は次スキルへ continue する」という上記の既定動作は、復元後検証が成功した場合にのみ成立する）。未追跡ファイルの退避（`mktemp -d` / `mktemp` / `git ls-files` / `mkdir` / `mv`）に失敗した場合は worktree への `git restore` を一切行わず fail-closed で停止する（退避されていない唯一のコピーを無音で上書きしないため）。

#### Step 7: 承認されたスキルを stage する（ループ内で積み上げる）

当該スキルのファイル（tracked の変更と Step 5 で提示した未追跡ファイル）だけを stage する。checker を持つリポジトリでは、承認対象（Step 6 の最終 diff）に含めた durable patch（`scripts/local-patches/`）の変更も同じ承認単位で stage する。

```bash
git add skills-lock.json ".agents/skills/${SKILL_NAME}/"

if [[ -f scripts/check-skill-local-patches.sh && -d scripts/local-patches/ ]]; then
  git add scripts/local-patches/
fi
```

`skills-lock.json` は単一 JSON ファイルのため行単位での部分ステージは現実的でない。しかし Step 1 の事前ガードで実行開始時の clean 状態を保証しているため、ファイル全体をステージしても sync 由来の変更のみが含まれ、無関係な編集が混入することはない。このコマンドをループ内で実行することで、複数スキルの全スキル sync でも処理した全スキルが過不足なく stage に積み上がる。**checker を持つリポジトリでは Step 5.5(apply + final check)の成功が stage の前提**であり、`computedHash` は npx が書いた upstream 版の値のまま変更しない(local patch で hash を更新しない)。

### Step 8: コミット提案（ループ後に1回だけ実行）

ループ完了後、stage 済みの全承認スキルをまとめて1コミットにする。

```bash
git commit -m "$(cat <<'EOF'
chore(skills-lock): upstream の最新ハッシュと同期

<変更内容の要約>
EOF
)"
```

ユーザーにコミットしてよいか確認する（承認が無ければコミットせず、stage 済みのまま報告して止める）。承認済みスキルが1つもなかった場合（全却下・差分なし）はコミットせずその旨を伝える。

## skills CLI のバージョン固定と更新手順

**Why**: 未固定の `npx skills add` は、ローカルキャッシュに無いとレジストリの最新版を確認なしで即時実行する。`skills`（vercel-labs/skills）が乗っ取られると任意コード実行の経路になり、しかもこの実行は Step 5 の差分確認・Step 6 の承認より**前**に走るため、source の `Fandhe-AI/<repo>` 完全一致検証では防げない。exact 版（`X.Y.Z`。dist-tag・`^`/`~` レンジは禁止）への固定が信頼アンカーになる。

**固定版の決め方**: `npm view skills version` で latest を確認し、`repository.url` が `vercel-labs/skills` であること・公開日時が不自然でないこと・該当タグ間の差分とリリースノートに問題がないことを確認して採用する（手順は `references/cli-pin-and-failure-paths.md`）。
**更新手順**:
1. `scripts/skills-lock-update.sh` の `SKILLS_CLI_VERSION` と、本ファイルの Step 4 フェンス内の `SKILLS_CLI_VERSION` を**同一コミット**で更新する（値は完全一致させる）
2. `node --test dev/sync-skills-lock/tests/` で両ファイルの一致を検証する
3. **`universal` が新版でも有効な agent id であることを確認する**。無効値へ変わっていた場合、CLI はエラー表示のうえ `exit 0` の no-op になる（実測: `skills@1.5.22` で確認済み）ため、気付かずに運用すると「同期したつもりで何も更新されていない」状態になる。確認方法: スクラッチリポジトリで 1 スキルを実際に `--agent universal` で実行し、出力に `Invalid agents` が出ないこと、および `.agents/skills/<name>/` が実際に更新されることを確認する
4. 1 スキルで実際に実行し、差分が正常であること・書き込みが `.agents/skills/<name>/` と `skills-lock.json` のみに限定されていること（`git status --porcelain` に `.claude/` 等の他ツリーが現れないこと）を確認する
5. `chore(sync-skills-lock): skills CLI を X.Y.Z へ更新` でコミットする

**fail-closed**: 固定版が解決できなければ `npx` は非ゼロ終了する。最新版へのフォールバックも、dist-tag・レンジへの書き換えも禁止する。成功・失敗のどちらの経路でも事後のスコープ外検査を実行するため、`npx` 行だけ `set +e` / `set -e` で挟んで終了コードを `PIPESTATUS` に保存する。Step 4 フェンスは呼び出し元の errexit 状態（`$-`）を保存し、元々有効だった場合だけ `set -e` へ戻す（errexit が無効な対話シェルに貼られても、後続の Step 6 の却下コマンドが途中 abort しないため）。`scripts/skills-lock-update.sh` は先頭の `set -euo pipefail` により無条件復元でよい。`npx` の失敗は事後検査のうえ当該スキル分をリバートして `continue` し、スコープ外書き込み・署名不一致の検出は成功・失敗のどちらでも `exit 1` でループ全体を止める（`continue` すると未リバートの差分を「元から存在した dirty 状態」と誤認する）。全文は `references/cli-pin-and-failure-paths.md`。

## 書き込みスコープの制限（`--agent universal` とスコープ外検出）

`--agent universal` を付けても、CLI の将来の挙動変化に備えて 2 層で防ぐ。clean ガード・プレビュー・リバート・`git add` は `skills-lock.json` と `.agents/skills/<name>/` だけを対象にするため、スコープ外への書き込みは WIP 上書き・レビュー迂回・「clean 報告後の dirty 残留」を起こし得る。

1. **一次防御**: npx に `--agent universal` を付け、書き込みを `.agents/skills/<name>/` と `skills-lock.json` に限定する。個別 agent 指定（`claude-code` 等）は `.agents/skills/` を経由せず対象ツリーへ直接コピーするため使わない
2. **多層防御**: npx の実行直前・直後に、`git status --porcelain -z -uall` のスナップショット（スコープ内を除く）と、リポジトリルート全体の状態シグネチャ（`repo_state_signature`。`.gitignore` 対象・`.git` の大半・index の論理状態を含み、除外はスコープ内と `.git/index`・`.git/index.lock` の完全一致など限定）を比較する。差分があればスコープ内をリバートして `exit 1` でループ全体を止める。**`continue` はしない**: スコープ外の汚染は自動リバートされず、続行すると最終報告が「clean」でも実際は dirty 残留になる。承認・stage 済みの他スキル分は index に残るので、操作者が `git status` で確認して `git commit` か `git reset` かを判断する

`npx` 実行前の事前検査（メイン worktree と実 Git ディレクトリの実体・許可先経路と `skills-lock.json` の実体・許可先配下の既存 symlink の不在・既存 ignored ファイルのバックアップ）は開始時点しか見ない（TOCTOU）。実行中の置換と作成は、検出の経路ごとに扱いが異なる。(a) 許可先要素自身の署名（`prune-under`）の不一致は、通常のスコープ外検出（スコープ内をリバートして `exit 1`）。(b) 経路の再検証（`verify_scope_path_after_run`）と配下 symlink の再走査は `SCOPE_PATH_COMPROMISED=1` の保全経路に入り、symlink 越しにリンク先を削除・書き換えないよう、許可先配下への `git checkout` / `git clean` / ignored 削除 / 既存 ignored の復元をすべて省いて `skills-lock.json` の復元だけを行い、手動確認を案内して非ゼロ終了する。(c) `skills-lock.json` の再検証（`verify_lock_file_after_run`）は `LOCK_FILE_COMPROMISED=1` で、symlink を `rm` で除去（リンク先は辿らない）してから checkout で regular file として書き戻す。symlink 以外の想定外の実体には一切触らず、手動復旧を案内して非ゼロ終了する。(b)(c) はどちらもループ全体を止める。

**検出の限界**: 残る盲点は `.git/index` のファイルとしての書き込み（論理状態は `index_state_signature` が検出する）と `.git/index.lock` 自体に限られる。`.git` の大半を署名対象にした代償として、同期実行中の並行 git 操作が誤検知で同期を止め得る（fail-closed 側）。既存 ignored ファイルの上書き・削除はバックアップとの比較で検出して復元する（成功経路は警告して継続、復元失敗時だけバックアップを保全して停止）。各防御の全文は `references/write-scope-defense.md` にある。

## 注意事項

- **全スキル sync での途中却下**: 1 スキルずつ承認・stage するため、途中で却下しても承認済みスキルの stage は保持される。全スキル処理後に一括コミットする
- **同期実行中は並行 git 操作（他 worktree 含む）をしない**: `.git` 配下の変動が署名不一致（誤検知）になり同期が停止し得る（fail-closed 側）。誤検知したら並行操作を止めて再実行する
- **スコープ外書き込みの検出はループ全体を停止する**（`exit 1`）。承認・stage 済みの他スキル分が index に残るので、`git status` を確認してコミットか `git reset` かを判断する。実行できない構成（linked worktree・symlink の許可先など）は npx 実行前に停止するので、通常構成へ直して再実行する。既存 ignored ファイルの変更は実行前バックアップから自動復元し、復元に失敗したらバックアップディレクトリ（パスはエラーメッセージに表示）を残して停止する
- **`skills-lock.json` は実行前 clean 前提で全体をステージする**（部分ステージは現実的でない。Step 1 の事前ガードで混入を防ぐ）。編集するのはルートの `skills-lock.json` だけで、submodule 配下には触らない
- **source 完全一致検証（必須）**: `OWNER/REPO` へ正規化し、`Fandhe-AI/<repo>` に完全一致しないエントリは skip する（`contribute-skill` と同じ安全弁。前方一致は `../` が通過するため使わない）
- **`npx skills add --yes` は上書き確認をスキップする**: upstream に破壊的変更がある場合は `git diff` で内容を必ず確認する
- **新スキルの取扱い**: ローカルに存在するが upstream に未登録のスキル（`contribute-skill`, `sync-skills-lock` 自身など）は、upstream マージ後に登録する。マージ前に `computedHash` を書き込まない
- **Step 5 のプレビューは index を変更しない**: 未追跡ファイルの表示は `git add -N` ではなく `git diff --no-index` を使う。Step 6 の拒否が index からの `git checkout --` で承認済み他スキルの hash を復元する設計と、i-t-a エントリが干渉するため
- **local patch の保護（checker を持つリポジトリでは必須）**: npx 前の checker（Step 4）→ 承認前の再適用・最終検証（Step 5.5）→ 成功時のみ stage（Step 7）の順を省略しない。local patch が欠けた状態を stage・commit しない。durable patch（`scripts/local-patches/`）は承認・stage・却下で同じ集合として扱い、`computedHash` は upstream 版の値を維持する

各項目の原文は `references/preconditions-and-notes.md` にある。

## ユーザーへの確認と承認

ユーザーに確認し、明示的な返答を待つ。選択肢は番号付きで示す。「skills-lock を同期して」等、このスキルを起動する依頼そのものは、この確認の承認にならない。起動時の指示にこの確認を省くことの明示（例: 「確認なしでコミットまで進めて」）が含まれている場合に限り、確認を省いて続行してよい。承認が無く対話もできない環境（非対話実行）では、書き込み・実装をせず確認事項を報告して止める。ただし Step 6 の時点では `npx skills add` が作業ツリーを書き換え済みのため、Step 6 で承認が無いときは契約範囲を戻してから（`restore_contract_scope`）、確認事項を報告して止める。

| Step | 確認内容 | 起動時の承認で省略 |
|------|---------|------------------|
| Step 3 | `source` が `Fandhe-AI/<repo>` に一致しないエントリの skip と警告 | 不可（安全弁による中止） |
| Step 4 | checker スクリプトの由来・内容・blob hash を提示して実行を承認する | 不可（未レビューのコード実行を防ぐ安全上の確認。Step 4 冒頭の確認を参照） |
| Step 4 | スコープ外書き込み検出・clean ガード不成立による停止 | 不可（安全弁による中止） |
| Step 6 | スキルごとの「この更新を適用してよいか」 | 可（更新の適用を明示承認している場合） |
| Step 8 | 承認済みスキルをまとめてコミットしてよいか | 可（コミットまでの明示承認がある場合） |

安全上の確認は起動時の承認でも省けない。検出時は必ず止めて報告する。

## sandbox 環境での実行

このスキルはネットワーク越しの GitHub 操作（`npx skills add` による上流リポジトリの取得等）を必須とする。該当コマンドはコマンド単位で sandbox 無効にして実行する。ネットワーク遮断を解除できない環境では実行できない。`.git`（`git add`・`git commit`・`git checkout`）と `.agents/skills/`・`skills-lock.json` へ書き込むため、`npx` のキャッシュ（ホーム配下）にも書き込む。`.git`・`.agents` が読み取り専用の sandbox（Codex の既定）では書き込みに失敗する。Codex の対話セッションでは承認による昇格を求める。`codex exec` では昇格要求が出ないため、書けなかったことを報告して止める。その場合は「`.git` を書き込み可にした permissions プロファイルで実行し直す」か「ユーザーが自分で実行する」を案内する。

## 検証

コミット後、以下で完了を確認する。

```bash
# skills-lock.json が更新済みであることを確認
git show HEAD -- skills-lock.json | grep computedHash

# 差分なし（sync 完了）を確認
git status --porcelain skills-lock.json
```

- コミットに sync 対象スキルの `computedHash` 更新が含まれること
- ステージ・未ステージに残留変更がないこと

### 未追跡ファイル可視化の手動回帰確認

Step 5 のプレビュー部を変更したときは、npx を実行せずに未追跡ファイルを模擬して、フラットファイルと新規サブディレクトリの両方がフルパスで表示されることを確認する（手順は `references/manual-regression.md`。サブディレクトリは `git clean -fdn` の出力との前方一致で照合する）。

## 既存スキルとの関係

- `contribute-skill` でスキル改修が upstream にマージされた後に本スキルを実行する運用を推奨
- `create-commit` の Conventional Commits を踏襲（Step 8）
- 実行可能コマンド集として `scripts/skills-lock-update.sh` を参照
