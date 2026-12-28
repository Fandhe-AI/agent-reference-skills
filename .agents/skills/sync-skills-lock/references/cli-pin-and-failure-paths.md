# skills CLI の固定版の決め方と失敗経路（原文）

SKILL.md の「skills CLI のバージョン固定と更新手順」節のうち、Why・固定版の決め方・fail-closed の詳細（errexit の扱いと失敗経路ごとの停止・継続の違い）を、変更前の SKILL.md から逐語で移したもの。更新手順と固定版の lock の扱いは、その後に SKILL.md から移した・追記した節。固定版を更新するとき、または npx の失敗経路の制御フローを確かめるときに読む。

**Why**: `npx skills add` をバージョン未固定で実行すると、npx はローカルキャッシュに無い場合レジストリのその時点の最新版を確認なしで即時取得・実行する。`skills`（vercel-labs/skills）パッケージが乗っ取られた場合、これは任意コード実行の経路になる。しかもこの実行は Step 5 の差分確認・Step 6 のユーザー承認より**前**に走るため、source の `Fandhe-AI/<repo>` 完全一致検証では防げない。exact 版（`X.Y.Z`。dist-tag・`^`/`~` レンジは禁止）への固定が信頼アンカーになる。

**固定版の決め方**:
1. `npm view skills version` で現在の latest を確認する
2. `npm view skills repository.url` が `vercel-labs/skills` であることを確認する
3. `npm view skills time --json` 等で公開日時が不自然でないことを確認する
4. upstream リポジトリの該当タグ間の差分・リリースノートを確認し、問題なければ採用する

**更新手順**:
1. `scripts/skills-lock-update.sh` の `SKILLS_CLI_VERSION` を更新する（固定版の正はこの 1 か所。SKILL.md には値も `npx` の実行行も書かない）
2. `node --test dev/sync-skills-lock/tests/*.test.mjs` で形式と、SKILL.md に固定版の値・`npx` の実行行が無いことを検証する
3. **`universal` が新版でも有効な agent id であることを確認する**。無効値へ変わっていた場合、CLI は `Invalid agents` を表示して何も実行しない（終了コードは `skills@1.12.2` が非ゼロ、`skills@1.5.22` は 0 だった。スクリプトはどちらでもループ全体を止める）。確認方法: スクラッチリポジトリで 1 スキルを実際に `--agent universal` で実行し、出力に `Invalid agents` が出ないこと、および `.agents/skills/<name>/` が実際に更新されることを確認する
4. 1 スキルで実際に実行し、差分が正常であること・書き込みが `.agents/skills/<name>/` と `skills-lock.json` のみに限定されていること（`git status --porcelain` に `.claude/` 等の他ツリーが現れないこと）を確認する
5. `chore(sync-skills-lock): skills CLI を X.Y.Z へ更新` でコミットする

**`skills@1.12.2` の lock の扱い**（実測）:
- lock は `version` 2 で、キーは名前順に並ぶ（`skills` が `version` より前）。`add` したエントリには取得元の HEAD が `commit` として入るため、内容が同じでも `commit` だけの差分が出ることがある
- `version` 1 の lock へ `add` すると全エントリが 2 へ書き換わり、実体が 1 の hash と合わないスキルの `computedHash` は空になる。このためスクリプトは npx の前に停止する
- `add` は指定したスキルの実体を上流の内容で上書きする（コミット済みの手元の改変は消え、差分として Step 5 に出る）。`skills update` は上流が変わらなければ改変を残すとされる（本節の実測の対象外）が、本スキルは `update` を使わない。指定していないスキルの改変には触れないため、復元コマンド（`skills install --frozen-lockfile`）は本スキルでは実行しない


**fail-closed**: 固定版が解決できない場合（該当版の不存在・レジストリ障害）は `npx` が非ゼロ終了する。黙って最新版へフォールバックする経路は存在せず、dist-tag・レンジ指定への書き換えも禁止する。`npx` の失敗経路でも成功経路と同じスコープ外書き込み検査（後述の「多層防御」）を必ず実行する。両実行経路とも、`npx` 行だけ errexit を無効化（`set +e`/`set -e`）して終了コードを `PIPESTATUS` から保存し、成功・失敗いずれの経路でも事後のスコープ外検査を必ず実行する（`set -e`/`pipefail` の下でこの無効化を欠くと、`npx` の非ゼロ終了でパイプラインごとその場で異常終了し、事後検査・リバートに到達できないまま部分書き込みが残置される）。errexit の復元は、直前の errexit 状態（`$-`）を保存し、元々有効だった場合のみ `set -e` で再有効化する条件付き復元であり、無条件 `set -e` は行わない（この区間を errexit が無効なシェルへ写しても、呼び出し元へ errexit を新規有効化しないため）。SKILL.md の Step 4 は `scripts/skills-lock-update.sh` を別プロセスで起動するため、呼び出し元シェルの errexit は変わらず、同一シェルで後続する Step 6 却下コマンド等が途中 abort しない。`npx` の失敗を検出したら、同スクリプトは事後検査のうえ Step 6 の却下時と同じ手順（`git checkout --` / `git clean -fd`）で当該スキル分の部分書き込みをリバートしてから終了コード 3（skip）で終わり、SKILL.md のループは次スキルへ `continue` する — Step 1/3 の他の skip 分岐と同じ制御フローであり、ループ全体を停止させるものではない。事後検査・リバートを挟まずに skip すると、失敗が部分書き込み後に発生した場合の残置変更（スコープ内は次スキルの `git add`（Step 7）が承認済み変更と一緒に stage してしまう、スコープ外は後続処理から「元から存在した dirty 状態」と誤認され得る）を防げないため、両方とも必須の手順である。**スコープ外書き込みの検出（`exit 1`）はこれとは別の停止経路であり、`continue` ではなくループ全体を止める**（詳細は次項「書き込みスコープの制限」を参照）。この停止経路は成功経路（`NPX_STATUS -eq 0`）だけでなく `npx` **失敗**経路にも及ぶ: 失敗後の事後検査でスコープ外差分・状態シグネチャ不一致を検出した場合も、成功経路と同じ判定基準で `NPX_STATUS_OUT_OF_SCOPE_DIRT=1` を立ててループ全体を `exit 1` で停止し、`continue` で次スキルへ進まない（そのまま skip すると未リバートのスコープ外差分が「元から存在した dirty 状態」と誤認され得るため）。
