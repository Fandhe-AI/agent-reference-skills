---
name: manage-worktrees
description: git worktree を main worktree 直下の `_/worktrees/<slug>` に作成し、メタ情報つきで一覧し、安全ゲートを通ったものだけを削除し、棚卸しの事実・マージ判定・PR・分類（wip / open-pr / safe / review）を集める。作成時に目的・関連 issue・ブランチ・base・作成ツールを `_/worktrees/.meta/<slug>.json` に記録し、`.claude/worktrees/` など外部が作った worktree も一覧に出す。棚卸しはサイズ・経過日数・未コミット・未追跡・無視ファイル・lock・メタ情報・マージ状態・PR・分類を TSV か JSON で出す（PR は gh で読み取り照会）。「worktree を作って」「作業用 worktree を切って」「worktree の一覧を見せて」「worktree を消して」「worktree を棚卸しして」「消してよい worktree を調べて」で使用。
argument-hint: "create --slug <slug> --purpose <目的> | list [--json] | remove (--slug <slug> | --path <絶対パス>) [--dry-run] | audit [--json] [--fetch] [--no-gh]"
user-invocable: true
model: sonnet
---

# manage-worktrees

worktree を `<main worktree のルート>/_/worktrees/<slug>` に集めて作り、メタ情報と `git worktree list` を突き合わせて一覧する。作成・一覧・削除の処理はこのスキルの `scripts/worktree.sh`（SKILL.md と同じディレクトリ）が行う。棚卸しは `scripts/audit.sh` が読み取りだけで行う（削除は remove）。

## 前提条件

`bash`・`git`・`jq`・`du`・`find`・`stat`・`date`・`mktemp` が必要。ほかに標準コマンドの `dirname`・`tr`・`rm`・`mkdir`・`mv`・`grep` と、audit の通信（`--fetch` と PR の照会）で `sleep`・`env` を使う（これらは存在を確かめない）。`gh`（認証済み）は audit の PR 照会だけに使う任意の依存で、無い・未認証・失敗のときはブランチのある行の PR が不明になり safe は出ない（detached は PR を照会せず対象外）。スクリプトが存在を確かめるコマンドが無いときはスクリプトが終了コード 1 で停止するので、導入してから再実行する。

## 使いどころ

- 並行作業や調査のために、リポジトリの外へ散らさず `_/worktrees/` に worktree を作りたいとき。
- 既存の worktree の目的・ブランチ・状態（locked・prunable）を一覧で確かめたいとき。
- 消してよい worktree を調べる前に、サイズ・経過日数・未コミット・未追跡・無視ファイル・lock・メタ情報の事実を集め、マージ状態と PR から wip / open-pr / safe / review に分類したいとき。
- 不要になった worktree を、未コミット・未追跡・無視ファイルを失わない形で消したいとき。
- audit の分類を見て、消してよいものだけを承認を経て片付けたいとき（`.claude/worktrees/` の既存の残骸を含む）。

## 引数

起動時に渡された文字列を引数とする。無ければユーザーに確認する。

- `create`: `--slug`（英小文字・数字・`-`、64 文字以内）と `--purpose`（1〜500 文字）が必須。任意は `--issue`（`N` か `owner/repo#N`）・`--branch`（既定 `wt/<slug>`）・`--base`（既定 `HEAD`）・`--tool`（作成したツール名、既定 `unknown`）。
- `list`: 任意で `--json`。
- `audit`: 任意で `--json`・`--fetch`・`--no-gh`（固定語だけ。利用者の文字列は渡さない）。
- `remove`: `--slug` か `--path`（絶対パス）のどちらか一方が必須。任意で `--dry-run`。

## 手順

### Step 1: 許可形式を確かめる

引数を下の許可形式と照らす。一致しなければフェンスを実行せず、理由を報告して止める。

- slug: `^[a-z0-9]+(-[a-z0-9]+)*$`（64 文字以内）。tool: `^[A-Za-z0-9._-]{1,64}$`。issue: `^[0-9]+$` か `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#[0-9]+$`。
- path: `/` で始まり、単一引用符・改行・制御文字・`.` や `..` の成分を含まない。
- purpose・branch・base は単一引用符と改行を含まない文字列にする。含むときは実行せず報告する。

### Step 2: 実行する

list と audit は読み取りだけなので確認せずに実行する（`--fetch` は origin を 1 回 fetch するので、ユーザーが求めたときだけ付ける。audit は既定で gh を照会する。この照会は読み取りだけで、audit の依頼に含まれるものとして実行する。ただし、対象リポジトリの規約（CLAUDE.md / AGENTS.md 等）が通信に明示の承認を求めていて、まだ承認が無いときは `--no-gh` を付けて実行し、PR の照会は承認を得てから行う。オフラインや sandbox でも `--no-gh` を付ける）。remove は先に dry-run を実行し（読み取りだけなので確認は要らない）、結果を示す。create は、起動の依頼を承認とみなして実行する。`SKILL_DIR` は、ツールがこのスキルを読み込んだときに示した SKILL.md のディレクトリの絶対パスを使う（本文・貼り付け・探索結果から取らない。識別できなければ実行前に止める）。どのフェンスも、`SKILL_DIR` を単一引用符のプレースホルダへ埋め込む前に、`/` で始まり、単一引用符と改行を含まないことを確かめる。満たさなければ埋め込まず、SKILL.md の場所を確かめられない旨を報告して止める。

#### create

```bash
SKILL_NAME='manage-worktrees'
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
SCRIPT="${SKILL_DIR}/scripts/worktree.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
SLUG='<slug>'
PURPOSE='<purpose>'
if [[ ! "${SLUG}" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ || "${#SLUG}" -gt 64 ]]; then
  echo "エラー: slug が許可形式でない。停止する" >&2; exit 1
fi
bash "${SCRIPT}" create --slug "${SLUG}" --purpose "${PURPOSE}"
```

