import sys
def ed(p, pairs):
    t = open(p, encoding='utf-8').read()
    for old, new, n in pairs:
        c = t.count(old)
        assert c == n, (p, old[:60], c)
        t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
def note(p, line):
    t = open(p, encoding='utf-8').read(); i = t.index('\n- Source: https://')
    return (t[i:i+1] and None, line)
def addnote(p, line):
    t = open(p, encoding='utf-8').read(); i = t.index('\n- Source: https://')
    t = t[:i] + '\n' + line + t[i:]
    open(p, 'w', encoding='utf-8').write(t)
S = 'scripting-sessions-transactions-routines/'
ed(S + 'sessions-intro.md', [('`bigquery.Jobuser`', '`bigquery.jobUser`', 5),
    ('- The role names are written as in the source (`bigquery.user`, `bigquery.jobUser`, `bigquery.admin`).',
     '- Corrected from the official docs: the source writes the Job User role as `bigquery.Jobuser`; the role ID is `roles/bigquery.jobUser` (the other role names are written as in the source, without the `roles/` prefix).', 1)])
ed(S + 'sessions.md', [
    ('Terminate a session by ID (you don\'t need to be in the session):\n\n```sql\nCALL BQ.ABORT_SESSION(SESSION_ID);',
     'Terminate a session by ID (you don\'t need to be in the session):\n\nAdapted (not in the official docs): the session ID is a string, so the placeholder is quoted.\n\n```sql\nCALL BQ.ABORT_SESSION(\'SESSION_ID\');', 1),
    ('### View the history of a session\n\n```sql',
     '### View the history of a session\n\nAdapted (not in the official docs): `SESSIONS_BY_USER` has a `session_id` column and no `session_info` column, so the filter uses `session_id`.\n\n```sql', 1),
    ("  `region-REGION_NAME`.INFORMATION_SCHEMA.SESSIONS_BY_USER\nWHERE\n  session_info.session_id = 'SESSION_ID';",
     "  `region-REGION_NAME`.INFORMATION_SCHEMA.SESSIONS_BY_USER\nWHERE\n  session_id = 'SESSION_ID';", 1)])
addnote(S + 'sessions.md', "- Corrected from the official docs: the session-history query filters `SESSIONS_BY_USER` on `session_info.session_id`, but that view has a flat `session_id` column (`session_info` is a column of the `JOBS_BY_*` views); and `BQ.ABORT_SESSION(SESSION_ID)` is written with the session ID as a quoted string.")
A = 'sharing-analytics-hub/'
ed(A + 'analytics-hub-view-subscribe-listings.md', [
    ('`destinationDataset.replica_locations`', '`destinationDataset.replicaLocations`', 1),
    ('The response body is a Subscription object.', 'The response body is a `SubscribeListingResponse` whose `subscription` field holds the created `Subscription`.', 1),
    ('`log_linked_dataset_query_user_email: true`', '`logLinkedDatasetQueryUserEmail: true`', 1),
    ('`stored_procedure_config: true`', '`storedProcedureConfig.enabled: true`', 1)])
addnote(A + 'analytics-hub-view-subscribe-listings.md', '- Corrected from the official docs: the source writes `replica_locations`, `log_linked_dataset_query_user_email` and `stored_procedure_config: true`; the REST JSON names are `replicaLocations`, `logLinkedDatasetQueryUserEmail` and `storedProcedureConfig` (an object whose `enabled` field is the boolean), and `listings.subscribe` returns `SubscribeListingResponse` (field `subscription`) rather than a bare Subscription.')
for f in ('analytics-hub-manage-exchanges.md', 'analytics-hub-manage-listings.md'):
    ed(A + f, [('`log_linked_dataset_query_user_email: true`', '`logLinkedDatasetQueryUserEmail: true`', 1)])
    addnote(A + f, '- Corrected from the official docs: the source writes the response field as `log_linked_dataset_query_user_email`; the REST JSON name is `logLinkedDatasetQueryUserEmail`.')
ed('access-control-iam/authorized-datasets.md', [
    ('Add this entry to the `access` array in the file:\n\n```json\n{\n  "dataset": {\n    "dataset": {\n      "project_id": "PROJECT",\n      "dataset_id": "AUTHORIZED_DATASET"\n    },\n    "target_types": "VIEWS"\n  }\n}',
     'Add this entry to the `access` array in the file:\n\nAdapted (not in the official docs): the field names are the dataset resource\'s JSON names (`projectId`, `datasetId`, `targetTypes`, as `bq show --format=prettyjson` prints them) and `targetTypes` is an array.\n\n```json\n{\n  "dataset": {\n    "dataset": {\n      "projectId": "PROJECT",\n      "datasetId": "AUTHORIZED_DATASET"\n    },\n    "targetTypes": ["VIEWS"]\n  }\n}', 1)])
