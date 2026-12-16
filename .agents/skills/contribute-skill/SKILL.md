---
name: contribute-skill
description: ローカルで改修した `skills/<skill-name>/` を upstream リポジトリ (Fandhe-AI/agent-cli-skills 等) へ PR として投稿する。`skills-lock.json` の `source` を読み、`Fandhe-AI/` 以外への push は安全弁で中止。clone → 反映 → セキュリティチェック → ブランチ作成 → push → `gh pr create` を実行。マージ後は sync-skills-lock で hash 更新。「スキルを upstream に貢献」「外部リポジトリに PR」などで使用。
argument-hint: "<skill-name> (例: contribute-skill create-pr)"
user-invocable: true
model: sonnet
---

# contribute-skill

ローカルで改修した `skills/<skill-name>/` を、`skills-lock.json` に記録された upstream リポジトリへ PR として投稿します。

詳細・背景は `references/` に分けてある。各ファイルは 10 KB 未満で、節に分かれていないものが多い。下の索引で場面に合うファイルを選び、全文を読む。Step 1・2 の安全弁のフェンスは本文に置いてあり、references を読まなくても実行できる。

## 参照索引

| 場面 | 読むファイル |
|------|-------------|
| Step 1: 引数が空のときの候補列挙と、検査の背景を確認するとき | `references/skill-resolution.md` |
| Step 2: `Fandhe-AI/` 安全弁の検査の背景を確認するとき | `references/upstream-validation.md` |
| Step 5: スクリプトの内部処理（配置判定・削除伝搬・symlink 境界検証）を確認するとき。**Step 5 の実行前に必ず読む** | `references/copy-internals.md` |
| 安全弁・fail-closed の根拠と限界の全文を確認するとき | `references/safety-notes.md` |

## 前提条件

- `gh` CLI がインストールされ認証済みであること（対象 org への push / PR 権限が必要）
- 対象スキルが `skills-lock.json` に登録され `source` を持つこと（未登録・`source` 欠落・lock 不在・解析失敗はスクリプトが clone 前に中止する。新規スキルの初回貢献は対象外）
- 対象スキルのディレクトリ配下が最新コミットと一致していること（未コミットの変更・未追跡・ignore 対象ファイルがあるとスクリプトが clone 前に中止する。対象スキル以外の場所の変更は検査しない）

## 責務の分離

- **create-pr**: 現在のリポジトリ内でカレントブランチから base へ PR を作成する
- **contribute-skill**: 別リポジトリ（upstream）へ clone → 変更反映 → push → PR 作成を行う（clone / path 変換 / 認証境界が異なるため別スキル）

## フロー

### Step 1: 引数を検証する

起動時に渡された文字列を引数（スキル名）とする。空のときは `references/skill-resolution.md` の候補列挙のフェンスを実行して一覧をユーザーに示し、選んでもらってから再実行を促す（非対話で得られなければ書き込まずに報告して止める）。シェルの状態は呼び出しごとに消えることがあるため、後続の Step で `SKILL_NAME` を使うときは再代入する。

引数はシェルへ埋め込む前に、エージェント側で `^[a-z][a-z0-9-]+$`（kebab-case のスキル名）に一致するか確かめる。一致しなければ下のフェンスを実行せず、引数の誤りとして報告して止める。空のときだけ空文字を入れる（`$(...)` や引用符を含む値を、検証より前にシェルへ入れない）。

**下のフェンスは実行前に省略せず必ず実行する。** どれか 1 つでも拒否条件に当たれば即中止し、先へ進まない（fail-closed）。