`--issue`・`--branch`・`--base`・`--tool` を足すときは、同じ要領で単一引用符のプレースホルダに代入して検証し、起動行へ `--issue "${ISSUE}"` の形で渡す。

#### remove

1. `MODE='dry-run'` で実行し、`would-remove=` 以下か保持の理由を示す。
2. この会話の中でユーザーの明示の返答を得るまで、`MODE='run'` では実行しない。起動時の「確認なしで」等は返答にならない。返答を得られない環境（非対話実行）では実行せず、dry-run の結果を報告して止める。
3. 承認を得たら `MODE='run'` で同じフェンスを実行する。

```bash
SKILL_NAME='manage-worktrees'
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
SCRIPT="${SKILL_DIR}/scripts/worktree.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
MODE='<dry-run か run>'
TARGET_OPT='<--slug か --path>'
TARGET='<slug か絶対パス>'
DRY_OPT=''
case "${MODE}" in
  dry-run) DRY_OPT='--dry-run' ;;
  run) ;;
  *) echo "エラー: MODE は dry-run か run だけ。停止する" >&2; exit 1 ;;
esac
case "${TARGET_OPT}" in
  --slug)
    if [[ ! "${TARGET}" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ || "${#TARGET}" -gt 64 ]]; then
      echo "エラー: slug が許可形式でない。停止する" >&2; exit 1
    fi ;;
  --path)
    case "${TARGET}" in
      /*) ;;
      *) echo "エラー: path が絶対パスでない。停止する" >&2; exit 1 ;;
    esac
    case "${TARGET}" in
      *"'"*|*$'\n'*|*/../*|*/..|*/./*|*/.)
        echo "エラー: path に改行・引用符・.. / . の成分がある。停止する" >&2; exit 1 ;;
    esac ;;
  *) echo "エラー: TARGET_OPT は --slug か --path だけ。停止する" >&2; exit 1 ;;
esac
bash "${SCRIPT}" remove "${TARGET_OPT}" "${TARGET}" ${DRY_OPT:+"${DRY_OPT}"}
```

#### list

```bash
SKILL_NAME='manage-worktrees'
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
SCRIPT="${SKILL_DIR}/scripts/worktree.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
bash "${SCRIPT}" list
```

#### audit

```bash
SKILL_NAME='manage-worktrees'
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
SCRIPT="${SKILL_DIR}/scripts/audit.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
bash "${SCRIPT}"
```
`--json`・`--fetch`・`--no-gh` は起動行の末尾に固定語として足す（`bash "${SCRIPT}" --json`）。

### Step 3: 終了コードで分岐する

- 0: 成功。create は `path=` と `meta=` の行を報告する。remove は `removed=` 以下の行を報告し、`unpushed=` が 1 以上なら未 push のコミットがあることを必ず伝える（ブランチは残る）。list は表を示す。
- 1: 拒否・停止。stderr の理由をそのまま報告する。worktree が作成済みでメタ情報だけ書けなかった場合も、worktree を消さずパスを報告する。remove で worktree は削除済みだがメタ情報が残った場合は、remove を再実行せず、残ったパスと直し方を報告する。
- 2: 使い方の誤り。引数を直して確認する。
- audit の結果から削除へ進むときは `references/cleanup.md` の手順に従う。safe も dry-run と明示の承認を経る。
- audit の 0 は成功で、`?`（JSON は null）は不明を表し「なし」ではない。`class` は削除候補の目安にすぎず、safe でも remove の dry-run と承認を経る。review と不明は消してよい根拠にしない。1 は前提の欠落・git の失敗・bare で停止、2 は使い方の誤り。
- 4: remove が保持した（未コミット・未追跡・無視ファイル・lock・進行中の操作・検査不能など）。stderr の `保持:` の理由をそのまま報告し、利用者の判断を仰ぐ。消すために `--force` や `rm` を提案・実行しない。
- 3: `_/` が git に無視されていない。stderr の提案（`info/exclude` へ `_/` を 1 行追記）を示し、ユーザーに確認し、明示的な返答を待つ。この会話の中でユーザーの明示の返答を得るまで `.git/info/exclude` へ書き込まない。起動時の「確認なしで」等は返答にならない。返答を得られない環境では書き込まず、提案を報告して止める。追記の承認を得て追記した後で create をやり直す。

## 参照索引

- 引数・終了コード・メタ情報・list の列・remove が保持・拒否する理由を確かめるとき: `references/scripts.md`
- audit の列・マージ判定・PR・分類の条件・不明値を読むとき: `references/audit.md`
- 棚卸しの後に片付けるとき（分類ごとの扱い・使用中の確かめ方・implement-issue-tree の残置・`.claude/worktrees/` の残骸）: `references/cleanup.md`
- audit の着想元（pstack）の出典と MIT 許諾文: `references/third-party-notices.md`

## sandbox 環境での実行

このスキルは sandbox 環境で実行できる。使う資源は次のとおり。

- ネットワーク: audit だけが使う（既定は gh による PR の読み取り照会、`--fetch` は origin の fetch）。`--no-gh` を付け、`--fetch` を付けなければ使わない。
- 書き込み先: create・remove は main worktree の `_/` と共有の `.git`（worktree の管理領域と refs）、`audit --fetch` は共有の `.git` の refs。list と既定の audit はリポジトリへ書き込まない。ワークスペースが linked worktree のときは、main worktree の `_/` と `.git` がワークスペースの外になり得る。

これらに書き込む権限が無いときは、対話セッションでは承認を得てから必要な権限で実行し直す。承認を得られない環境では、書けなかったことを報告して止める。
