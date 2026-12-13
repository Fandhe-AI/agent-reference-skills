#!/usr/bin/env bash
# worktree-remove.sh — worktree の破棄・掃除を、確認と削除を同じプロセスで決定的に行う
# 使い方（通常は run-verified.sh 経由。ホストがコマンドを組み立て、掃除エージェントが 1 回実行する）:
#   bash worktree-remove.sh remove --mode superseded --path <worktree>
#   bash worktree-remove.sh remove --mode discard [--path <worktree>] [--branch <branch> --base <base>] [--head <40 桁の sha>] [--expect-branch <branch>] [--require-missing]
#   bash worktree-remove.sh remove --mode ephemeral --path <worktree> --head <40 桁の sha> [--exclude <保護パス>]...
#   bash worktree-remove.sh sweep --file _/issue-trees/N.json     （標準入力: 削除候補のパスの JSON 配列）
#   bash worktree-remove.sh check-absent --path <worktree> [--repo-root <メイン worktree>]   （読み取り専用: そのパスが不在かだけを観測する）
# 役割: 登録の確認 → lock の扱い → 汚れの確認 → 削除 → ブランチ削除を固定のコマンド列にし、確認した状態のまま削除する
#   superseded  マージ済み・置き換え済み・最終スイープ。汚れていても --force で消す（汚れの行数を結果に記録）。ただし初期化済み submodule があれば保持する（中を観測しないので未記録の変更が無いと言えない）
#   discard     Recover の破棄・継続。汚れ・初期化済み submodule があれば保持する（--force なし）。--branch があれば worktree が無くなったあとでブランチも消す（消す前の先頭 sha を出す。base と同名は消さない）。結びつけの引数は、削除の前に同じプロセスで照合し、違えば何も消さない:
#     --path + --branch は worktree の HEAD が --branch と一致すること / --expect-branch は同じ照合だけでブランチは消さない（--path が要る・--branch と併用しない） / --head <sha> は HEAD のコミットが一致すること（マージ済み PR の head との一致で未 push のコミットが無いことを確かめる。squash は base との差分で見分けられない）/
#     --require-missing は実体がまだ無いときだけ消す（check-absent が prunable と言ったあとにパスへ worktree が作り直される TOCTOU で、実体のある worktree を消さない。--branch / --head / --expect-branch と併用しない）
#   ephemeral   merged 確定後の review・pr-create の worktree。detached・HEAD が --head と一致・汚れなし・初期化済み submodule なしのときだけ消す（--force なし。ブランチ上は一致しても保持）。--exclude（複数可）は実体のパスで照合する保護パス。--branch・--base・--expect-branch・--require-missing は取らない。詳細: references/script-trust-model.md
#   sweep       ラン終了時の残骸回収。候補ごとに superseded と同じ規則で消す。状態ファイルが failed / blocked / monitoring のイシューに記録した worktree・登録されていないパス・メイン worktree は消さない。保持の照合は、記録も候補も字面の正規化と実在する祖先を実体にした形の両方で大小を畳んで行う。状態ファイルを読めなければ何も消さない
#   check-absent  削除を一切しない不在専用の確認（人が worktree を手で消した後の再実行で、状態の worktree 記録を捨ててよいかの根拠）。`git worktree list --porcelain` の読み取りとパスの実在の観測だけ。--path は正規化してから照合する。大小だけが違う登録と一致するときは unknown。--repo-root（無ければ最寄りの実在する祖先）の属するリポジトリとカレントの共通 git ディレクトリが違う・求められないときも unknown
#     absent = 登録もパスも無い / prunable = 登録だけ残り実体が無い（lock なし・ブランチ上。登録の掃除はこのモードでしない。ホストが remove --mode discard --path <旧パス> で登録だけ片づける）。ホストが不在として扱うのはこの 2 語だけ。ほかは保全側: prunable-detached（登録だけ残り detached または HEAD 0000…。登録がコミットの唯一の参照かもしれない）/ prunable-locked / present / unregistered-present / main / unknown
# 付属 worktree の中の git: このスクリプトはサンドボックスの外で直接実行され得る。付属 worktree と <共通>/worktrees/<名前>/ はエージェントが書けるので、素の git を呼ぶと偽の共通ディレクトリ・config.worktree の core.fsmonitor などのコマンドを実行させられる。worktree の中で git を呼ぶ前に wr_gitlink_check（.git が通常ファイルで 1 行の gitdir・その実体が <カレントの共通>/worktrees/<名前>・commondir が共通ディレクトリ・逆向きの gitdir が worktree の .git・config.worktree が無い）をファイルの読み取りだけで行い、
#       通らなければ git を呼ばず retained-broken にする。削除（unlock・remove）の直前にももう一度照合し、<共通>/worktrees/ の下にシンボリックリンクがあれば remove・prune をしない（リンク先の中身を消す）。worktree の git には --no-optional-locks -c core.fsmonitor=false を付け、submodule の中へは降りない（--ignore-submodules=all。初期化済みは保持）。
#       信頼する共通ディレクトリはカレントの worktree から wr_main_common が求める（メインの .git の実体、または照合に通るカレントの付属 worktree の共通ディレクトリ）。カレントのリポジトリに対する最初の git より前にファイルだけで求め（wr_trust_cwd）、求められなければカレントのリポジトリでも git を呼ばず、付属 worktree の中の git・remove・prune・ブランチの削除もしない
# 汚れの確認: `git -c core.excludesFile= status --porcelain=v2 -uall --ignore-submodules=all`（利用者の status.showUntrackedFiles やグローバルの除外に左右されない）。.gitignore と .git/info/exclude の ignore 対象（node_modules・dist 等）は数えず中身ごと消える（--ignored は見ない）。--ignore-submodules=all が隠す未初期化 submodule の gitlink だけの変更は `git diff-index --cached --raw --ignore-submodules=none <HEAD>` の gitlink の行（wr_count_gitlink_raw）を足す。残る限界は references/script-trust-model.md
# lock: Claude Code の形（`claude agent|session <名前> (pid N)` と `… (pid N start <LC_ALL=C TZ=UTC ps -o lstart= の出力>)`）で、そのプロセスが死んでいる（kill -0 が ESRCH・自己確認の通った ps -p が「無い」・/proc が見える環境で /proc/<pid> が無い、のうち 1 つ以上が肯定的に「存在しない」と言い、どれも「存在する」と言わない。EPERM は存在扱い）か、start が現在の値と一致しない（pid の再利用）ときだけ外す。
#       観測できない・エラー・判定不能は生存扱い。それ以外の lock は外さず保持して結果に記録する。この pid はセッション（メインの claude プロセス）の pid なので、同じセッションの中から実行すると lock は常に生存と判定されて保持になる
# --branch の削除: ブランチを持つ実体の無い登録が残っていると git branch -D が used by worktree で拒否する。全体の prune に頼らず、その登録だけを remove_one（同じ確認・同じ許可形の git worktree remove）で 1 件消してからブランチを消す。lock あり・detached・HEAD 0000… は保持の語を holder に記録してブランチも残す（keep）。実体のある別の worktree が持つブランチは触らない。
#       後始末の remove_one は unregistered ガード付きで、さらに --require-missing と同じ結びつけ（第 6 引数 1）で実体の有無を削除の直前に読み直す: 作り直された worktree は retained-present（読めなければ retained-unobservable）、登録の無い実体は retained-unregistered、lock ありは pid の生死を問わず unlock せず retained-locked を holder に記録し、何も消さずブランチも残す。unlock を走らせるのは結びつけの無い呼び出しだけ（lock の読み取りから unlock までの間に作り直された worktree の lock を外す窓を構造でなくす）。
#       登録が読み直しで消えて holder_free にするときも、同じプロセスでパスの不在を確かめ、観測できなければ keep。後始末の結果は --path の結果（worktree・dirty・unlocked）を上書きせず結果の holder に出る（removed / retained-… / failed。後始末をしたときだけ）。holder が removed でなければブランチは keep で、discard の ok は false。実体の無いパスは実体のパス（祖先のシンボリックリンクを解決した形）でも照合する。大小だけ違う綴りは一致させない（大小を区別する FS では別の場所を消しかねない）
# 受容する限界（確認と削除の窓）: (1) git には確認と削除を原子的に行う手段が無い。(2) 最終の観測（--require-missing / 後始末の読み直し）は唯一の変更コマンド git worktree remove の直前に置き、この結びつけがあるときは unlock をしないので、最終の観測と remove の間に別の変更コマンドは挟まらない。unlock が走るのは結びつけの無い呼び出し（superseded・結びつけ無しの discard・sweep）だけで、それらは「実体が無い」ことを前提にしない。
#   (3) 有無を観測できない登録（親を検索・読み取りできない）があるプロセスでは全体の prune をしない（prune はその登録を不在と扱って落とす）。(4) 並行するプロセスがナノ秒単位で作り直すなど、上記以外の窓は受容する。(5) 後始末の retained-unregistered はそのプロセスの中でしか効かず、結果の行はパスを返さないので、ホストが知らないパスの holder は次の `discard --branch`（--path なし）でブランチを消し得る。--path に登録の無い実体を渡せば --branch つきでも retained-unregistered で保持するので、ホスト経由（Recover の discard）は次のランでも効く
# prune: 全体の `git worktree prune` は safe_prune の 1 か所だけが呼ぶ。remove で何かを消したとき（--path を removed にした、または後始末で登録を消した）、sweep で候補を 1 件でも消したときだけ呼ぶ（何も消さなかった・保持・failed・--path なしのブランチだけの discard では呼ばない）。呼ぶときも、実体の無い登録のうち detached または HEAD 0000… のもの（コミットの唯一の参照かもしれない）か、有無を観測できない登録（wr_path_state が unknown）が 1 件でもあれば全体をスキップする（prune は対象を絞れない。登録が残るだけで結果の語は変わらない）。原因の登録の件数（重複なし）は結果の pruneSkipped（0 のときは出さない）
# 自衛: メイン worktree（porcelain の先頭エントリ・実体のパスの一致）、登録されていないパス、カレントがその中にあるパスは消さない。rm の再帰削除は持たない（git worktree remove が消せなかったものは保持して報告する）
# 出力: 標準出力の最後の 1 行が `WORKTREE_REMOVE_RESULT {json}`。値は固定語彙と件数のみ（パスは sweep の removed だけで、検証済みの候補のパスに限る）。結果を出せたら削除の失敗や保持を含め exit 0。保持の語:
#   main / cwd = メイン worktree・カレントがその中（消さない）/ retained-branch-mismatch = --path と --branch（または --expect-branch）で worktree の HEAD が違う（detached を含む）/ retained-head-mismatch = --head と HEAD のコミットが違う（読めない・unborn を含む。毎ラン再試行させない決定的な状態）/
#   retained-unregistered = --head・--expect-branch・--branch・--require-missing のいずれかを --path と一緒に与えたとき、登録が無いのに実体がある（未 push の作業が残るかもしれない。--branch つきならブランチも残す。--path なしの --branch だけ・superseded・sweep は従来どおり not-registered）/ retained-present = --require-missing で登録も実体もある /
#   retained-protected = ephemeral で --path が --exclude の保護パスと（実体のパスでも）一致 / retained-branch = ephemeral でブランチ上の worktree（実体の無い登録を含む。消さない）/
#   retained-detached = --head を与えたとき HEAD が一致しても detached、または実体の無い登録が detached・HEAD 0000… で lock なし（登録がコミットの唯一の参照かもしれず、superseded・discard・sweep のすべてで消さない）/ retained-unobservable = 観測に失敗した（git status 自体の失敗・--head 指定時の HEAD の一過性の読み取り失敗・登録が無くパスの有無を確かめられない）。何も消さず、ホストは次のランで再試行する /
#   retained-broken = git の対象が worktree 自身でない（.git の破損・wr_gitlink_check の不一致・toplevel の不一致・管理ディレクトリのシンボリックリンク）。決定的な状態なのでホストは記録する側（rev-parse の一過性の失敗と区別できないときもこちらへ倒す）。retained-dirty / retained-head-mismatch / retained-broken は観測した結果の保持で、retained-unobservable は観測できなかったという別の語
#   branchSha は消す前（または消さなかった）ブランチの先頭 sha で、ブランチの削除に失敗したとき（failed）は空。
#   check-absent: remove と同じ形で mode が check-absent、worktree が上の語、branch は none、dirty は 0、retained は absent・prunable 以外で true
#   remove: {"ok":bool,"mode":"…","worktree":"removed|not-registered|skipped|main|cwd|retained-dirty|retained-broken|retained-submodule|retained-locked|retained-branch-mismatch|retained-head-mismatch|retained-branch|retained-protected|retained-detached|retained-unregistered|retained-unobservable|failed",
#            "branch":"none|deleted|absent|keep-base|keep|failed","branchSha":"<40 桁 | 空>","dirty":N,"unlocked":bool,"retained":bool[,"holder":"removed|retained-…|failed"][,"pruneSkipped":N]}
#   sweep:  {"ok":true,"mode":"sweep","removed":["…"],"retained":N,"skipped":N,"failed":N,"reason":"…"[,"pruneSkipped":N]}（reason は空 / state-unreadable / invalid-input。後 2 者では何も消さない）
# 終了コード: 0 結果の行を出力した / 2 使い方の誤り（結果の行なし）/ 3 git・jq が無い。互換: macOS（BSD userland・bash 3.2）と Linux（GNU・busybox）

