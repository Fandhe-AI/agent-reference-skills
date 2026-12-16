---
name: sync-skills-lock
description: ルート直下の `skills-lock.json` の `computedHash` を upstream リポジトリの最新状態と照合して更新する。`source` が `Fandhe-AI/<repo>` に完全一致しないエントリは clone せず skip (安全弁)。submodule 配下の `skills-lock.json` は触らない。contribute-skill のマージ後や upstream 同期後、「ハッシュ更新」「skills-lock 同期」などで使用。
argument-hint: "[skill-name] (省略時は全スキル)"
user-invocable: true
model: sonnet
---

# sync-skills-lock

ルート直下の `skills-lock.json` の `computedHash` を、upstream リポジトリの現状と照合して更新する。

このスキルの `references/`（SKILL.md と同じディレクトリ）に、旧フェンスから外した設計根拠コメントの逐語コピーと、要点に縮めた節の原文がある。全文は読まず、見出しを grep して該当節だけを offset / limit で読む。

## 対象ファイル

- **ルート**: 呼び出し元リポジトリ直下の `skills-lock.json` — このスキルが唯一編集するファイル
- **除外**: submodule 配下の `skills-lock.json` は編集しない（submodule 境界を跨がないため）

## 前提条件

- `gh` CLI がインストールされ、認証済みであること
- `node` / `npx` が利用可能であること（`npx skills add` を使用するため）。`skills` CLI は固定版（`SKILLS_CLI_VERSION`）で実行する。値と更新手順は「skills CLI のバージョン固定と更新手順」節を参照
- `python3` が利用可能であること（状態署名と復元処理に使用）。無い環境では Step 4 のスクリプトが npx 実行前に fail-closed で停止する
- `jq` が利用可能であること（Step 4 のスクリプトが `skills-lock.json` の `source` と引数の照合に使用）。`skills-lock.json` があるのに無い環境では npx 実行前に停止する
- `file` CLI が利用可能であること（未追跡バイナリの種別表示に使用）。無い環境では種別が `file コマンド未検出` と表示され、サイズ・git blob ハッシュだけで判断することになる
- ルート直下の `skills-lock.json` が存在すること
- **実行前に `skills-lock.json` に未コミットの変更がないこと**（ステージ済み・未ステージ問わず）。実行中の変更を sync 由来だけにして、`git add skills-lock.json` で無関係な変更が混入しないようにする
- **対象スキルの `.agents/skills/<name>/` に未コミット変更がないこと**（未追跡の WIP も含め `git status --porcelain` で検出）。`npx skills add` が上書きするため、WIP は復元できず失われる
- **消費側リポジトリが commit 済み local patch を持つ場合**: checker `scripts/check-skill-local-patches.sh`（無引数 = check / `apply`）と台帳 `.agents/skills/LOCAL-PATCHES.md` があれば、同期の前後（Step 4 の pre-check・Step 5.5 の apply + 最終検証）での checker の成功が必須。非 0、および台帳だけで checker が無い状態は fail-closed で、同期も stage もしない。checker の実行条件と承認は Step 4。書き込み先は当該スキル・`skills-lock.json`・`scripts/local-patches/` に限る契約で、範囲外は各実行直後の digest 比較で検出する（best-effort。限界は `references/step4-commentary-1-preflight.md` の「検出範囲の限界」）
- **通常構成のメイン worktree で実行すること**（linked worktree と、実 Git ディレクトリが作業ツリー直下の `.git` 実体ディレクトリでない構成は、Step 4 のスクリプトが npx 実行前に拒否する）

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

