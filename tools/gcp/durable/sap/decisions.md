# gcp-sap decisions
## ユーザー（2026-12-01）: report-sap.md 末尾の 4 件（2 スキル案 2・ABAP ガイドのみ・DM 除外・HA RHEL/SLES 統合）
## main（2026-12-01、選定の確認事項 1〜6。ユーザー決定の範囲内の細目）
1. NetWeaver HA の DM 版の対: 案 B（外す）。Terraform 版の `netweaver-ha-pacemaker` で手順は通る。共有ストレージの手順は DM 版にしか無い旨を Notes に公式 URL 付きで 1 行。
2. Db2 HA: 外す（DM の手順しか無い）。`other-databases-ha` の Notes に公式 URL を 1 行。
3. VIP 移行 4・Hyperdisk / ディスクレイアウト移行 2: 外す。関連ページ（HA・planning）の Notes に公式 URL を 1 行ずつ。
4. iframe: 転送先（clouddocs-dot-devsite-v2-prod.appspot.com、Google の devsite frame）を 1 回取得 → `frame/hana-storage.frame`（200）。中身は Hyperdisk smart sizer の対話型計算機（JS が JSON を読んで計算）で静的な表ではない。表は作らず、`hana-planning` の Notes で公式ページを案内。
5. 予算は統合後の見込みで判定（手書きは twin の 0.40〜0.45 に圧縮される）。各カテゴリの手書きは約 1,100 行以内を目安に H2 単位でページを分ける。
6. RISE 3 ページは `sap-overview` の overview ページに `### RISE with SAP` として統合（借用はしない）。`compliance-and-sovereign-controls`・`sap-on-gc-versions` → overview、`checklist-sap` → `checklist-sap-other`、`cdf-plugin-for-sap`・`sap-datasphere-replication-bigquery-overview` → 各手順ページ、の統合も承認（scope の merge 列は更新せず、執筆の依頼で指示）。
7. カテゴリ上限 ~1,100 行は目安とし、HA 手順（コマンド中心）が超える場合は採用する（hana-ha-scaleup-pacemaker 2,533 行。網羅性優先、twin 7,060 行の 0.36）。1 ページ 250 行の上限は維持。
- 8（2026-12-01、main）: twin がプロンプト（`#` root / `$` user / `>` SAP adm）付きでコマンドを書くブロックは本文を verbatim のまま、言語タグを `bash` から `console` に付け替える（bash だと `# pcs ...` がコメントとして読める、と事前点検が指摘）。判定は機械（全コマンド行がプロンプト始まり）で main が全カテゴリに一括適用し、Notes の「`#` は root プロンプト」行はそのまま残す。

9. (2026-12-01 ユーザー判断) `secauth off` と Fast Restart の `chmod 777 -R` は公式の推奨値として原文のまま残し、fence / 表の直前に Caution を置く。Codex が再指摘したら公式ガイドの引用を根拠に返信して解決する（後続 PR も同じ）。
10. (2026-12-01 ユーザー判断) `nodes.txt` 等を読むシェルのループは `read -r ZONE HOST` に分け、`"${ZONE}"` / `"${HOST}"` でクォートする（Adapted 行付き）。単語分割に依存する 1 変数読みもやめる。後続 PR のページも含めて一括で直す。
11. (2026-12-01 ユーザー判断、9 を置き換え) Caution 付きで原文を残すと Codex が push のたびに P0 を出し直し、必須チェック `codex / review` が fail のままでマージできない。このため `secauth off` と `chmod 777 -R` は fence・推奨値の表から外し、直前に Adapted 行、Notes に原文の値と外した旨を書く（11 ページ: scale-out HA 2・scale-up HA 3・Fast Restart 3・standby 1・planning 1・MaxDB 1）。chmod は `chown SID_LCadm:sapsys` を残し、代わりの mode は捏造しない。
12. (2026-12-01) 11 の続き: `chmod` を外しても新しい tmpfs のルートは root 所有・1777 のため、Fast Restart の 5 ページの `mount -t tmpfs` と `/etc/fstab` に `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` を Adapted で足した（根拠は tmpfs(5) のマウントオプション）。