set -u
unset POSIXLY_CORRECT
# 環境の GIT_DIR などが残っていると、git の対象が引数のパスでなく環境の指すリポジトリになる（wr_repo_matches が誤って一致し、登録を見落として absent を返し得る）
unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE
LC_ALL=C
export LC_ALL

command -v git >/dev/null 2>&1 || { echo "worktree-remove: git が無い" >&2; exit 3; }
script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 3
# shellcheck source=lib/worktree-remove-lib.sh
. "${script_dir}/lib/worktree-remove-lib.sh" || exit 3

# 信頼する共通 git ディレクトリ（カレントの worktree から wr_main_common が求めたもの）。付属 worktree の中で git を呼ぶ前に、その worktree の .git・commondir・gitdir を
# これとファイルの読み取りだけで照合する（wr_gitlink_check）。カレントのリポジトリに対する最初の git より前に、ファイルだけで求める（wr_trust_cwd）。
# 求められないときは空で、カレントのリポジトリでも付属 worktree の中でも git を呼ばない（remove・sweep は保持、check-absent は unknown、ブランチは消さない）
wr_trust_cwd

usage() {
  echo "使い方: worktree-remove.sh remove --mode (superseded|discard|ephemeral) [--path P] [--branch B --base BASE] [--head SHA] [--expect-branch B] [--require-missing] / sweep --file _/issue-trees/N.json（候補は標準入力）/ check-absent --path P [--repo-root R]" >&2
  [ $# -eq 0 ] || echo "worktree-remove: $1" >&2
  exit 2
}

cmd=${1:-}
[ $# -gt 0 ] && shift
case "${cmd}" in
  remove | sweep | check-absent) ;;
  *) usage "サブコマンドは remove か sweep か check-absent" ;;
