# Step 4 フェンスのコメント（3/3）: npx の実行前後の処理と失敗経路

これは SKILL.md の「Step 4」の旧フェンスから外したコメントを、1 行も変えずに移したものである。旧フェンスのコードは同梱の `scripts/skills-lock-update.sh` へ統合し、SKILL.md の Step 4 はそのスクリプトを呼ぶだけになった。
各節の見出しは「原文 N-M 行」（旧フェンス内の行番号）と「直後」（そのコメントの直後にあるコード行）を持つ。スクリプトで気になるコードの行を、見出しの「直後」で grep して該当節だけを読む。全文を最初から読まない。

範囲: 原文 1148-1532 行。一時ファイルの作成、実行前スナップショット、errexit 状態の保存、`npx skills add` の実行、実行後の再検証・署名比較・失敗経路のリバートを扱う。

### Step 4 原文 1148-1150 行 / 直後: SNAP_BEFORE="$(mktemp)"

```text
# npx 実行前後のスナップショット比較（スコープ外書き込みの多層防御）用の一時ファイル。
# -uall は新規ディレクトリの collapse（`?? .agents/` への丸め）を防ぐため必須。
# status.renames=false でユーザー環境の git config に依存せず rename 検出を無効化する。
```

### Step 4 原文 1158-1159 行 / 直後: IGNORED_BACKUP_DIR="$(mktemp -d)"

```text
# 既存 ignored ファイルの実行前バックアップ先（相対パス構造・mode を保持）。
# 復元失敗時は IGNORED_BACKUP_KEEP=1 で削除を抑止し、手動復旧の素材として残す。
```

### Step 4 原文 1164-1167 行 / 直後: SCOPE_PATH_COMPROMISED=0

```text
# npx 実行後の許可先経路 再検証（verify_scope_path_after_run）と許可先配下の
# 実行後 symlink 走査の結果フラグ。1 のとき revert_in_scope は許可先配下への
# 削除系操作を行わない（symlink 越しのリポジトリ外削除の防止）。npx 実行直後に
# 一度だけ更新する。
```

### Step 4 原文 1169-1171 行 / 直後: LOCK_FILE_COMPROMISED=0

```text
# skills-lock.json の実行後 再検証（verify_lock_file_after_run）の結果フラグ。
# 1 のとき revert_in_scope は素の git checkout でリンク先へ書き込まないよう、
# symlink を rm で除去してから復元する。npx 実行直後に一度だけ更新する。
```

### Step 4 原文 1174-1180 行 / 直後: if [[ -e ".agents/skills/${SKILL_NAME}" ]]; then

```text
# npx 実行前の許可先配下の全ファイルインベントリ（.gitignore 対象を含む。
# find -print0 の NUL 区切り）。revert_in_scope（remove_new_ignored_in_scope）が
# 「npx が新規作成した ignored ファイル」だけを選別削除するための基準になる
# （実行前から存在した ignored ファイルの巻き添え削除防止）。取得に失敗すると選別基準を
# 失い、リバートが既存 ignored ファイルを誤削除し得るため fail-closed で中止する
# （この時点では npx 未実行のため残置なし）。許可先が不存在（初回インストール）の場合は
# 空インベントリ（npx が作るものはすべて新規）とする。
```

### Step 4 原文 1182-1187 行 / 直後: if ! SCOPE_PREEXISTING_SYMLINKS="$(find ".agents/skills/${SKILL_NAME}" -type l)"; then

```text
  # 許可先配下の既存 symlink の事前拒否。配下は prune-under で署名から除外されるため、
  # 実行前から symlink があると npx がリンクを辿ってリポジトリ外へ書き込んでも前後比較の
  # どの検査にも現れない（ルート 3 要素の lstat 検証は経路自身しか見ない）。1 件でも
  # あれば npx 未実行のまま中止し、これにより後段の既存 ignored バックアップ・復元は
  # regular file のみと仮定できる。走査自体の失敗も「なし」ではなく「確認できない」として
  # 中止する。レイアウト異常のため skip ではなくループ全体を exit 1 で停止する。
```