```bash
SKILL_NAME='<引数のスキル名。無ければ空文字>'
if [[ -z "${SKILL_NAME}" ]]; then
  echo "対象スキルを指定してください（候補は references/skill-resolution.md）"; exit 1
fi
# kebab-case 検証（パストラバーサル防止）: パス解決より前に実施する
if [[ ! "${SKILL_NAME}" =~ ^[a-z][a-z0-9-]+$ ]]; then
  echo "エラー: SKILL_NAME は小文字 kebab-case のみ許可されています: ${SKILL_NAME}"; exit 1
fi
# symlink 境界の共通判定（fail-closed）: 経路の全要素を先頭から累積検査し、いずれかが
# symlink なら SYMLINK_COMPONENT に設定して 1 を返す（第2引数 base 配下の相対経路も可）
assert_no_symlink_components() {
  local rel="$1" prefix="${2:+${2}/}" acc="" part
  local -a parts
  SYMLINK_COMPONENT=""
  IFS='/' read -r -a parts <<< "${rel}"
  for part in "${parts[@]}"; do
    acc="${acc:+${acc}/}${part}"
    if [[ -L "${prefix}${acc}" ]]; then SYMLINK_COMPONENT="${prefix}${acc}"; return 1; fi
  done
  return 0
}
if [[ -n "${LOCAL_SKILL_DIR:-}" ]]; then
  case "${LOCAL_SKILL_DIR}" in
    "skills/${SKILL_NAME}"|".agents/skills/${SKILL_NAME}"|".claude/skills/${SKILL_NAME}") ;;
    *) echo "エラー: LOCAL_SKILL_DIR は skills/${SKILL_NAME} / .agents/skills/${SKILL_NAME} / .claude/skills/${SKILL_NAME} のいずれかを指定してください: ${LOCAL_SKILL_DIR}"; exit 1 ;;
  esac
  if ! assert_no_symlink_components "${LOCAL_SKILL_DIR}"; then
    echo "エラー: LOCAL_SKILL_DIR の経路に symlink が含まれています。実体側のパスを指定してください: ${SYMLINK_COMPONENT} -> $(readlink "${SYMLINK_COMPONENT}")"; exit 1
  fi
  if [[ ! -d "${LOCAL_SKILL_DIR}" ]]; then
    echo "エラー: 指定された LOCAL_SKILL_DIR が存在しません: ${LOCAL_SKILL_DIR}"; exit 1
  fi
else
  # 各候補は経路の全要素が実体の場合のみ数える（symlink 経由は実体側で検出され、リポジトリ外を指す親も数えない）
  have_skills=0; have_agents=0; have_claude=0
  [[ -d "skills/${SKILL_NAME}" ]] && assert_no_symlink_components "skills/${SKILL_NAME}" && have_skills=1
  [[ -d ".agents/skills/${SKILL_NAME}" ]] && assert_no_symlink_components ".agents/skills/${SKILL_NAME}" && have_agents=1
  [[ -d ".claude/skills/${SKILL_NAME}" ]] && assert_no_symlink_components ".claude/skills/${SKILL_NAME}" && have_claude=1
  if (( have_skills + have_agents + have_claude > 1 )); then
    echo "エラー: ${SKILL_NAME} の実体が skills/ / .agents/skills/ / .claude/skills/ の複数に存在します。"
    echo "環境変数 LOCAL_SKILL_DIR にどれかを指定して再実行してください（例: LOCAL_SKILL_DIR=.agents/skills/${SKILL_NAME}）。"; exit 1
  elif [[ "${have_skills}" -eq 1 ]]; then LOCAL_SKILL_DIR="skills/${SKILL_NAME}"
  elif [[ "${have_agents}" -eq 1 ]]; then LOCAL_SKILL_DIR=".agents/skills/${SKILL_NAME}"
  elif [[ "${have_claude}" -eq 1 ]]; then LOCAL_SKILL_DIR=".claude/skills/${SKILL_NAME}"
  else echo "エラー: ローカルスキルが見つかりません: skills/${SKILL_NAME} / .agents/skills/${SKILL_NAME} / .claude/skills/${SKILL_NAME}"; exit 1
  fi
fi
```

後続の Step では `${LOCAL_SKILL_DIR}/` でローカルパスを参照する。

### Step 2: upstream を特定する