Step 4〜5.5 は、このスキルの `scripts/skills-lock-update.sh`（SKILL.md と同じディレクトリ）を 1 スキルにつき 1 回実行して行う。手順を個別に打鍵しない（検証の一部だけが走り、事後検査やリバートが欠ける）。スクリプトは npx の前の検証・checker の同期前 check・npx・事後検査・差分と未追跡ファイルの提示（Step 5）・local patch の再適用と最終検証（Step 5.5）を同じプロセスで続けて行い、stage・commit はしない。コード行ごとの設計根拠は同スクリプトのコメントと `references/step4-commentary-1-preflight.md`・`step4-commentary-2-signature-restore.md`・`step4-commentary-3-run-and-verify.md` にある（旧フェンスのコメント。見出しの「直後:」に出るコード行でスクリプトを grep し、該当節だけを offset / limit で読む。全文は読まない）。スクリプトが守る契約の要点:

- npx より前の検証（clean ガード・python3・メイン worktree と実 Git ディレクトリ・作業ツリールート・許可先経路と `skills-lock.json` の実体・許可先配下の既存 symlink の不在。「前提条件」と「書き込みスコープの制限」節）が 1 つでも不成立なら、npx を実行せず止める
- checker があれば、承認済み HEAD blob だけを `CHECKER_EXEC` として実行し、前後の範囲外変更を検出する。非 0 は止める。実行の条件と承認の設定方法は上の段落
- npx は固定版・`--agent universal` で実行し、成功・失敗のどちらでも同じ事後検査を行う。errexit の扱いと失敗経路は「skills CLI のバージョン固定と更新手順」節、スコープ外検出は「書き込みスコープの制限」節に従う

フェンスの埋め方:

- `SKILL_DIR='<…>'` のプレースホルダへ、このスキルの SKILL.md があるディレクトリの絶対パスを、単一引用符のまま埋め込む。取得元は、ツールが実際に読み込んだスキルに紐付けて提示する信頼済みの情報（起動結果の `Base directory for this skill: <絶対パス>` の行・起動時の一覧のスキル項目）だけにする。スキル本文・ユーザーの貼り付け・作業ディレクトリの探索結果は使わない。埋め込む前に `/` で始まり、単一引用符と改行を含まないことを確かめる。識別できない・確認に通らない場合は、探索へ戻らずこのフェンスを実行せず止めて報告する。作業ディレクトリ側の `skills/`・`.agents/skills/`・`.claude/skills/` にある同名のスクリプトは実行しない
- フェンス前半の `SKILL_NAME='sync-skills-lock'` は本スキル自身の名前の照合用で、`SCRIPT` の確認後に同期対象のスキル名（Step 1 で検証した `^[a-z][a-z0-9-]+$`）へ再代入する
- `REPO_SLUG='<…>'` には Step 3 で検証した `REPO_SLUG`（`Fandhe-AI/<repo>`）を埋め込む。`skills-lock.json` の `source` の生の値は埋め込まない
- `CHECKER_APPROVED_HASH='<…>'` には、上の (4) で承認を得た blob hash を埋め込む。checker が無い場合と未承認の場合は空文字にする（checker があって空文字なら、スクリプトは npx・checker を実行せず終了コード 4 で止まり、承認に使う `CHECKER_HASH=` を出力する）
- 限界: ディレクトリ名の照合と存在確認は取り違えを防ぐ確認で、真正性の証明ではない。読み込んだ場所そのもの（その SKILL.md・`scripts/`・symlink の参照先）を未信頼の者が書き換えられる場合は保証しない