### Step 4 原文 1201-1206 行 / 直後: if ! git ls-files -z --others --ignored --exclude-standard -- ".agents/skills/${SKILL_NAME}/" > "${I…

```text
  # 既存 ignored ファイル（実行前時点）の列挙とバックアップ。実行前インベントリは
  # パス一覧のみで内容を持たないため、npx が既存 ignored を上書き・削除しても
  # そのままでは復元も検出もできない（許可先配下は署名から除外され、シグネチャ
  # 比較にも現れない）。内容・mode を相対パス構造ごと退避し（cp -p）、実行後に
  # restore_preexisting_ignored が比較・復元する。列挙・バックアップの失敗は
  # 復元素材を確保できないため npx 未実行のまま中止する（fail-closed）。
```

### Step 4 原文 1227-1233 行 / 直後: if [[ ! -e ".agents" && ! -L ".agents" ]]; then

```text
# .agents / .agents/skills の omit（自身のメタデータ不記録）は「npx 実行前に存在
# したか」で決める。既存なら通常どおり署名対象にして chmod・ディレクトリ→symlink
# 置換を検出し、不存在だった場合のみ omit して初回インストールでの正当な親
# ディレクトリ新規作成を誤検知にしない。判定は npx 実行前のここで一度だけ行い、
# 前後の両シグネチャで同じ除外集合を使う（実行後に再判定すると初回作成が前後不一致に
# なる）。-e は壊れた symlink で偽になるため -L も併せて見る（symlink 自体は「存在」
# として署名対象に含める）。
```

### Step 4 原文 1240-1244 行 / 直後: if [[ ! -e ".agents/skills/${SKILL_NAME}" && ! -L ".agents/skills/${SKILL_NAME}" ]]; then

```text
# 許可先ディレクトリ自身も同じ基準で確定する: 既存なら prune-under（既定値）のまま
# 要素自身を署名し、npx 実行中のディレクトリ→symlink 置換（TOCTOU）を前後不一致で
# 検出する。実行前に不存在（初回インストール）の場合のみ prune へ切り替え、npx に
# よる正当な新規作成を誤検知にしない（このケースの symlink 化は実行後の
# verify_scope_path_after_run が拒否する）。
```

### Step 4 原文 1249-1253 行 / 直後: if ! REPO_STATE_BEFORE="$(repo_state_signature)"; then

```text
# リポジトリ全体の状態シグネチャは「その時点のディスク内容・モード」を読むため、
# 必ず npx を呼ぶ前にここで確定させる。npx 実行後に取得すると「変更前」のつもりが
# 実質「変更後」と一致してしまい、実行前から M・?? だったスコープ外ファイルの
# 内容・モードだけの上書きを見逃す。取得失敗時はスコープ外書き込みを検出できない
# ため fail-closed で中止する（この時点では npx 未実行のため残置なし）。
```

### Step 4 原文 1259-1290 行 / 直後: case $- in *e*) ERREXIT_WAS_ON=1 ;; *) ERREXIT_WAS_ON=0 ;; esac

