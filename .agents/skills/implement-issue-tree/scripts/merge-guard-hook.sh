#!/usr/bin/env bash
# implement-issue-tree の merge-guard hook（PreToolUse / matcher: Bash）。
# 位置づけ: subagent（monitor 等）のマージ系コマンドを deny する best-effort の攻撃面削減であり、承認境界ではない。hook と subagent は同じ FS・env・gh 認証を共有し、hook 専用の秘密を注入する経路も無いため、偽造不能な認可（grant の署名・MAC）を hook 側で検証できず、allow 経路は持たない（deny 専用・例外なし）。
#   間接実行（eval・base64 復元・変数間接呼び出し・コマンド置換 $(...)）や未知のスペリングは文字列照合では防げない。実際にマージを止めるのは、この Workflow が自動マージを行わない方針（autoMerge の fail-closed 化）とサーバ側 branch protection で、この hook は多層防御の一層にすぎない（references/script-trust-model.md）
# 呼び出し元の前提（契約）:
#   - .claude/settings.json の hooks.PreToolUse（matcher: "Bash"）に登録されて実行される（導入は任意）。stdin に hook JSON（agent_id / tool_input.command 等）を受け取る
#   - agent_id は subagent 実行時のみ存在する。main スレッド（agent_id なし）は人間の監督下の対話で、制限対象外（何も出力せず許可）
#   - deny 応答の permissionDecisionReason にはマーカー文字列「implement-issue-tree-merge-guard」を含める（ログ識別用）。reason は本スクリプト内の固定文言のみ（外部入力を埋め込まない）
# 判定ポリシー（deny 専用）:
#   - subagent からのマージ系スペリングは無条件 deny: gh pr merge（あらゆる形）/ REST merge（pulls/<n>/merge・repos/<o>/<r>/merges）/ GraphQL merge（mergePullRequest / enablePullRequestAutoMerge / mergeBranch）/ gh pr review の承認（--approve と短縮 -a。-ab 等の束ね書きを含む）/
#     reviews API の承認（pulls/<n>/reviews・pulls/<n>/reviews/<id>/events への event=APPROVE と、本文を判定できない --input・@file・変数・COMMENT / REQUEST_CHANGES 以外の event。--jq 等の値は対象外。明示の GET でも event を検査する）/
#     GraphQL の承認（addPullRequestReview / submitPullRequestReview は event が COMMENT / REQUEST_CHANGES のリテラルのときだけ許可。APPROVE・変数・@file・event なしは deny。addPullRequestReviewThreadReply は対象外）/ gh alias / gh extension
#   - リポジトリ設定変更も無条件 deny（読み取りは許可）: gh api による rulesets・branches/<b>/protection への書き込み（明示の PUT/PATCH/POST/DELETE、またはフィールド指定による暗黙の POST）/ repos/<o>/<r> 本体への明示の書き込み / GraphQL の ruleset・branch protection・updateRepository・deleteRepository・(un)archiveRepository mutation / gh repo edit・rename・archive・unarchive・delete。
#   - subagent の `git pull` も deny する: 小文字へ寄せ、引用符・バックスラッシュを空白にした形と削除した形の両方で、コマンド区切りをまたがずに `git`（`-` 始まりのオプションの後は任意の語を挟む）`pull` の並び、または `git-pull` の語があれば止める。cwd は見ないので worktree 内の pull も止める（メインの checkout の HEAD を動かし、実行中のスキルのスクリプトの版を変える事故の防止）
#     機械的に deny するのはここまで。variables・secrets・actions permissions・collaborators・hooks・environments 等の設定変更はプロンプト（REPO_SETTINGS_POLICY）上の禁止のみ
#   - jq 不在・stdin パース失敗等の異常時は deny（fail-closed）。ただし stdin に文字列 "agent_id" が現れない入力（main スレッド）は jq 不在でも許可する（jq 不在環境で main スレッドをロックアウトしないための入口判定）
#   - 上記以外（gh pr comment <番号> --body "<定型の報告>"・読み取り系等）は許可（出力なし exit 0）
# サブコマンド判定の設計（トークン化 + 語順部分列一致）:
#   1. 正規化済みコマンド全体（norm）から、`-` で始まるトークン（フラグ。値の有無を問わず）をすべて除去したトークン列（all_nf）を作る。フラグ名を列挙する方式は gh が新設するグローバルオプションに追従できず、「フラグと次の値トークン」を削る方式は `gh --version pr merge` の本物のサブコマンド語を値と誤認して見逃す（fail-open）ため採らない。孤立して残る値トークンは、順序判定では over-deny 側にしか働かない
#   2. all_nf に「gh」→「pr」→「merge」（または「gh」→「api」等）がこの順序で（連続でなくてよい）現れるかを判定する。`gh -R o/r pr merge` のようにグローバルオプションを挟む迂回を防ぐ。`--approve` はフラグなので all_nf に残らず、「gh」→「pr」→「review」の順序判定は all_nf、`--approve` の有無はフラグ除去前の norm で行う
#   - コマンド区切り（; & | && ||）によるセグメント分割は採用しない: 単一パイプラインの前段（mutation 名）と後段（gh api）が別セグメントに分かれて両方の照合が不成立になる。norm はクォートを除去済みなので、元は引用符内にあったリテラルの `;` も区切りに拾い、正規の文字列値へ区切り文字を紛れ込ませて gh api と mutation 名を分断できる。判定対象を削ることは fail-closed の hook では常に迂回面を広げるので、正規化済みコマンド全体を単位とする（`gh pr view 1 && git merge main` のような無関係な複合コマンドも deny されうる。Bash 呼び出しを分ければ回避でき、over-deny は under-deny より常に安全側）。
#     例外は gh pr review の短縮 -a の走査だけ: 引用符を追ってセグメントを分ける（`gh pr review 5 -c -b ok; cp -a x y` の -a は別コマンドの引数で、分割しないと承認と誤認して正当なコマンドを止めるため）。判定対象を削るのではなく走査の打ち切りだけに使い、区切りが隠れる形（$( ` <( >( <<）は全体を走査する
# 正規化の合成順序: シェルメタ文字（; & | < > ( ) { } ` $ と改行）を無条件に空白へ置換してトークン境界を確定させ（`merge;echo` を 2 トークンに分ける）、そのあと各トークン単位で、トークン全体が `*/gh` に一致するときだけ "gh" へ置き換える（パス修飾起動 `/usr/bin/gh`・`./gh` の basename 正規化）。この順序でないと `/usr/bin/gh&&true pr merge` のようにメタ文字が空白なしで続く形が境界を満たせずすり抜ける。
#   basename 化は部分削除をしない（同一トークン内の `query={mergePullRequest(...)};/x/gh` のような glued トークンで deny 証拠が消えるのを防ぐ。`gh-helper`・`ghcr.io/foo` は対象外）。deny 証拠の部分文字列照合（pulls/<n>/merge・mergePullRequest 等）は、メタ文字を保持した norm とメタ文字分割済みの tokenized の両方に対して行い、どちらかで成立すれば deny する（片方の正規化で証拠が変形しても他方で検出する over-deny 合成）
# この設計が安全な理由: tokenized は norm に対して (a) トークン区切りを増やす置換、(b) トークン全体一致時のみの "gh" への置換、しか行わず、(a) は判定のトークン列を細分化する方向、(b) は検知語への一致を増やす方向にしか働かない。証拠照合は変換を受けない norm にも常に並行して行うので、deny 判定が減る方向には働かない。GraphQL クエリの文字列引数中のリテラルや `echo 'gh pr merge のことです'` のような説明文が偶然語順を構成して deny されるのは意図した over-deny（実害は subagent が言い換えて再実行する手間だけ）
# 受容する残存ギャップ（best-effort の範囲内。実強制はサーバー側 ruleset と、人間が承認・マージする運用）:
#   - git pull の判定の過検知と見逃し: 引数・引用符内・コミット本文に書いただけでも deny する（`grep "git pull"`・`git commit -m "... git pull ..."`・`git -c a=b log --grep pull` 等。言い換えるか本文をファイルで渡す）。変数・alias・コマンド置換などの間接実行と、引用符内に区切り文字を含む値（`git -C "/tmp/a;b" pull`）は見逃す
#   - 難読化: ブレース展開（`m{erge,}` 等）・glob 展開（`[m]erge`・`me?ge` 等）は実行時にしか語が復元されず追えない。raw 段階の構文検知は、この Workflow の正当な読み取りコマンド（`gh api graphql -f query='...{...,...}...'` の GraphQL 引数リストや `--jq '{a, b}'`）と構文上区別できず、クォート状態を追わない検知は正当なコマンドを大量に誤 deny してスキルを機能不全にする。クォート追跡によるセグメント分割は P0 回帰を出したため採らない。eval・base64 復元・変数間接呼び出し・コマンド置換と同じ残存リスククラスとして受容する
#   - レビュー承認の判定の過検知: パイプ後段の jq 式（`... | jq '.[] | select(.event=="APPROVE")'`）・本文に書いた `event=APPROVE`・ヒアドキュメント本文の `-la` のような語・引用符内のコマンドを全体走査で見直す際の別コマンドの `-a`・`GET ... -f event=APPROVE`（GET の免除は置かない）は deny になりうる。言い換えて再実行すれば足りる
#   - 見逃し: curl 等での API 直接呼び出し、変数・コマンド置換・eval・base64 復元による間接実行（`$GH pr review 5 -a` 等）。引用符を追う走査（shell_tokens）は、引用符が閉じないまま終わる（コメント中のアポストロフィ等）場合と、gh pr review が引用符の外で見えた回数よりコマンド全体に多く現れる場合に、全体走査へ倒す
# set -f はトークン走査（`for tok in $s`）でのパス名展開を無効化する（cwd のファイル名がトークン列へ混入する非決定性を排除。glob は一切必要としない）。
set -uf