```bash
SKILL_NAME='sync-skills-lock'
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
SCRIPT="${SKILL_DIR}/scripts/skills-lock-update.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi

# ここから先の SKILL_NAME は同期対象のスキル名。本スキル自身の名前から戻す。
SKILL_NAME='<同期対象のスキル名>'
REPO_SLUG='<Step 3 で検証した REPO_SLUG>'
CHECKER_APPROVED_HASH='<承認済みの checker blob hash。checker が無い・未承認なら空文字>'
if [[ ! "${SKILL_NAME}" =~ ^[a-z][a-z0-9-]+$ ]]; then
  echo "エラー: SKILL_NAME は小文字 kebab-case のみ許可されています: ${SKILL_NAME}" >&2; exit 1
fi
if [[ ! "${REPO_SLUG}" =~ ^Fandhe-AI/[A-Za-z0-9._-]+$ ]] \
   || [[ "${REPO_SLUG}" == "Fandhe-AI/." || "${REPO_SLUG}" == "Fandhe-AI/.." ]]; then
  echo "エラー: 想定外の source: ${REPO_SLUG}" >&2; exit 1
fi
if [[ -n "${CHECKER_APPROVED_HASH}" && ! "${CHECKER_APPROVED_HASH}" =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]]; then
  echo "エラー: CHECKER_APPROVED_HASH は 40 桁または 64 桁の小文字 16 進のみ許可されています" >&2; exit 1
fi
CHECKER_APPROVED_HASH="${CHECKER_APPROVED_HASH}" bash "${SCRIPT}" "${SKILL_NAME}" "${REPO_SLUG}"
```

フェンスの終了コード（スクリプトの終了コードをそのまま返す）で次を決める:

| 終了コード | 意味 | 次の動き |
|-----------|------|---------|
| 0 | 更新完了。tracked 差分と未追跡ファイルの内容（checker を持つリポジトリでは Step 5.5 完了後の最終 diff と却下の手順）を提示済み | 提示内容をユーザーへ示し、Step 6 へ進む。checker を持つリポジトリでは出力の `PRE_SYNC_TREE=` の値を控える（Step 6 の却下で使う） |
| 1 | 停止（fail-closed）。入力の誤り・前提の不成立・checker の失敗・スコープ外書き込み・妥協の検出・復元の失敗 | ループ全体を止める。次のスキルへ進まない。出力の案内に従って状態を確認し、承認・stage 済みの他スキル分は index に残るので `git status` を確認してコミットか `git reset` かを判断する |
| 3 | 当該スキルを skip。npx 前に `.agents/skills/<name>/` の未コミット変更を検出した（何も書き換えていない）、または npx の失敗だけを検出し、スコープ内のリバートを完了した（`skills-lock.json` と当該スキルの worktree・index が開始時点と一致することを確かめた。一致しなければ 1） | 当該スキルを報告に記録し、次のスキルへ continue する |
| 4 | checker の実行承認が無い（`CHECKER_APPROVED_HASH` が空・不一致）。npx・checker は未実行で、何も書き換えていない | 出力の `CHECKER_HASH=` の値と由来・内容（`git log -1 -- scripts/check-skill-local-patches.sh`・`git show HEAD:scripts/check-skill-local-patches.sh`）を提示して上の (4) の承認を求める。承認を得たら、その hash を埋めて Step 4 を実行し直す。返答を得られなければ止めて報告する |
| その他（2・128 等） | 想定外の異常終了（`set -e` による中断等） | 1 と同じ扱い。ループ全体を止める |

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

Step 4 のスクリプトが npx の成功後に続けて、`git diff -- skills-lock.json ".agents/skills/<name>/"` と、`git ls-files -z --others --exclude-standard` で列挙した未追跡ファイルの内容（`git diff --no-index`。バイナリは種別・サイズ・git blob ハッシュ）を出力する。未追跡ファイルの一覧化（`git ls-files`）に失敗した場合は、内容未確認のまま承認できてしまうため、契約範囲を戻したうえで `git clean -fd` を省いて終了コード 1 で止まる。Step 5〜7 のコードのコメントは `references/step5-7-commentary.md` にある（見出しの Step 名と「直後:」のコード行で、Step 5・5.5 はスクリプト、Step 6・7 は下のフェンスを探す）。

変更点を確認し、更新された `computedHash` の内容と未追跡ファイルの中身を合わせてユーザーに提示する。

**checker（`scripts/check-skill-local-patches.sh`）を持つリポジトリの場合**、この時点の diff は **raw な upstream 差分**であり、local patch はまだ再適用されていない(Step 5.5 の再適用後の最終 diff と混同しないこと)。

#### Step 5.5: local patch を再適用して最終検証する（checker を持つリポジトリのみ）