esac

mode=""
path=""
branch=""
base=""
head=""
head_set=0
expect_branch=""
expect_set=0
require_missing=0
file=""
repo_root=""
repo_root_set=0
# --exclude（ephemeral 専用・複数可）で渡された保護パスを改行区切りで持つ
excludes=""
while [ $# -gt 0 ]; do
  case "$1" in
    --mode | --path | --branch | --base | --head | --expect-branch | --file | --repo-root | --exclude)
      [ $# -ge 2 ] || usage "$1 に値が無い"
      case "$1" in
        --exclude) excludes="${excludes}${2}"$'\n' ;;
        --mode) mode=$2 ;;
        --path) path=$2 ;;
        --branch) branch=$2 ;;
        --base) base=$2 ;;
        --head) head=$2; head_set=1 ;;
        --expect-branch) expect_branch=$2; expect_set=1 ;;
        --file) file=$2 ;;
        --repo-root) repo_root=$2; repo_root_set=1 ;;
      esac
      shift 2
      ;;
    --require-missing)
      require_missing=1
      shift
      ;;
    *) usage "未知の引数: $1" ;;
  esac
done

# 1 件の worktree を調べて消す（または保持する）。結果は T_WT / T_DIRTY / T_UNLOCKED に入る
T_WT=""
T_DIRTY=0
T_UNLOCKED=false
# $1 = モード、$2 = パス、$3 = 結びつけるブランチ（discard の --branch。空 = 結びつけない）、$4 = 結びつける HEAD の sha（discard の --head。空 = 結びつけない）、
# $5 = 1 のとき、登録が無いのに実体のパスがあるものを retained-unregistered にする（discard の --head / --expect-branch / --require-missing。空 = not-registered のまま）
# $6 = 1 のとき、実体が無いときだけ消す（discard の --require-missing と --branch の後始末。実体がある・lock ありは何も消さず、unlock もしない。lock は pid の生死を問わず retained-locked）
remove_one() {
  local m=$1 path=$2 expect=${3:-} expect_sha=${4:-} unreg_guard=${5:-0} req_missing=${6:-0} wt_sha wt_head wt_full wt_sym_rc sr_rc wt_unborn lreal list top real cwd_real plan lockact alive cur_start status_out ls_out sub_init gd gl_base gl_raw rc kmsg krc kw pw pself pout prc xw
  T_WT=""
  T_DIRTY=0
  T_UNLOCKED=false
  # 字面を正規化してから使う（末尾の / と /.・連続する /・途中の /./。.. は入力検証が拒否済み）。remove は実体の無いパスを自分では
  # 解決せず、登録の字面と比べるので、正規化しない綴りで指すと登録を見つけても消せない
  path=$(wr_norm_path "${path}")
  # 信頼する共通ディレクトリが無ければ、カレントのリポジトリの一覧も取らずに保持する（カレントの .git が偽なら、一覧の git もその偽の config を読む）
  if [ -z "${TRUSTED_COMMON}" ]; then T_WT=retained-broken; return 0; fi
  list=$(git worktree list --porcelain 2>/dev/null) || { T_WT=failed; return 0; }
  wr_find_entry "${list}" "${path}"
  if [ "${WR_REGISTERED}" != 1 ] && [ ! -e "${path}" ] && [ ! -L "${path}" ]; then
    # 実体の無いパスは字面のままでは登録（実体のパス）と照合できない（祖先がシンボリックリンクのとき）。check-absent と同じく、実在する祖先を実体にした形でも探す。
    # 一致したらそのパスで以降を進める（git worktree remove は実体の無いパスを自分では解決しない）。大小だけ違う綴りは一致させない（大小を区別する
    # ファイルシステムでは別の場所を消しかねない。照合できないなら従来どおり not-registered）
    lreal=$(wr_loose_real "${path}")
    wr_find_entry "${list}" "${lreal}"
    if [ "${WR_REGISTERED}" = 1 ]; then path=${lreal}; fi
  fi
  # ephemeral: 保護パス（--exclude）と実体のパスでも照合する。ホストの字面の照合は祖先のシンボリックリンク経由の別名を見分けられないので、削除するこのプロセスで比べる
  if [ "${m}" = ephemeral ] && [ -n "${excludes}" ]; then
    xw=$(wr_loose_real "${path}")
    while IFS= read -r pw; do
      [ -n "${pw}" ] || continue
      if [ "$(wr_norm_path "${pw}")" = "${path}" ] || [ "$(wr_loose_real "${pw}")" = "${xw}" ]; then T_WT='retained-protected'; return 0; fi
    done <<<"${excludes}"
  fi
  if [ "${WR_MAIN}" = 1 ]; then T_WT=main; return 0; fi
  if [ "${WR_REGISTERED}" != 1 ]; then
    # 登録は無いが実体のパスがある（登録だけが失われたチェックアウト）。--head / --expect-branch を結びつけられた discard で『登録が無い = もう無い』と返すと、ホストは消えたものとして
    # 追跡から外す。未 push の作業が残っているかもしれないので、その結びつけがあるときは保持の語（記録対象）で返す。結びつけの無い呼び出し（superseded・sweep・後始末）は従来どおり not-registered。
    # 実体の有無を確かめられないとき（祖先を検索・読み取りできず stat が失敗する）は、読めない親の下の実体が『無い』ように見える。
    # 『もう無い』と言えないので、モードを問わず retained-unobservable（何も消さない・追跡から外さない）で返す。判定は check-absent / --require-missing と同じ wr_path_state
    if [ "$(wr_path_state "${path}")" = unknown ]; then T_WT='retained-unobservable'; return 0; fi
    if { [ "${m}" = discard ] || [ "${m}" = ephemeral ]; } && [ "${unreg_guard}" = 1 ] && { [ -e "${path}" ] || [ -L "${path}" ]; }; then T_WT='retained-unregistered'; else T_WT='not-registered'; fi
    return 0
  fi
  # --require-missing: 確認と削除を同じプロセスで行う。登録があるのに実体が（もう）ある = check-absent のあとに作り直された worktree かもしれないので消さない
  if [ "${req_missing}" != 0 ]; then
    case "$(wr_require_missing_check "${path}")" in
      ok) ;;
      unobservable) T_WT='retained-unobservable'; return 0 ;; # 有無を確かめられない（読めない親など）。「無い」と言えないので消さない
      *) T_WT='retained-present'; return 0 ;;
    esac
  fi
  real=$(wr_real "${path}")
  cwd_real=$(pwd -P)
  case "${cwd_real}/" in
    "${real}/"*) T_WT=cwd; return 0 ;; # カレントがこの worktree の中（自分が居る場所は消さない）
  esac

  # lock: agent の形で pid が死んでいるときだけ外す
  lockact=none
  if [ "${WR_LOCKED}" = 1 ]; then
    alive=1
    if wr_lock_pid "${WR_LOCK_REASON}"; then
      # 死亡は「存在しない」と肯定的に言えたときだけ確定する。EPERM・ps の不在や失敗・/proc の不在・未知のエラーは生存扱い（保持）
      kmsg=$(builtin kill -0 "${WR_LOCK_PID}" 2>&1 >/dev/null) && krc=0 || krc=$?
      kw=$(wr_kill_class "${krc}" "${kmsg}")
      # ps は自己確認（自分の pid が見える）が通ったときだけ根拠に使う。終了コード 1・出力空のときだけ「存在しない」
      pself=$(ps -p "$$" -o pid= 2>/dev/null) || pself=""
      pout=$(ps -p "${WR_LOCK_PID}" -o pid= 2>/dev/null) && prc=0 || prc=$?
      pw=$(wr_ps_class "${pself}" "${prc}" "${pout}")
      # /proc は Linux のみ。/proc/self が見えるときだけ「無い」を根拠にする
      xw=unavailable
      if [ -d /proc/self ]; then
        if [ -d "/proc/${WR_LOCK_PID}" ]; then xw=present; else xw=absent; fi
      fi
      if [ "$(wr_pid_state "${kw}" "${pw}" "${xw}")" = dead ]; then alive=0; fi
      # start つきの lock: 生きているプロセスの開始時刻が lock に書かれた値と違えば、pid が再利用された別のプロセス（= lock した側は死んでいる）。
      # ps が無い・失敗・出力が空のときは観測できないので生存扱いのまま（保持側）
      if [ "${alive}" = 1 ] && [ -n "${WR_LOCK_START}" ]; then
        cur_start=$(LC_ALL=C TZ=UTC ps -o lstart= -p "${WR_LOCK_PID}" 2>/dev/null) || cur_start=""
        if [ -n "${cur_start}" ] && ! wr_start_matches "${cur_start}" "${WR_LOCK_START}"; then alive=0; fi
      fi
    fi
    lockact=$(wr_lock_action 1 "${WR_LOCK_PID}" "${alive}")
    if [ "${lockact}" = retain ]; then T_WT='retained-locked'; return 0; fi
    # --require-missing / --branch の後始末（req_missing が 0 でない）は lock を外さない（pid の生死を問わない。check-absent の prunable は lock なしだけ。lock ありの登録は
    # 外付けの一時的な未接続かもしれない）。呼び出しの前半で取った lock の読み取りに基づく unlock が、その間に同じパスへ作り直された worktree の lock を外す窓を、構造でなくす
    # （unlock が走るのは req_missing=0 のときだけで、その経路には最終確認が無い）
    if [ "${req_missing}" != 0 ]; then T_WT='retained-locked'; return 0; fi
  fi

  # 実体の無い登録で、detached または HEAD が 0000…（ブランチ ref が無い）ものは、登録がそのコミットの唯一の参照かもしれない（消すと到達不能になる）。
  # 消さずに保持する（superseded・discard・sweep のすべて。lock を外すのもこの確認のあと）。ブランチ上の登録は HEAD をブランチ ref が持つので失うものが無い
  if [ ! -e "${path}" ] && [ ! -L "${path}" ] && [ "${WR_DETACHED}" = 1 ]; then T_WT='retained-detached'; return 0; fi
  # ephemeral は実体を観測できないブランチ上の登録を消さない（全条件を同じプロセスで確かめられない）
  if [ "${m}" = ephemeral ] && [ ! -e "${path}" ] && [ ! -L "${path}" ]; then T_WT='retained-branch'; return 0; fi

  # 汚れの確認。実体があるときだけ。git の対象がこの worktree 自身であることを確かめる（.git が壊れていると git は親のリポジトリを
  # 見てしまい、メインの status を読んでしまう）
  WR_DIRTY=0
  WR_SUB_DIRTY=0
  sub_init=0
  wt_head=""
  wt_sha=""
  wt_unborn=0
  wt_sym_rc=128
  if [ -d "${path}" ]; then
    top=""
    gd=""
    # git を呼ぶ前に、.git・commondir・gitdir をファイルの読み取りだけで照合する（偽の共通ディレクトリの config を git に読ませない）。通らなければ git を呼ばない
    if wr_gitlink_check "${path}" "${TRUSTED_COMMON}"; then
      gd=${WR_GITDIR}
      top=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" rev-parse --show-toplevel 2>/dev/null) || top=""
    fi
    if [ -z "${top}" ] || [ "$(wr_real "${top}")" != "${real}" ]; then
      # git の対象がこの worktree 自身でない（.git の破損・照合の不一致・toplevel の不一致）。読み直しても変わらない決定的な状態なので retained-broken（記録する側）。
      # rev-parse の一過性の失敗もここへ入るが、区別できないときは恒久側へ倒す（毎ラン再試行して closed 後始末の枠を食い続けるより、記録して人に見せる）
      WR_DIRTY=-2
    elif ls_out=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" ls-files -s 2>/dev/null) &&
      status_out=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" -c core.excludesFile= status --porcelain=v2 -uall --ignore-submodules=all 2>/dev/null); then
      # submodule の中へは降りない（--ignore-submodules=all）。その config はエージェントが書ける場所にあり、中へ降りる git がそこのコマンドを実行し得る。
      # 実体のある submodule は数えて保持する（下の sub_init）
      wr_count_status "${status_out}"
      # この worktree が実際に指すブランチ（toplevel がこの worktree 自身だと確かめた後に、削除と同じプロセスで読む）
      wt_head=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" symbolic-ref -q --short HEAD 2>/dev/null) || wt_head=""
      # 終了コードは ephemeral の detached 判定用（0 = ブランチ上・1 = detached・それ以外 = 観測不能）
      wt_sym_rc=0
      wt_full=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" symbolic-ref -q HEAD 2>/dev/null) || { wt_sym_rc=$?; wt_full=""; }
      wt_sha=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" rev-parse -q --verify 'HEAD^{commit}' 2>/dev/null) || wt_sha=""
      # コミットを読めなかった理由の見分け: HEAD が指す ref（フル名。refs/heads の外を指す HEAD も同じに扱う）が無いと git が終了コード 1 で言ったときだけ unborn（決定的）。
      # ref はあるのに読めない・show-ref 自体が別の理由で失敗した（1 以外）ときは unborn にせず、一過性の観測失敗（retained-unobservable）として残す
      if [ -z "${wt_sha}" ] && [ -n "${wt_full}" ]; then
        sr_rc=0
        git --no-optional-locks -c core.fsmonitor=false -C "${path}" show-ref --verify -q "${wt_full}" >/dev/null 2>&1 || sr_rc=$?
        if [ "${sr_rc}" -eq 1 ]; then wt_unborn=1; fi
      fi
      # 未初期化 submodule の gitlink だけの変更（index での付け替え・追加・削除）は --ignore-submodules=all の status に出ない。
      # 汚れに数えないと discard は素の git worktree remove に拒まれて failed になる。index と HEAD の木（コミットが無ければ空の木）を
      # 比べた gitlink の差を汚れに足す（--cached は index と木だけを読み、submodule の中へは降りない）。比べられなければ確認不能。
      # 空の木と比べるのは unborn と決まったときだけ（コミットを一過性に読めなかっただけなら、全 gitlink を変更と数えず確認不能にする）
      gl_base=${wt_sha}
      if [ -z "${gl_base}" ] && [ "${wt_unborn}" = 1 ]; then
        gl_base=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" hash-object -t tree /dev/null 2>/dev/null) || gl_base=""
      fi
      if [ -n "${gl_base}" ] &&
        gl_raw=$(git --no-optional-locks -c core.fsmonitor=false -C "${path}" diff-index --cached --raw --no-renames --no-ext-diff --ignore-submodules=none "${gl_base}" 2>/dev/null); then
        WR_DIRTY=$((WR_DIRTY + $(wr_count_gitlink_raw "${gl_raw}")))
      else
        WR_DIRTY=-1
      fi
      # 初期化済み submodule（index の gitlink のうち作業ツリー側に .git があるもの。git submodule status は中へ降りるので使わない）と、
      # この worktree 専用の modules ディレクトリ（deinit 後もコミットが残り得る。照合済みの git ディレクトリの下を読む）
      sub_init=$(wr_count_populated "${path}" "${ls_out}")
      if [ -d "${gd}/modules" ] && [ -n "$(ls -A "${gd}/modules" 2>/dev/null)" ]; then sub_init=$((sub_init + 1)); fi
    else
      WR_DIRTY=-1 # git status コマンドそのものの失敗（一過性になり得る）
    fi
  fi
  T_DIRTY=${WR_DIRTY}
  if [ "${T_DIRTY}" -lt -1 ]; then T_DIRTY=-1; fi
  plan=$(wr_plan "${m}" "${WR_DIRTY}" "${WR_SUB_DIRTY}" "${sub_init}")
  case "${plan}" in
    retain-dirty) T_WT='retained-dirty'; return 0 ;;
    retain-unobservable) T_WT='retained-unobservable'; return 0 ;;
    retain-broken) T_WT='retained-broken'; return 0 ;;
    retain-submodule) T_WT='retained-submodule'; return 0 ;;
  esac
  # discard で --branch を結びつけられた worktree は、その HEAD が --branch と一致するときだけ消す（呼び出し側が別のブランチ名を渡しても、
  # 無関係な worktree とそのブランチを消さない。worktree もブランチも残る）。実体が無い worktree（dead）は読めないので従来どおり
  if [ "${m}" = discard ] && [ -d "${path}" ] && [ "$(wr_branch_check "${expect}" "${wt_head}")" != ok ]; then T_WT='retained-branch-mismatch'; return 0; fi

  # --head を結びつけられた worktree は、HEAD のコミットが一致するときだけ消す（マージ済み PR の head に無いコミット = 未 push の作業を守る）。
  # 実体が無い worktree（dead）は読めない・失う作業も無いので従来どおり
  if [ "${m}" = discard ] && [ -n "${expect_sha}" ] && [ -d "${path}" ]; then
    case "$(wr_head_check "${expect_sha}" "${wt_sha}" "${wt_head}" "${wt_unborn}")" in
      ok) ;;
      retain-detached) T_WT='retained-detached'; return 0 ;;
      retain-unobservable) T_WT='retained-unobservable'; return 0 ;;
      *) T_WT='retained-head-mismatch'; return 0 ;;
    esac
  fi

  # ephemeral: detached を肯定的に観測し（symbolic-ref の終了コード 1）、HEAD が --head と一致するときだけ消す
  if [ "${m}" = ephemeral ]; then
    case "$(wr_ephemeral_check "${expect_sha}" "${wt_sha}" "${wt_sym_rc}")" in
      ok) ;;
      retain-branch) T_WT='retained-branch'; return 0 ;;
      retain-unobservable) T_WT='retained-unobservable'; return 0 ;;
      *) T_WT='retained-head-mismatch'; return 0 ;;
    esac
  fi

  # 変更コマンド（unlock・remove）の直前の照合。<共通>/worktrees/ の下にシンボリックリンクがあると、git worktree remove は登録のディレクトリの
  # リンク先の中身を消す。実体があるときは .git・commondir・gitdir をもう一度照合する（上の観測から削除までの間の差し替え。--force なしの remove は
  # 中で git status を走らせる）。どちらも通らなければ何も変えず retained-broken
  if [ "$(wr_admin_links "${TRUSTED_COMMON}")" != 0 ] || { [ -d "${path}" ] && ! wr_gitlink_check "${path}" "${TRUSTED_COMMON}"; }; then
    T_WT='retained-broken'
    T_DIRTY=-1
    return 0
  fi
  rc=0
  if [ "${lockact}" = unlock ]; then
    git -c core.fsmonitor=false worktree unlock -- "${path}" >/dev/null 2>&1 || rc=$?
    if [ "${rc}" -ne 0 ]; then T_WT='retained-locked'; return 0; fi
    T_UNLOCKED=true
  fi
  # 削除の直前にもう一度実体を読む（上の確認から削除までの間に作り直された場合）。唯一の変更コマンド（下の git worktree remove）の直前に置く
  # （この結びつけがあるとき req_missing != 0 は unlock を走らせない（上の lock の節で retained-locked）ので、確認と remove は隣り合う）
  if [ "${req_missing}" != 0 ]; then
    case "$(wr_require_missing_check "${path}")" in
      ok) ;;
      unobservable) T_WT='retained-unobservable'; return 0 ;; # 有無を確かめられない（読めない親など）。「無い」と言えないので消さない
      *) T_WT='retained-present'; return 0 ;;
    esac
  fi
  if [ "${plan}" = force ]; then
    git -c core.fsmonitor=false worktree remove --force -- "${path}" >/dev/null 2>&1 || rc=$?
  else
    git -c core.fsmonitor=false worktree remove -- "${path}" >/dev/null 2>&1 || rc=$?
  fi
  if [ "${rc}" -eq 0 ]; then T_WT=removed; else T_WT=failed; fi
  return 0
}

