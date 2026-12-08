#!/usr/bin/env bash
# merge-gate-lib.sh — merge-gate.sh の判定だけを切り出した純関数（source 専用）
#
# 取得済みの JSON を判定語・件数へ畳む。gh・ネットワーク・時間・ファイルに触れないので、tests/merge-gate-unit.test.mjs は JSON の表を 1 回の bash 起動で検査できる。
# - 契約: 結果は stdout に 1 語（または整数）。入力が想定外の形（型違い・欠落・jq の失敗）なら非ゼロ return で何も出さず、呼び出し側が判定不能として fail-closed に倒す
# - 入力: rules は gh api --paginate の出力を平坦化したルールの配列（[.[][]]）、rsc は required status checks の [{context, integration_id}] の配列
# - 判定の根拠と各語の意味: references/automerge-design.md の G0 の節
# - 互換: macOS（bash 3.2）と Linux。jq 1.5 以降の構文だけを使う
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# 適用 ruleset 全体の分類。none = required status checks が 1 件も無い（classic のみ・保護なし）、
# source = ruleset_id が数値でない、または Repository 以外のルールがある（ただし $2 の宣言に完全一致する workflows 規則だけの
# Organization 継承は許す）、ok = それ以外。$2 = 宣言 [{path, sha}] の JSON 配列（省略・空は宣言なし = Organization 継承は常に source）。
# 宣言と一致する条件: type が workflows、parameters.workflows が 1 件以上、全要素の path と sha が宣言のどれかと完全一致（sha の無い ref 指定だけの要素は不一致）
mg_rules_class() {
  printf '%s' "$1" | jq -er --argjson decl "${2:-[]}" '
    def wf_ok($w): ($w.path | type) == "string" and ($w.sha | type) == "string" and any($decl[]; .path == $w.path and .sha == $w.sha);
    def rule_ok: (.ruleset_id | type) == "number" and (
      .ruleset_source_type == "Repository"
      or (.ruleset_source_type == "Organization" and .type == "workflows"
          and (.parameters.workflows | type) == "array" and (.parameters.workflows | length) >= 1
          and all(.parameters.workflows[]; wf_ok(.))));
    if (type != "array") then error("rules")
    elif ([.[] | select(.type == "required_status_checks")] | length) == 0 then "none"
    elif ([.[] | rule_ok] | all) | not then "source"
    else "ok" end'
}

# ruleset id $2 が Organization ソースのルールを持つか。1 = 持つ、0 = 持たない
mg_rule_is_org() {
  printf '%s' "$1" | jq -er --argjson id "$2" '[.[] | select(.ruleset_id == $id) | .ruleset_source_type] | any(. == "Organization") | if . then 1 else 0 end'
}

# Organization の ruleset の詳細（repos/<r>/rulesets/<id> の応答）が宣言どおりか。$1 = 詳細、$2 = 宣言の JSON 配列。成立 = 0、不成立・想定外 = 非ゼロ。
# 成立条件: source_type が Organization、rules が 1 件以上で全件が workflows、各 workflows 要素の path と sha が宣言に完全一致
# （enforcement と bypass_actors は mg_ruleset_ok が全 ruleset に対して別に見る）
mg_org_ruleset_ok() {
  printf '%s' "$1" | jq -e --argjson decl "${2:-[]}" '
    def wf_ok($w): ($w.path | type) == "string" and ($w.sha | type) == "string" and any($decl[]; .path == $w.path and .sha == $w.sha);
    type == "object" and .source_type == "Organization" and (.rules | type) == "array" and (.rules | length) >= 1
    and all(.rules[]; .type == "workflows" and (.parameters.workflows | type) == "array" and (.parameters.workflows | length) >= 1
      and all(.parameters.workflows[]; wf_ok(.)))' >/dev/null
}

