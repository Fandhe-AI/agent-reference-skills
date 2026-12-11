"""usage: python3 -I fix_borrow.py <borrow-hard.md> -> 借用元の訂正と、統合案が scope 未反映である旨の段落（1 回だけ）"""
import sys
p = sys.argv[1]; s = open(p).read()
s = s.split("\n上の表の統合（RISE 3 → 、")[0].rstrip("\n") + "\n"
R = [
 ("`resilience-for-sap`（`onHostMaintenance` / `automaticRestart` を述べる）は `hana-deployment-terraform` の VM 定義から借りる。",
  "`resilience-for-sap`（`onHostMaintenance` / `automaticRestart` を述べる）は `bare-metal-solution` の `manage-maintenance-events-for-bare-metal-instances`（maintenance event の metadata と gcloud の simulate、fence 4。`onHostMaintenance` を述べる唯一の fence ありページ）から借りる。"),
 ("`filers-for-sap`（`/hana/data` `/hana/log`）は `sap-hana-with-gcnv` のマウント例から借りる。",
  "`filers-for-sap`（`/hana/data` `/hana/log`）は `sap-hana-with-gcnv` の NFS マウント例（`mount -t nfs ...` と `/etc/fstab` の行、fence 4）から借りる。"),
 ("`compliance-and-sovereign-controls`・`sap-on-gc-versions` は借用元が無く、短いので `overview` に統合する案",
  "`compliance-and-sovereign-controls`・`sap-on-gc-versions` は借用元が無く、短いので `overview`（`tf-for-sap` から借りる）に統合する案"),
 ("other →  の ASE の Terraform 例（）または （）。 は 4 ページとも fence 無し`other-databases-planning`",
  "other → `other-databases-deployment` の `sap-ase-deployment-linux-tf`（fence 20）または `other-databases-ha` の `sap-maxdb-ha-config-rhel`。`other-databases-planning` は 4 ページとも fence 無し"),
 ("3 ページを 1 ページ `rise` に統合し、fence は借用できない。確認事項 6",
  "3 ページを 1 ページ `rise` に統合しても fence は借用できない。外すか、ユーザーが借用元を指定するか（確認事項 6）"),
]
for a, b in R:
    assert s.count(a) == 1, a; s = s.replace(a, b)
s += "\n上の表の統合（RISE 3 → `rise`、`compliance-and-sovereign-controls`・`sap-on-gc-versions` → `overview`、`checklist-sap` → `checklist-sap-other`、`cdf-plugin-for-sap`・`sap-datasphere-replication-bigquery-overview` → 各手順ページ）は**案で、`sap-scopes/` の `merge:` 列にはまだ入れていない**（確認事項 6 の回答後に `decide.py` の MERGE に足して出し直す）。`merge:` 列にある組だけが「要約」の統合後見込みに入っている。\n"
open(p, "w").write(s); print("ok")