# 結果（deny の出力、または意図した許可の exit 0）を出さずに終わったかの印。
RESULT_DONE=0

# deny 応答を出力して終了する。reason は本スクリプト内の固定文言のみを渡す契約
# （外部入力を埋め込むと JSON 破壊・reason 経由の注入面になるため禁止）。
deny() {
  RESULT_DONE=1
  printf '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"implement-issue-tree-merge-guard: %s"}}\n' "$1"
  exit 0
}

# 意図した許可（出力なし exit 0）の唯一の出口。
allow_exit() {
  RESULT_DONE=1
  exit 0
}

# 結果を出す前に落ちた場合（未定義変数・想定外の失敗。set -u の違反は exit 1 で、exit 1 は
# Claude Code では非ブロックのエラー = 許可と同じ）は、許可へ倒さず deny を出す
# （init-codex の agent-guard.sh と同じ方式）。
trap 'if [ "$RESULT_DONE" -eq 0 ]; then deny "想定外の異常終了のため deny（fail-closed）"; fi' EXIT

# 判定の照合（grep -qE）の唯一の入口。$1 の文字列が拡張正規表現 $2 に一致すれば 0、しなければ 1 を返す。
# grep の終了コード 2 以上（構文エラー・入出力エラー）は deny で終わる。2 以上を不一致と同じに扱うと、
# deny の証拠照合が黙って不成立になり許可へ倒れる（fail-open）ため。終了コードはパイプ末尾の grep の値
# （pipefail は使わない。grep -q が一致で先に終わると printf が SIGPIPE を受けるため）。
# deny の exit を効かせるため、$(...)・パイプの中では呼ばず、本体のシェルで呼ぶ契約。
match_ere() {
  local rc=0
  printf '%s' "$1" | grep -qE "$2" || rc=$?
  [ "$rc" -le 1 ] || deny "判定の照合（grep）に失敗したため deny（fail-closed）"
  return "$rc"
}

