# Step 5〜7 フェンスのコメント: 差分表示・再適用・承認・却下・stage

これは SKILL.md の「Step 5・5.5・6・7」のフェンスから外したコメントを、1 行も変えずに移したものである。Step 5・5.5 のフェンスは同梱の `scripts/skills-lock-update.sh`（Step 4 で実行する）に統合済みで、SKILL.md に残るのは Step 6・7 のフェンスである。
各節の見出しは「原文 N-M 行」（変更前のフェンス内の行番号）と「直後」（そのコメントの直後にあるコード行）を持つ。Step 5・5.5 はスクリプトを、Step 6・7 は SKILL.md のフェンスを、見出しの「直後」で grep して該当節だけを読む。全文を最初から読まない。

範囲: 見出しの先頭が Step 5（未追跡の差分表示）・Step 5.5（local patch の再適用と最終検証）・Step 6 (最終 diff 提示)・Step 6 却下 (checker なし)・Step 6 却下 (checker あり)・Step 7（stage）のどのフェンスかを示す。

### Step 5 原文 1-1 行 / 直後: git diff -- skills-lock.json ".agents/skills/${SKILL_NAME}/"

```text
# 当該スキルにスコープした tracked 差分を表示する
```

### Step 5 原文 4-11 行 / 直後: UNTRACKED_COUNT=0

```text
# 未追跡ファイルを列挙し、内容を diff 形式で表示する。
# この集合は Step 7（承認・git add）が新規に取り込む集合、Step 6（拒否・git clean -fd）が
# 削除する集合と同一（.gitignore 対象を除く非追跡ファイル）であり、
# 「プレビュー = 承認 = 拒否」の 3 経路が同じ対象を扱うことを保証する。
# git ls-files の既定出力は改行区切りのため、ファイル名自体に改行を含む未追跡ファイルが
# あると 1 パスが複数の存在しないパスへ分割される。分割後の各 git diff は失敗し || true で
# 握り潰される一方、Step 7 の git add は実ファイルをそのまま取り込むため、内容を表示しない
# まま承認できてしまう（-z / NUL 区切りで防ぐ）。
```

### Step 5 原文 13-16 行 / 直後: UNTRACKED_LIST_FILE="$(mktemp)"

```text
# git ls-files をプロセス置換へ直接つなぐと、set -euo pipefail はその終了コードを
# 検査しない。失敗（破損 index・権限エラー等）しても while は0回実行され「なし」と
# 誤表示するため、一時ファイルへ書き出し if ! ... で明示的に終了コードを検査する
# （scripts/skills-lock-update.sh と同一のガード）。
```

### Step 5 原文 21-25 行 / 直後: if [[ "${LOCAL_PATCH_GUARD}" == true ]]; then

```text
  # scripts/skills-lock-update.sh の同一経路（preview_untracked）と揃える。git ls-files が
  # 壊れている以上「何が npx の新規作成物か」を安全に確定できないため、破壊的な
  # git clean -fd は行わない。tracked 分の非破壊的な復元（restore_contract_scope || true →
  # revert_in_scope 1〔非破壊モード。git clean -fd / remove_new_ignored_in_scope を
  # スキップする〕）だけを行い、未追跡ファイルは手動確認へ委ねる。
```

### Step 5 原文 38-40 行 / 直後: printf '%s\n' "--- ${f} ---"

```text
  # 空ファイルは git diff --no-index が差分を出力しないため、diff の見出しだけでは
  # どのファイルが追加されるか分からない。先に printf でファイル名自体を明示してから
  # 内容の diff を表示する（0 byte のファイルでも名前は必ず見える）。
```

### Step 5 原文 42-45 行 / 直後: NUMSTAT="$(git diff --no-index --numstat -- /dev/null "${f}" 2>/dev/null || true)"

```text
  # バイナリファイルは git diff --no-index が "Binary files ... differ" としか出力せず、
  # 追加される中身を一切提示しない。numstat の追加/削除行数が両方 "-" になる出力で
  # バイナリ判定し、内容の代わりに種別・サイズ・ハッシュを明示することで、中身を
  # 確認できないまま承認（Step 7 の git add）だけが通ってしまう非対称を防ぐ。
```

