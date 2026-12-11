# 担当 regen: 生成器の新しい規則を収録済み gcp-* に反映する規模の計測（PR は出さない）

`brief-common.md` を先に読む。作業場所 `$SS/gcp-left/regen/`。報告 `$G/durable/leftovers/report-regen.md`。
これは計測のみ。`$R/_/tools/gcp/` の生成器を編集する場合は先に `$G/bak-leftover/<name>.<YYYYMMDD-HHMM>` へバックアップし、変更点を報告する。

1. 環境の確認: 生成に必要な gcloud 593.0.0 の help（memory の手順では `HELP=<scratchpad>/gcp/sdk/help`）、SDK（`$SS/gcp/sdk593/`、`g.sh` / `g1.sh`）、venv（grpcio）が生きているか。`find $HELP -type f | wc -l`（全量で約 2 万件）、`g1.sh version` が 593.0.0 か。欠けていれば、どう復旧するか（memory の `scratchpad-cleanup-breaks-sdk.md` / gcp-skills-progress.md の 2026-11-19 の記録）を示し、pin を変えずに復旧できるならする（ネットワーク取得は pin した tarball・版指定のみ）。
2. 基準合わせ: 最新規則で作った最後のファミリー（gcp-api-management / gcp-apigee / gcp-apigee-ops / gcp-hybrid-migration / gcp-vmware-engine と gcp-devops の device-run）を、現在の生成器と再生成レシピ（add_preview_examples → add_runnable → add_options_table ×2、gen_machine の後。正確な順序は durable / memory から確認）で scratch に再生成し、main（clone）の同スキルの機械生成ディレクトリと diff する。差分が 0 でなければ、どこが違うか（最終 PR で手直しした rest-schemas のリンク復元・凡例など、生成器に入っていない手直し）を列挙する。この差分を 0 にする生成器の変更案を出す（実装してよいが、バックアップと変更点の報告必須）。
3. `esc()` が apigee resourcefiles の正規表現セルで `\!` `\-` のバックスラッシュを落とす件: 再現（該当ページ・行）と修正案。
4. 全 gcp-* の再生成: 基準合わせ後の生成器で全スキルの機械生成を scratch に再生成し、main との差分をスキル別に「変わるファイル数 / +行 / −行 / KB」で表にする。差分の種類（REST の表を Options へ移す構造変更、pageToken、非推奨の移行先句、HELP_TEXT_FIXES、MIDLINE_EX、_mail_fix 等）ごとの件数も出す。`pathform_notes` は点検済み API だけ有効のままにし、未点検 149 件は一括で有効にしない（件数だけ報告）。
5. `out/gcp-devops` の device-run 以外 26 ファイルが main より古い件: 4 の再生成で置き換わるか確認。
6. PR 本数の見積もり: 1 PR ≤ 4.5k 行かつ ≤ 340KB（`pr_plan.py` の詰め方）で、スキル別の本数と合計。再生成後の検査（check_gcp_skills / check_gcp_coverage / markdownlint / secret_gate）を scratch の木に対して実行し、件数を出す。

PR・push はしない。main が見積もりをユーザーに見せて判断する。