input=$(cat) || deny "stdin の読み取りに失敗したため deny（fail-closed）"

# main スレッドの入力（agent_id フィールドを含まない hook JSON）は jq の有無より前に許可する。
# jq 不在の環境で main スレッドの全 Bash コマンドをロックアウトしないための入口判定であり、
# 文字列 "agent_id" を含む入力はすべて後段の厳密判定（jq パース）へ回す（subagent の判定を
# この簡易照合で許可側へ倒すことはない）。
case "$input" in
  *'"agent_id"'*) : ;;
  *) allow_exit ;;
esac

# jq 不在は subagent 判定が不能のため fail-closed（許可へ倒すと hook が形骸化する）
command -v jq >/dev/null 2>&1 || deny "jq が見つからないため deny（fail-closed）。jq を導入すること"
# 判定に使う基盤コマンドが無いと、証拠照合が黙って不成立（= 許可）になる。不在は deny に倒す
for _mg_cmd in awk grep sed tr; do
  command -v "$_mg_cmd" >/dev/null 2>&1 || deny "判定に必要なコマンド（${_mg_cmd}）が見つからないため deny（fail-closed）"
done

# agent_id 判定より前のパース失敗も deny でよい（不正な hook 入力を許可へ倒さない）
agent_id=$(printf '%s' "$input" | jq -r '.agent_id // empty' 2>/dev/null) \
  || deny "hook 入力 JSON のパースに失敗したため deny（fail-closed）"

# main スレッド（agent_id 空値）は制限対象外。何も出力せず許可する
[ -z "$agent_id" ] && allow_exit

cmd=$(printf '%s' "$input" | jq -r '.tool_input.command // empty' 2>/dev/null) \
  || deny "tool_input.command の取得に失敗したため deny（fail-closed）"

# command が空（Bash 以外のツール・空コマンド）は照合対象がないため許可
[ -z "$cmd" ] && allow_exit

# 制御文字（\t・\n・\r を除く）を含むコマンドは deny する。\001 は区切りの目印（SEP_MARK）、\002 は
# 引用符内の空白の目印として判定内部で使うため、コマンド文字列に混ぜられると走査の区切りを偽造できる。
# 正当なコマンドは使わない（過検知は fail-closed 方向で安全）。
cmd_clean=$(printf '%s' "$cmd" | LC_ALL=C tr -d '\001-\010\013\014\016-\037\177') \
  || deny "コマンドの制御文字検査に失敗したため deny（fail-closed）"
[ "$cmd_clean" = "$cmd" ] || deny "制御文字を含むコマンドは deny（判定の区切り目印の偽造を防ぐ。fail-closed）"

# --- deny 最前段: デコード用プリミティブの存在検知（raw コマンドに対して）----------------
# ANSI-C クォート（$'\x67\x68' 等）と IFS 由来展開（$IFS / ${IFS} / ${IFS%?} 等）は、文字削除ベースの正規化では意味的にデコードできない。正当な gh コマンドは使わないので、構文の存在自体を raw 段階で deny する（過検知は fail-closed 方向で安全）。
# 既知の直接実行難読化を減らす best-effort で、間接実行は文字列照合では原理的に防げない（冒頭の位置づけ参照）。
if match_ere "$cmd" "[$]'"; then
  deny "ANSI-C クォート構文（\$'...'）を含むコマンドは deny（デコードで難読化されたマージ経路を防ぐ best-effort。fail-closed）"
fi
if match_ere "$cmd" '[$]\{?IFS'; then
  deny "IFS 由来の展開（\$IFS / \${IFS} / \${IFS%?} 等）を含むコマンドは deny（トークン分割難読化を防ぐ best-effort。fail-closed）"
fi

# --- 正規化 第1段（norm）: 文字レベルの難読化（クォート分割・行継続・IFS 直書き）を潰す ---
# 順に: (1) バックスラッシュ + 改行の行継続を除去 (2) 改行 → 空白 (3) ${IFS} / $IFS を空白へ（gh${IFS}pr${IFS}merge の分割難読化） (4) シングル / ダブルクォート文字の除去（g''h → gh） (5) 残存する単独バックスラッシュの除去（g\h pr merge） (6) 連続空白の圧縮
# norm ではトークン境界を変える置換（メタ文字空白化・basename 正規化）を行わない（証拠の部分文字列照合の対象を変形させないため）。トークン境界に依存する正規化は第 2 段（tokenized）で行う。意味的デコードが要る形（ANSI-C クォート・IFS 展開）は前段の存在検知 deny が担う。
norm_of() {
  # パイプの途中（awk 等）の失敗を呼び出し側へ伝える（$(...) 内なので他の判定へは波及しない）
  set -o pipefail
  printf '%s\n' "$1" \
    | awk '{ if (sub(/\\$/, "")) printf "%s", $0; else print }' \
    | tr '\n' ' ' \
    | sed -e 's/[$]{IFS}/ /g' -e 's/[$]IFS/ /g' \
    | tr -d "'\"" \
    | tr -d "\\\\" \
    | tr -s '[:space:]' ' '
}
norm=$(norm_of "$cmd") || deny "コマンドの正規化に失敗したため deny（fail-closed）"

# トークン列（空白区切り）の各トークンについて、トークン全体が「非空白プレフィックス + /gh」に一致する場合のみ "gh" へ置き換える（パス修飾起動の basename 正規化。部分削除はしない — 同一トークン内の deny 証拠が消えるため）。
# メタ文字空白化の後に呼ぶ契約（`/usr/bin/gh&&true` のような glued トークンを先に分離してから basename を見る）。
normalize_gh_tokens() {
  local s="$1" tok out=""
  for tok in $s; do
    # 大文字小文字を区別しない（macOS の FS 対策。`GH pr merge` も gh として動く）
    case "$tok" in
      */[Gg][Hh]|[Gg][Hh]) tok="gh" ;;
    esac
    out="$out $tok"
  done
  printf '%s' "$out"
}