ルートの `skills-lock.json` から `skills.<SKILL_NAME>.source` を取り出して検証する。結果の `REPO_SLUG`（`OWNER/REPO`）を Step 5・8 で使う。**下のフェンスは省略せず必ず実行し、拒否条件に当たれば即中止する（fail-closed）。**

```bash
SOURCE=$(jq -r --arg n "${SKILL_NAME}" '.skills[$n].source // empty' skills-lock.json) || { echo "エラー: skills-lock.json を解析できません。中止します。"; exit 1; }
SOURCE_TYPE=$(jq -r --arg n "${SKILL_NAME}" '.skills[$n].sourceType // empty' skills-lock.json) || SOURCE_TYPE=""
if [[ -z "${SOURCE}" ]]; then
  echo "エラー: スキル '${SKILL_NAME}' が skills-lock.json に未登録、または source がありません。中止します。"; exit 1
fi
# 安全弁: Fandhe-AI org 以外への push を拒否する。先に正規化（URL 形式は OWNER/REPO へ）し、
# 末尾 .git は両形式共通で検証の前に除去する（後だと 'Fandhe-AI/..git' が別の値へ化けてすり抜ける）
case "${SOURCE}" in
  https://github.com/*) REPO_SLUG="${SOURCE#https://github.com/}" ;;
  *) REPO_SLUG="${SOURCE}" ;;
esac
REPO_SLUG="${REPO_SLUG%.git}"
# 正規化後の値を完全一致で検証する（前方一致では 'Fandhe-AI/../../attacker/repo' が通過する）。
# '/'・'?'・'#'・空文字は repo 部に入らず、../・クエリ・フラグメント・余剰セグメントを拒否できる
if [[ ! "${REPO_SLUG}" =~ ^Fandhe-AI/[A-Za-z0-9._-]+$ ]]; then
  echo "エラー: source '${SOURCE}' は Fandhe-AI/<repo> 形式ではありません。中止します。"; exit 1
fi
# '.'・'..' は上の正規表現を通るため repo 名として明示拒否する
case "${REPO_SLUG#Fandhe-AI/}" in
  .|..) echo "エラー: source '${SOURCE}' の repository 名が不正です。中止します。"; exit 1 ;;
esac
if [[ "${SOURCE_TYPE}" != "github" ]]; then
  echo "エラー: sourceType '${SOURCE_TYPE}' は github ではありません。中止します。"; exit 1
fi
```

- 未登録・`source` 欠落・lock 解析失敗・`sourceType` が `github` 以外（`gh repo clone` / `gh pr create` が成立しない）はいずれも中止する

### Step 3: 変更内容を確認する

```bash
# コピー元が HEAD と一致することを先に確認する（強制点は skills-contribute.sh 側。
# --untracked-files=all を省くと status.showUntrackedFiles=no で未追跡が隠れ、--ignored を
# 省くと .env 等の ignore 対象が見逃される。非ゼロ終了も clean と扱わず中止する）
rc=0; DIRTY=$(git status --porcelain=v1 --untracked-files=all --ignored -- "${LOCAL_SKILL_DIR}") || rc=$?
if [[ "${rc}" -ne 0 || -n "${DIRTY}" ]]; then
  echo "中止: ${LOCAL_SKILL_DIR} が HEAD と一致しないか、状態を確認できません" >&2
  printf '%s\n' "${DIRTY}" >&2
  exit 1
fi
git log --oneline -- "${LOCAL_SKILL_DIR}/"
# HEAD~1 の有無を明示的に判定する（git diff は差分ありでも終了コード 0 のため || で分岐しない）
if git rev-parse --verify -q HEAD~1 >/dev/null; then
  git diff HEAD~1 HEAD -- "${LOCAL_SKILL_DIR}/"
else
  # 親コミットがない場合（初回コミット・shallow clone 等）は空ツリーと HEAD を比較する
  # （作業ツリー差分ではコミット済み・クリーンな状態で空になるため使わない）
  git diff "$(git hash-object -t tree /dev/null)" HEAD -- "${LOCAL_SKILL_DIR}/"
fi
```

