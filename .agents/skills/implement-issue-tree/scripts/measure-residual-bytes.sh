#!/usr/bin/env bash
# measure-residual-bytes.sh — 残置 worktree のディスク使用量（KiB）を測る読み取り専用スクリプト
# 使い方（通常は run-verified.sh 経由。ホストがコマンドを組み立てる）: bash measure-residual-bytes.sh --nonce <nonce> <<'EOF' … EOF（標準入力に絶対パスを 1 行 1 件）
# 入力: パスはデータであり、シェルへ再評価させない（eval なし・変数はすべてクォート・du には -- で区切って渡す）。空行も 1 件として数える（欠落を黙って捨てない）。
#   行末の CR（CRLF 化）だけをハッシュ前に落とす（CR は許可文字集合に無くパスの一部になり得ない）。行末の空白は半角スペースがパスの一部になり得るため落とさず、空行・行末空白・CR を含む行の件数を標準エラーへ出す。
#   許可文字集合（ホストの sanitizeWorktreePath と同じ）: 絶対パス、英数字・/・-・_・.・半角スペースのみ、.. を含まない。外れたパスは du に渡さず err に数える
# 出力: 標準出力に 1 行の封筒（lib/signed-output.sh）。payload は {"count":N,"dup":N,"err":N,"inputSha256":"<64 桁 16 進>","kib":N,"missing":N}（キー昇順）
#   - inputSha256: 標準入力の内容（末尾の改行 1 つを除く）の SHA-256。ホストは送ったパス列から再計算して照合する（封筒が入力を束縛する）。count: 処理した行数（ホストは送った件数と一致を検証する）
#   - kib: 実在したパスへの du -sk の第 1 列の合計（存在しないパスは 0）。同じ実体を指す別の綴り（/./ 混じり・/var と /private/var・シンボリックリンク経由）は物理パスに解決して 1 回だけ測り、重複行は kib・missing・err に足さず dup に数える。
#     物理パスに解決できなければ渡された綴りのまま測る（重複を除けないだけで過少には振れない）。物理パスは末尾の改行も保って受け取る。du の第 1 列は数字だけ・15 桁以内のときだけ採用し、合計も 15 桁以内に縛る（超える加算は err）
#   - dup: 同じ実体の別の綴りとして測らなかった行数。ホストは 1 worktree あたりの平均の分母を count - missing - dup にする（引かないと平均が下がり空き容量の予約が過小になる）
#   - missing: 測定時点で存在しなかった件数（並行 cleanup で消えたパスを測定失敗にしない。du の走査中に対象そのものが消えた場合も含む。「0 KiB だった」とは区別する）
#   - err: 測定失敗の件数（du の非 0 終了〔走査中に消えたもの（ENOENT）だけが原因なら除き、残りの合計を採用する〕・出力欠損・許可文字集合外のパス・相対パス・物理パスが許可外〔改行を含む等。シンボリックリンク経由で許可外へ解決する場合も fail-closed〕）。取得失敗を kib=0 に畳まず、ホストは err が 0 のときだけ kib を採用する
# 環境: POSIXLY_CORRECT や BLOCKSIZE 系の環境変数に左右される実装に備えて、これらを外してから du -sk を実行する
# 終了コード: 0 封筒を出力した（成否は payload.err） / 2 使い方の誤り / 3 封筒を作れなかった（sha256sum / shasum が無い、標準入力を読めない等）。互換: macOS（bash 3.2）と Linux。副作用: なし

set -u
LC_ALL=C
export LC_ALL
unset POSIXLY_CORRECT BLOCKSIZE BLOCK_SIZE DU_BLOCK_SIZE

script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 2
# shellcheck source=lib/signed-output.sh
. "${script_dir}/lib/signed-output.sh" || exit 3

nonce=""
while [ $# -gt 0 ]; do
  case "$1" in
    --nonce)
      [ $# -ge 2 ] || { echo "使い方: measure-residual-bytes.sh --nonce NONCE（パスは標準入力）" >&2; exit 2; }
      nonce=$2
      shift 2
      ;;
    *)
      echo "使い方: measure-residual-bytes.sh --nonce NONCE（パスは標準入力。未知の引数: $1）" >&2
      exit 2
      ;;
  esac