```text
# CLI に computedHash を更新させる。固定版が解決できない場合（該当版の不存在・
# レジストリ障害）は npx が非ゼロ終了する。その場合は当該スキルを中止（skip）し、
# 固定版を外した再実行はしない（fail-closed。暗黙の最新版フォールバックはしない）。
# ここでの fail-closed は「他スキルへの処理を止めない」という Step 1/3 の他の skip
# 分岐と同じ意味であり、「script 全体を停止する」という意味ではない
# （`scripts/skills-lock-update.sh` 単体実行時の set -euo pipefail による停止とは別軸。
# 詳細は下記「skills CLI のバージョン固定と更新手順」節の fail-closed 記述を参照）。
# --agent universal は書き込み先を union ストア（.agents/skills/<name>/）+
# skills-lock.json のみに限定する一次防御。個別 agent 指定（claude-code 等）は
# .agents/skills を経由せず .claude/skills/ 等へ直接コピーしレイアウトを変えるため
# 使わない（実測: スクラッチリポジトリで --agent universal のみ .agents/skills/
# 以外へ書き込みが無いことを確認済み）。npx の出力を tee で NPX_OUTPUT_FILE へも
# 保存し、後段の「Invalid agents」no-op 検出に使う。PIPESTATUS は pipeline 直後の
# 「次のコマンド実行前」にしか正しい値を保持しない。変数代入も1個のコマンドと
# 数えられるため、`NPX_STATUS=...; TEE_STATUS=...` のように2つの代入に分けると、
# 1つ目の代入自体がその時点の PIPESTATUS を上書きしてしまい、2つ目の代入が参照する
# PIPESTATUS[1] は `set -u` 下で unbound variable エラーになる（実測: bash 5.3 で
# 再現）。配列全体を単一の代入 `arr=("${PIPESTATUS[@]}")` でスナップショットし、
# 添字アクセスはそのコピーに対して行う。npx（[0]）・tee（[1]）両方を読む理由: tee が
# ディスク容量不足等で非ゼロ終了すると NPX_OUTPUT_FILE が空・不完全なまま残り得るが、
# npx 自体は成功（exit 0）し得るため、tee 側の失敗は npx の終了コードだけを見る分岐
# からは検出できない（Issue #410）。TEE_STATUS が非ゼロなら、その不完全な NPX_OUTPUT_FILE
# を前提にした「Invalid agents」no-op 判定を信頼せず、NPX_STATUS を強制的に失敗へ倒して
# 以降の失敗経路（事後スコープ外検査・スコープ内リバート・skip）へ合流させる。
# errexit の無効化（scripts/skills-lock-update.sh と同じ理由。詳細は下記節参照）:
# npx 行の前後だけ errexit を無効化し、pipeline の終了コードを PIPESTATUS から読む。
# `set -e`/`pipefail` 下で無効化を欠くと、npx の非ゼロ終了でパイプラインごとシェルが
# 終了し、事後のスコープ外検査・スコープ内リバートに到達できないまま部分書き込みが残置される。
# 元の状態（`$-`）を保存し、元々有効だった場合のみ再有効化する: 本フェンスは errexit が
# 無効なエージェント対話シェルへコピペ実行され得るため、無条件 `set -e` で復元すると
# 呼び出し元シェルへ errexit を新規に有効化し、同一シェルで後続する Step 6 却下コマンド等が
# ガードの無い非ゼロ終了で途中 abort し得る（Issue #417）。
```

### Step 4 原文 1304-1307 行 / 直後: if ! verify_scope_path_after_run; then

```text
# 許可先経路の実行後再検証（実行中の symlink 置換 / 初回インストールでの symlink 作成）。
# 事後シグネチャ取得より前にここで一度だけ判定し、検出時は共通失敗経路へ合流させる
# （revert_in_scope は SCOPE_PATH_COMPROMISED を見て許可先配下への削除系操作を行わず、
# リポジトリ外書き込みの可能性の手動確認を案内する）。
```

### Step 4 原文 1313-1315 行 / 直後: if ! verify_lock_file_after_run; then

```text
# skills-lock.json の実行後再検証（実行中の symlink 置換）。検出時は共通失敗経路へ
# 合流させる（revert_in_scope は LOCK_FILE_COMPROMISED を見て symlink を rm で除去して
# から checkout し、リンク先への書き込みを避ける）。
```

### Step 4 原文 1321-1326 行 / 直後: if [[ "${SCOPE_PATH_COMPROMISED}" -eq 0 && -d ".agents/skills/${SKILL_NAME}" ]]; then

```text
# 許可先配下の実行後 symlink 走査（TOCTOU）。事前走査は実行前の 0 件しか保証せず、npx が
# 実行中に配下へ作った外向き symlink 経由の書き込みは、前後比較にも経路 3 要素しか見ない
# verify_scope_path_after_run にも現れない。事後に見つかる symlink はすべて npx の作成物で、
# 残したまま checkout・clean・ignored 削除・復元を走らせるとリンク先（リポジトリ外を含む）
# への削除・書き込みになり得るため、1 件でも（走査失敗も同様に）SCOPE_PATH_COMPROMISED と
# 同じ保全経路へ倒す（fail-closed）。
```