# 実測した組織 workflow の集合。$1 = rules（実効規則の平坦な配列）、$2 = ruleset id、$3 = その ruleset の詳細。
# 実効規則（ruleset_id が $2 の Organization の workflows 規則）と詳細の双方に現れた {path, sha} だけを、重複排除した compact 配列で返す。
# 宣言（args.orgWorkflows）は含めない: 除外判定へ渡してよいのはサーバーが実際に強制している workflow だけである（宣言に余分な workflow があっても入らない）
mg_org_measured() {
  jq -nc --argjson rules "$1" --argjson id "$2" --argjson detail "$3" '
    def pairs: [.[]? | select(type == "object" and (.path | type) == "string" and (.sha | type) == "string") | {path, sha}];
    ([$rules[] | select(.ruleset_id == $id and .ruleset_source_type == "Organization" and .type == "workflows") | .parameters.workflows | pairs[]]) as $eff
    | ([$detail.rules[]? | select(.type == "workflows") | .parameters.workflows | pairs[]]) as $det
    | [$eff[] | select(. as $e | any($det[]; . == $e))] | unique'
}

# 適用 ruleset の id（重複排除・1 行 1 件）
mg_rule_ids() {
  printf '%s' "$1" | jq -er '[.[] | .ruleset_id | select(type == "number")] | unique | .[] | floor'
}

# 1 つの ruleset が有効（enforcement が active）で bypass_actors が空配列か。成立 = 0、不成立・想定外 = 非ゼロ
mg_ruleset_ok() {
  printf '%s' "$1" | jq -e '
    type == "object" and .enforcement == "active" and (.bypass_actors | type) == "array" and (.bypass_actors | length) == 0' >/dev/null
}

# 宣言 workflow の成功 check-run の check_suite id の候補（重複排除・昇順の compact 配列）。$1 = rsc、$2 = check-run の平坦な配列。
# 候補 = required の context に名前が無く、GitHub Actions（app.id 15368・slug github-actions）が発行し completed / success の check-run の check_suite.id。
# suite id が数値でなければ判定不能（非ゼロ）
mg_orgwf_suites() {
  jq -nc --argjson rsc "$1" --argjson runs "$2" '
    ([$rsc[] | .context]) as $req
    | [$runs[]
        | select(.app.id == 15368 and .app.slug == "github-actions" and .status == "completed" and .conclusion == "success"
          and (.name as $n | ($req | index($n)) | not))
        | .check_suite.id | if type == "number" then floor else error("suite") end]
    | unique'
}

# check_suite の workflow run の照会結果（actions/runs?check_suite_id= の応答）が、宣言の path の workflow の HEAD に対する成功実行 1 件か。
# $1 = 応答、$2 = 宣言、$3 = HEAD sha、$4 = 対象リポジトリ自身が持つ workflow の path の JSON 配列（必須。配列でなければ判定不能）。
# 1 = 検証済み、0 = 不一致、非ゼロ = 形の崩れ（判定不能）。
# event が pull_request / pull_request_target / merge_group の実行だけを認める（組織の workflows 規則の実行はこれらの event。push 等の通常の workflow は除外に使えない）。
# 宣言の path がリポジトリ自身の workflow の path と重なるときは検証済みにしない: 同じ path の通常の workflow の実行と、組織規則の実行を run から見分けられないため（見分けられないものは除外せず止める）。
# 示せるのは「宣言した path の、リポジトリ自身のものではない workflow の実行である」ことまでで、workflow ファイルの sha は run から読めない（sha はサーバー側の ruleset が強制する）
mg_orgwf_run_ok() {
  printf '%s' "$1" | jq -er --argjson decl "${2:-[]}" --arg head "$3" --argjson local "${4:-null}" '
    if (type != "object" or (.total_count | type) != "number" or (.workflow_runs | type) != "array" or ($local | type) != "array") then error("runs")
    elif .total_count == 1 and (.workflow_runs | length) == 1
      and (.workflow_runs[0]
        | (.path | type) == "string" and (.event == "pull_request" or .event == "pull_request_target" or .event == "merge_group") and .head_sha == $head and .status == "completed" and .conclusion == "success"
            and (.path as $p | any($decl[]; .path == $p) and ([$local[] | select(. == $p)] | length) == 0))
    then "1" else "0" end'
}