done
so_valid_nonce "${nonce}" || { echo "measure-residual-bytes: --nonce は小文字英数字 1〜64 文字で指定する" >&2; exit 2; }

# 標準入力を丸ごと読み（末尾の改行 1 つだけを除く）、その SHA-256 を封筒に入れる。入力を変数に保持して
# 同じバイト列を「ハッシュ」と「1 行ずつの処理」の両方に使う。コマンド置換は末尾の改行を落とすので x を付けて守る
nl='
'
# cat の失敗を終了コードに反映する（`cat; printf x` だと最後の printf の成功が代入の終了コードになり、読み取り失敗が
# count:0, err:0 の封筒に化ける）
input=$(cat && printf x) || { echo "measure-residual-bytes: 標準入力を読めなかった" >&2; exit 3; }
input=${input%x}
# CR（貼り付けで CRLF 化した行末）はハッシュ前に落とす。ホストが送るパスは許可文字集合内で CR を含まないので、落としても
# ホストの計算と食い違わず、別のパスが同じハッシュになることもない
cr=$(printf '\r')
case "${input}" in
  *"${cr}"*)
    crcount=$(printf '%s' "${input}" | tr -cd '\r' | wc -c | tr -d ' ')
    echo "measure-residual-bytes: 入力に CR が ${crcount} 個あった（貼り付けで CRLF になった疑い。CR を落として処理する）" >&2
    input=$(printf '%s' "${input}" | tr -d '\r'; printf x)
    input=${input%x}
    ;;
esac
case "${input}" in
  *"${nl}") input=${input%"${nl}"} ;;
esac
input_sha=$(printf '%s' "${input}" | so_sha256) || {
  echo "measure-residual-bytes: 入力のハッシュを計算できなかった（sha256sum / shasum が無い等）" >&2
  exit 3
}

# 実在するパス（$1。絶対・許可文字のみ・存在確認済み）の物理パスを「<物理パス>x」の形で出力する（改行を付けない）。番兵 x は受け取り側が外す
# （コマンド置換は末尾の改行をすべて落とすので、名前が改行で終わるディレクトリが短い別のパスに化けるのを防ぐ）。ディレクトリは cd -P で、それ以外は親を cd -P で解決して末尾の名前を足す。
# 解決できなければ非 0（呼び出し側が渡された綴りのまま測る）。cd はサブシェル内で行い、CDPATH は外す
phys_dir() {
  (unset CDPATH; cd -P -- "$1" 2>/dev/null && pwd -P && printf x)
}
phys_path() {
  local d b o
  if [ -d "$1" ]; then
    o=$(phys_dir "$1") || return 1
    o=${o%x}
    printf '%sx' "${o%"${nl}"}"
    return 0
  fi
  d=${1%/*}
  b=${1##*/}
  [ -n "${d}" ] || d=/
  o=$(phys_dir "${d}") || return 1
  o=${o%x}
  d=${o%"${nl}"}
  if [ "${d}" = / ]; then printf '/%sx' "${b}"; else printf '%s/%sx' "${d}" "${b}"; fi
}