# 全体の worktree prune。prune はこの 1 か所だけが呼ぶ。実体の無い登録のうち、そのコミットの最後の参照になり得るもの（detached、または HEAD が
# 0000… = wr_prune_risk）が 1 件でもあるときは、prune しない（登録ごと消えるとコミットが到達不能になる。git worktree prune は対象を絞れない）。
# スキップの原因になった登録の件数（重複なし）は PRUNE_SKIPPED に入り、結果の行に pruneSkipped として出る。スキップしても登録が残るだけで、ほかの結果の語は変わらない。
# 一覧を読めないときも prune しない（保全側）
PRUNE_SKIPPED=0
safe_prune() {
  local plist plinks
  PRUNE_SKIPPED=0
  [ -n "${TRUSTED_COMMON}" ] || { PRUNE_SKIPPED=1; return 0; }
  plist=$(git worktree list --porcelain 2>/dev/null) || { PRUNE_SKIPPED=1; return 0; }
  # 1 回の走査で、各登録の有無を 1 回だけ観測して risk と unobservable に互いに素に振り分ける（観測できない登録は prune が不在と扱って落とすので数える）
  wr_prune_scan "${plist}"
  # <共通>/worktrees/ の下のシンボリックリンク（prune はリンク先の中身を消す）。求められないときも 1 と数えてスキップする
  plinks=$(wr_admin_links "${TRUSTED_COMMON}")
  if [ "${WR_PRUNE_RISK}" -gt 0 ] || [ "${WR_PRUNE_UNOBS}" -gt 0 ] || [ "${plinks}" -gt 0 ]; then PRUNE_SKIPPED=$((WR_PRUNE_RISK + WR_PRUNE_UNOBS + plinks)); return 0; fi
  git worktree prune >/dev/null 2>&1 || true
}