### Step 5 原文 55-57 行 / 直後: OBJECT_FORMAT="$(git rev-parse --show-object-format 2>/dev/null || echo unknown)"

```text
    # object format は repository 設定依存（既定 sha1 / 拡張 sha256）で出力桁数が変わる
    # （sha1: 40 桁 / sha256: 64 桁）。固定表記 "git-blob-sha1" だと sha256 リポジトリで
    # 実際のアルゴリズムと表示が食い違うため、表記自体をアルゴリズム非依存にする。
```

### Step 5 原文 61-65 行 / 直後: git diff --no-index -- /dev/null "${f}" || true

```text
    # --no-index は index を変更しない（git add -N は使わない。Step 6 の拒否経路が
    # index からの git checkout -- で承認済み他スキルの hash を復元する設計に依存しており、
    # intent-to-add エントリの混入はその復元設計と干渉するため）。
    # 差分ありのとき exit 1 を返す仕様のため、表示専用のこの呼び出しに限り || true で
    # set -e の中断を避ける。
```

### Step 5.5 原文 2-6 行 / 直後: : "${PRE_OUTSIDE:?Step 4 で表示された基準 digest を設定してから実行する}"

```text
  # Step 4 と同一 shell セッションの前提を機械検証する。セッションが切れて失われた場合は、
  # outside_state / verify_outside_and_checker / restore_contract_scope / run_checker
  # (いずれも Step 4 で定義した関数)を Step 4 のとおり再定義し、
  # PRE_OUTSIDE / CHECKER_APPROVED_HASH には Step 4 が表示・承認した値を設定してから進む。
  # 値が不明なまま進んではならない(fail-closed で中止し、Step 6 の却下手順で戻す)
```

### Step 5.5 原文 10-13 行 / 直後: : "${PRE_SYNC_TREE:?Step 4 で表示された同期開始前 snapshot を設定してから実行する}"

```text
  # 却下・失敗時の復元は Step 4 で「checker 初回実行より前」に取得・表示済みの
  # PRE_SYNC_TREE(同期開始前の index snapshot)を使う。ここで snapshot を取り直しては
  # ならない — npx 後の index を基準にすると、復元先が「raw upstream + 同期前 check の
  # stage」になり、「同期前へ戻す」という契約に反する(local patch が外れた状態が残る)
```

### Step 5.5 原文 16-28 行 / 直後: apply_rc=0

```text
  # 範囲外 digest の基準(PRE_OUTSIDE)・outside_state・verify_outside_and_checker は
  # Step 4 で checker の初回実行より前に定義・取得済みのものを同一 shell セッションで
  # そのまま使う(ここで取り直すと、同期前 check 以降の範囲外変更が基準へ取り込まれてしまう)
  # 実行対象は worktree の checker ではなく、承認済み blob(CHECKER_APPROVED_HASH)を
  # 毎回再検証してから取り出す一時ファイル(run_checker。Step 4 で定義済み)。checker の
  # 各実行（同期前 check・apply・最終検証）の直前に必ずハッシュを再検証する（apply は
  # checker 自身のコードを実行するため一時ファイルを自己書換えし得るが、直後の最終検証は
  # run_checker が再検証してから承認済み blob へ書き戻すので、書き換えられた内容が
  # そのまま実行されることはない）。ここで個別に取り出し・検証するコードは不要。
  # local patch の再適用(--3way fallback や index 復元により、patch 対象 file や durable patch が
  # stage されることがある)
```

### Step 5.5 原文 36-40 行 / 直後: restore_contract_scope || true

```text
    # 範囲外の破壊は verify_outside_and_checker の案内どおり手動復旧として残しつつ、
    # 契約範囲(部分適用された patch・checker 由来の index 変更)は Step 4 で定義済みの
    # restore_contract_scope で自動復元してから終了する(「すべての失敗経路で同期開始前へ
    # 戻す」契約。以下の 3 失敗分岐も同じ。shell セッションが切れて関数が失われている
    # 場合は Step 4 のとおり再定義してから実行する)
```

