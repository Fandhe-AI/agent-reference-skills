def ed(p, pairs):
    t = open(p, encoding='utf-8').read()
    for old, new, n in pairs:
        c = t.count(old); assert c == n, (p, old[:70], c)
        t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
def addnote(p, line):
    t = open(p, encoding='utf-8').read(); i = t.index('\n- Source: https://')
    open(p, 'w', encoding='utf-8').write(t[:i] + '\n' + line + t[i:])
p = 'access-control-iam/dataset-access-control.md'
ed(p, [('### `datasets.update` with `updateMode`\n\n```text\nPUT https://bigquery.googleapis.com/bigquery/v2/projects/YOUR_PROJECT/datasets/YOUR_DATASET?updateMode=METADATA&',
        '### `datasets.update` with `updateMode`\n\nAdapted (not in the official docs): `updateMode=METADATA` is written `updateMode=UPDATE_METADATA`, the enum value of the `updateMode` parameter.\n\n```text\nPUT https://bigquery.googleapis.com/bigquery/v2/projects/YOUR_PROJECT/datasets/YOUR_DATASET?updateMode=UPDATE_METADATA&', 1)])
addnote(p, '- Corrected from the official docs: the `datasets.update` example passes `updateMode=METADATA`; the `updateMode` values are `UPDATE_MODE_UNSPECIFIED`, `UPDATE_METADATA`, `UPDATE_ACL` and `UPDATE_FULL` (`METADATA` is a `datasetView` value of `datasets.get`).')
p = 'access-control-iam/authorized-views.md'
ed(p, [('it is quoted as `"*"`. `caller_r` and `project_r` are the source\'s placeholders.',
        'it is quoted as `"*"`. `identityType: caller_r` is written as an `identities` list with the placeholder `CALLER_R`, and `sources[].resource` is a single string, not a list. `project_r` is the source\'s placeholder.', 1),
       ('Adapted (not in the official docs): `method: *` is not valid YAML (`*` starts an alias); it is quoted as `"*"`.\n\n```yaml\n- egressTo:',
        'Adapted (not in the official docs): `method: *` is not valid YAML (`*` starts an alias); it is quoted as `"*"`. `identityType: caller_r` is written as an `identities` list with the placeholder `CALLER_R`, and `sources[].resource` is a single string, not a list.\n\n```yaml\n- egressTo:', 1),
       ('    identityType: caller_r\n    sources:\n    - resource:\n      - projects/project_r\n',
        '    identities:\n    - CALLER_R\n    sources:\n    - resource: projects/project_r\n', 2)])
addnote(p, '- Corrected from the official docs: the rules write `identityType: caller_r` and `sources: - resource: [projects/project_r]`; `identityType` takes only `ANY_IDENTITY`, `ANY_USER_ACCOUNT` or `ANY_SERVICE_ACCOUNT`, specific callers go in `identities` (for example `user:alice@example.com` or `serviceAccount:SA_EMAIL`), and `IngressSource.resource` / `EgressSource.resource` are strings (`projects/PROJECT_NUMBER`).')
p = 'dataform/create-tables.md'
A = 'Adapted (not in the official docs): '
ed(p, [('### Reference dependencies with `ref`\n\n```sql', '### Reference dependencies with `ref`\n\n' + A + 'the non-aggregated `order_status` column is added to `GROUP BY` (`GROUP BY 1, 2, 3`).\n\n```sql', 1),
       ('FROM ${ref("store_clean")}\n\nGROUP BY 1, 2\n', 'FROM ${ref("store_clean")}\n\nGROUP BY 1, 2, 3\n', 1),
       ('### Incremental tables\n\n```sql\nconfig { type: "incremental" }\n\nSELECT timestamp, message FROM',
        '### Incremental tables\n\n' + A + '`date` is added to the `SELECT` list, because the incremental branch reads `MAX(date)` from the output table.\n\n```sql\nconfig { type: "incremental" }\n\nSELECT timestamp, message, date FROM', 1),
       ('Daily snapshot:\n\n```sql', 'Daily snapshot:\n\n' + A + 'the incremental filter compares `CURRENT_DATE()` instead of the `snapshot_date` alias, which a `WHERE` clause cannot reference.\n\n```sql', 1),
       ('`WHERE snapshot_date > (SELECT MAX(snapshot_date) FROM ${self()})`', '`WHERE CURRENT_DATE() > (SELECT MAX(snapshot_date) FROM ${self()})`', 1),
       ('Merge on a unique key:\n\n```sql', 'Merge on a unique key:\n\n' + A + '`transaction_id`, the `uniqueKey`, is added to the `SELECT` list.\n\n```sql', 1),
       ('Target pruning with `updatePartitionFilter` and source pruning with `WHERE`:\n\n```sql', 'Target pruning with `updatePartitionFilter` and source pruning with `WHERE`:\n\n' + A + '`transaction_id`, the `uniqueKey`, is added to the `SELECT` list.\n\n```sql', 1),
       ('SELECT timestamp, action FROM weblogs.user_actions', 'SELECT transaction_id, timestamp, action FROM weblogs.user_actions', 2)])
addnote(p, '- Corrected from the official docs: the `ref` example groups by `1, 2` although `order_status` is not aggregated (`GROUP BY 1, 2, 3`); the first incremental example filters on `MAX(date)` of the output table but does not select `date`; the daily snapshot filters on the `SELECT` alias `snapshot_date` in `WHERE` (written with `CURRENT_DATE()`); the two `uniqueKey: ["transaction_id"]` examples do not select `transaction_id`.')
p = 'encryption-vpc-sc-audit-monitoring/customer-managed-encryption.md'
ed(p, [('Over the REST API, set `EncryptionConfiguration.kmsKeyName` in `datasets.insert` or `datasets.patch`; to remove the key, set it to null in `datasets.patch`.',
        'Over the REST API, set `defaultEncryptionConfiguration.kmsKeyName` (an `EncryptionConfiguration`) of the `Dataset` resource in `datasets.insert` or `datasets.patch`; to remove the key, set `defaultEncryptionConfiguration.kmsKeyName` to null in `datasets.patch`.', 1)])
addnote(p, '- Corrected from the official docs: the source says to set `EncryptionConfiguration.kmsKeyName` when calling `datasets.insert` / `datasets.patch`; the `Dataset` field that holds it is `defaultEncryptionConfiguration`.')
print('ok')
