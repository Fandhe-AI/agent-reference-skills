"""usage: python3 -I fix_rest.py <rest.md> -> 2,500 行超カテゴリの列挙を budget.tsv の値に合わせる"""
import sys, re
p = sys.argv[1]; s = open(p).read()
new = "10. 統合後見込みでも 2,500 行を超えるカテゴリが gcp-sap に 9（`hana-ha-scaleup-pacemaker` 4,352・`hana-ha-terraform` 3,632・`hana-ha-scaleout-pacemaker` 3,366・`agent-for-sap-backup` 3,363・`agent-for-sap-monitoring` 3,107・`hana-scaleout-standby` 2,994・`hana-planning` 2,935・`sap-overview` 2,758・`other-databases-deployment` 2,634）、gcp-sap-apps に 4（`abap-sdk-authentication` 3,102・`abap-sdk-reference-architectures` 3,063・`abap-sdk-vertex-ai-models` 2,855・`secops-for-sap` 2,725）。gcp-sap は 22 カテゴリの上限でこれ以上分けられない。執筆時に H2 単位で 150〜250 行のページに分ける。"
s, n = re.subn(r"(?m)^10\. 統合後見込みでも.*$", new, s); assert n == 1
open(p, "w").write(s); print("ok")