# --- 正規化 第2段（tokenized）: トークン境界の確定 → トークン単位 basename 正規化（合成順序の根拠は冒頭） ---
# (1) シェルメタ文字（; & | < > ( ) { } ` $）を無条件に空白へ置換して、制御演算子が空白なしで連結された形（`merge;echo`・`merge&&true`・`/usr/bin/gh&&true`）を分離する（over-deny 設計） (2) 連続空白の圧縮 (3) トークン単位の basename 正規化（normalize_gh_tokens。トークン全体が */gh の場合のみ）
tokenize_of() {
  local t
  t=$(set -o pipefail; printf '%s' "$1" \
    | sed -e 's/[;&|<>(){}`$]/ /g' \
    | tr -s '[:space:]' ' ') || return 1
  normalize_gh_tokens "$t"
}
tokenized=$(tokenize_of "$norm") || deny "コマンドのトークン化に失敗したため deny（fail-closed）"

# --- 暗黙 POST 判定専用の走査対象（scan_norm / scan_tok）--------------------------------
# 契約: `gh api repos/o/r/rulesets | grep -F 'enforcement=active'` のように既定 GET の読み取りのパイプ後段が `grep -F key=value` を持つと、-F を gh api のフィールド指定と誤認して deny してしまう。そこで暗黙 POST を決めるフィールド指定の照合だけを、読み取りフィルタのセグメントを除いた残りに限る。
# マージ系 deny・REST/GraphQL 証拠・explicit_write・パス証拠・GET 免除はコマンド全体（norm / tokenized）で判定し、変更しない（免除のためだけに使い、判定対象を削る側には使わない）。
# セグメント化はクォート（'・"・バックスラッシュ）を追跡する awk で、非引用符の区切り（; & | と改行。`>&` `<&` `&>` `>|` は区切りにしない）だけを境界とする（引用符内の `|` や `;` で gh api の引数が分断され `-f name=x` が免除側へ落ちる迂回を防ぐ）。
# 免除するのは先頭トークンが既知の読み取りフィルタ（grep egrep fgrep jq head tail sort uniq wc cut tr column cat）と完全一致し、かつ gh トークンを含まないセグメントのみ。awk・sed・xargs・env・未知コマンド・gh 始まりは走査対象に残す（over-deny 側）。
# 区切りが隠れる・不明な状況（$(・バッククォート・<(・>(・ヒアドキュメント・引用符の閉じ忘れ・awk 異常終了）はセグメント化せず全体を走査する（fail-closed）。残存リスク: 許可リストのフィルタ自体が gh を間接実行する難読化は防げない。awk は POSIX 範囲（mawk / gawk / BSD awk 共通）で、コマンドは stdin で渡し -v は使わない。
segment_scan_text() {
  printf '%s\n' "$1" | awk '
    BEGIN {
      n = split("grep egrep fgrep jq head tail sort uniq wc cut tr column cat", a, " ")
      for (k = 1; k <= n; k++) ok[a[k]] = 1
      out = ""; seg = ""
    }
    { if (sub(/\\$/, "")) text = text $0; else text = text $0 "\n" }
    function flush(   tmp, w, c, m, j, hasgh) {
      if (seg ~ /^[ \t\n]*$/) { seg = ""; return }
      tmp = seg; sub(/^[ \t]+/, "", tmp)
      split(tmp, w, /[ \t]+/)
      hasgh = 0
      if (w[1] in ok) {
        c = seg
        gsub("[;&|<>(){}`$\047\"\\\\]", " ", c)
        m = split(c, w, /[ \t]+/)
        for (j = 1; j <= m; j++) if (tolower(w[j]) == "gh" || tolower(w[j]) ~ /\/gh$/) hasgh = 1
        if (!hasgh) { seg = ""; return }
      }
      out = out " ; " seg
      seg = ""
    }
    END {
      len = length(text); st = 0
      for (i = 1; i <= len; i++) {
        ch = substr(text, i, 1)
        if (st == 1) { seg = seg ch; if (ch == "\047") st = 0; continue }
        if (st == 2) {
          seg = seg ch
          if (ch == "\\") { i++; seg = seg substr(text, i, 1) }
          else if (ch == "\"") st = 0
          continue
        }
        if (ch == "\\") { seg = seg ch; i++; seg = seg substr(text, i, 1); continue }
        if (ch == "\047") { st = 1; seg = seg ch; continue }
        if (ch == "\"") { st = 2; seg = seg ch; continue }
        if (ch == "|" && substr(text, i - 1, 1) == ">") { seg = seg ch; continue }
        if (ch == "&") {
          if (substr(text, i - 1, 1) == ">" || substr(text, i - 1, 1) == "<" || substr(text, i + 1, 1) == ">") { seg = seg ch; continue }
        }
        if (ch == ";" || ch == "|" || ch == "&" || ch == "\n") { flush(); continue }
        seg = seg ch
      }
      if (st != 0) exit 3
      flush()
      printf "%s", out
    }'
}

scan_src="$cmd"
case "$cmd" in
  *'$('*|*'`'*|*'<('*|*'>('*|*'<<'*) scan_src="$cmd" ;;
  *)
    if seg_out=$(segment_scan_text "$cmd"); then
      scan_src="$seg_out"
    fi
    ;;
esac
scan_norm=$(norm_of "$scan_src") || deny "コマンドの正規化に失敗したため deny（fail-closed）"
scan_tok=$(tokenize_of "$scan_norm") || deny "コマンドのトークン化に失敗したため deny（fail-closed）"

# 暗黙 POST 用の証拠照合（走査対象のみ。evidence() の scan 版）。
scan_evidence() {
  match_ere "$scan_norm" "$1" && return 0
  match_ere "$scan_tok" "$1"
}