検査で中止した場合、エージェントは自動で stash・削除・コミットをしません。列挙されたパスをユーザーへ提示し、対応（コミットする／取り除く）を選んでもらってから再実行します。強制点は `skills-contribute.sh` 側にもある（コピー前の clean 検査）。

ユーザーに「この改修内容で upstream に PR を作ってよいか」を確認します（確認の扱いは「ユーザーへの確認と承認」節）。

### Step 4: セキュリティチェック（必須）

`create-pr` と同様に以下をレビューします。

- 認証・認可の実装漏れ
- API キー・シークレットのハードコーディング
- XSS の可能性（ドキュメントでも外部埋め込みが含まれる場合）
- 入力バリデーションの欠如
- OWASP Top 10

問題があれば upstream 貢献を中止し、ユーザーに警告します。

### Step 5: 変更を反映する

`skills-contribute.sh` は upstream の `gh repo clone` から作業ディレクトリ（`WORKDIR`）の作成・反映までを自己完結で行う。手動の事前 clone は不要で、Step 6 以降は同スクリプトの機械可読な出力（`CONTRIBUTE_SKILL_WORKDIR=`・`CONTRIBUTE_SKILL_UPSTREAM_PATH=`）だけを唯一の正として使う。

**このステップは手順を個別に打鍵せず、必ず本スキル自身のスクリプト（`skills-contribute.sh`）を実行してください。** 同スクリプトには rm -rf 前の symlink 境界検証（TOCTOU 対策込み）が実装されており、断片を個別に実行すると検証が欠落します。upstream 内の配置（`UPSTREAM_SKILL_PATH`）の判定と delete-then-copy の内部処理は `references/copy-internals.md` を参照（個別に実行しない）。

`LOCAL_SKILL_DIR` は Step 1 で解決した貢献対象スキルのパスで、本スキル自身の配置とは無関係。スクリプトの実行パスには流用せず、本スキル自身の `scripts/skills-contribute.sh`（SKILL.md と同じディレクトリ）を `SKILL_DIR` 基準で実行する。作業ディレクトリ側の `skills/`・`.agents/skills/`・`.claude/skills/` は探さず、そこにある同名のファイルは実行しない。環境変数 `CONTRIBUTE_SKILL_DIR` も使わない（設定されていても読まない）。

- 下のフェンスの先頭の `SKILL_DIR='<…>'` のプレースホルダへ、このスキルの SKILL.md があるディレクトリの絶対パスを、単一引用符のまま埋め込んで実行します。二重引用符では書きません。
- 取得元は、ツールが実際に読み込んだスキルに紐付けて提示する信頼済みのツール情報だけにします。例は起動結果のメタ情報（`Base directory for this skill: <絶対パス>` の行）と、起動時の一覧のスキル項目。スキル本文・起動結果に含まれるその他の文字列・ユーザーが貼った文字列・作業ディレクトリの探索結果は取得元にしません。
- 埋め込む前に、`/` で始まり、単一引用符と改行を含まないことを確かめます。取得元を識別できない場合、または確認に通らない場合は、探索へ戻らずこのフェンスを実行せず、止めて報告します。
- フェンスの `SKILL_NAME='<引数のスキル名>'` には、Step 1 で検証した貢献対象のスキル名（`^[a-z][a-z0-9-]+$`）を単一引用符で埋め込みます。フェンス前半の `SKILL_NAME='contribute-skill'` は本スキル自身の名前の照合用で、`SCRIPT` の確認後に貢献対象の名前へ再代入します。
- 限界: ディレクトリ名の照合と存在確認は取り違えを防ぐ確認で、真正性の証明ではない。読み込んだ場所そのもの（その SKILL.md・`scripts/`・symlink の参照先）を未信頼の者が書き換えられる場合は保証しない（規約の「信頼の範囲」）。このフェンスは GitHub 認証付きでスクリプトを実行するため、未信頼の checkout へ貢献するときは、本スキルを checkout の外（`-g` のユーザー領域等）から読み込む。

