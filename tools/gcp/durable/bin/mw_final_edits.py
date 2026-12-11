"""gcp-messaging-workflows 最終 PR の手書き修正（予定表記・planned 表記）。R をカレントにして 1 回だけ実行する。"""
import os

H = '_/tools/gcp/hand'
EDITS = []
# 1) 姉妹スキルの「gcp-messaging-workflows（予定）」を外す（公開版と hand の両方）
for s in ('gcp-security', 'gcp-security-compliance', 'gcp-observability'):
    for root in ('skills', H):
        EDITS.append((f'{root}/{s}/SKILL.md', '`gcp-messaging-workflows`（予定）', '`gcp-messaging-workflows`', 1))
EDITS.append(('skills/gcp-run/SKILL.md', '（`gcp-security`・`gcp-observability` は収録済み、他は予定）',
              '（`gcp-messaging-workflows`・`gcp-security`・`gcp-observability` は収録済み、`gcp-devops` は予定）', 1))
EDITS.append((f'{H}/gcp-run/SKILL.md', '（いずれも予定）', '（`gcp-devops` は予定、他は収録済み）', 1))
# 2) messaging 自身の gcp-integration（予定）と planned 表記（gcp-integration は #1104 で収録済み）
M = f'{H}/gcp-messaging-workflows'
EDITS.append((f'{M}/SKILL.md', '- `gcp-integration`（予定）—', '- `gcp-integration` —', 1))
EDITS.append((f'{M}/SKILL.md', '（`gcp-integration`（予定））', '（`gcp-integration`）', 1))
for f in ('workflows-connectors-callbacks-triggers/connectors.md', 'workflows-syntax/calls.md',
          'kafka-connect-schema-registry/create-pubsub-sink-connector.md',
          'kafka-connect-schema-registry/create-connect-cluster.md',
          'kafka-connect-schema-registry/kafka-connect-overview.md'):
    EDITS.append((f'{M}/references/{f}', '(planned `gcp-integration`)', '(`gcp-integration`)', 1))

for path, old, new, n in EDITS:
    t = open(path, encoding='utf-8').read()
    c = t.count(old)
    assert c == n, (path, old, c)
    open(path, 'w', encoding='utf-8').write(t.replace(old, new))
    print('edited', path)