# 非再帰のツリー応答（git/trees/<sha>。再帰取得は大規模リポで切り詰め・16 MiB 超になるため使わない）から、直下の子ツリー $2 の sha を返す。
# 応答は .tree が配列かつ .truncated == false のときだけ受理し、それ以外（切り詰め・形の崩れ）は非ゼロ（判定不能）。
# 子が無い・ツリーでない（同名のファイル等）ときは空文字（= 無い。成功）。sha が 40 桁 16 進でなければ非ゼロ
mg_tree_child() {
  printf '%s' "$1" | jq -er --arg n "$2" '
    if ((.tree | type) == "array" and .truncated == false) then
      ([.tree[] | select(.type == "tree" and .path == $n) | .sha] | first // "")
      | if . == "" or (type == "string" and test("\\A[0-9a-f]{40}\\z")) then . else error("sha") end
    else error("tree") end'
}

# 非再帰のツリー応答（HEAD の .github/workflows 直下）から、workflow として読まれるファイルの path（.github/workflows/<名前>）の JSON 配列を返す。
# GitHub Actions が読むのは直下の *.yml / *.yaml だけなので、サブディレクトリ（tree）と他の拡張子は含めない。切り詰め・形の崩れは非ゼロ（判定不能）
mg_tree_workflow_paths() {
  printf '%s' "$1" | jq -ce '
    if ((.tree | type) == "array" and .truncated == false) then
      [.tree[] | select(.type == "blob") | .path | strings | select(test("\\.ya?ml\\z")) | ".github/workflows/" + .]
    else error("tree") end'
}

# 検証済みの suite（$2 = id の配列）に属する宣言 workflow の成功 check-run を、check-run 単位で外した名前の配列。$1 = check-run の平坦な配列。
# 同名の別 suite・別 App・失敗・skipped の check-run は残る（名前の偽装で除外を得られない）
mg_cr_names_kept() {
  jq -nc --argjson runs "$1" --argjson ok "$2" '
    [$runs[] | select((.app.id == 15368 and .app.slug == "github-actions" and .status == "completed" and .conclusion == "success"
        and (.check_suite.id as $s | $ok | index($s) != null)) | not) | .name]'
}

# 宣言した集約チェック（--aggregate-checks）のうち、check-run の条件を満たしたものを、宣言の path・sha と成立した check_suite の id の組にした配列（重複排除）。
# $1 = rsc、$2 = check-run の平坦な配列（id・name・status・conclusion・app・check_suite.id）、$3 = 宣言 [{name, path, sha}]。
# 宣言ごとに、App を問わず同名の check-run を全部見る。同じ (check_suite.id, app.id) の中では id 最大の 1 件（最新の attempt）だけを残し、残った全件が
# GitHub Actions（app.id 15368・slug github-actions）の completed / success で、required に同じ名前が integration_id 15368 で登録されているときだけ成立。skipped・neutral は成立させない。
# suite を宣言に束縛して返すのは、後段が suite の workflow の path をその宣言の path と照合するため。
# 同名の check-run の id が数値でない、または成立した check-run の suite id が数値でなければ判定不能（非ゼロ。形の崩れも同じ）
mg_agg_cands() {
  jq -nc --argjson rsc "$1" --argjson runs "$2" --argjson decl "$3" '
    if (($rsc | type) == "array" and ($runs | type) == "array" and all($runs[]; type == "object") and ($decl | type) == "array"
        and all($decl[]; type == "object" and (.name | type) == "string" and (.path | type) == "string" and (.sha | type) == "string")) then . else error("shape") end
    | [ $decl[] as $d
        | [$runs[] | select(.name == $d.name)] as $named
        | (if all($named[]; (.id | type) == "number") then . else error("id") end)
        | ($named | group_by([.check_suite.id, .app.id]) | map(max_by(.id))) as $latest
        | select(($latest | length) >= 1
            and all($latest[]; .app.id == 15368 and .app.slug == "github-actions" and .status == "completed" and .conclusion == "success")
            and any($rsc[]; .context == $d.name and .integration_id == 15368))
        | {path: $d.path, sha: $d.sha, suites: ([$latest[] | .check_suite.id | if type == "number" then floor else error("suite") end] | unique)}
          + (if ($d | has("pinPaths")) then {pinPaths: $d.pinPaths} else {} end) ]
    | unique'
}

# AggWorkflowTrees の応答の共通定義（mg_agg_pinned と mg_cov_pinned が共有する）。wf_repo は errors・形の崩れを error にして .data.repository を返し、
# wf_same($r) は HEAD と base の .github/workflows の tree oid が 40 桁 16 進で一致するか（取れない null は不一致）
# shellcheck disable=SC2016  # jq の変数（$t・$r 等）はシェルで展開しない
MG_WF_TREE_DEFS='
    def treeoid($t):
      if $t == null then null
      elif ($t | type) != "object" then error("shape")
      elif ($t | has("entries")) and ($t.entries | type) != "array" then error("shape")
      elif ($t.oid // null) == null then null
      elif ($t.oid | type) != "string" then error("shape")
      else $t.oid end;
    def wf_repo:
      if ((.errors // null) != null or (.data.repository | type) != "object" or (.data.repository | has("head") and has("base") | not)) then error("shape") else .data.repository end;
    def wf_same($r):
      treeoid($r.head) as $ho | treeoid($r.base) as $bo
      | if ($ho != null and $ho == $bo and ($ho | test("\\A[0-9a-f]{40}\\z"))) then true else false end;
'

# $1 = mg_agg_cands の結果、$2 = GraphQL（AggWorkflowTrees）の応答、$3（任意）= 宣言をまたいで重複を除いた集約の pinPaths の配列（別名 q<i>h・q<i>b の i は配列の添字）。次の全部を満たす組だけの配列。
#   (d) HEAD と base 先端の .github/workflows ディレクトリの tree oid が 40 桁 16 進で一致する（PR が .github/workflows 配下を 1 つも変えていない。reusable workflow の呼び出し先も含めて固定する）。取れない・一致しないなら組を評価せず [] を返す。pinPaths の有無にかかわらず必須
#   (b)(c) HEAD と base の直下の宣言 path のファイルが blob で、blob sha が宣言の sha と一致する
# $3 があるとき、pinPaths を持つ組は (d) に加えて、全 pinPaths の q<i>h と q<i>b の oid が 40 桁 16 進で一致することを求める（締める方向だけ。(d) の代わりにはしない）。取れない（null）・一致しない・$3 に無い・別名の欠落は落とす
# 直下のファイル（サブディレクトリの下は Actions が読まない）で type が blob のものだけを見る。ディレクトリ・ファイルが無い（null）、blob でない、oid が無い（null）ものは一致しない（空として扱う）。
# errors・応答の形の崩れ・想定外の型（entries が配列でない・oid が文字列でない・$3 が配列でない・組の pinPaths が空か文字列以外を含む等）は非ゼロ（判定不能）
mg_agg_pinned() {
  printf '%s' "$2" | jq -ce --argjson c "$1" --argjson all "${3:-null}" "${MG_WF_TREE_DEFS}"'
    def oids($t; $n):
      if $t == null then []
      else [($t.entries // [])[] | select(type == "object" and .type == "blob" and .name == $n) | .oid] end;
    def pins_ok($ps; $r):
      if ($ps | type) != "array" or ($ps | length) == 0 or any($ps[]; type != "string") then error("shape")
      else all($ps[]; . as $p | ($all | index($p)) as $i
        | $i != null
          and (treeoid($r["q\($i)h"]) as $x | treeoid($r["q\($i)b"]) as $y
            | ($x != null and $x == $y and ($x | test("\\A[0-9a-f]{40}\\z"))))) end;
    if ($c | type) != "array" or ($all != null and ($all | type) != "array") then error("shape") else . end
    | wf_repo as $r
    | wf_same($r) as $ws
    | if ($ws | not) then []
      else
        [ $c[] | . as $e | ($e.path | ltrimstr(".github/workflows/")) as $n
          | select(($n | contains("/") | not)
              and (if ($all != null and ($e | has("pinPaths"))) then pins_ok($e.pinPaths; $r) else true end)
              and (oids($r.head; $n) | index($e.sha) != null)
              and (oids($r.base; $n) | index($e.sha) != null)) ]
      end'
}

# $1 = GraphQL（AggWorkflowTrees）の応答、$2 = 集約の pinPaths の件数 N。別名 q<i>h・q<i>b（i = 0..N-1）が全部あれば 0（値が null のパス欠落は「ある」扱い。mg_agg_pinned が落とす）。
# 別名の欠落・errors・形の崩れ・N が number・非負・整数でないとき（負数・小数を含む）は非ゼロ（判定不能）
mg_agg_pin_keys() {
  printf '%s' "$1" | jq -e --argjson n "$2" "${MG_WF_TREE_DEFS}"'
    if ($n | type) == "number" and $n >= 0 and $n == ($n | floor) then . else error("n") end
    | wf_repo as $r
    | all(range(0; $n); . as $i | ($r | has("q\($i)h") and has("q\($i)b")))' >/dev/null 2>&1
}

# $1 = GraphQL（AggWorkflowTrees）の応答、$2 = pinPaths の件数 N。--covered-checks の除外の前提（gate の判定が依存するファイルを PR が変えていない）を見る。
# HEAD と base の .github（別名 gh・gb）と pinPaths の各パス（p<i>h・p<i>b）の oid が全組 40 桁 16 進で一致すれば 1、
# どれか取れない（null = パスが無い）・一致しないなら 0。別名の欠落・errors・形の崩れは非ゼロ（判定不能）
mg_cov_pinned() {
  printf '%s' "$1" | jq -er --argjson n "$2" "${MG_WF_TREE_DEFS}"'
    def pairs: [["gh", "gb"]] + [range(0; $n) | ["p\(.)h", "p\(.)b"]];
    def same($a; $b): treeoid($a) as $x | treeoid($b) as $y | ($x != null and $x == $y and ($x | test("\\A[0-9a-f]{40}\\z")));
    wf_repo as $r
    | if all(pairs[]; . as $k | ($r | has($k[0]) and has($k[1]))) then . else error("shape") end
    | if all(pairs[]; same($r[.[0]]; $r[.[1]])) then "1" else "0" end' 2>/dev/null
}

# $1 = actions/runs?check_suite_id= の応答。判定に要る項目だけの行 {n: total_count, r: [{p: path, e: event, h: head_sha}]} へ畳む。形の崩れは非ゼロ（判定不能）
mg_agg_run_row() {
  printf '%s' "$1" | jq -ce 'if (type == "object" and (.total_count | type) == "number" and (.workflow_runs | type) == "array" and all(.workflow_runs[]; type == "object"))
    then {n: .total_count, r: [.workflow_runs[] | {p: .path, e: .event, h: .head_sha}]} else error("runs") end'
}

# 検証済みの集約の suite の id（昇順の compact 配列）。$1 = mg_agg_pinned の結果（{path, sha, suites} の配列）、$2 = suite id（文字列）→ mg_agg_run_row の行の連想配列、$3 = HEAD sha。
# 宣言の suites の全件について、その suite の workflow run が 1 件だけで、path が宣言の path・event が pull_request / pull_request_target / merge_group・head_sha が HEAD のときだけ、
# その宣言の suites を返す（1 件でも欠けたら宣言ごと返さない）。run の status・conclusion は問わない（失敗・未完了の兄弟は checks 段が止める）。
# 示せるのは「宣言した path の workflow の、HEAD に対する PR 系の実行である」ことまでで、run が使った workflow ファイルの版は run から読めない（版は mg_agg_pinned の HEAD と base の blob sha が根拠）
mg_agg_verified() {
  jq -nc --argjson c "$1" --argjson rows "$2" --arg head "$3" '
    def run_ok($s; $path):
      ($rows[($s | tostring)]) as $w
      | ($w | type) == "object" and $w.n == 1 and ($w.r | length) == 1
        and ($w.r[0] | .p == $path and (.e == "pull_request" or .e == "pull_request_target" or .e == "merge_group") and .h == $head);
    if (($c | type) == "array" and ($rows | type) == "object") then . else error("shape") end
    | [ $c[] | . as $e | select(all($e.suites[]; run_ok(.; $e.path))) | $e.suites[] ] | unique'
}

# 検証済みの集約の suite（$2 = mg_agg_verified の id の配列）に属する GitHub Actions の check-run を、check-run 単位で外した配列。$1 = check-run の平坦な配列。
# 兄弟の status・conclusion は問わない（失敗・未完了の兄弟は checks 段が止める）。別 App・別 suite・suite id が数値でない check-run は残る
mg_agg_drop() {
  jq -nc --argjson runs "$1" --argjson ok "$2" '
    [$runs[] | select((.app.id == 15368 and .app.slug == "github-actions" and (.check_suite.id | type) == "number"
        and (.check_suite.id as $s | $ok | index($s) != null)) | not)]'
}

# レビュースレッド解消の必須化（pull_request ルールのどれかが required_review_thread_resolution == true）。1 = 強制、0 = なし
mg_thread_enforced() {
  printf '%s' "$1" | jq -er '[.[] | select(.type == "pull_request")] | any(.parameters.required_review_thread_resolution == true) | if . then 1 else 0 end'
}

# required status checks の {context, integration_id} の重複排除済み配列（compact JSON）
mg_rsc() {
  printf '%s' "$1" | jq -ec '[.[] | select(.type == "required_status_checks") | .parameters.required_status_checks[] | {context: .context, integration_id: .integration_id}] | unique'
}

# 宣言した外部チェック（App ID + context の組）に完全一致する required check の件数。$1 = rsc、$2 = App ID（数値）、$3 = context
mg_external_bound_count() {
  printf '%s' "$1" | jq -er --argjson appid "$2" --arg ctx "$3" '[.[] | select(.integration_id == $appid and .context == $ctx)] | length'
}

# required に含まれない client-only の context の件数。$1 = rsc、$2 = check-run 名の配列、$3 = commit status の context の配列
mg_client_only_count() {
  jq -nr --argjson rsc "$1" --argjson cr "$2" --argjson st "$3" '
    ([$rsc[] | .context]) as $req | [($cr + $st) | unique | .[] | select(. as $c | ($req | index($c)) | not)] | length'
}

# integration_id が数値でない required check の件数（任意の発行元で条件を満たせるため発行元を束縛できない）
mg_unbound_count() {
  printf '%s' "$1" | jq -er '[.[] | select((.integration_id | type) != "number")] | length'
}

# 宣言の integration_id と一致する App 発行の check-run が HEAD に無い required context の件数。$1 = rsc、$2 = [{n, a}] の配列
mg_unissued_count() {
  jq -nr --argjson rsc "$1" --argjson runs "$2" '
    [$rsc[] | select(. as $r | (($r.integration_id | type) == "number" and ($runs | any(.n == $r.context and .a == $r.integration_id))) | not)] | length'
}

# チェックの state の配列 → 「総数 合格以外の件数」。合格 = SUCCESS / NEUTRAL / SKIPPED
mg_checks_counts() {
  printf '%s' "$1" | jq -er '
    if (type == "array" and all(.[]; type == "string")) then
      "\(length) \([.[] | select(. != "SUCCESS" and . != "NEUTRAL" and . != "SKIPPED")] | length)"
    else error("states") end'
}

# 外部チェック App 1 件の判定（check-run が全件合格、0 件ならレビューで代替。どちらでも HEAD への CHANGES_REQUESTED は止める）。
# $1 = その App の check-run の結論（無ければ状態）の配列、$2 = その App の [bot] が HEAD sha に付けたレビュー state の配列。
# 結果: ok / not-green（check-run が不合格・未完了）/ missing（合格の根拠が無い、または HEAD への CHANGES_REQUESTED がある）
mg_external_verdict() {
  jq -nr --argjson cr "$1" --argjson rv "$2" '
    def n(x): [$rv[] | select(. == x)] | length;
    if ($cr | length) >= 1 then
      (if ([$cr[] | select(. != "success" and . != "neutral" and . != "skipped")] | length) > 0 then "not-green"
        elif n("CHANGES_REQUESTED") >= 1 then "missing" else "ok" end)
    else
      (if n("APPROVED") >= 1 and n("CHANGES_REQUESTED") == 0 and n("COMMENTED") == 0 and n("PENDING") == 0 then "ok" else "missing" end)
    end'
}