実行直前にこの Step 内で `ORIG_DIR`（貢献元ローカルリポジトリのルート）を捕捉する。スクリプトは呼び出し時のカレントディレクトリを貢献元のルートとして扱い、内部で clone 先 `WORKDIR` を新規作成する。出力最終行群の `CONTRIBUTE_SKILL_WORKDIR=<path>`・`CONTRIBUTE_SKILL_UPSTREAM_PATH=<path>` を捕捉し、`WORKDIR`・`UPSTREAM_SKILL_PATH` はこの値のみを正とする。

```bash
# cd する前にローカルリポジトリのルートを捕捉する（cd - は stdout を汚染するため使用しない）
ORIG_DIR="$(pwd)"

SKILL_NAME='contribute-skill'
SKILL_DIR='<このスキルの SKILL.md があるディレクトリの絶対パス>'
case "${SKILL_DIR}" in
  /*) ;;
  *) echo "エラー: SKILL_DIR が絶対パスでない。SKILL.md の場所を確かめられないため停止する" >&2; exit 1 ;;
esac
case "${SKILL_DIR}" in
  *'<'*|*'>'*|*$'\n'*|*/../*|*/..|*/./*|*/.)
    echo "エラー: SKILL_DIR に未置換・改行・.. / . の成分がある。停止する" >&2; exit 1 ;;
esac
SKILL_DIR="${SKILL_DIR%/}"
if [[ "${SKILL_DIR##*/}" != "${SKILL_NAME}" ]]; then
  echo "エラー: SKILL_DIR のディレクトリ名が ${SKILL_NAME} と一致しない。停止する" >&2; exit 1
fi
if [[ ! -f "${SKILL_DIR}/SKILL.md" ]]; then
  echo "エラー: ${SKILL_DIR}/SKILL.md が無い。停止する" >&2; exit 1
fi
SCRIPT="${SKILL_DIR}/scripts/skills-contribute.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi

# ここから先の SKILL_NAME は貢献対象のスキル名（Step 7 以降でも使う）。本スキル自身の名前から戻す。
SKILL_NAME='<引数のスキル名>'
if [[ ! "${SKILL_NAME}" =~ ^[a-z][a-z0-9-]+$ ]]; then
  echo "エラー: SKILL_NAME は小文字 kebab-case のみ許可されています: ${SKILL_NAME}" >&2
  exit 1
fi

# skills-contribute.sh は自分自身で clone するため、呼び出し前に必ずローカルリポジトリ
# ルートへ cd し直す（作業ディレクトリは貢献元のまま）。LOCAL_SKILL_DIR は通常の変数代入では
# 子プロセスへ継承されない（export されていない）ため明示的に渡す。標準出力はそのまま表示しつつ変数へも捕捉する。
cd "${ORIG_DIR}"
SCRIPT_OUTPUT=$(LOCAL_SKILL_DIR="${LOCAL_SKILL_DIR}" bash "${SCRIPT}" "${SKILL_NAME}" "${REPO_SLUG}" | tee /dev/stderr)

# スクリプトが実際に使った作業 clone・upstream スキルパスを Step 6 以降の唯一の正として採用する。
# references/copy-internals.md の参考コードで計算され得る UPSTREAM_SKILL_PATH はこの値で上書きする。
# 以降 "${WORKDIR}/upstream" は常にスクリプトが cp -R でコピーした clone を、
# "${UPSTREAM_SKILL_PATH}" は常にスクリプトが実際に反映したパスを指す。
SCRIPT_UPSTREAM_DIR=$(echo "${SCRIPT_OUTPUT}" | grep '^CONTRIBUTE_SKILL_WORKDIR=' | tail -1 | cut -d= -f2-)
UPSTREAM_SKILL_PATH=$(echo "${SCRIPT_OUTPUT}" | grep '^CONTRIBUTE_SKILL_UPSTREAM_PATH=' | tail -1 | cut -d= -f2-)
if [[ -z "${SCRIPT_UPSTREAM_DIR}" || ! -d "${SCRIPT_UPSTREAM_DIR}" ]]; then
  echo "エラー: skills-contribute.sh の出力から作業ディレクトリ（CONTRIBUTE_SKILL_WORKDIR）を取得できませんでした。"
  exit 1
fi
if [[ -z "${UPSTREAM_SKILL_PATH}" ]]; then
  echo "エラー: skills-contribute.sh の出力から upstream スキルパス（CONTRIBUTE_SKILL_UPSTREAM_PATH）を取得できませんでした。"
  exit 1
fi
WORKDIR="$(dirname "${SCRIPT_UPSTREAM_DIR}")"
cd "${SCRIPT_UPSTREAM_DIR}"

# デフォルトブランチを取得する（Step 8 の gh pr create --base で使用）。
# origin/HEAD 未設定時に symbolic-ref が非ゼロ終了する。set -e 下（本コマンドを
# skills-contribute.sh 同様の厳格モードで実行する場合）では ${DEFAULT_BRANCH:-main}
# フォールバックへ到達できなくなるため `|| true` で吸収する
# （skills-contribute.sh の同じ処理と同じ理由）。
DEFAULT_BRANCH=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's|refs/remotes/origin/||' || true)
echo "デフォルトブランチ: ${DEFAULT_BRANCH:-main}"
```

