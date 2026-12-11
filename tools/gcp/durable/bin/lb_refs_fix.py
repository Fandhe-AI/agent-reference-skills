# 収録済み gcp-* の「gcp-networking（予定）」を、収録済みの gcp-networking と gcp-load-balancing の担当に直す
import os, re, sys
root = sys.argv[1]
C = 'gcp-compute/references/'
SPEC = {
 C+'compute-instance-groups/regional-migs.md': [('Load balancing, VPC and firewall concepts are in the planned `gcp-networking`; Cloud Load Balancing itself is not covered here', 'VPC and firewall concepts are in `gcp-networking` and load balancing concepts in `gcp-load-balancing`; Cloud Load Balancing itself is not covered here')],
 C+'compute-instance-groups/creating-groups-of-managed-instances.md': [('the networks themselves are in the planned `gcp-networking`', 'the networks themselves are in `gcp-networking` and the load balancers in `gcp-load-balancing`')],
 C+'compute-instances/instance-creation-overview.md': [('VPC networks, firewall policies and Cloud Load Balancing themselves belong to the planned `gcp-networking`', 'VPC networks and firewall policies themselves belong to `gcp-networking`, and Cloud Load Balancing to `gcp-load-balancing`')],
 C+'compute-instance-groups/about-repair.md': [('Health check firewall rules and load balancing are in the planned `gcp-networking`', 'Health check firewall rules are in `gcp-networking` and load balancing in `gcp-load-balancing`')],
 C+'compute-instance-groups/instance-groups.md': [('VPC networks, firewall policies and Cloud Load Balancing themselves are in the planned `gcp-networking`', 'VPC networks and firewall policies themselves are in `gcp-networking`, and Cloud Load Balancing in `gcp-load-balancing`')],
 C+'compute-instance-groups/working-with-managed-instances.md': [('covered by the planned `gcp-networking`', 'covered by `gcp-load-balancing`')],
 C+'compute-overview/global-regional-zonal-resources.md': [('VPC networks, firewall policies and load balancing themselves are in the planned `gcp-networking`', 'VPC networks and firewall policies themselves are in `gcp-networking`, and load balancing in `gcp-load-balancing`')],
 C+'bare-metal-solution/bms-setup.md': [('VPC networks, firewall policies, Cloud Router, Cloud NAT and Cloud Load Balancing themselves are in the planned `gcp-networking`', 'VPC networks, firewall policies, Cloud Router and Cloud NAT themselves are in `gcp-networking`, and Cloud Load Balancing in `gcp-load-balancing`')],
 C+'bare-metal-solution/bms-planning.md': [('VPC networks, firewall policies and Cloud Load Balancing themselves are in the planned `gcp-networking`', 'VPC networks and firewall policies themselves are in `gcp-networking`, and Cloud Load Balancing in `gcp-load-balancing`')],
 C+'batch/networking-overview.md': [('VPC networks, firewall policies and Cloud Load Balancing themselves are in the planned `gcp-networking`', 'VPC networks and firewall policies themselves are in `gcp-networking`, and Cloud Load Balancing in `gcp-load-balancing`')],
 C+'cluster-director/networking.md': [('VPC networks, firewall policies and Cloud Load Balancing themselves are in the planned `gcp-networking`', 'VPC networks and firewall policies themselves are in `gcp-networking`, and Cloud Load Balancing in `gcp-load-balancing`')],
 C+'compute-autoscaling/scaling-load-balancing.md': [('load balancers and backend services themselves are in the planned `gcp-networking`', 'load balancers and backend services themselves are in `gcp-load-balancing`')],
 'gcp-compute/SKILL.md': [
  ('概念・手順のガイドは本スキルに無い（`gcp-networking` / `gcp-security`（予定）の担当）。', '概念・手順のガイドは本スキルに無い（`gcp-networking`・`gcp-load-balancing`・`gcp-security`（予定）の担当）。'),
  ('- `gcp-networking`（予定）— VPC・ファイアウォール・Cloud Load Balancing・Cloud DNS・Cloud NAT・VPN / Interconnect の概念と手順。これらのコマンド・メソッド・ロールは本スキルの機械生成ページ（`compute` グループ）にある', '- `gcp-networking` — VPC・ファイアウォール・Cloud DNS・Cloud NAT・VPN / Interconnect の概念と手順。これらのコマンド・メソッド・ロールは本スキルの機械生成ページ（`compute` グループ）にある\n- `gcp-load-balancing` — Cloud Load Balancing（バックエンドサービス・転送ルール・URL マップ・ヘルスチェック・SSL 証明書）・Cloud CDN の概念と手順。これらのコマンド・メソッド・ロールは本スキルの機械生成ページ（`compute` グループ）にある'),
  ('ロードバランシング・Cloud Armor の概念と手順（`gcp-networking` / `gcp-security`（予定）。', 'ロードバランシング・Cloud Armor の概念と手順（`gcp-networking` / `gcp-load-balancing` / `gcp-security`（予定）。')],
 'gcp-gke/SKILL.md': [
  ('- `gcp-networking`（予定）— VPC・Cloud Load Balancing・Cloud DNS・Cloud NAT・Traffic Director のサービスルーティング（GKE 以外のターゲット）。', '- `gcp-networking` — VPC・Cloud DNS・Cloud NAT・Traffic Director のサービスルーティング（GKE 以外のターゲット）。\n- `gcp-load-balancing` — Cloud Load Balancing を直接構成する場合のロードバランサー・NEG・URL マップ。'),
  ('`trafficdirector` は `gcp-networking`（予定）の担当。', '`trafficdirector` は `gcp-networking` の担当。')],
 'gcp-gke/references/service-mesh/service-routing-overview.md': [('Cloud Load Balancing configured directly (planned `gcp-networking`)', 'Cloud Load Balancing configured directly (`gcp-load-balancing`)')],
 'gcp-run/SKILL.md': [('- `gcp-messaging-workflows` / `gcp-networking` / `gcp-security` / `gcp-observability` / `gcp-devops` — Pub/Sub・Eventarc・Workflows、VPC・Load Balancing・Serverless VPC Access、Secret Manager・IAP・Binary Authorization、Logging・Monitoring、Cloud Build・Artifact Registry の本体（いずれも予定）。',
   '- `gcp-networking` / `gcp-load-balancing` — VPC・Serverless VPC Access の本体、Load Balancing（serverless NEG を含む）の本体\n- `gcp-messaging-workflows` / `gcp-security` / `gcp-observability` / `gcp-devops` — Pub/Sub・Eventarc・Workflows、Secret Manager・IAP・Binary Authorization、Logging・Monitoring、Cloud Build・Artifact Registry の本体（いずれも予定）。')],
}
GEN = [  # 残りは担当を変えず「予定」だけを外す
 (r'not Cloud Load Balancing configured directly \(planned `gcp-networking`\)', 'not Cloud Load Balancing configured directly (`gcp-load-balancing`)'),
 (r'not Cloud Load Balancing configured directly \(`gcp-networking`, planned\)', 'not Cloud Load Balancing configured directly (`gcp-load-balancing`)'),
 (r'in the planned `gcp-networking` / `gcp-security`', 'in `gcp-networking` / the planned `gcp-security`'),
 (r'the planned `gcp-networking`', '`gcp-networking`'),
 (r'\(planned `gcp-networking`\)', '(`gcp-networking`)'),
]
n = 0
for d in ('gcp-compute', 'gcp-gke', 'gcp-run'):
    for dp, _, fs in os.walk(os.path.join(root, d)):
        for f in fs:
            if not f.endswith('.md'): continue
            p = os.path.join(dp, f); rel = os.path.relpath(p, root); t = o = open(p).read()
            for a, b in SPEC.get(rel, []):
                assert t.count(a) == 1, (rel, a); t = t.replace(a, b)
            for a, b in GEN: t = re.sub(a, b, t)
            if t != o: open(p, 'w').write(t); n += 1
print('changed', n)