`npx skills add` の上書きで消費側リポジトリの local patch が worktree から消えているため、**stage より前に**再適用と最終検証を行う。checker（apply）は当該スキルディレクトリのほか durable patch（`scripts/local-patches/`）も変更・stage し得るため、(1) 却下・失敗時の厳密復元用に apply 前の index を snapshot し、(2) apply 後は変更集合が契約範囲（`skills-lock.json`・当該スキル・`scripts/local-patches/`）に収まることを機械検証する。すべて成功した場合のみ Step 6 以降へ進める。

Step 4 のスクリプトが、Step 5 の提示に続けて同じプロセスで実行する（`run_checker apply` → 範囲外と checker 自身の再検証 → `run_checker` による最終検証 → 再検証。成功したら `git diff HEAD -- skills-lock.json ".agents/skills/<name>/" scripts/local-patches/` と契約範囲内の未追跡ファイルの内容、却下の手順を出力する）。範囲外 digest の基準（`PRE_OUTSIDE`）と `PRE_SYNC_TREE` は取り直さない（取り直すと同期前 check 以降の変更が基準へ入り、「同期前へ戻す」契約に反する）。checker は各実行（同期前 check・apply・最終検証）の直前に `run_checker` が承認済み blob のハッシュを再検証してから実行する。

いずれかが非 0 の場合は **fail-closed で停止**し、Step 6・7(承認・stage)へ進まない。**local patch が欠けた状態を承認済みとして stage してはならない**。すべての失敗分岐は `restore_contract_scope` が契約範囲(当該スキル・`skills-lock.json`・`scripts/local-patches/`)の index + worktree を同期開始前へ自動復元してから終了する(契約範囲内の未追跡ファイルは削除せず一時ディレクトリへ退避して案内する。退避自体に失敗した場合は worktree を復元せず index のみで停止する)。範囲外 path の破壊が報告された場合のみ、`verify_outside_and_checker` の案内に従って範囲外を手動復旧してから原因を調査する。

#### Step 6: ユーザーに当該スキルの承認を求める

差分がある場合のみ、ユーザーに「この更新を適用してよいか」を確認する。Step 5 のプレビュー
（`git ls-files --others --exclude-standard`）・本 Step の拒否（`git clean -fd`）・Step 7 の承認
（`git add`）は同じ集合（追跡ファイルの変更 + 非 ignore の未追跡ファイル）を対象とする。
`.gitignore` 対象はいずれの経路でも扱わない。承認が無く対話もできない場合は、却下と同じ手順（下記の却下フェンス）で契約範囲を戻してから、差分を報告して止める（`npx skills add` は本 Step より前に書き換え済みのため、戻さずに止めない）。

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
1. `scripts/skills-lock-update.sh` の `SKILLS_CLI_VERSION` を更新する（固定版の正はこの 1 か所。本ファイルには値も `npx` の実行行も書かない）
2. `node --test dev/sync-skills-lock/tests/` で形式と、本ファイルに固定版の値・`npx` の実行行が無いことを検証する
3. **`universal` が新版でも有効な agent id であることを確認する**。無効値へ変わっていた場合、CLI はエラー表示のうえ `exit 0` の no-op になる（実測: `skills@1.5.22` で確認済み）ため、気付かずに運用すると「同期したつもりで何も更新されていない」状態になる。確認方法: スクラッチリポジトリで 1 スキルを実際に `--agent universal` で実行し、出力に `Invalid agents` が出ないこと、および `.agents/skills/<name>/` が実際に更新されることを確認する
4. 1 スキルで実際に実行し、差分が正常であること・書き込みが `.agents/skills/<name>/` と `skills-lock.json` のみに限定されていること（`git status --porcelain` に `.claude/` 等の他ツリーが現れないこと）を確認する
5. `chore(sync-skills-lock): skills CLI を X.Y.Z へ更新` でコミットする