### Step 5.5 原文 50-50 行 / 直後: check_rc=0

```text
  # 再適用後の最終検証(worktree / index / durable patch)
```

### Step 6 (最終 diff 提示) 原文 2-5 行 / 直後: (フェンス末尾)

```text
# 未追跡分は Step 5 のプレビュー処理(一時ファイル + NUL 区切り + 空/バイナリ判定。
# git ls-files の失敗は fail-closed で中止)を、pathspec を
# ".agents/skills/${SKILL_NAME}/" scripts/local-patches/ の 2 つへ広げて再実行し、
# 名前の列挙だけでなく内容(git diff --no-index / バイナリは種別・サイズ・hash)まで提示する
```

### Step 6 却下 (checker なし) 原文 1-13 行 / 直後: git checkout -- skills-lock.json 2>/dev/null || true

```text
# 当該スキルの変更のみをリバート（追跡ファイル）。
# git checkout -- <file> は HEAD ではなく「index（ステージ）」の内容を作業ツリーへ復元する。
# 前スキルの承認変更は git add で既に index に載っているため、checkout 後の作業ツリーにも
# 引き継がれ、承認済み computedHash が消えることはない。
# 2つのパスを1つの `git checkout --` に渡すとアトミックに扱われ、どちらか一方が
# 「追跡対象なし」（初回具現化・untracked のみの書き込み時）で pathspec エラーになると
# コマンド全体が失敗し、もう一方（skills-lock.json）も復元されない。必ず1コマンド1パスで
# 分離し、一方の失敗が他方の復元を阻害しないようにする。
# skills-lock.json は初回生成（未追跡）だと pathspec エラーで非ゼロ終了するため、
# revert_in_scope と同じく || true で吸収する。errexit 有効シェルで実行された場合でも
# ここで途中 abort しない（Issue #417。復元の成否はこの直後の検証ブロックで確認する —
# || true は成功扱いではなく確認を先送りするだけ）
```

### Step 6 却下 (checker なし) 原文 16-30 行 / 直後: if ! LOCK_UNTRACKED_CHECK="$(git ls-files -z --others --exclude-standard -- skills-lock.json)"; then

```text
# skills-lock.json が npx の初回生成で未追跡のまま残っている場合、上の checkout は
# 「追跡対象なし」で何もせず(|| true が吸収)ファイルは削除されない。Step 4 の事前
# clean ガードにより実行前の未追跡 skills-lock.json は無いことが保証されているため、
# ここで未追跡のまま見つかる skills-lock.json は今回の npx が生成したものに限られ、
# 安全に削除できる。削除しないと直後の検証(git ls-files --others)が必ず残留を検出し、
# 「却下時は当該スキルのみリバートして次スキルへ continue」という契約を満たせないまま
# 必ず exit 1 になる(Issue #417)。
# この経路は checker 非経由の単純リバート専用のため、未追跡 skills-lock.json の出所は
# npx の初回生成だけである。checker を持つリポジトリ向けの却下フェンス（下記「checker を
# 持つリポジトリの却下は次を使う」節）が削除せず一時ディレクトリへ退避するのは、checker
# （apply）が既存内容を書き換えた唯一のコピーであり得るためで、事情が異なる。
# `[[ -n "$(cmd)" ]]` は cmd の終了コードを見ず出力の空/非空だけを見るため、権限・index
# 異常等で cmd 自体が失敗して空出力になった場合「残留なし」と誤判定し得る（Issue #417）。
# command substitution は if の条件式として実行し、失敗時は変数を空のまま fail-closed で
# 停止してから、内容の空・非空を判定する
```

### Step 6 却下 (checker なし) 原文 38-41 行 / 直後: if [[ -d ".agents/skills/${SKILL_NAME}" ]]; then