# 結果の行に足す holder（--branch を持っていた実体の無い登録の後始末の結果。removed / retained-… / failed。後始末をしなかったときは何も足さない）。
# worktree・dirty・unlocked は --path の結果のまま保つ。語は remove_one の固定語彙だけなので、そのまま出す
holder_word=""
holder_free=0
holder_field() {
  if [ -n "${holder_word}" ]; then printf ',"holder":"%s"' "${holder_word}"; fi
}

# 結果の行に足す prune スキップの件数（0 のときは何も足さない）
prune_field() {
  if [ "${PRUNE_SKIPPED}" -gt 0 ]; then printf ',"pruneSkipped":%s' "${PRUNE_SKIPPED}"; fi
}

emit_remove() {
  local ok=false retained=false sha=$1
  if wr_ok "${mode}" "${T_WT}" "${T_BR}"; then ok=true; fi
  if wr_retained "${T_WT}"; then retained=true; fi
  printf 'WORKTREE_REMOVE_RESULT {"ok":%s,"mode":"%s","worktree":"%s","branch":"%s","branchSha":"%s","dirty":%s,"unlocked":%s,"retained":%s%s%s}\n' \
    "${ok}" "${mode}" "${T_WT}" "${T_BR}" "${sha}" "${T_DIRTY}" "${T_UNLOCKED}" "${retained}" "$(holder_field)" "$(prune_field)"
  exit 0
}