### Step 4 原文 1340-1350 行 / 直後: NPX_NOOP_DETECTED=0

```text
# CLI がバージョン更新等で --agent universal を認識できなくなった場合、エラー表示の
# うえ exit 0 の no-op になる（実測: skills@1.5.22 で確認済み）。検知しないまま先へ進むと
# 「同期したつもりで何も更新されていない」まま完了扱いになるため、npx 自体の終了コード
# とは別に明示的な失敗として扱う（上の TEE_STATUS チェックで NPX_STATUS が強制失敗化
# されていればここは通らない）。この分岐で直接 exit すると実行後スナップショット・
# シグネチャ比較・スコープ内リバートをすべて迂回する。「Invalid agents」は CLI の出力
# 文言に過ぎず、将来版が部分書き込みの後に同じ文言を出しても no-op とは限らないため、
# NPX_STATUS=1 を設定して下の共通失敗経路へ合流させ、「成功・失敗いずれの経路でも
# 事後検査へ必ず到達」の契約を守る。universal 無効は以降の全スキルでも再現し続行に
# 意味がないため、共通失敗経路の末尾で continue ではなく exit 1 で終端する
# （NPX_NOOP_DETECTED がその分岐と汎用メッセージの抑止を担う）。
```

### Step 4 原文 1362-1364 行 / 直後: git -c status.renames=false status --porcelain -z -uall > "${SNAP_AFTER}" || true

```text
  # 失敗が部分書き込み後に発生した場合、skills-lock.json / .agents/skills/${SKILL_NAME}/ に
  # 加えてスコープ外（他エージェントツリー等）にも残置され得るため、失敗経路でも
  # 実行後スナップショットを取ってスコープ外残留を検査する（下の成功経路と同一ロジック）。
```

### Step 4 原文 1367-1368 行 / 直後: if ! REPO_STATE_AFTER="$(repo_state_signature)"; then

```text
  # 実行後シグネチャの取得失敗は「変化なしと確認できない」であって「変化なし」では
  # ないため、比較不能な sentinel を入れて必ず不一致（= 残置疑いの報告）へ倒す。
```

### Step 4 原文 1373-1377 行 / 直後: NPX_STATUS_OUT_OF_SCOPE_DIRT=0

```text
  # 成功経路の多層防御（下記の判定表・NPX_STATUS -eq 0 の分岐）と同じ検出基準を失敗経路にも
  # 適用する。ここで検出したら NPX_STATUS_OUT_OF_SCOPE_DIRT=1 を立てて下の exit 1 判定に
  # 合流させる（検出しても continue するだけでは、未リバートのスコープ外差分が「元から
  # 存在した dirty 状態」と誤認され得る。`scripts/skills-lock-update.sh` もこの検出を
  # ループ全体を止める理由に含めており、このフェンスも同じ停止経路を取る）。
```

### Step 4 原文 1386-1388 行 / 直後: CONTRACT_RESTORE_VERIFY_FAILED=0

```text
  # 次スキルの `git add skills-lock.json`（Step 7）が
  # この残置変更を承認済みの変更と一緒に stage してしまわないよう、Step 6 の却下時と
  # 同じ手順で当該スキル分のみを即座にリバートしてから skip する。
```

### Step 4 原文 1391-1403 行 / 直後: if ! restore_contract_scope; then