# deny 証拠の部分文字列照合。メタ文字を保持した norm とトークン分割済みの tokenized の両方を
# 照合し、どちらかで成立すれば真（片方の正規化で証拠が変形しても他方で検出する over-deny 合成。
# 例: `merges;echo` の glued 境界は tokenized 側で、`pulls/$PR/merge` の `$` 混じり URL は
# norm 側で検出される）。
evidence() {
  match_ere "$norm" "$1" && return 0
  match_ere "$tokenized" "$1"
}

# コマンド全体を引用符を考慮してトークンに分け、1 行 1 トークンで出す（レビュー承認の判定専用。init-codex の agent-guard.sh と同じ実装）。引用符の外の ; | & 改行はトークンの代わりに区切り行（SEP_MARK）を出す（>& &> >| は区切りにしない）。引用符の中の空白は \002 に置き換えて 1 トークンに保つ。
# $1 が keep のとき ( ) { } ` $ < > をトークン文字として残し、それ以外は空白と同じ扱いにする。分割するのは -a の走査だけで、他の判定はコマンド全体を見る（冒頭の例外）。
SEP_MARK=$'\001SEP'
shell_tokens() {
  printf '%s\n' "$cmd" | awk -v keep="$1" '
    function flush() { if (have) print cur; cur = ""; have = 0 }
    { text = text $0 "\n" }
    END {
      len = length(text); q = 0; cur = ""; have = 0
      for (i = 1; i <= len; i++) {
        ch = substr(text, i, 1)
        if (q == 1) { if (ch == "\047") q = 0; else cur = cur ((ch ~ /[ \t\n]/) ? "\002" : ch); continue }
        if (q == 2) {
          if (ch == "\"") q = 0
          else if (ch == "\\") { i++; cur = cur substr(text, i, 1) }
          else cur = cur ((ch ~ /[ \t\n]/) ? "\002" : ch)
          continue
        }
        if (ch == "\\") { i++; nx = substr(text, i, 1); if (nx != "\n") { cur = cur nx; have = 1 }; continue }
        if (ch == "\047") { q = 1; have = 1; continue }
        if (ch == "\"") { q = 2; have = 1; continue }
        if (ch == " " || ch == "\t" || ch == "\r") { flush(); continue }
        if (ch == "\n" || ch == ";" || ch == "|" || ch == "&") {
          pv = substr(text, i - 1, 1); nt = substr(text, i + 1, 1)
          flush()
          if ((ch == "&" && (pv == ">" || pv == "<" || nt == ">")) || (ch == "|" && pv == ">")) continue
          print "\001SEP"; continue
        }
        if (keep != "keep" && index("(){}`$<>", ch) > 0) { flush(); continue }
        cur = cur ch; have = 1
      }
      flush()
      # 引用符が閉じないまま終わった（コメント中のアポストロフィ等）。以降のトークンは信用できない
      if (q != 0) exit 3
    }'
}

# フラグトークン（`-` で始まるすべてのトークン）を除去したトークン列を返す。
# 値トークンは孤立して残る（ファイル冒頭の設計注記のとおり、これは語順部分列判定と
# 組み合わせる前提で安全側）。
strip_flags() {
  local s="$1" tok out=""
  for tok in $s; do
    case "$tok" in
      -*) : ;;
      *) out="$out $tok" ;;
    esac
  done
  printf '%s' "$out"
}

# $1 に渡したトークン列（空白区切り、word-splitting 前提）の中に、$2 以降で指定した語が
# **この順序で**（連続でなくてよい）出現するかを判定する。
contains_subsequence() {
  local tokens="$1"; shift
  local -a want=("$@")
  local idx=0 tok
  for tok in $tokens; do
    if [ "$tok" = "${want[$idx]}" ]; then
      idx=$((idx + 1))
      [ "$idx" -eq "${#want[@]}" ] && return 0
    fi
  done
  return 1
}

# フラグ除去後のトークン列（メタ文字区切り済みの tokenized が対象。セグメント分割は行わない —
# 理由はファイル冒頭のコメント参照）。
all_nf=$(strip_flags "$tokenized")

# gh pr merge（あらゆる形。グローバルオプションの挟み込みで迂回不可）
if contains_subsequence "$all_nf" gh pr merge; then
  deny "subagent からの gh pr merge は禁止（この基盤では自動マージを行わない。マージは GitHub 上で人間が行う）"
fi