# 許可文字集合の検査（入力のパスと物理パスで同じ条件）。通れば 0
path_allowed() {
  case "$1" in
    '' | / | /[!A-Za-z0-9]* | *..* | *[!A-Za-z0-9/_.${sp}-]*) return 1 ;;
    /*) return 0 ;;
    *) return 1 ;;
  esac
}

# 物理パス $1 が測定済みの一覧 seen にあるか。seen は先頭と各要素の後ろに改行を置いた形で、文字列の包含で比べる（パターンではないので * ? [ を含む物理パスが別のパスに一致して測定が飛ばされることはない）。
# リダイレクトしたループの中から return しない。一覧に入る物理パスは許可文字集合内（改行を含まない）に限る
seen_has() {
  case "${seen}" in
    *"${nl}${1}${nl}"*) return 0 ;;
  esac
  return 1
}

# du の標準エラー $1 が「消えたもの（ENOENT）」の行だけなら 0。空・別のエラーの混在・読めない形はすべて非 0（fail-closed）
# パス名に改行や ENOENT の文面が含まれても、別のエラーの行は必ずその文面で終わるので見逃さない（文面は LC_ALL=C で固定）
only_enoent() {
  local grc
  [ -n "$1" ] || return 1
  printf '%s' "$1" | grep -qv '^du: .*: No such file or directory$'
  grc=$?
  [ "${grc}" -eq 1 ] || return 1
  # 走査自体の打ち切りは合計が途中までになり得るので認めない
  case "$1" in
    *'du: fts_read'*) return 1 ;;
  esac
  return 0
}

sp=' '
seen=${nl}
total=0
missing=0
dup=0
err=0
count=0
blank=0
trail=0
# 空入力は 0 件（here-string は空でも 1 行を渡すので分けて扱う）
[ -n "${input}" ] && while IFS= read -r p || [ -n "${p}" ]; do
  count=$((count + 1))
  case "${p}" in
    '') blank=$((blank + 1)) ;;
    *" ") trail=$((trail + 1)) ;;
  esac
  if ! path_allowed "${p}"; then
    err=$((err + 1))
    continue
  fi
  if [ ! -e "${p}" ]; then
    missing=$((missing + 1))
    continue
  fi
  # 同じ実体を別の綴りで 2 回渡されても 1 回だけ数える（物理パスに解決できたものを測定の対象にし、解決できなければ渡された綴りのまま測る）。重複した行は count には数え、kib・missing・err には足さない
  real=$(phys_path "${p}") && real=${real%x} && [ -n "${real}" ] || real=${p}
  # 物理パスが許可文字集合を外れる（改行を含む等）ときは測らず err に数える（fail-closed）。du に渡す前・seen に入れる前に弾く
  if ! path_allowed "${real}"; then
    err=$((err + 1))
    continue
  fi
  if seen_has "${real}"; then
    dup=$((dup + 1))
    continue
  fi
  seen="${seen}${real}${nl}"
  # du は 1 回だけ実行し、「<標準エラー><改行><終了コード> <第 1 列>」の形で受け取る（一時ファイルを作らない。パイプ直結だと終了コードが後段のものに化ける）
  cap=$({ out=$(du -sk -- "${real}" 2>&3); rc=$?; printf '\n%d %s' "${rc}" "${out%%[[:space:]]*}"; } 3>&1)
  duerr=${cap%"${nl}"*}
  cap=${cap##*"${nl}"}
  rc=${cap%% *}
  sz=${cap#* }
  if [ "${rc}" != 0 ]; then
    if [ "${rc}" != 1 ] || ! only_enoent "${duerr}"; then
      err=$((err + 1))
      continue
    fi
    if [ ! -e "${real}" ]; then
      missing=$((missing + 1))
      continue
    fi
  fi
  case "${sz}" in
    '' | *[!0-9]*) err=$((err + 1)) ;;
    *)
      if [ "${#sz}" -gt 15 ] || [ $((total + 10#${sz})) -gt 999999999999999 ]; then
        err=$((err + 1))
      else
        total=$((total + 10#${sz}))
      fi
      ;;
  esac
done <<< "${input}"

if [ $((blank + trail)) -gt 0 ]; then
  echo "measure-residual-bytes: 空行 ${blank} 件・行末が空白の行 ${trail} 件があった（貼り付け崩れの疑い。行末の空白は許可文字のため落とさず、そのまま別のパスとして処理した）" >&2
fi

so_emit "${nonce}" "$(printf '{"count":%d,"dup":%d,"err":%d,"inputSha256":"%s","kib":%d,"missing":%d}' "${count}" "${dup}" "${err}" "${input_sha}" "${total}" "${missing}")" || {
  echo "measure-residual-bytes: 出力封筒を作れなかった（sha256sum / shasum が無い等）" >&2
  exit 3
}