```text
    # checker を持つリポジトリでは、同期前 check(check mode)が契約範囲(durable patch 含む)を
    # 変更・stage している可能性があり、index からの worktree 復元しか行わない
    # revert_in_scope だけでは同期開始前へ戻らない。契約パス限定の restore_contract_scope で
    # index も同期開始前へ戻す(前スキルの承認済み積上げは PRE_SYNC_TREE に含まれるため保持。
    # 許可先経路・skills-lock.json の妥協検出時は関数内で index のみの復元へ切り替わる)。
    # 呼び出しは revert_in_scope より「前」でなければならない: revert_in_scope の
    # git clean -fd を先に走らせると、restore_contract_scope が退避するはずの契約範囲内の
    # 未追跡ファイル(checker が移動・新規作成した唯一のコピーであり得る)が削除される。
    # 復元後の revert_in_scope は契約パスの checkout / clean が実質 no-op になり、ignored
    # ファイルの選別削除・既存 ignored の復元・妥協検出時の保全案内だけが働く。
    # 戻り値を明示的に拾う: この分岐は他の失敗経路と異なり条件次第で continue し得るため、
    # restore_contract_scope の復元後検証が失敗した場合に「契約範囲が半端に復元されたまま
    # 次スキルの npx へ進む」ことを防ぐには、下の exit 1 判定へ明示的に合流させる必要がある。
```

### Step 4 原文 1411-1422 行 / 直後: if [[ "${NPX_NOOP_DETECTED}" -eq 1 || "${SCOPE_PATH_COMPROMISED}" -eq 1 || "${LOCK_FILE_COMPROMISED}…

```text
  # universal 無効の no-op は以降の全スキルでも再現するため、skip（continue）ではなく
  # ループ全体を停止する（事後検査・リバートは上で完了済み）。許可先経路の
  # symlink 化（SCOPE_PATH_COMPROMISED）もレイアウト自体の異常で人間の確認を要する
  # ため、同様にループ全体を停止する（事前 lstat 検査の exit 1 と同じ扱い）。
  # 既存 ignored の復元失敗（IGNORED_RESTORE_FAILED）も手動復旧を要するため停止する
  # （バックアップ dir は revert_in_scope が保全済み）。skills-lock.json の置換
  # （LOCK_FILE_COMPROMISED）もリンク先への書き込み有無の手動確認を要するため停止する。
  # スコープ外書き込みの検出（NPX_STATUS_OUT_OF_SCOPE_DIRT）も、上のスコープ外書き込み
  # 検出（多層防御）と同じ停止経路であり、continue（skip）ではなくループ全体を止める。
  # 契約範囲の復元後検証失敗（CONTRACT_RESTORE_VERIFY_FAILED）も同様: 半端に復元された
  # 契約範囲のまま次スキルの npx を続けると、その npx が汚染された前提状態の上で動く
  # ため continue せずループ全体を止める。
```

### Step 4 原文 1430-1435 行 / 直後: if ! git -c status.renames=false status --porcelain -z -uall > "${SNAP_AFTER}"; then

```text
# npx 実行後のスナップショット。前後のスコープ外差分を見るため、取得条件は
# SNAP_BEFORE と完全に揃える。取得失敗時にその場で exit すると、npx が生成済みの
# スコープ内変更を残置したままスコープ外シグネチャ検査も行われない。状態シグネチャは
# git 非依存（python3 の走査）で取得できるため、可能な範囲で事後検査（スコープ外残置
# 疑いの報告）を行い、スコープ内をリバートしてから fail-closed で exit 1 する
# （ループ停止。以降のスキルも同じ git 障害に当たるため skip 継続に意味がない）。
```

### Step 4 原文 1443-1444 行 / 直後: echo "エラー: 実行後の状態シグネチャ取得にも失敗しました。スコープ外残置の可能性を排除できません。git status / git diff で手動確認してください（fail-closed）。…

```text
    # シグネチャも取れない場合は「変化なし」と確認できないため、残置の可能性ありと
    # して案内する（fail-closed。green 側へ倒さない）。
```

### Step 4 原文 1448-1449 行 / 直後: restore_contract_scope || true

```text
    # 同期前 check の staged 契約変更を残さない(fail-closed 契約)。git clean -fd による
    # 未追跡削除より先に退避を効かせるため revert_in_scope より前に呼ぶ(NPX_STATUS 分岐と同じ)
```

### Step 4 原文 1453-1457 行 / 直後: if [[ "${REVERT_IN_SCOPE_SKIPPED:-0}" -ne 1 ]]; then