# gh api 経由のマージ（グローバルオプションの挟み込みで迂回不可）
if contains_subsequence "$all_nf" gh api; then
  # REST merge: PUT repos/<owner>/<repo>/pulls/<n>/merge
  # パスの途中にコマンド置換（`pulls/$(gh pr view ... -q .number)/merge`）があると空白で語が割れるため、
  # 空白を許す緩い形で照合する（過検知は fail-closed 方向で安全）。
  if evidence 'pulls/.*/merge'; then
    deny "subagent からの REST merge（gh api pulls/<n>/merge）は禁止"
  fi
  # REST ブランチマージ: POST repos/<owner>/<repo>/merges
  if evidence '/merges([[:space:]?]|$)'; then
    deny "subagent からの REST ブランチマージ（gh api repos/<o>/<r>/merges）は禁止"
  fi
  # GraphQL merge / auto-merge 有効化 / ref 直接マージ mutation。
  # mergeBranch は PR を経由せず head ref を base へ直接マージできる迂回経路として塞ぐ。
  if evidence 'mergePullRequest|enablePullRequestAutoMerge|mergeBranch'; then
    deny "subagent からの GraphQL merge 系 mutation（mergePullRequest / enablePullRequestAutoMerge / mergeBranch）は禁止"
  fi

  # API 経由の承認（外部レビューゲートの自作自演。）。REST は pulls/<n>/reviews（作成）と
  # pulls/<n>/reviews/<id>/events（送信）で、event フィールドが COMMENT / REQUEST_CHANGES の
  # リテラル以外（APPROVE・@file・変数・判定できない値）なら deny する。--input は本文を
  # ファイル / stdin から渡すため中身が見えず deny する。event を持たない書き込み（保留レビュー
  # の作成）と、event を持たない読み取りは許可。
  # パスの照合は、途中にコマンド置換（`pulls/$(gh pr view ... -q .number)/reviews`）があって空白で
  # 語が割れる形と、末尾スラッシュ（`reviews/`）も拾うよう緩くする。
  # 明示の GET でも event は検査する（GET の免除は、コマンド全体の `-X GET` の字面が別の gh api
  # 呼び出しやコメント（`... -f event=APPROVE # -X GET`）にあるだけで成立してしまうため置かない。
  # `GET ... -f event=APPROVE` を deny するのは意図した過検知）。
  if evidence 'pulls/.*/reviews([?/[:space:]]|$)'; then
    if match_ere "$tokenized" '(^|[[:space:]])--input([[:space:]]|=|$)'; then
      deny "subagent からの reviews API への --input（本文を判定できない）は禁止（承認の自作自演を防ぐ）"
    fi
    # event の検査はフィールド指定の引数に限る。--jq / -q / --template / -t の値（フィルタ式）は除く。
    # 引用符を追う分割が信用できない（閉じ忘れ・awk 失敗）ときは、引用符を除いた norm を空白で割る。
    # 分割の tr が失敗すると rt_keep が空になり event の検査を飛ばすため、その失敗は deny にする。
    if ! rt_keep=$(shell_tokens keep); then
      rt_keep=$(printf '%s' "$norm" | tr ' ' '\n') || deny "判定の分割（tr）に失敗したため deny（fail-closed）"
    fi
    rest_text=""; rest_drop=0
    while IFS= read -r rest_tok; do
      if [ "$rest_drop" -eq 1 ]; then rest_drop=0; continue; fi
      case "$rest_tok" in
        --jq|--template) rest_drop=1; continue ;;
        --jq=*|--template=*) continue ;;
        -[qt]|-[A-Za-z]*[qt]) rest_drop=1; continue ;;
        -[qt]?*) continue ;;
      esac
      rest_text="$rest_text ${rest_tok//$'\002'/ }"
    done <<EOF_RT
$rt_keep
EOF_RT
    rc=0
    ev_vals=$(printf '%s' "$rest_text" | grep -oiE 'event[[:space:]]*=[[:space:]]*[^[:space:]]*') || rc=$?
    [ "$rc" -le 1 ] || deny "event の検査（grep）に失敗したため deny（fail-closed）"
    while IFS= read -r ev_line; do
      [ -n "$ev_line" ] || continue
      ev_v=${ev_line#*=}
      ev_v=$(printf '%s' "$ev_v" | tr -d '[:space:]' | tr '[:lower:]' '[:upper:]')
      case "$ev_v" in
        COMMENT|REQUEST_CHANGES) : ;;
        *) deny "subagent からの reviews API の承認（event=APPROVE・判定できない event）は禁止（承認の自作自演を防ぐ）" ;;
      esac
    done <<EOF_EV
$ev_vals
EOF_EV
  fi
  # GraphQL: レビュー作成・送信の mutation（addPullRequestReviewThreadReply 等の別名は対象外）。
  # `gh api graphql` の語の位置に依らず（`/graphql`・URL 形も）mutation 名で判定する。mutation がある
  # 場合は event が COMMENT / REQUEST_CHANGES のリテラルで、$var・@file・$(...) を含まない形だけを許可
  # する（event を持たない・変数経由・引用符内の値は判定できないので deny。APPROVE の語も deny）。
  if evidence '(addPullRequestReview|submitPullRequestReview)([^A-Za-z0-9_]|$)'; then
    rc=0
    gq_vals=$(printf '%s' "$norm" | grep -oE 'event[[:space:]]*:[[:space:]]*[^[:space:],})]*') || rc=$?
    [ "$rc" -le 1 ] || deny "GraphQL の event の検査（grep）に失敗したため deny（fail-closed）"
    gq_n=0
    while IFS= read -r gq_line; do
      [ -n "$gq_line" ] || continue
      gq_v=${gq_line#*:}
      gq_v=$(printf '%s' "$gq_v" | tr -d '[:space:]')
      case "$gq_v" in
        COMMENT|REQUEST_CHANGES) gq_n=$((gq_n + 1)) ;;
        *) deny "subagent からの GraphQL レビュー承認（APPROVE・変数・判定できない event）は禁止" ;;
      esac
    done <<EOF_GQ
