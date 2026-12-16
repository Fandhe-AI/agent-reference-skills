# base CI プローブの手順・スクリプト・実行例

本書は [automerge-design.md](../automerge-design.md)（索引）から分けた主題別ファイル。base CI プローブの手順（スクリプト本体・実行例）を置く。他のファイルの節を指すときはファイル名と節名で書く。

### 補償策の成立確認（base CI プローブ）（続き: プローブ手順）

- **プローブ手順**: 対象ブランチはエントリの `@<branch>`（`implement-issue-tree` の `args.branch` と同一値を明示する）で指定する。**省略時のみ** `gh repo view --json defaultBranchRef` で既定ブランチへフォールバックする（`main` 決め打ち禁止は既定ブランチ解決時も同様）。ブランチ名は `jq -sRr '@uri'` でエンコードしてから API パスへ展開する（`release/1.0` 等の `/` 対策）。head sha の存在確認は終了コードではなく HTTP status で行う（`gh api` はエラーも stdout に出すため）。続いて `gh api repos/<repo>/actions/workflows --paginate --slurp | jq '[.[].workflows[] | select(.state == "active") | {name, path, id}]'` で全ページを集約した active workflow の `name`→`path`→`id` 対応を取得し（`--slurp` と `--jq` は併用不可のため外部 `jq` へパイプする。`jq` 不在時は判定不能。**パイプの終了ステータスも確認する**。`set -o pipefail` 下でも、代入結果を使う前に明示チェックしないと、先行ページだけで有効な JSON 配列が生成された場合に後続ページの取得失敗を見逃し、ページを跨ぐ同名 workflow を検出できないまま通過し得る）、必須集合の各名前について対応する `path` の件数を数える。1 件ちょうどでない名前（0 件・複数件のいずれも）が 1 つでもあればその時点で判定不能として次のリポへ進む（`gh run list` を呼ぶ前に fail-closed）。1 件に確定した名前は対応する `id`（workflow データベース ID）へ解決し、以降の run 突き合わせの同定根拠として使う（`workflowName` の文字列一致のみだと、無効化・改名された別 workflow が過去に同じ名前を持っていた場合の run まで拾い得るため — 詳細は `base-ci-probe-rationale.md` の「`workflowName` は同名衝突があり得る識別子」の項）。次に `gh run list -R <repo> -c <head> -L 100 --json workflowName,workflowDatabaseId,status,conclusion,event,headBranch` を取得し、応答が配列であることを検証したうえで**配列長が取得上限 100 件に到達していないことも検証する**（到達時は取得できた分だけを集計すると取得範囲外の失敗・未完了 run を見落とすため、判定不能として扱う。件数を上げる場合もこの上限チェック自体は必須のまま残す）。`gh run list -c <head>` は commit SHA のみで絞り込み、headBranch を見ないため、同じ SHA を指す feature branch・別ブランチ・tag への push run も混入し得る（feature branch 上で必須 workflow が成功した後、その SHA が base へ fast-forward されても base push が paths 条件等で起動しなかった場合、feature-branch 側の run だけで required_missing が空かつ全件 success となり、base CI 未実行にもかかわらず green と誤判定される）。そのため push run の絞り込みは **`event == "push"` かつ `headBranch == <対象ブランチ名>`** を必須条件とし、この 2 条件を満たす run について**必須 workflow の充足は `workflowDatabaseId` を前段で解決した `id` と突き合わせて判定する**（`workflowName` は表示・ログ用の補助情報に留め、同定根拠には使わない。値はシェルへ展開せず jq 内の比較に閉じる。比較対象は呼び出し側が `--arg` で渡す必須集合の文字列と、そこから解決した `id` の JSON のみ）。**集計の直前に対象ブランチの head sha を再取得し、プローブ冒頭で取得した head と一致することを確認する**（workflow 一覧取得・run list 取得の間に base が更新されると、古い head の run がすべて成功していても現在の base に未検証の新しいコミットがある状態を green と誤判定し得るため。不一致は判定不能として次のリポへ進む。取り直して再測はしない — その場で再取得すると同じ競合が再発し得るため、呼び出し側が改めてプローブを実行する）。`while` / `for` ループはインライン実行不可の環境があるため 1 ファイルにしてから `bash <file> '<repo>[@<branch>]:["workflow1","workflow2"]'` で実行する（`ruleset-policy.md` 手順 A / 手順 B と同型。必須 workflow 集合は JSON 配列で渡す。呼び出し側はシェルの引用符でエントリ全体をクォートすること）。1 リポの判定不能で全体を止めない（`exit` ではなく `continue` で次のリポへ進む）。

  ```bash
  #!/usr/bin/env bash
  # base CI プローブ: 対象（マージ先）ブランチ head で「意味的コンフリクト検出に必須な
  # workflow 集合」が push イベントで起動し尽くし、かつ全件が失敗・未完了・判定不能なしで
  # 完了しているかを判定する。引数は 'owner/repo[@branch]:["workflowName1","workflowName2"]' の
  # 並び（コロンの後に必須 workflow の name: 値を JSON 配列で列挙する — Issue #363。
  # GitHub Actions の workflow 名にはカンマを含められるため、カンマ区切り文字列では区切りと
  # 衝突し誤分割される。必須集合は呼び出し側が .github/workflows/*.yml と *.yaml の両方を
  # 事前確認して決め打つ — 常時起動する軽量ドキュメント用 workflow のみを根拠に green 判定
  # しないため）。`@branch` は対象ブランチ（`implement-issue-tree` の `args.branch` と同一値）
  # を明示する。省略時のみ既定ブランチへフォールバックする（後方互換: 既存の
  # "owner/repo:[...]" 形式はそのまま動く。ただし旧カンマ区切り "owner/repo:workflow" 形式は
  # JSON として不正なため判定不能で拒否する — 黙って誤分割する経路を残さない）。1 リポの
  # 判定不能で全体を止めない（continue で継続）。
  set -uo pipefail

  # 外部 jq への依存を先に確認する。本スクリプトは workflow 一覧の集約に
  # `gh api --paginate --slurp | jq` を使う（gh は --slurp と --jq を併用できない）。
  # jq が無いと全リポが「判定不能」になり、補償策が丸ごと無効化されたことに
  # 気づけないため、ここで止める（SKILL.md の (B) 診断コマンドと同じ扱い）。
  command -v jq >/dev/null || { echo "jq が見つからないためプローブを中断する" >&2; exit 1; }

  for entry in "$@"; do
    target="${entry%%:*}"       # owner/repo[@branch]
    required_json="${entry#*:}"
    if [ "${required_json}" = "${entry}" ] || [ -z "${required_json}" ]; then
      echo "${target}: 判定不能 — 必須 workflow 集合が未指定（'owner/repo[@branch]:[\"name1\",\"name2\"]' 形式で明示すること）"; continue
    fi

    # 必須集合は JSON 配列（要素 1 個以上・全要素が非空文字列）のみを受理する。
    # 旧カンマ区切り形式（例: "CI,Lint"）は JSON として不正なため、ここで判定不能へ
    # 落ちて gh API を一切呼ばずに終端する（fail-closed。カンマ入りの workflow 名を
    # 存在しない複数名へ黙って誤分割する経路を残さないため — Issue #363）。
    if ! printf '%s' "${required_json}" | jq -e 'type == "array" and length >= 1 and all(.[]; type == "string" and length > 0)' >/dev/null 2>&1; then
      echo "${target}: 判定不能 — 必須 workflow 集合が JSON 配列でない（旧カンマ区切り形式は受理しない。'[\"name1\",\"name2\"]' 形式で指定すること）"; continue
    fi

    # リポジトリ名に @ は使えず、git の refname は : を含められないため、
    # 「最初の : の手前 = owner/repo[@branch]、最初の @ の手前 = owner/repo」で
    # 一意に分解できる。誤パースは fail-open 方向（判定不能を回避してしまう）の
    # ため、%%/# の等価トリックではなく case による明示分岐にして目視・テストで
    # 確認できる形にする。
    case "${target}" in
      *@*) repo="${target%%@*}"; branch="${target#*@}"; branch_explicit=1 ;;
      *)   repo="${target}";     branch="";              branch_explicit=0 ;;
    esac
    case "${repo}" in
      */*/*|*/) echo "${target}: 判定不能 — owner/repo 形式でない"; continue ;;
      */*) : ;;
      *) echo "${target}: 判定不能 — owner/repo 形式でない"; continue ;;
    esac

    # "@" が明示されたのに branch が空（"owner/repo@:workflow" 等）は、指定対象を
    # 検査できないまま既定ブランチへ fail-open フォールバックしてはならない。
    # 明示指定の有無を branch_explicit で保持し、空なら判定不能で終端する。
    if [ "${branch_explicit}" = 1 ] && [ -z "${branch}" ]; then
      echo "${target}: 判定不能 — @ の後にブランチ名が空（既定ブランチへフォールバックしない）"; continue
    fi

    if [ -n "${branch}" ]; then
      # 対象ブランチが明示指定された場合は gh repo view を呼ばない（API 呼び出し
      # 削減に加え、既定ブランチ取得の失敗が明示指定ランを巻き込むのを防ぐ）。
      # 空白・タブ・制御文字・非 ASCII を含むブランチ名は fail-closed で判定不能
      # とする（LC_ALL=C の非印字検出。git は非 ASCII ブランチ名を許容するが、
      # このプローブでは同定の確実性を優先し判定不能側へ倒す）。
      if printf '%s' "${branch}" | LC_ALL=C grep -q '[^ -~]' || printf '%s' "${branch}" | grep -q '[[:space:]]'; then
        echo "${target}: 判定不能 — ブランチ名に空白・非印字・非 ASCII 文字を含む"; continue
      fi
    else
      branch=$(gh repo view "${repo}" --json defaultBranchRef --jq '.defaultBranchRef.name' 2>/dev/null)
      case "${branch}" in
        ""|*" "*) echo "${repo}: 判定不能 — defaultBranchRef を取得できない"; continue ;;
      esac
    fi
    branch_enc=$(printf '%s' "${branch}" | jq -sRr '@uri')

    code=$(gh api -i "repos/${repo}/commits/${branch_enc}" 2>/dev/null | awk 'NR==1{print $2}')
    if [ "${code}" != "200" ]; then
      echo "${repo}@${branch}: 判定不能 (HTTP ${code:-?}) — head sha を取得できない"; continue
    fi
    head=$(gh api "repos/${repo}/commits/${branch_enc}" --jq '.sha' 2>/dev/null)
    if ! printf '%s' "${head}" | grep -Eq '(^[0-9a-f]{40}$)'; then
      echo "${repo}@${branch}: 判定不能 — head sha が 40 桁 hex でない"; continue
    fi

    # workflowName は同名衝突があり得る識別子（複数 workflow ファイルが同一 name: を
    # 持てる仕様）。必須集合の各名前が active workflow のちょうど 1 path に対応する
    # ことを確認する（0 件・複数件のいずれも run list の workflowName 突き合わせが
    # 同定根拠にならないため fail-closed）。--paginate と --jq を素朴に組み合わせると
    # jq フィルタがページ単位で適用され、ページを跨いだ同名重複を検出できない
    # （group_by(.name) がページ内でしか集約されない）。そのため --slurp で全ページの
    # 生レスポンスを 1 配列に集約してから 1 回の jq 呼び出しで展開する。
    # --slurp は --jq と併用できない（gh が
    # "the --slurp option is not supported with --jq or --template" で拒否する）ため、
    # gh 側は生 JSON を出すだけにして外部の jq へパイプする。併用形のまま
    # 2>/dev/null を付けると全リポが「判定不能」へ倒れ、fail-closed ではあるが
    # 補償策そのものが無効化される。
    # `pipefail` はパイプの非ゼロ終了をコマンド全体の終了ステータスへ伝えるが、
    # 代入した後に終了ステータスを確認しないと効果がない。先行ページだけで
    # 有効な JSON 配列が返るとページ跨ぎの取得失敗を素通しし、後続ページにある
    # 同名 workflow を見落として「ちょうど1 path」判定を誤らせ得るため、
    # 代入自体を if で囲んで fail-closed にする。
    if ! workflows=$(gh api "repos/${repo}/actions/workflows" --paginate --slurp 2>/dev/null \
                  | jq '[.[].workflows[] | select(.state == "active") | {name, path, id}]' 2>/dev/null); then
      echo "${repo}@${branch}: 判定不能 — workflow 一覧の取得が失敗（ページ取得の途中失敗を含む）"; continue
    fi
    if ! printf '%s' "${workflows}" | jq -e 'type == "array"' >/dev/null 2>&1; then
      echo "${repo}@${branch}: 判定不能 — workflow 一覧を取得できない"; continue
    fi
    bad_hit=$(printf '%s' "${workflows}" | jq -r --argjson req "${required_json}" '
      $req as $required |
      (group_by(.name) | map({name: .[0].name, count: length})) as $counts |
      [
        $required[] | . as $n |
        (([$counts[] | select(.name == $n) | .count][0]) // 0) as $c |
        select($c != 1) | "\($n):\($c)"
      ] | join(" / ")')
    if [ -n "${bad_hit}" ]; then
      echo "${repo}@${branch}: 判定不能 — 必須 workflow 名が active workflow のちょうど1 path に対応しない（0件=未存在 / 複数件=同名衝突）: ${bad_hit}"; continue
    fi

    # 必須集合の各名前を、直前の1:1検証で確定した active workflow の `id`
    # （workflow データベース ID。path 変更・名前変更を跨いでも同一 workflow を指す
    # 安定な識別子）に解決しておく。run 側の突き合わせを workflowName の文字列一致
    # のみに頼ると、対象 workflow が無効化・改名された後に残る過去の run（無効化
    # 前は同じ名前で存在した別 workflow の run を含む）まで拾い、その run が
    # たまたま成功していれば green を偽装できてしまう（同名だが別 workflow という
    # なりすまし）。id 束縛によりこの偽装経路を塞ぐ。
    required_map=$(printf '%s' "${workflows}" | jq -c --argjson req "${required_json}" '
      . as $wfs |
      $req as $required |
      [ $required[] | . as $n | { name: $n, id: ($wfs[] | select(.name == $n) | .id) } ]')

    runs=$(gh run list -R "${repo}" -c "${head}" -L 100 \
            --json workflowName,workflowDatabaseId,status,conclusion,event,headBranch 2>/dev/null)
    if ! printf '%s' "${runs}" | jq -e 'type == "array"' >/dev/null 2>&1; then
      echo "${repo}@${branch}: 判定不能 — run list の応答が配列でない"; continue
    fi
    total_count=$(printf '%s' "${runs}" | jq 'length' 2>/dev/null)
    if ! printf '%s' "${total_count}" | grep -Eq '(^[0-9]+$)'; then
      echo "${repo}@${branch}: 判定不能 — 取得件数を数値として読めない"; continue
    fi
    if [ "${total_count}" -ge 100 ]; then
      echo "${repo}@${branch}: 判定不能 — run list が取得上限 100 件に到達（切り捨ての可能性。ページングで全件取得するか件数を上げて再測する）"; continue
    fi

    # workflow 一覧取得・run list 取得の間に base が更新され得るため、集計直前に
    # head sha を再取得して冒頭で取得した head と一致するか確認する。不一致のまま
    # 集計すると、古い head の run が全件成功していても現在の base に未検証の
    # 新しいコミットがある状態を green と誤判定する（strict=false が前提にする
    # 「ラン完了後の base CI green」補償策そのものを無効化する）。ここでは
    # continue で次のリポへ進むのみとし、その場での取り直しはしない
    # （同じ競合が再発し得るため、呼び出し側が改めてプローブ全体を再実行する）。
    # 再取得自体が認証切れ・ネットワーク断・レート制限で失敗した場合、stderr を
    # 捨てたままだと recheck が空文字や非 SHA になり得る。それを head と単純比較
    # すると API 障害を「base head 更新のレース」と誤分類し、運用者を再測定へ
    # 誘導してしまう（実際の障害の是正から遠ざける）。そこで冒頭の head 取得と
    # 同様に HTTP status での成否確認 → 40 桁 hex 形式の検証を先に行い、
    # 「API 障害」と「実際の SHA 不一致」を別メッセージで区別する。
    recheck_code=$(gh api -i "repos/${repo}/commits/${branch_enc}" 2>/dev/null | awk 'NR==1{print $2}')
    if [ "${recheck_code}" != "200" ]; then
      echo "${repo}@${branch}: 判定不能 — 集計中の head 再取得に失敗（HTTP ${recheck_code:-?}）。base 更新のレースと区別できないため判定不能とする"; continue
    fi
    recheck=$(gh api "repos/${repo}/commits/${branch_enc}" --jq '.sha' 2>/dev/null)
    if ! printf '%s' "${recheck}" | grep -Eq '(^[0-9a-f]{40}$)'; then
      echo "${repo}@${branch}: 判定不能 — 集計中の head 再取得が 40 桁 hex を返さない（API 応答異常）"; continue
    fi
    if [ "${recheck}" != "${head}" ]; then
      echo "${repo}@${branch}: 判定不能 — 集計中に base head が更新された（旧: ${head:0:8} / 新: ${recheck:0:8}）"; continue
    fi

    # -c で 1 リポ 1 行にする（複数リポを並べたときに目視で差分を追えるようにするため）。
    # `gh run list -c "${head}"` は commit SHA のみで絞り込み、headBranch を見ない
    # ため、同じ SHA を指す feature branch・別ブランチ・tag への push run も
    # 混入し得る（feature branch 上で必須 workflow が成功した後、その SHA が
    # base へ fast-forward されても base push が paths 条件等で起動しなかった
    # 場合、feature-branch 側の run だけで required_missing==[] かつ全件 success
    # となり、base CI 未実行にもかかわらず green と誤判定される）。そのため
    # push run の絞り込みは `.headBranch == $b`（対象ブランチ）を必須条件に含める。
    # 必須 workflow の充足判定は `workflowName` の文字列一致ではなく
    # `workflowDatabaseId` を `required_map` の `id`（直前で 1:1 検証済みの active
    # workflow に解決済み）と突き合わせる。名前一致のみだと、無効化・改名された
    # 別 workflow の過去 run が同じ `workflowName` を持っていた場合にそれを本物と
    # 誤認し得る（なりすまし）。id 束縛によりこの経路を塞ぐ。
    # 集計は必須 workflow の run（$rp）に限定する（必須外の skipped/neutral/失敗は
    # 補償策の合否と無関係のため除外。push_total は push CI の構造的不在検出のため
    # 全 run（$p）を数える — Issue #364）。$rp は $req_ids（必須集合の id 集合）との
    # workflowDatabaseId 突き合わせで抽出する。必須集合自身の run が skipped/neutral
    # で完了した場合は $rp 内で引き続き unknown に計上し green へ倒さない（厳格側の
    # 設計は必須集合の内側で維持する）。
    printf '%s' "${runs}" | jq -c --arg r "${repo}" --arg b "${branch}" --arg h "${head:0:8}" --argjson reqmap "${required_map}" '
      [.[] | select(.event == "push" and .headBranch == $b)] as $p |
      ($reqmap | map(.id)) as $req_ids |
      [$p[] | select(.workflowDatabaseId | IN($req_ids[]))] as $rp |
      ($rp | map(.workflowDatabaseId)) as $seen_ids |
      ($reqmap | map(select(([.id] - $seen_ids) | length > 0) | .name)) as $missing |
      {
        repo: $r, branch: $b, head: $h,
        push_total: ($p | length),
        required_push_total: ($rp | length),
        required_missing: $missing,
        incomplete: ([$rp[] | select(.status != "completed")] | length),
        failed:     ([$rp[] | select(.status == "completed" and .conclusion != null
                       and ((.conclusion | IN("failure","cancelled","timed_out","action_required","startup_failure","stale")))
                     )] | length),
        unknown:    ([$rp[] | select(.status == "completed"
                       and ((.conclusion // "") | IN("success",
                            "failure","cancelled","timed_out","action_required","startup_failure","stale") | not)
                     )] | length)
      }'
  done
  ```

  実行例（`Fandhe-AI/agent-cli-skills` で実測。本リポは `.github/workflows/ci.yml` のみが `on.push` を持ち、workflow レベルの `name:` は `CI` の1本のため必須集合は JSON 配列 `["CI"]`）。フォールバック形（`@branch` 省略、既定ブランチ `main` を検査）:

  ```
  $ bash probe.sh 'Fandhe-AI/agent-cli-skills:["CI"]'
  {"repo":"Fandhe-AI/agent-cli-skills","branch":"main","head":"b1edb268","push_total":1,"required_push_total":1,"required_missing":[],"incomplete":0,"failed":0,"unknown":0}
  ```

  対象ブランチ明示形（`@branch` で非既定ブランチを検査。本リポの `ci.yml` は `push: branches: [main]` のため非既定ブランチでは push run が起動せず `push_total: 0` = 補償策不成立になる）:

  ```
  $ bash probe.sh 'Fandhe-AI/agent-cli-skills@fix/352-post-failure-compensation:["CI"]'
  {"repo":"Fandhe-AI/agent-cli-skills","branch":"fix/352-post-failure-compensation","head":"b140607f","push_total":0,"required_push_total":0,"required_missing":["CI"],"incomplete":0,"failed":0,"unknown":0}
  ```

  fail-closed 経路も同じスクリプトで実測している（`gh run list` へ到達する前に打ち切られる）:

  ```
  $ bash probe.sh 'Fandhe-AI/agent-cli-skills:["NoSuchWorkflow"]'
  Fandhe-AI/agent-cli-skills@main: 判定不能 — 必須 workflow 名が active workflow のちょうど1 path に対応しない（0件=未存在 / 複数件=同名衝突）: NoSuchWorkflow:0

  $ bash probe.sh 'Fandhe-AI/agent-cli-skills'
  Fandhe-AI/agent-cli-skills: 判定不能 — 必須 workflow 集合が未指定（'owner/repo[@branch]:["name1","name2"]' 形式で明示すること）

  $ bash probe.sh 'Fandhe-AI/agent-cli-skills@no/such/branch:["CI"]'
  Fandhe-AI/agent-cli-skills@no/such/branch: 判定不能 (HTTP 422) — head sha を取得できない
  ```

  旧カンマ区切り形式は JSON として不正なため判定不能で拒否される（gh API を呼ぶ前に終端する。カンマ入りの名前を存在しない複数名へ誤分割する経路がないことの直接証拠）:

  ```
  $ bash probe.sh 'Fandhe-AI/agent-cli-skills:CI,Lint'
  Fandhe-AI/agent-cli-skills: 判定不能 — 必須 workflow 集合が JSON 配列でない（旧カンマ区切り形式は受理しない。'["name1","name2"]' 形式で指定すること）
  ```

  集計直前の head 再確認による判定不能も実測している（`recheck` を強制的に不一致させたスクリプトで検証。実運用ではこの分岐は base head が本当に更新された場合にのみ通る）:

  ```
  $ bash probe_forced_mismatch.sh 'Fandhe-AI/agent-cli-skills:["CI"]'
  Fandhe-AI/agent-cli-skills@main: 判定不能 — 集計中に base head が更新された（旧: 1dacc6b6 / 新: deadbeef）
  ```