```text
# npx が新規作成した未追跡ファイルも削除（Step 4 の clean ガードで実行前は clean を保証済み）。
# ${SKILL_NAME} は kebab-case 検証済みのため、対象は当該スキルディレクトリ配下に限定される。
# git clean はディレクトリが存在しない場合に非ゼロ終了するため、revert_in_scope と同じく
# 存在確認してから呼ぶ（errexit 有効シェルでの途中 abort 防止。Issue #417）
```

### Step 6 却下 (checker なし) 原文 45-62 行 / 直後: if ! FINAL_STATUS_OUT="$(git status --porcelain -- ".agents/skills/${SKILL_NAME}/")"; then

```text
# 上記 || true / 存在確認ガードは失敗を握り潰し得るため、却下リバートが実際に完了したかを
# ここで実測してから次スキルへ進む。スキルディレクトリ配下が clean（porcelain 空）かつ
# skills-lock.json が clean（tracked/untracked 双方）でなければ fail-closed でループ全体を
# 停止する。
# - `git diff --quiet` は worktree vs index の比較（他スキルの承認済み stage 分には影響
#   されない）であり、tracked な残留変更を検出する
# - ただし `git diff --quiet` は untracked ファイルを無視するため、これだけでは
#   skills-lock.json が初回生成（未追跡）のまま残置されたケースを見逃す（`|| true` が
#   吸収する pathspec エラーと同じ穴）。`git ls-files --others` で untracked
#   の残留も別途検出する
# 却下リバートが未完了のまま次スキルへ進むと、残留した却下対象の変更が次スキルの承認時に
# 一緒に stage され得るため、warning のみで継続してはならない（Issue #417。checker を
# 持つリポジトリ向けの却下フェンス（同期開始前 snapshot からの復元）と同じ fail-closed
# 扱いに揃える）
# `[[ -n "$(git status ...)" ]]` / `[[ -n "$(git ls-files ...)" ]]` は command substitution
# の終了コードを見ないため、権限・index 異常等でコマンド自体が失敗して空出力になった場合
# 「残留なし」と誤判定し得る（Issue #417）。各出力を個別代入し、取得失敗を明示的に検知
# してから内容判定へ進む
```

### Step 6 却下 (checker あり) 原文 1-2 行 / 直後: : "${PRE_SYNC_TREE:?Step 4 の同期開始前 snapshot hash を設定してから実行する(未設定のまま復元しない)}"

```text
# PRE_SYNC_TREE は Step 4 が表示した同期開始前の snapshot hash。shell を跨いで変数が消えている
# 場合は表示済みの値を代入してから実行する。未設定のまま復元してはならない
```

### Step 6 却下 (checker あり) 原文 5-12 行 / 直後: if ! CONTRACT_UNTRACKED_BACKUP_DIR="$(mktemp -d)"; then

```text
# npx・apply が新規作成した未追跡ファイルは git clean で即削除せず一時ディレクトリへ退避する
# (checker が契約ディレクトリ内へ移動・新規作成したファイルの唯一のコピーであり得るため。
# 退避先を確認し、不要と判断してから手動で削除する)。退避(mktemp -d / mktemp /
# git ls-files / mkdir / mv)自体の失敗を検査せず git restore --worktree へ進むと、退避されなかった「唯一の
# コピー」が PRE_SYNC_TREE の内容で無音に上書きされ、データ喪失になる(Issue #418)。
# このフェンスはループ外側でユーザーが直接実行する手動手順のため、mktemp -d /
# mktemp / git ls-files の失敗は復元へ一切進まず即座に停止する（自動復元経路(Step 4 の
# restore_contract_scope)のような「index のみへ降格して継続」は行わない）
```

### Step 6 却下 (checker あり) 原文 17-22 行 / 直後: if ! untracked_list="$(mktemp)"; then

```text
# skills-lock.json も対象に含める(checker が git rm --cached 等で未追跡化して内容変更した
# 場合、その唯一の内容を退避せずに restore で上書きしないため。通常は tracked で列挙されない)。
# パイプ経由の while はサブシェルで実行され git ls-files 自体の失敗が不可視になるため、
# 一時ファイルへ書き出してから読む。mktemp 自体の失敗も検査する(検査しないと、errexit
# オフのシェルでは空パスへのリダイレクトが後続で誤解を招くエラーになり、set -e 下では
# fail-closed メッセージも退避先の掃除もないまま即中断する。Issue #418 と同型)
```