$gq_vals
EOF_GQ
    [ "$gq_n" -ge 1 ] || deny "subagent からの GraphQL レビュー作成・送信は event が COMMENT / REQUEST_CHANGES のリテラルで指定されない限り禁止"
    if evidence '(^|[^A-Za-z0-9_])APPROVE([^A-Za-z0-9_]|$)' \
      || match_ere "$norm" '=[[:space:]]*@'; then
      deny "subagent からの GraphQL レビュー作成・送信に APPROVE・@file が含まれる形は禁止"
    fi
  fi
  # GraphQL の query を @file / 変数 / コマンド置換（先頭が @ か $）や --input で渡す形は中身を見られない。
  if evidence '(^|[^A-Za-z0-9_])graphql([^A-Za-z0-9_]|$)'; then
    if evidence '(^|[[:space:]])(-[A-Za-z]*[fF]|--(raw-)?field)[[:space:]=]*query[[:space:]]*=[[:space:]]*[@$]' \
      || match_ere "$tokenized" '(^|[[:space:]])--input([[:space:]]|=|$)'; then
      deny "subagent からの GraphQL の query を @file / 変数 / --input で渡す形（中身を判定できない）は禁止"
    fi
  fi

  # リポジトリ設定の書き込み（ruleset・branch protection・リポジトリ本体）。承認なしの ruleset 変更
  # （fix エージェントが gh api --method PUT .../rulesets/<id> を実行した事例）の再発防止。
  # 機械的に deny する範囲はここと下の GraphQL / gh repo 系に限る（variables・secrets・actions
  # permissions・collaborators・hooks・environments 等はプロンプトの REPO_SETTINGS_POLICY による
  # 禁止のみ。best-effort）。
  # 読み取り（G0 の rules/branches・rulesets/<id> の GET 等）は止めない — 書き込みの証拠がある
  # 場合のみ deny する。証拠照合はファイル冒頭の契約どおり evidence()（norm・tokenized の両方）で行う:
  #   - 明示の書き込みメソッド（-X / --method の PUT・PATCH・POST・DELETE。-XPUT・-iX DELETE の
  #     結合ショートオプション・--method=PUT も）
  #   - gh api が暗黙に POST へ切り替えるフィールド指定（-f/-F key=value・-f=key=value・--field・
  #     --raw-field・--input）で、明示の GET が無いもの。-f/-F は key=value 形に限る（grep -F・
  #     jq -f 等の同名フラグを誤検知しないため）。GET 免除は norm のみで判定する（免除側を
  #     広げない）
  # リポジトリ本体（repos/<o>/<r> 単独。フル URL・末尾スラッシュを含む）は GET が常用されるため
  # 明示の書き込みメソッドのみで判定する。
  m_write='([Pp][Uu][Tt]|[Pp][Aa][Tt][Cc][Hh]|[Pp][Oo][Ss][Tt]|[Dd][Ee][Ll][Ee][Tt][Ee])'
  explicit_write=0
  implicit_write=0
  if evidence "(^|[[:space:]])(-[A-Za-z]*X|--method)(=|[[:space:]]*)${m_write}([^A-Za-z]|\$)"; then
    explicit_write=1
  elif scan_evidence '(^|[[:space:]])(-[A-Za-z]*[fF](=|[[:space:]]*)[^[:space:]=-][^[:space:]=]*=|--(raw-)?field([[:space:]]|=)|--input([[:space:]]|=|$))' \
    && ! match_ere "$norm" '(^|[[:space:]])(-[A-Za-z]*X|--method)(=|[[:space:]]*)[Gg][Ee][Tt]([^A-Za-z]|$)'; then
    implicit_write=1
  fi
  if [ "$explicit_write" -eq 1 ] || [ "$implicit_write" -eq 1 ]; then
    if evidence '(repos|orgs)/[^[:space:]]*/rulesets([^A-Za-z0-9_-]|$)|branches/[^[:space:]]+/protection'; then
      deny "subagent からの ruleset・branch protection の変更（gh api の書き込み）は禁止（設定変更は人間が行う。要対応事項として報告すること）"
    fi
  fi
  if [ "$explicit_write" -eq 1 ] \
    && evidence '(^|[[:space:]/])repos/[^/[:space:]]+/[^/[:space:]]+/?([^A-Za-z0-9_./-]|$)'; then
    deny "subagent からのリポジトリ設定の変更（gh api repos/<o>/<r> の書き込み）は禁止（設定変更は人間が行う。要対応事項として報告すること）"
  fi
  # GraphQL のリポジトリ設定系 mutation（ruleset・branch protection・リポジトリ本体・archive）。
  if evidence '(create|update|delete)(BranchProtectionRule|RepositoryRuleset)|updateRepository|deleteRepository|(un)?archiveRepository'; then
    deny "subagent からの GraphQL リポジトリ設定系 mutation（ruleset・branch protection・updateRepository・deleteRepository 等）は禁止"
  fi
fi

# リポジトリ設定を変える gh repo サブコマンド（gh repo view 等の読み取りは対象外）
for sub in edit rename archive unarchive delete; do
  if contains_subsequence "$all_nf" gh repo "$sub"; then
    deny "subagent からの gh repo edit / rename / archive / unarchive / delete は禁止（設定変更は人間が行う。要対応事項として報告すること）"
  fi
done

# git pull の判定。小文字へ寄せたコマンドを 2 通りに正規化し、どちらかに `git`（`-` 始まりのオプションの後は任意の語を挟む）
# `pull` の並び、または `git-pull` の語があれば deny する。pull_sp は引用符・バックスラッシュを空白に、pull_del は削除する
# （行継続も削除。`g''it pull`・`git pu\<改行>ll` の分割を戻す）。; & | ( ) 改行は区切りの ; として残し、区切りをまたいで照合しない。
# トークン化・実行位置・bash -c の解析はしないので、引数・引用符内・コミット本文に書いただけでも止まる（意図した過検知。
# `git -c a=b log --grep pull` も止まる。言い換えるか本文をファイルで渡す）。変数・alias・コマンド置換による間接実行は見逃す。
# `pull.rebase` のような設定キーは止めない。cwd は見ない。パイプのどの段の失敗も deny する（コマンド置換の中だけ pipefail）。
PULL_RE='(^|[^a-z0-9_.-])(git-pull|git([[:space:]]+-[^[:space:];]*([[:space:]]+[^[:space:];]+)*)?[[:space:]]+pull)([^a-z0-9_.=-]|$)'
pull_bsnl=$'\\\n'
pull_sp=$(set -o pipefail; printf '%s' "$cmd" | LC_ALL=C tr "'\"\`<>{}\$"$'\t\r\\\\' ' ' | LC_ALL=C tr '&|()\n' ';' | LC_ALL=C tr 'A-Z' 'a-z') \
  || deny "判定の正規化（tr）に失敗したため deny（fail-closed）"
pull_del=$(set -o pipefail; printf '%s' "${cmd//"$pull_bsnl"/}" | LC_ALL=C tr -d "'\"\`"'\\' | LC_ALL=C tr "<>{}\$"$'\t\r' ' ' | LC_ALL=C tr '&|()\n' ';' | LC_ALL=C tr 'A-Z' 'a-z') \
  || deny "判定の正規化（tr）に失敗したため deny（fail-closed）"