T_BR=none
if [ "${repo_root_set}" -eq 1 ] && [ "${cmd}" != check-absent ]; then usage "--repo-root は check-absent 専用"; fi
# 不在専用の確認。ここで必ず exit する（remove の prune・sweep の処理へ落ちない）。--path 以外の引数は受け付けない
if [ "${cmd}" = check-absent ]; then
  [ -z "${mode}${branch}${base}${head}${expect_branch}${file}" ] && [ "${head_set}" -eq 0 ] && [ "${expect_set}" -eq 0 ] && [ "${require_missing}" -eq 0 ] || usage "check-absent は --path と --repo-root だけを取る"
  [ -n "${path}" ] && wr_valid_path "${path}" || usage "check-absent には妥当な --path が要る"
  if [ "${repo_root_set}" -eq 1 ]; then
    [ -n "${repo_root}" ] && wr_valid_path "${repo_root}" || usage "--repo-root の形が不正"
  fi
  # 照合は字面を正規化してから行う（末尾の / と /.・連続する /・途中の /./）。.. は wr_valid_path が拒否済みで、解決して別の場所を指させない
  path=$(wr_norm_path "${path}")
  ca_ok=1
  ca_ci=0
  ca_list=""
  # 信頼する共通ディレクトリが無ければ一覧を取らない（unknown）
  if [ -z "${TRUSTED_COMMON}" ]; then
    ca_ok=0
  else
    ca_list=$(git worktree list --porcelain 2>/dev/null) || { ca_ok=0; ca_list=""; }
  fi
  # 一覧を取るのはカレントのリポジトリ。対象のリポジトリと違えば登録を見落として absent に倒れるので、確定できないとき・違うときは unknown
  [ "${ca_ok}" -eq 0 ] || wr_repo_matches "${repo_root}" "${path}" || ca_ok=0
  ca_fs=$(wr_path_state "${path}")
  wr_find_entry "${ca_list}" "${path}"
  if [ "${WR_REGISTERED}" != 1 ] && [ "${ca_fs}" = missing ]; then
    # 存在しないパスは字面のままでは登録（実体のパス）と照合できないので、実在する祖先を実体にした形でも探す
    wr_find_entry "${ca_list}" "$(wr_loose_real "${path}")"
  fi
  if [ "${WR_REGISTERED}" != 1 ] && [ "${ca_fs}" = missing ]; then
    # 大小だけが違う登録（大小を区別しないファイルシステムでは同じ場所）。登録なしとは言えないので、不在側に倒さない（unknown）
    wr_find_entry "${ca_list}" "$(wr_loose_real "${path}")" 1
    ca_ci=${WR_REGISTERED}
    WR_REGISTERED=0
  fi
  T_WT=$(wr_absent_word "${ca_ok}" "${ca_fs}" "${WR_REGISTERED}" "${WR_MAIN}" "${WR_LOCKED}" "${WR_DETACHED}" "${ca_ci}")
  mode=check-absent
  emit_remove ""