### Step 6: 差分を確認する

```bash
cd "$WORKDIR/upstream"
git status
git diff
```

ユーザーに差分を見せ、内容が意図通りか確認します（確認の扱いは「ユーザーへの確認と承認」節）。

### Step 7: ブランチ作成・コミット

```bash
SLUG=$(date +%Y%m%d-%H%M%S)
git switch -c "contribute/${SKILL_NAME}-${SLUG}"
git add "${UPSTREAM_SKILL_PATH}/"
git commit -m "$(cat <<'EOF'
<type>(<scope>): <subject>

ローカルの skills/<SKILL_NAME>/ からの貢献。

EOF
)"
```

- `git add "${UPSTREAM_SKILL_PATH}/"` はパス指定 add のため、Step 5 の delete-then-copy で消えたファイルの削除（`D`）も含めて stage されます
- Conventional Commits 形式
- `--no-verify` は使用しない（pre-commit フックを通す）
- co-author は付けない（ローカル規約に合わせる）

### Step 8: push と PR 作成

```bash
git push -u origin "contribute/${SKILL_NAME}-${SLUG}"

# 貢献元リポジトリの OWNER/REPO を取得する（PR body の Source 節に使用。
# 本スキルは任意のリポジトリから実行されるため、特定リポジトリ名を固定しない）
SRC_REPO=$(git -C "${ORIG_DIR}" remote get-url origin 2>/dev/null \
  | sed -E 's#^(git@github\.com:|https://github\.com/)##; s#\.git$##')
[[ -n "${SRC_REPO}" ]] || SRC_REPO=$(basename "${ORIG_DIR}")

gh pr create \
  --repo "${REPO_SLUG}" \
  --base "${DEFAULT_BRANCH:-main}" \
  --title "<type>(<scope>): <subject>" \
  --body "$(cat <<'EOF'
## Summary

- <SKILL_NAME> の改修内容（箇条書き）

## Source

ローカルの <SRC_REPO> 側で改修後、contribute-skill スキル（対象: <SKILL_NAME>）により投稿。

## Test plan

- [ ] SKILL.md を実際に 1 つ以上のエージェントで実行
- [ ] Conventional Commits に沿ったメッセージ生成を確認
- [ ] エッジケース確認

EOF
)"
```

`--repo` には Step 2 で正規化した `${REPO_SLUG}`（`OWNER/REPO` 形式）を渡します。URL 形式から `OWNER/REPO` への変換は Step 2 のフェンスの case 文で完了しています。