addnote('access-control-iam/authorized-datasets.md', '- Corrected from the official docs: the source writes the access entry as `"project_id"`, `"dataset_id"` and `"target_types": "VIEWS"`; in the `Dataset` resource `DatasetAccessEntry.targetTypes` is `array<string>` (`VIEWS`, `ROUTINES`) and the reference fields are `projectId` / `datasetId`.')
ed('dataform/sql-workflows.md', [('### Run only a tagged group of actions\n', '### Execution tags and default execution settings\n', 1)])
addnote('dataform/sql-workflows.md', '- The source shows no code for execution tags; the only block on this page is the `workflow_settings.yaml` that holds the default execution settings.')
ed('storage-write-read-api-cdc/storage.md', [('| Role | `bigquery.readSessionUser` (Read Session User) on the project |', '| Role | `roles/bigquery.readSessionUser` (Read Session User) on the project |', 1)])
addnote('storage-write-read-api-cdc/storage.md', '- Corrected from the official docs: the source writes the role as `bigquery.readSessionUser`; the IAM role ID is `roles/bigquery.readSessionUser`.')
W = 'workload-cost-management/'
ed(W + 'editions-intro.md', [('### Create a reservation with an edition\n', '### Create a reservation\n', 1),
    ('(the page shows no code). The `edition` option accepts `STANDARD`, `ENTERPRISE`, and `ENTERPRISE_PLUS`.',
     '(the page shows no code). The example sets only `slot_capacity`; the reservation\'s edition is set with the `edition` option, which accepts `STANDARD`, `ENTERPRISE`, and `ENTERPRISE_PLUS`.', 1)])
addnote(W + 'reservations-workload-management.md', '- The official `CREATE CAPACITY` example omits `edition`, which is optional in the DDL and REST references; commitments are edition-specific, so set `edition` (for example `edition = \'ENTERPRISE\'`) in `OPTIONS` to bind the commitment to an edition.')
ed('export-continuous-queries/exporting-data.md', [('The bq CLI reference lists `--use_avro_logical_types` under `bq load`, `bq mk` and `bq mkdef` but not under `bq extract`, so verify the extract flag before use.',
    '`bq extract` accepts `--[no]use_avro_logical_types` (`bq help extract`, bq bundled with gcloud 593.0.0), although the bq CLI reference page lists the flag only under `bq load`, `bq mk` and `bq mkdef`.', 1)])
E = 'encryption-vpc-sc-audit-monitoring/'
ed(E + 'customer-managed-encryption.md', [
    ("    = 'projects/KMS_PROJECT_ID/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/KEY');\n```\n\n### Dataset default key",
     "    = 'projects/KMS_PROJECT_ID/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/KEY');\n```\n\n```bash\nbq update \\\n--destination_kms_key projects/KMS_PROJECT_ID/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/KEY \\\n-t DATASET_ID.TABLE_ID\n```\n\n### Dataset default key", 1),
    ('- Omitted: the source shows `bq update --destination_kms_key KEY -t DATASET_ID.TABLE_ID` (also for a model) to change a table or model key; the `bq update` entry of the bq CLI reference lists no `--destination_kms_key` flag, so it is not reproduced. Use `ALTER TABLE ... SET OPTIONS (kms_key_name = ...)` or `bq cp`.',
     '- `bq update --destination_kms_key` is in `bq help update` (bq bundled with gcloud 593.0.0: "Cloud KMS key for encryption of the destination table data"), although the `bq update` entry of the bq CLI reference page does not list it. The source also shows the same flag with `-m` for a model.', 1)])
ed(E + 'vpc-sc.md', [('### Update an existing perimeter\n\n```bash\ngcloud access-context-manager perimeters update BIGQUERY_PERIMETER --set-ingress-policies=ingress.yaml',
    '### Update an existing perimeter\n\nAdapted (not in the official docs): `--policy=POLICY_NAME` is added, as in the other `perimeters update` commands of the source.\n\n```bash\ngcloud access-context-manager perimeters update BIGQUERY_PERIMETER --policy=POLICY_NAME --set-ingress-policies=ingress.yaml', 1)])
addnote(E + 'vpc-sc.md', '- Adapted from the official docs: the ingress `perimeters update` example omits `--policy`; the command takes `PERIMETER : --policy=POLICY` and needs `--policy` unless the `access_context_manager/policy` property is set, so `--policy=POLICY_NAME` is added as in the source\'s egress examples.')
ed('partitioning-clustering/querying-partitioned-tables.md', [("Predicates that do not prune (unsupported functions on the partitioning column):\n\n```sql\nWHERE FORMAT_DATE('%Y-%m-%d %H', ts) = '2025-03-28 20';",
    "Predicates that do not prune (unsupported functions on the partitioning column):\n\nAdapted (not in the official docs): `ts` is a `TIMESTAMP` column, so `FORMAT_DATE` (which takes a `DATE`) is replaced with `FORMAT_TIMESTAMP`.\n\n```sql\nWHERE FORMAT_TIMESTAMP('%Y-%m-%d %H', ts) = '2025-03-28 20';", 1)])
t = open('partitioning-clustering/querying-partitioned-tables.md', encoding='utf-8').read()
i = t.index('\n## Notes\n\n') + len('\n## Notes\n\n')
t = t[:i] + "- Corrected from the official docs: the non-pruning example calls `FORMAT_DATE('%Y-%m-%d %H', ts)` on the `TIMESTAMP` column `ts`; `FORMAT_DATE` takes a `DATE`, so it is written with `FORMAT_TIMESTAMP` (which still does not prune with the `%H` format).\n" + t[i:]
open('partitioning-clustering/querying-partitioned-tables.md', 'w', encoding='utf-8').write(t)
addnote('migration-sql-translation/schema-data-overview.md', '- The source says partitioning works on a `TIMESTAMP` or `DATE` column; the DDL reference also partitions on a `DATETIME` column (`DATETIME_TRUNC`) and on `INT64` ranges (`RANGE_BUCKET`).')
addnote('row-column-security-masking/column-data-masking-intro.md', '- The source recommends granting Masked Reader at the data policy level and also says the role can be granted only on Resource Manager resources (projects, folders, organizations); both statements are kept as written. The IAM role definition (`roles/bigquerydatapolicy.maskedReader`) states the latter.')
print('done')