**fail-closed**: 固定版が解決できなければ `npx` は非ゼロ終了する。最新版へのフォールバックも、dist-tag・レンジへの書き換えも禁止する。成功・失敗のどちらの経路でも事後のスコープ外検査を実行するため、`npx` 行だけ `set +e` / `set -e` で挟んで終了コードを `PIPESTATUS` に保存する。`scripts/skills-lock-update.sh` は直前の errexit 状態（`$-`）を保存し、元々有効だった場合だけ `set -e` へ戻す。Step 4 はスクリプトを別プロセス（`bash "${SCRIPT}"`）で起動するため、呼び出し元シェルの errexit は変わらない（後続の Step 6 の却下コマンドが途中 abort しない）。`npx` の失敗は事後検査のうえ当該スキル分をリバートして終了コード 3 で終わり、ループは `continue` する。スコープ外書き込み・署名不一致の検出は成功・失敗のどちらでも `exit 1` でループ全体を止める（`continue` すると未リバートの差分を「元から存在した dirty 状態」と誤認する）。全文は `references/cli-pin-and-failure-paths.md`。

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
- **Step 4 のスクリプトの `skills-lock.json` 検査は stage 済み（worktree と一致）の変更だけを通す**: ループの 2 件目以降では、承認済みスキルの分が Step 7 で stage されているため。実行開始時の clean（ステージ済み・未ステージ問わず）は Step 1 の事前ガードが保証するので、ループ中に stage 済みの差分は承認済みの分に限られる。加えてスクリプトは HEAD と index の `skills-lock.json` を比べ、エントリの集合・各エントリの `source`・`skills` 以外のキーが変わっていれば停止する（exit 1）。未 stage の変更・未追跡・追加・削除も停止する（exit 1）。ループの途中で `skills-lock.json` を手で stage しない
- **source 完全一致検証（必須）**: `OWNER/REPO` へ正規化し、`Fandhe-AI/<repo>` に完全一致しないエントリは skip する（`contribute-skill` と同じ安全弁。前方一致は `../` が通過するため使わない）
- **`npx skills add --yes` は上書き確認をスキップする**: upstream に破壊的変更がある場合は `git diff` で内容を必ず確認する
- **新スキルの取扱い**: ローカルに存在するが upstream に未登録のスキル（`contribute-skill`, `sync-skills-lock` 自身など）は、upstream マージ後に登録する。マージ前に `computedHash` を書き込まない
- **Step 5 のプレビューは index を変更しない**: 未追跡ファイルの表示は `git add -N` ではなく `git diff --no-index` を使う。Step 6 の拒否が index からの `git checkout --` で承認済み他スキルの hash を復元する設計と、i-t-a エントリが干渉するため
- **local patch の保護（checker を持つリポジトリでは必須）**: npx 前の checker（Step 4）→ 承認前の再適用・最終検証（Step 5.5）→ 成功時のみ stage（Step 7）の順を省略しない。local patch が欠けた状態を stage・commit しない。durable patch（`scripts/local-patches/`）は承認・stage・却下で同じ集合として扱い、`computedHash` は upstream 版の値を維持する

各項目の原文は `references/preconditions-and-notes.md` にある。

## ユーザーへの確認と承認

ユーザーに確認し、明示的な返答を待つ。選択肢は番号付きで示す。「skills-lock を同期して」等、このスキルを起動する依頼そのものは、この確認の承認にならない。起動時の指示にこの確認を省くことの明示（例: 「確認なしでコミットまで進めて」）が含まれている場合に限り、確認を省いて続行してよい。承認が無く対話もできない環境（非対話実行）では、書き込み・実装をせず確認事項を報告して止める。ただし Step 6 の時点では `npx skills add` が作業ツリーを書き換え済みのため、Step 6 で承認が無いときは契約範囲を戻してから（Step 6 の却下フェンス）、確認事項を報告して止める。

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
- Step 4〜5.5 は同梱の `scripts/skills-lock-update.sh` を実行する
