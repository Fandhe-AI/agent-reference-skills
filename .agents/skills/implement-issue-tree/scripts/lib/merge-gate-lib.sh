#!/usr/bin/env bash
# merge-gate-lib.sh — merge-gate.sh の判定だけを切り出した純関数（source 専用。Issue #603 第 6 弾）
#
# 呼び出し元: merge-gate.sh（本体）と tests/merge-gate-unit.test.mjs（表で単体検査する）。
# 役割: 取得済みの JSON を判定語・件数へ畳む部分だけを持つ。gh・ネットワーク・時間・ファイルに触れないので、
#       テストは gh なしで JSON の表を 1 回の bash 起動で検査できる（実時間を待たない）。
# 契約: 結果は stdout に 1 語（または整数）を出す。入力が想定外の形（型違い・欠落・jq の失敗）のときは非ゼロ return で
#       何も出さない。呼び出し側はそれを判定不能として fail-closed に倒す（合格にしない）。
#       rules は gh api --paginate の出力を平坦化した「ルールの配列」（[.[][]]）、rsc は required status checks の
#       [{context, integration_id}] の配列。判定の根拠と各語の意味は references/automerge-design.md の G0 の節にある。
# 互換: macOS（BSD userland・bash 3.2）と Linux の両方で動く。jq 1.5 以降の構文だけを使う。
#
# このファイルは単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象に含む。
# 読み込み済みを示す変数でのガードは置かない（環境から継承した変数で定義が飛ばされ、export -f した偽の関数が使われるのを防ぐ）。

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

# 外部チェック App 1 件の判定。$1 = cursor（レビュー到着 + 否定的 state なし）か other（check-run が合格、0 件ならレビューで代替）、
# $2 = その App の check-run の結論（無ければ状態）の配列、$3 = その App の [bot] が HEAD sha に付けたレビュー state の配列。
# 結果: ok / not-green（check-run が不合格・未完了）/ missing（合格の根拠が無い）
mg_external_verdict() {
  jq -nr --arg kind "$1" --argjson cr "$2" --argjson rv "$3" '
    def n(x): [$rv[] | select(. == x)] | length;
    if $kind == "cursor" then
      (if ($rv | length) == 0 or n("CHANGES_REQUESTED") > 0 then "missing" else "ok" end)
    elif ($cr | length) >= 1 then
      (if ([$cr[] | select(. != "success" and . != "neutral" and . != "skipped")] | length) > 0 then "not-green" else "ok" end)
    else
      (if n("APPROVED") >= 1 and n("CHANGES_REQUESTED") == 0 and n("COMMENTED") == 0 and n("PENDING") == 0 then "ok" else "missing" end)
    end'
}