fi
if [ "${cmd}" = remove ]; then
  case "${mode}" in
    superseded | discard | ephemeral) ;;
    *) usage "--mode は superseded か discard か ephemeral" ;;
  esac
  if [ -n "${path}" ]; then wr_valid_path "${path}" || usage "--path の形が不正"; fi
  [ -n "${path}" ] || [ "${mode}" = discard ] || usage "${mode} には --path が要る"
  if [ "${mode}" = ephemeral ]; then
    [ -n "${path}" ] && [ "${head_set}" -eq 1 ] || usage "ephemeral には --path と --head が要る"
    [ -z "${branch}${base}${expect_branch}${file}" ] && [ "${expect_set}" -eq 0 ] && [ "${require_missing}" -eq 0 ] || usage "ephemeral は --path と --head と --exclude だけを取る"
    while IFS= read -r pw; do
      [ -z "${pw}" ] || wr_valid_path "${pw}" || usage "--exclude の形が不正"
    done <<<"${excludes}"
  elif [ -n "${excludes}" ]; then
    usage "--exclude は ephemeral 専用"
  fi
  if [ -n "${branch}" ]; then
    [ "${mode}" = discard ] || usage "--branch は discard 専用"
    wr_valid_branch "${branch}" || usage "--branch の形が不正"
  fi
  if [ -n "${base}" ]; then wr_valid_branch "${base}" || usage "--base の形が不正"; fi
  if [ "${expect_set}" -eq 1 ]; then
    [ "${mode}" = discard ] || usage "--expect-branch は discard 専用"
    [ -n "${path}" ] || usage "--expect-branch には --path が要る"
    [ -z "${branch}" ] || usage "--expect-branch は --branch と併用しない"
    wr_valid_branch "${expect_branch}" || usage "--expect-branch の形が不正"
  fi
  if [ "${head_set}" -eq 1 ]; then
    [ "${mode}" = discard ] || [ "${mode}" = ephemeral ] || usage "--head は discard か ephemeral 専用"
    [ -n "${path}" ] || usage "--head には --path が要る"
    wr_valid_head "${head}" || usage "--head は 40 桁の小文字 16 進"
  fi
  if [ "${require_missing}" -eq 1 ]; then
    [ "${mode}" = discard ] || usage "--require-missing は discard 専用"
    [ -n "${path}" ] || usage "--require-missing には --path が要る"
    [ -z "${branch}${head}${expect_branch}" ] && [ "${head_set}" -eq 0 ] && [ "${expect_set}" -eq 0 ] || usage "--require-missing は --branch / --head / --expect-branch と併用しない"
  fi
  [ -z "${file}" ] || usage "--file は sweep 専用"

  if [ -n "${path}" ]; then
    unreg_guard=0
    if [ "${mode}" = ephemeral ]; then unreg_guard=1; fi
    if [ "${mode}" = discard ] && { [ -n "${head}" ] || [ -n "${expect_branch}" ] || [ -n "${branch}" ] || [ "${require_missing}" -eq 1 ]; }; then unreg_guard=1; fi
    remove_one "${mode}" "${path}" "${branch:-${expect_branch}}" "${head}" "${unreg_guard}" "${require_missing}"
  else
    T_WT=skipped
  fi
  # --branch の削除は、そのブランチを持つ実体の無い登録が残っていると git に拒否される（used by worktree）。全体の prune に頼らず、
  # そのブランチを持つ登録だけを remove_one で（同じ確認・同じ許可形の git worktree remove で）1 件消す。lock 中・detached・HEAD 0000… は
  # remove_one が保持の語で返すので、その語を holder に記録してブランチは残す。実体のある別の worktree が持つ場合は触れない（従来どおり branch -D が失敗する）。
  # --path の結果（T_WT・T_DIRTY・T_UNLOCKED）は後始末の結果で上書きしない（元の worktree が残ったように見えるのを防ぐ）。後始末の結果は holder と、ブランチを消すかの判断にだけ使う
  did_remove=0
  if [ "${T_WT}" = removed ]; then did_remove=1; fi
  if [ -n "${branch}" ] && [ -n "${TRUSTED_COMMON}" ] && wr_wt_gone "${T_WT}"; then
    hl=$(git worktree list --porcelain 2>/dev/null) || hl=""
    wr_branch_holder "${hl}" "${branch}"
    holder=${WR_HOLDER}
    if [ -n "${holder}" ] && [ ! -e "${holder}" ] && [ ! -L "${holder}" ] && wr_valid_path "${holder}"; then
      keep_wt=${T_WT}
      keep_dirty=${T_DIRTY}
      keep_unlocked=${T_UNLOCKED}
      remove_one discard "${holder}" "" "" 1 1
      holder_word=${T_WT}
      T_WT=${keep_wt}
      T_DIRTY=${keep_dirty}
      if [ "${keep_unlocked}" = true ] || [ "${T_UNLOCKED}" = true ]; then T_UNLOCKED=true; fi
      if [ "${holder_word}" = removed ]; then did_remove=1; fi
      # not-registered は『後始末の時点で登録が既に無かった』（並行して消えた）。ブランチを掴むものが無くなった可能性が高いが、語だけでは信じず、
      # 同じプロセスの中で登録の一覧を読み直し、ブランチを持つ登録が本当に無いことを確かめたときだけ『掴むものは無い』とする。読めない・まだ残るなら keep のまま
      if [ "${holder_word}" = not-registered ]; then
        if hl_again=$(git worktree list --porcelain 2>/dev/null); then
          wr_branch_holder "${hl_again}" "${branch}"
          # 登録が無いだけでは足りない: 同じプロセスで holder のパスに何も無い（実体もシンボリックリンクも無い）ことも確かめる。
          # 登録の無い実体が現れていたら（確認と削除の間の TOCTOU）ブランチを残す
          if [ -z "${WR_HOLDER}" ] && [ ! -e "${holder}" ] && [ ! -L "${holder}" ] && [ "$(wr_path_state "${holder}")" = missing ]; then holder_free=1; fi
        fi
      fi
    fi
  fi
  # 何かを消したあとの登録情報の掃除。--path の worktree を消した、または後始末で登録を消したときだけ prune する（ブランチだけの discard や、
  # 何も消さなかった・保持・失敗のときは、無関係な実体の無い登録を prune しない）。
  # 実体の無い登録のうちコミットの唯一の参照になり得るもの（detached・HEAD 0000…）があれば safe_prune がスキップする
  if [ "${did_remove}" = 1 ]; then safe_prune; fi

  sha=""
  if [ -n "${branch}" ]; then
    gone=0
    # 後始末が保持・失敗なら、ブランチはまだ登録が掴んでいるので消さない（keep）
    { wr_wt_gone "${T_WT}" && { [ -z "${holder_word}" ] || [ "${holder_word}" = removed ] || [ "${holder_free}" = 1 ]; }; } && gone=1
    exists=0
    # 信頼する共通ディレクトリを求められないときはブランチを調べず消さない（keep。git はカレントの共通ディレクトリの config を読み、git branch -D は
    # そこのフック〔reference-transaction〕を走らせる。照合に通らないカレントではそれが偽物であり得る）
    if [ -z "${TRUSTED_COMMON}" ]; then
      sha=""
      act=keep
    else
      if sha=$(git rev-parse --verify -q "refs/heads/${branch}^{commit}" 2>/dev/null); then exists=1; else sha=""; fi
      act=$(wr_branch_action "${branch}" "${base}" "${gone}" "${exists}")
    fi
    case "${act}" in
      delete)
        # 先頭 sha は消す前に結果へ出す（消した後は gc まで到達不能なオブジェクトとして残るだけで、reflog には残らない）
        rc=0
        git branch -D -- "${branch}" >/dev/null 2>&1 || rc=$?
        if [ "${rc}" -eq 0 ]; then T_BR=deleted; else T_BR=failed; fi
        ;;
      keep-base | keep | absent) T_BR=${act} ;;
      *) T_BR=none ;;
    esac
    [ "${act}" = delete ] || [ "${act}" = keep-base ] || [ "${act}" = keep ] || sha=""
    # 削除に失敗したときの sha は『消す前の先頭』ではなく『消えずに残った先頭』なので、復元の手がかりとしては出さない
    [ "${T_BR}" != failed ] || sha=""
  fi
  emit_remove "${sha}"