if match_ere "$pull_sp" "$PULL_RE" || match_ere "$pull_del" "$PULL_RE"; then
  deny "subagent からの git pull は禁止（メインの checkout の HEAD を動かし得る。最新の base は git fetch と origin/<branch> の参照で読むこと）"
fi

# レビュー承認（外部レビューゲートの自作自演を防ぐ）。--approve はフラグなので
# strip_flags 後には残らない。tokenized（フラグ除去前・メタ文字区切り済み）に対して判定する
# ことで、`--approve;echo` のようにメタ文字が空白なしで後置された形の境界判定漏れも防ぐ。
if contains_subsequence "$all_nf" gh pr review \
  && match_ere "$tokenized" '(^|[[:space:]])--approve([[:space:]]|$|=)'; then
  deny "subagent からの gh pr review --approve は禁止"
fi

# 短縮 -a（--approve の略。）。束ね書き（-ab 等）は pflag と同じく先頭から読み、値を取る
# -b / -F が来たらそれ以降は値（-ba の a は本文）。値を取るオプションの次トークンも値として読み飛ばす。
# gh pr review の後ろだけを見る。
# 走査は 2 モード:
#   normal: 引用符を追うトークン化（shell_tokens strip）。引用符の外の ; | & 改行で状態を戻し、
#           `gh pr review 5 -c -b ok; cp -a x y` の -a（別コマンドの引数）を承認と誤認しない。
#   flat:   トークン化済みの全体（tokenized）を区切りなしで走査する（over-deny 側）。引用符の中の
#           コマンド（`bash -c 'gh pr review 5 -a'`）、$( ` <( >( << で区切りが隠れる形、引用符を追えない形で使う。
# gh / git の語では状態を戻さない（`gh pr review 5 -b "see $(git rev-parse HEAD)" -a`・
# `gh pr review fix/git -a` のように引数に現れても -a を見失わないため。次のコマンドの境界は normal の区切りだけが担う）。
# 戻り値: 0 = 承認あり / 1 = なし / 2 = 引用符を追えず信用できない（normal のみ）。REV_N に review への突入回数を残す。
REV_N=0
review_scan() {
  local mode="$1" tok st=0 skip=0 body m ch rt
  REV_N=0
  if [ "$mode" = normal ]; then
    rt=$(shell_tokens strip) || return 2
  else
    # flat は最後の見直しで、ここで 2 を返すと「承認なし」と同じに扱われる。分割の失敗は deny にする
    rt=$(printf '%s' "$tokenized" | tr ' ' '\n') || deny "判定の分割（tr）に失敗したため deny（fail-closed）"
  fi
  while IFS= read -r tok; do
    if [ "$mode" = normal ] && [ "$tok" = "$SEP_MARK" ]; then st=0; skip=0; continue; fi
    if [ "$st" -lt 3 ]; then
      # コマンド名はフルパス・相対パス・大文字小文字違いでも gh として比較する（normalize_gh_tokens と同じ基準）。
      case "$tok" in
        */[Gg][Hh]|[Gg][Hh]) tok=gh ;;
      esac
      case "$tok" in
        -*) continue ;;
      esac
      case "$st:$tok" in
        0:gh) st=1 ;;
        1:pr) st=2 ;;
        2:review) st=3; REV_N=$((REV_N + 1)) ;;
      esac
      continue
    fi
    # 値トークン（-b gh の gh 等）を先に消化する。
    if [ "$skip" -eq 1 ]; then skip=0; continue; fi
    case "$tok" in
      --body|--body-file) skip=1 ;;
      --*) : ;;
      -?*)
        body=${tok#-}
        m=0
        while [ "$m" -lt "${#body}" ]; do
          ch=${body:$m:1}
          case "$ch" in
            a) return 0 ;;
            b|F) [ "$m" -eq $((${#body} - 1)) ] && skip=1; break ;;
          esac
          m=$((m + 1))
        done
        ;;
    esac
  done <<EOF_RV
$rt
EOF_RV
  return 1
}

# gh → pr → review の語順が（フラグ除去後に）何回現れるか。
count_gh_pr_review() {
  local tok idx=0 n=0
  for tok in $1; do
    case "$idx:$tok" in
      0:gh) idx=1 ;;
      1:pr) idx=2 ;;
      2:review) n=$((n + 1)); idx=0 ;;
    esac
  done
  printf '%s' "$n"
}

review_short_approve() {
  local rc=0 n_flat
  case "$cmd" in
    *'$('*|*'`'*|*'<('*|*'>('*|*'<<'*)
      review_scan flat && return 0
      return 1
      ;;
  esac
  review_scan normal || rc=$?
  [ "$rc" -eq 0 ] && return 0
  if [ "$rc" -eq 1 ]; then
    # 引用符の中のコマンド（bash -c '...'・eval '...'）は normal では 1 トークンになり review 状態に入らない。
    # 全体に gh pr review が normal の見た回数より多く現れるときは、flat で見直す。
    n_flat=$(count_gh_pr_review "$all_nf")
    [ "$n_flat" -gt "$REV_N" ] || return 1
  fi
  review_scan flat && return 0
  return 1
}
if review_short_approve; then
  deny "subagent からの gh pr review -a（--approve の短縮形）は禁止"
fi

# 別名・拡張経由の迂回封じ: gh alias（set / import 等すべて）・gh extension（install 等）
if contains_subsequence "$all_nf" gh alias; then
  deny "subagent からの gh alias は禁止（別名経由のマージ迂回を防ぐ）"
fi
if contains_subsequence "$all_nf" gh extension \
  || contains_subsequence "$all_nf" gh extensions; then
  deny "subagent からの gh extension は禁止（拡張経由のマージ迂回を防ぐ）"
fi

# マージ系以外のコマンド（gh pr comment・読み取り系等）は許可
allow_exit