```text
  # revert_in_scope が CONTRACT_UNTRACKED_BACKUP_FAILED を検知して checkout・clean を
  # 保全のためスキップした場合、worktree には未退避の変更が残っている（「リバート
  # しました」は虚偽になる）。REVERT_IN_SCOPE_SKIPPED で分岐し、その場合は
  # revert_in_scope 自身が案内済みの警告と重複させず、完了を意味する文言は出さない
  # （Issue #418 系）。
```

### Step 4 原文 1468-1469 行 / 直後: if ! REPO_STATE_AFTER="$(repo_state_signature)"; then

```text
# 実行後シグネチャの取得失敗は「変化なしと確認できない」であって「変化なし」では
# ないため、比較不能な sentinel を入れて必ず不一致（= 検出・リバート・停止）へ倒す。
```

### Step 4 原文 1475-1486 行 / 直後: if ! cmp -s "${SNAP_FILTERED_BEFORE}" "${SNAP_FILTERED_AFTER}" \

```text
# スコープ外の状態が前後で一致しなければ、--agent universal が抑止しているはずの
# スコープ外書き込みが発生したことになる（一次防御を突破した場合の多層防御）。
# 判定は 2 軸: (1) porcelain レコード（SNAP_FILTERED_*）と (2) リポジトリ全体の
# 状態シグネチャ（REPO_STATE_*、repo_state_signature の出力）。実行前から M・??
# だったスコープ外ファイルの内容・モードだけの上書きや、ディレクトリの chmod・
# ディレクトリ向け symlink の変更・.gitignore 対象ファイルの上書きは porcelain
# レコードに現れないため、シグネチャ側の不一致だけがそれを検出できる。
# 他の skip 分岐と異なり、ここは continue ではなく exit 1 でループ全体を停止する。
# スコープ外の汚染は自動リバートされないため、続行すると最終報告が「clean」でも実際は
# dirty 残留となる。この時点までに承認・stage 済みの他スキル分は index に残ったままに
# なるため、停止後は `git status` で確認し、必要な分だけ `git commit` するか
# `git reset` で戻すかを判断すること。
```

### Step 4 原文 1502-1503 行 / 直後: restore_contract_scope || true

```text
    # 同期前 check の staged 契約変更を残さない(fail-closed 契約)。git clean -fd による
    # 未追跡削除より先に退避を効かせるため revert_in_scope より前に呼ぶ(NPX_STATUS 分岐と同じ)
```

### Step 4 原文 1512-1517 行 / 直後: if ! restore_preexisting_ignored; then

```text
# 成功経路でも既存 ignored ファイル（.DS_Store 等）の変更・削除を実行前バックアップ
# との比較で検査する。許可先配下は署名から除外されるためシグネチャ比較には現れず、
# この比較だけが検出手段になる。変化があればバックアップから復元して警告し、同期
# 自体は継続する（ignored ファイルは同期対象外で、復元すれば成果物に影響しないため）。
# 復元に失敗した場合のみバックアップ dir を保全し、手動復旧を要するためループ全体を
# exit 1 で停止する（fail-closed）。
```

### Step 4 原文 1522-1523 行 / 直後: restore_contract_scope || true

```text
    # 失敗終端では同期前 check の staged 契約変更も残さない(fail-closed 契約。
    # npx の同期結果ごと同期開始前へ戻し、部分状態のまま Step 7 の git add へ進む経路を断つ)
```

### Step 4 原文 1526-1532 行 / 直後: revert_in_scope

```text
  # 他の post-npx 失敗経路と同じくスコープ内をリバートする。checker が無い
  # リポジトリでは、ここで revert_in_scope を呼ばないと npx による skills-lock.json /
  # .agents/skills/${SKILL_NAME}/ への書き込みが worktree に残ったまま停止し、
  # 次回実行時の「実行前 clean」ガードに引っかかって当該スキルが skip され続ける。
  # revert_in_scope は内部で restore_preexisting_ignored を再試行するが、失敗が
  # 続いても IGNORED_BACKUP_KEEP=1 で警告するだけで非ゼロ終了はしない
  # （呼び出し元のこの分岐がすでに exit 1 を担保しているため）。
```