fi

# --- sweep ---
[ -z "${mode}${path}${branch}${base}${head}${expect_branch}" ] && [ "${head_set}" -eq 0 ] && [ "${expect_set}" -eq 0 ] && [ "${require_missing}" -eq 0 ] || usage "sweep は --file だけを取る"
wr_valid_file "${file}" || usage "--file は _/issue-trees/N.json の形で指定する"
command -v jq >/dev/null 2>&1 || { echo "worktree-remove: jq が無い" >&2; exit 3; }

sweep_result() { # $1 = removed（改行区切り）、$2 = retained、$3 = skipped、$4 = failed、$5 = reason
  local arr
  arr=$(printf '%s' "$1" | jq -R . | jq -sc .) || arr='[]'
  printf 'WORKTREE_REMOVE_RESULT {"ok":true,"mode":"sweep","removed":%s,"retained":%s,"skipped":%s,"failed":%s,"reason":"%s"%s}\n' "${arr}" "$2" "$3" "$4" "$5" "$(prune_field)"
  exit 0
}

input=$(cat) || usage "標準入力を読めない"
# 形の検証（ちょうど 1 個の JSON 値が文字列の配列）と取り出しは分ける（空配列は有効で、取り出しの出力が 0 件になる）
printf '%s\n' "${input}" | jq -s -e 'length == 1 and (.[0] | type) == "array" and all(.[0][]; type == "string")' >/dev/null 2>&1 || sweep_result "" 0 0 0 invalid-input
candidates=$(printf '%s\n' "${input}" | jq -r -s '.[0][]' 2>/dev/null) || sweep_result "" 0 0 0 invalid-input
# 保持対象: failed / blocked / monitoring のイシューが記録した worktree。読めなければ（ファイル無し・壊れている）何も消さない
# 空ファイル・空白だけ・2 値・items が無い／配列は jq が 0 終了で通すので、保持対象が空のまま進んで消すことのないよう、形を先に確かめる
# items の値がオブジェクトでない・worktree が文字列でない状態も、保持対象を取りこぼしたまま進まないよう読めない扱いにする
jq -s -e 'length == 1 and (.[0] | type) == "object" and (.[0].items | type) == "object" and all(.[0].items[]; type == "object" and (if has("worktree") then .worktree else "" end | type) == "string")' "${file}" >/dev/null 2>&1 || sweep_result "" 0 0 0 state-unreadable
# 抽出側（wr_retain_list）も想定外の型に出会ったら非 0 終了する（黙って 0 件にしない）
retain_list=$(wr_retain_list "${file}") || sweep_result "" 0 0 0 state-unreadable
retain_real=""
while IFS= read -r r; do
  [ -n "${r}" ] || continue
  # 保持側は 2 つの綴り（字面の正規化・実在する祖先を実体にした形）を、大小を畳んで並べる。remove_one は実体の無いパスを wr_loose_real で登録と照合して消すので、
  # 同じ正規化で比べないと、シンボリックリンクを含む綴りで記録された worktree が候補として消される。大小の畳み込みは保持を広げる側（安全）
  retain_real="${retain_real}$(wr_lower "$(wr_norm_path "${r}")")
$(wr_lower "$(wr_loose_real "${r}")")
"
done <<EOF
${retain_list}
EOF

removed=""
n_retained=0
n_skipped=0
n_failed=0
while IFS= read -r p; do
  [ -n "${p}" ] || continue
  if ! wr_valid_path "${p}"; then n_skipped=$((n_skipped + 1)); continue; fi
  pr=$(wr_lower "$(wr_norm_path "${p}")")
  pl=$(wr_lower "$(wr_loose_real "${p}")")
  held=0
  while IFS= read -r r; do
    if [ -n "${r}" ] && { [ "${r}" = "${pr}" ] || [ "${r}" = "${pl}" ]; }; then held=1; break; fi
  done <<EOF
${retain_real}
EOF
  if [ "${held}" = 1 ]; then n_retained=$((n_retained + 1)); continue; fi
  remove_one superseded "${p}"
  case "${T_WT}" in
    removed) removed="${removed}${p}
" ;;
    not-registered | main | cwd) n_skipped=$((n_skipped + 1)) ;;
    failed) n_failed=$((n_failed + 1)) ;;
    *) n_retained=$((n_retained + 1)) ;;
  esac
done <<EOF
${candidates}
EOF
if [ -n "${removed}" ]; then safe_prune; fi
sweep_result "${removed}" "${n_retained}" "${n_skipped}" "${n_failed}" ""