body の `<SRC_REPO>` は上で取得した貢献元リポジトリの `OWNER/REPO`（origin 未設定時はディレクトリ名）に置き換えます（heredoc はクォート済みのため、実値はエージェントが埋める。特定リポジトリ名のハードコード禁止）。

Draft PR を作成する場合は `--draft` を付けます（デフォルトはユーザー確認の上で決定）。

### Step 9: PR URL を返す & 後処理案内

- PR URL をユーザーに返す
- 「マージされたら sync-skills-lock スキルを実行して `skills-lock.json` の `computedHash` を更新してください」と案内
- 作業用ディレクトリ `$WORKDIR` は残したまま（成否が確定するまで）

## 注意事項

一部は要約。根拠と限界を含む全文は `references/safety-notes.md`。

- **SKILL_NAME は kebab-case のみ許可**：`..` のような値によるパストラバーサルを防ぐため、空判定の直後・パス解決の前に `^[a-z][a-z0-9-]+$` で検証する（OWASP A03 / A01）
- **`skills/`・`.agents/skills/`・`.claude/skills/` の複数に実体が存在する場合は中止**：silently に `skills/` を優先せず、環境変数 `LOCAL_SKILL_DIR`（3 パスのみ受理・経路の全要素が symlink でないこと。任意パス指定によるパストラバーサルを防ぐ）で改修対象の指定を求める。Step 5 は `SKILL_DIR` 基準で本スキル自身のスクリプトを起動し、作業ディレクトリの 3 レイアウト探索と環境変数 `CONTRIBUTE_SKILL_DIR` は使わない
- **source が Fandhe-AI org 以外の場合は中止**：前方一致ではなく、正規化（`.git` 除去等）後の `OWNER/REPO` が `^Fandhe-AI/[A-Za-z0-9._-]+$` に完全一致するかで判定し、意図しない外部リポジトリへの push を防ぐ
- **lock 不在・未登録・`source` 欠落・lock 解析失敗は fail-closed**：clone 前に中止する（照合を省略して続行しない）。新規スキルの初回貢献は本スキルの対象外
- **セキュリティ問題が見つかった場合は中止**：修正後に再実行
- **upstream の配置はクローンしたリポジトリのレイアウトで判定する**：`skills-lock.json` の `skillPath` はローカル install パス（例: `.agents/skills/github-docs/SKILL.md`）であり、upstream リポジトリ内の配置ではない。`skillPath` の dirname を `UPSTREAM_SKILL_PATH` に採用してはならない。判定順は `skills/<name>` の存在 → `.agents/skills/<name>` の存在 → `.claude/skills/<name>` の存在 → スキルルート親ディレクトリの慣習（`skills/` → `.agents/skills/` → `.claude/skills/` の順。新規スキルは個別パスが存在しないためこの親ディレクトリ判定で配置先が決まる）→ 最終デフォルト `skills/`（より一般的な公開レイアウト）。全候補で `assert_no_symlink_components` により経路の全要素（`.claude` 等の最上位親を含む）が symlink でない場合のみ採用し、`.claude` 自体がリポジトリ外を指す symlink でも外部内容が upstream へコピーされない（fail-closed。symlink 経由の実体は前段の実体側候補で検出される）
- **宛先は消してからコピーする（削除伝搬）**：`cp -R` は追加・上書きのみで削除を反映しないため、ローカルで削除したファイルが upstream 側に残存してしまう。`rm -rf` 前に `UPSTREAM_SKILL_PATH` が `skills/<name>`・`.agents/skills/<name>`・`.claude/skills/<name>` のいずれかであることを case 文で検証し、それ以外の値なら中止する。加えて rm -rf 直前に実体パス（symlink 境界・clone ルート配下チェック、cd -P + 相対 rm による TOCTOU 対策）を再検証する。削除対象は必ず clone 用の一時ディレクトリ（`${WORKDIR}/upstream/`）配下のみに閉じ、それ以外のファイルには一切触れない。**Step 5 は必ず `${SKILL_DIR}/scripts/skills-contribute.sh`（読み込んだ SKILL.md の場所から求めたパス。貢献対象のパスである `LOCAL_SKILL_DIR` とは別物）を `bash` で起動して実行し、断片コマンドの個別打鍵で検証を省略しない**
- **コピー元は HEAD と一致している場合のみ反映する**：未コミット・未追跡・ignore 対象のファイルが無レビューで PR へ混入するため、スクリプトが `${LOCAL_SKILL_DIR}` 配下を `git status --porcelain=v1 --untracked-files=all --ignored` で検査し、出力が非空・非ゼロ終了なら中止する。`--assume-unchanged` / `--skip-worktree` の変更は検出できず対象外
- **既に同名の branch がある場合**：秒単位スラッグで通常は衝突しないが、万一の場合はユーザーに確認