### Step 6 却下 (checker あり) 原文 25-25 行 / 直後: rmdir "${CONTRACT_UNTRACKED_BACKUP_DIR}" 2>/dev/null || true

```text
  # この時点で退避先はまだ空(mv 前)のため、空ディレクトリのみ削除して片付ける
```

### Step 6 却下 (checker あり) 原文 32-32 行 / 直後: rmdir "${CONTRACT_UNTRACKED_BACKUP_DIR}" 2>/dev/null || true

```text
  # この時点でも退避先はまだ空(mv 前)のため、空ディレクトリのみ削除して片付ける
```

### Step 6 却下 (checker あり) 原文 42-43 行 / 直後: backup_failed=1

```text
    # 退避に失敗したファイルはスキップし、残りのファイルの退避は継続する
    # (保全できるコピーを最大化する)。1 件でも失敗すれば worktree 復元は行わない
```

### Step 6 却下 (checker あり) 原文 53-60 行 / 直後: restore_targets=(--staged --worktree)

```text
# 契約パス限定で index (+ 退避が全件成功していれば worktree も) を同期開始前へ復元する。
# この同期(pre-check・npx・apply)で生じた契約範囲の stage だけが取り除かれ、承認済みの
# 他スキル分・範囲外 path の index は一切変更されない。git restore は no-overlay が既定の
# ため、同期開始前 tree に無い tracked ファイルは契約パス内に限り index・worktree から
# 取り除かれる(pathspec は index にも照合されるため、snapshot 後に新規作成・stage された
# ファイルも取り除かれる)。tree にも index にも無い pathspec の不一致エラーのみ復元対象
# なしとして無視できるが、真の失敗と区別が付かないため path ごとに分離したうえで、成功
# 可否は下の復元後検証で判定する
```

### Step 6 却下 (checker あり) 原文 63-64 行 / 直後: restore_targets=(--staged)

```text
  # 退避の完全性を確認できない以上、worktree への git restore は行わない
  # (未退避の唯一のコピーを上書きするおそれがあるため)。index のみ復元へ降格する
```

### Step 6 却下 (checker あり) 原文 81-90 行 / 直後: if git diff --cached --quiet "${PRE_SYNC_TREE}" -- skills-lock.json ".agents/skills/${SKILL_NAME}/" …

```text
# 復元後検証(fail-closed): 契約パスの index・worktree が同期開始前(PRE_SYNC_TREE)と一致し、
# 未追跡も残っていない(未追跡は上で退避済み)ことを実測してから完了と扱う。判定基準は
# HEAD ではなく PRE_SYNC_TREE(HEAD 基準の git status --porcelain だと、同期前から存在した
# 正当な staged 変更が復元完了後も非空として現れ、正しい復元を誤報する)。
# 検証に失敗した場合はループ全体を exit 1 で停止する。echo するだけで完了扱いのまま
# 次スキルへ continue すると、半端に復元された契約範囲（skills-lock.json・当該スキル・
# durable patch のいずれかに raw upstream + 同期前 check の stage が混在した状態）のまま
# 次スキルの npx が走り得る。この却下フェンスは Step 4・5.5 の自動失敗経路と異なり
# ループの外側でユーザーが実行する手動手順のため、`revert_in_scope` の「次スキルへ
# continue」という既定動作とは切り離し、検証失敗時だけ明示的に停止する。
```

### Step 7 原文 1-1 行 / 直後: git add skills-lock.json ".agents/skills/${SKILL_NAME}/"

```text
# 当該スキルのファイルのみをステージング（tracked 変更 + Step 5 で提示した未追跡ファイル）
```

### Step 7 原文 4-5 行 / 直後: if [[ -f scripts/check-skill-local-patches.sh && -d scripts/local-patches/ ]]; then

```text
# checker を持つリポジトリは、承認対象(Step 6 の最終 diff)に含めた durable patch の
# 変更も同じ承認単位で stage する
```