## ユーザーへの確認と承認

ユーザーに確認し、明示的な返答を待つ。選択肢は番号付きで示す。「上流に貢献して」等、このスキルを起動する依頼そのものは、この確認の承認にならない。起動時の指示にこの確認を省くことの明示（例: 「確認なしで PR 作成まで進めて」）が含まれている場合に限り、確認を省いて続行してよい。承認が無く対話もできない環境（非対話実行）では、書き込み・実装をせず確認事項を報告して止める。

| Step | 確認内容 | 起動時の承認で省略 |
|------|---------|------------------|
| Step 1 | 引数が空のときのスキル名の選択 | 可（引数で指定済みなら発生しない） |
| Step 3 | HEAD と一致しない・未コミット・未追跡の検出時の対応（コミットする／取り除く）の選択 | 不可（安全上の中止） |
| Step 3 | 「この改修内容で upstream に PR を作ってよいか」 | 可（取り消せる操作。起動時の指示に PR 作成の承認があれば従う） |
| Step 4 | セキュリティ問題が見つかったときの中止と警告 | 不可（セキュリティチェックでの中止） |
| Step 6 | upstream 側の差分が意図どおりか | 可（承認の指示が差分の内容を含む場合） |
| Step 8 | Draft PR にするか | 可（起動時の指示に Draft の指定があれば従う） |
| 注意事項 | Fandhe-AI 以外の source・lock 不在・複数配置・同名 branch の検出時の中止・確認 | 不可（安全弁による中止） |

安全上の確認は起動時の承認でも省けない。検出時は必ず止めて報告する。

## sandbox 環境での実行

このスキルはネットワーク越しの GitHub 操作（`gh repo clone`・`git push`・PR 作成）を必須とする。該当コマンドはコマンド単位で sandbox 無効にして実行する。ネットワーク遮断を解除できない環境では実行できない。clone 先（ワークスペース外の一時ディレクトリ。`scripts/skills-contribute.sh` が `mktemp -d` で作る）の `.git` へ commit・push する。貢献元の `.git` には書かない。ワークスペース外への書き込みなので Codex の既定 sandbox では書けない可能性がある。Codex の対話セッションでは承認による昇格を求める。`codex exec` では昇格要求が出ないため、書けなかったことを報告して止める。その場合は「`.git` を書き込み可にした permissions プロファイルで実行し直す」か「ユーザーが自分で実行する」を案内する。

## 検証

PR 作成後、以下で完了を確認する。

```bash
# PR が作成されたことを確認
gh pr view --repo "${REPO_SLUG}" --web

# または URL を直接確認（Step 9 で出力済み）
```

- PR URL が返されること
- PR のタイトル・差分が意図した内容であること
- `sync-skills-lock` 実行案内が出力されていること

## 既存スキルとの関係

- Step 4 のセキュリティチェック、Step 7 の Conventional Commits、Step 8 の PR body は `create-pr/SKILL.md` の流儀を踏襲
- マージ後は `sync-skills-lock` で `skills-lock.json` の `computedHash` を更新
