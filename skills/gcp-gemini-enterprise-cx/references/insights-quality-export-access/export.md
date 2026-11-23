---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/export
---

# Export Conversation Data to BigQuery

Customer Experience Insights (CX Insights) exports conversation and analysis data to BigQuery for raw queries. The export writes a schema similar to the speech analysis framework and runs as a long-running `Operation` that you can poll.

## Signature / Usage

### Create a target dataset and table

A target table is required. You don't need to specify a schema because the export writes one; if you do specify a schema, you must explicitly define the version. The `EXPORT_VERSION_LATEST_AVAILABLE` value doesn't reliably provide the most recent version and might remove columns from your table. Sending a query with a schema but no version provides an early version by default.

Adapted (not in the official docs): `--location` is a global flag, so it comes before `mk`. `DESTINATION_PROJECT_ID` is the BigQuery project that receives the export. The source's `bq mk --table` step moves into the first-export command below, the only place this page creates a table.

```bash
bq --location=LOCATION mk --dataset DESTINATION_PROJECT_ID:DATASET
```

BigQuery has restrictions on the location of its data source, and the restrictions that apply to Cloud Storage buckets also apply to CX Insights. For example, if your BigQuery dataset is in the `EU` multi-region, you can only export CX Insights data from one of the `europe-*` locations.

Not in the official docs: both the REST and the Python export write conversation data, and the v19 export includes `transcript`, "The complete text transcript of the conversation." (see bigquery-v19-schema.md). BigQuery permissions decide who can read it, so before choosing the destination for either example, check its readers, including inherited IAM, and use a dataset that only people allowed to see conversation data can read.

### Optional request settings

- Filter: export supports all filter combinations of conversation queries. Example (conversations with 10 or more turns handled by `agent_id` "007" between January 1st 2021 and January 2nd 2021 PST), to put in the request body's `"filter"` (`FILTER_QUERY` below): `create_time>"2021-01-01T00:00:00-08:00" create_time<"2021-01-02T00:00:00-08:00" agent_id="007" turn_count>="10"`
- CMEK-protected table: grant your CX Insights service account the Cloud Key Management Service CryptoKey Encrypter/Decrypter role (`roles/cloudkms.cryptoKeyEncrypterDecrypter`), then set `KMS_KEY` in the first-export command, or add the fully-qualified KMS key name to the request body below, as `"kmsKey": "projects/PROJECT/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/KEY_NAME/cryptoKeyVersions/VERSION"` (the `kmsKey` format of the `contactcenterinsights.v1` Discovery document, with `VERSION` the key version number; the source's form differs, see Notes). Not in the official docs: the destination project's BigQuery service account also uses the key for a CMEK-protected table. Before you export, find it with `bq --project_id=DESTINATION_PROJECT_ID show --encryption_service_account` (`DESTINATION_PROJECT_ID` is the destination project; the ID has the form `bq-PROJECT_NUMBER@bigquery-encryption.iam.gserviceaccount.com`) and confirm that it already has `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key (see the customer-managed encryption page of the gcp-bigquery skill).
- Write disposition: `WRITE_TRUNCATE` (default; if the table exists BigQuery overwrites the table data and uses the schema from the query result) or `WRITE_APPEND` (appends). The REST and Python examples below set `WRITE_APPEND`. Not in the official docs: the source says "the export process writes" a schema, but does not say whether `WRITE_APPEND` does so in an empty table, so the first-export command sets no write disposition (`WRITE_TRUNCATE`, which "uses the schema from the query result"). Keep every other writer off the new table until it completes: a successful `bq mk` shows only that the table was new at that moment, and `writeDisposition` has no write-if-empty value (Discovery lists only `WRITE_TRUNCATE` and `WRITE_APPEND`).

### First export to a new table

Adapted (not in the official docs): this uses the default `WRITE_TRUNCATE`, and `bq mk` only checks the table at creation time, so the destination must be a new table in a dataset dedicated to this export, where only the identity running it and the CX Insights service account can write until the operation completes; the command does not enforce this (see Write disposition). The destination is set once. Nothing is sent unless the variables are valid (`SRC_PROJECT` owns the CX Insights data; `FILTER` is the Filter example above) and `bq mk --table --force=false` succeeds on that destination; `--force=false` keeps a `.bigqueryrc` `force` setting from making an existing table succeed. A set `KMS_KEY` must end in `/cryptoKeyVersions/VERSION` with a numeric `VERSION` such as `1` (the Discovery `kmsKey` format), or the command stops before `bq mk`. `bq mk` then gets `--destination_kms_key` without that suffix (BigQuery: "You cannot specify a key resource ID that includes the `/cryptoKeyVersions/` token."), `kmsKey` gets the full value, and nothing is sent unless `bq show` reports the versionless key in `encryptionConfiguration.kmsKeyName`; with it empty, neither step runs. The body is then built from the same variables with no `writeDisposition`, and the token and status handling match the REST export below. After `bq mk` succeeds the table exists, so a rerun stops there: after a failure use a new table name, and after `may have been accepted` check the operation first.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
SRC_PROJECT=SOURCE_PROJECT_ID; BQ_PROJECT=DESTINATION_PROJECT_ID; BQ_DATASET=DATASET; BQ_TABLE=TABLE_V19; KMS_KEY=
FILTER='create_time>"2021-01-01T00:00:00-08:00" create_time<"2021-01-02T00:00:00-08:00" agent_id="007" turn_count>="10"'
jq -en --arg s "$SRC_PROJECT" --arg p "$BQ_PROJECT" --arg d "$BQ_DATASET" --arg t "$BQ_TABLE" --arg f "$FILTER" 'all($s, $p; test("\\A[a-z][a-z0-9-]{4,28}[a-z0-9]\\z")) and ($d | test("\\A[A-Za-z0-9_]{1,1024}\\z")) and ($t | test("\\A[A-Za-z0-9_-]{1,1024}\\z")) and ($f | test("\\S"))' >/dev/null || { echo "invalid project, dataset, table or filter; nothing sent" >&2; exit 1; }
[ -z "$KMS_KEY" ] || jq -en --arg k "$KMS_KEY" '$k | test("\\Aprojects/[^/\\s]+/locations/[^/\\s]+/keyRings/[^/\\s]+/cryptoKeys/[^/\\s]+[/]cryptoKeyVersions[/][1-9][0-9]*\\z")' >/dev/null || { echo "invalid KMS_KEY; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
bq mk --table --force=false ${KMS_KEY:+"--destination_kms_key=${KMS_KEY%%/cryptoKeyVersions/*}"} "$BQ_PROJECT:$BQ_DATASET.$BQ_TABLE" || { echo "bq mk failed; nothing sent" >&2; exit 1; }
[ -z "$KMS_KEY" ] || { T=$(bq --format=json show "$BQ_PROJECT:$BQ_DATASET.$BQ_TABLE") && printf '%s' "$T" | jq -es --arg k "${KMS_KEY%%/cryptoKeyVersions/*}" 'length == 1 and (.[0].encryptionConfiguration.kmsKeyName | strings | sub("[/]cryptoKeyVersions[/][^/]+\\z"; "") == $k)' >/dev/null; } || { echo "table key unreadable or differs from KMS_KEY; nothing sent" >&2; exit 1; }
BODY=$(jq -cn --arg p "$BQ_PROJECT" --arg d "$BQ_DATASET" --arg t "$BQ_TABLE" --arg f "$FILTER" --arg k "$KMS_KEY" '{bigQueryDestination: {projectId: $p, dataset: $d, table: $t}, filter: $f, exportSchemaVersion: "EXPORT_V19"} + (if $k == "" then {} else {kmsKey: $k} end)') || { echo "no request body; nothing sent" >&2; exit 1; }
R=$(printf '%s' "$BODY" | curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     --data-binary @- \
     "https://contactcenterinsights.googleapis.com/v1/projects/${SRC_PROJECT}/locations/us-central1/insightsdata:export") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

### Export (REST)

The source warns: "CX Insights export will truncate any data in the provided table before writing." The default write disposition is `WRITE_TRUNCATE`, so the examples below set `WRITE_APPEND`; the official docs do not say whether running the same export again with `WRITE_APPEND` skips rows that are already in the table. Not in the official docs: after a `may have been accepted` message, check the destination table or the location's operations (Discovery: `operations.list`; the source: "You can poll the operation to check its status.") before retrying.

Requires the `contactcenterinsights.conversations.list` permission on the parent resource. The examples use the global instance (resource location `us-central1`); see the regionalization page for regional instances. Placeholders: `SOURCE_PROJECT_ID` (the project that owns the CX Insights data), `DESTINATION_PROJECT_ID` (the BigQuery project; the same ID as `SOURCE_PROJECT_ID` to export within one project), `DATASET`, `TABLE_V19`, `FILTER_QUERY` (the body uses the Filter example above, agent 007, 10 or more turns, between January 1 and 2, 2021 PST, escaped for JSON; adapted, see Notes). Request to `POST https://contactcenterinsights.googleapis.com/v1/projects/SOURCE_PROJECT_ID/locations/us-central1/insightsdata:export` with body:

Not in the official docs: this example only appends to an existing table; for a new table, use the first-export command above.

Adapted (not in the official docs): `projectId` is `DESTINATION_PROJECT_ID`; the table is `TABLE_V19`, for the v19 schema only (an existing table must match the exported schema version); the `filter` value is the Filter example above, escaped for JSON (each inner `"` as `\"`), in place of `FILTER_QUERY` (replace it with your own filter, escaping each inner `"` as `\"`); `"writeDisposition": "WRITE_APPEND"` (a `writeDisposition` enum value of `ExportInsightsDataRequest` in the `contactcenterinsights.v1` Discovery document) is added, so an existing table is appended to instead of truncated, and `"exportSchemaVersion": "EXPORT_V19"` ("Export schema version 19.") selects the v19 schema that the summary query on summarization.md in insights-ingest-analysis assumes; without it the export uses an earlier version (the source: "Sending a query with a schema but no version provides an early version by default.").

```json
{
  "bigQueryDestination": {
    "projectId": "DESTINATION_PROJECT_ID",
    "dataset": "DATASET",
    "table": "TABLE_V19"
  },
  "filter": "create_time>\"2021-01-01T00:00:00-08:00\" create_time<\"2021-01-02T00:00:00-08:00\" agent_id=\"007\" turn_count>=\"10\"",
  "writeDisposition": "WRITE_APPEND",
  "exportSchemaVersion": "EXPORT_V19"
}
```

Save the body in `export-request.json` and run:

Adapted (not in the official docs): the path uses `SOURCE_PROJECT_ID`. The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6 or 7 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The command reads `export-request.json` instead of the source's `request.json`, once, and sends nothing unless it is one JSON object with no snake_case top-level key (so a `write_disposition` alias cannot carry a second value), `filter` is a string with a non-whitespace character, `exportSchemaVersion` is exactly `EXPORT_V19` (default `EXPORT_V3`) and `writeDisposition` is exactly `WRITE_APPEND`, because a missing value means `WRITE_TRUNCATE`; curl gets that checked body on stdin.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
BODY=$(jq -ces 'if length == 1 and (.[0] | type) == "object" and (.[0] | keys | any(.[]; test("_")) | not) and (.[0].filter | type == "string" and test("\\S")) and .[0].writeDisposition == "WRITE_APPEND" and .[0].exportSchemaVersion == "EXPORT_V19" then .[0] else empty end' export-request.json 2>/dev/null) || { echo "export-request.json must be one JSON object with camelCase keys, a non-blank filter, writeDisposition WRITE_APPEND and EXPORT_V19; not sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(printf '%s' "$BODY" | curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     --data-binary @- \
     "https://contactcenterinsights.googleapis.com/v1/projects/SOURCE_PROJECT_ID/locations/us-central1/insightsdata:export") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

Adapted (not in the official docs): the response shows `SOURCE_PROJECT_ID`, the project in the request path:

```json
{
  "name": "projects/SOURCE_PROJECT_ID/locations/us-central1/operations/OPERATION_ID"
}
```

Not in the official docs: this response only means the export was started. Before you query BigQuery, poll the operation with `GET https://contactcenterinsights.googleapis.com/v1/OPERATION_NAME` (the `name` above, on the same host; an operations get request as on cmek.md) until it shows `"done": true` with no `error`.

### Export (Python, default schema only)

This request exports the default schema (`EXPORT_V3`; Discovery: "Unspecified. Defaults to EXPORT_V3."), not v19; for the summary query on summarization.md in insights-ingest-analysis, use the REST export above. Pass a different table from the REST example (for example `TABLE_V3`); `project_id` is `SOURCE_PROJECT_ID` and `bigquery_project_id` is `DESTINATION_PROJECT_ID`. Not in the official docs: this example is for `us-central1` (global endpoint); for other regions, switch the host and location as in the Python client section of regionalization.md.

Not in the official docs: this client uses ADC. With `CLOUDSDK_CONFIG` set as it was for the setup login (before-you-begin.md in insights-ingest-analysis), run it as `GOOGLE_APPLICATION_CREDENTIALS="${CLOUDSDK_CONFIG:-$HOME/.config/gcloud}/application_default_credentials.json" python3 your_script.py`, so it uses the same file as the setup check; otherwise an existing `GOOGLE_APPLICATION_CREDENTIALS` wins and it can run as another principal. `your_script.py` must import or contain the function below and call it with real arguments.

Not in the official docs: this example only appends, so it requires an existing v3 table. For a new one, run the first-export command above with `BQ_TABLE` set to your v3 table and `EXPORT_V19` replaced by `EXPORT_V3`; its dedicated-dataset condition still applies.

Adapted (not in the official docs): the source's fixed `request.filter = 'agent_id="007"'` becomes the argument `filter_` (no default), so the caller chooses which conversations to export, and the function raises `ValueError` before the API call if `filter_` is empty or only whitespace; the `contactcenterinsights.v1` Discovery document describes `ExportInsightsDataRequest.filter` only as "A filter to reduce results to a specific subset. Useful for exporting conversations with specific properties.", and the official docs do not say what an empty filter exports. The check only refuses an empty or blank filter; the rows exported depend on the filter, so one that matches everything, such as a broad time range, exports all of those conversations. `request.write_disposition` is set to `ExportInsightsDataRequest.WriteDisposition.WRITE_APPEND` (`google-cloud-contact-center-insights` 1.29.0), so an existing table is appended to instead of truncated, and `export_operation.result()` waits `timeout=3600` seconds instead of the source's `600000` (about a week). The operation name (`export_operation.operation.name`) is printed before `result()` is called. Not in the official docs: if the wait times out, check the long-running operation later by that name with the operations get method (`GET v1/projects/{projectsId}/locations/{locationsId}/operations/{operationsId}` in the `contactcenterinsights.v1` Discovery document), and do not send the `WRITE_APPEND` export again until you have checked it, or the rows may be appended twice. `ExportInsightsDataRequest` in `google-cloud-contact-center-insights` 1.29.0 has no `export_schema_version` field, so this Python request cannot select `EXPORT_V19`; use the REST request above for a v19 export. The docstring's dataset example `my-dataset` becomes `my_dataset`.

```python
from google.cloud import contact_center_insights_v1


def export_to_bigquery(
    project_id: str,
    bigquery_project_id: str,
    bigquery_dataset_id: str,
    bigquery_table_id: str,
    filter_: str,
) -> None:
    """Exports data to BigQuery.

    Args:
        project_id:
            The project identifier that owns the data source to be exported.
            For example, 'my-project'.
        bigquery_project_id:
            The project identifier that owns the BigQuery sink to export data to.
            For example, 'my-project'.
        bigquery_dataset_id:
            The BigQuery dataset identifier. For example, 'my_dataset'.
        bigquery_table_id:
            The BigQuery table identifier. For example, 'my-table'.
        filter_:
            The filter for the conversations to export. For example,
            'agent_id="007"'. There is no default.

    Returns:
        None.
    """
    # Construct an export request.
    request = contact_center_insights_v1.ExportInsightsDataRequest()
    request.parent = (
        contact_center_insights_v1.ContactCenterInsightsClient.common_location_path(
            project_id, "us-central1"
        )
    )
    request.big_query_destination.project_id = bigquery_project_id
    request.big_query_destination.dataset = bigquery_dataset_id
    request.big_query_destination.table = bigquery_table_id
    if not filter_.strip():
        raise ValueError("filter_ must not be empty")
    request.filter = filter_
    request.write_disposition = (
        contact_center_insights_v1.ExportInsightsDataRequest.WriteDisposition.WRITE_APPEND
    )

    # Call the Insights client to export data to BigQuery.
    insights_client = contact_center_insights_v1.ContactCenterInsightsClient()
    export_operation = insights_client.export_insights_data(request=request)
    print(f"Export operation: {export_operation.operation.name}")
    export_operation.result(timeout=3600)
    print("Exported data to BigQuery")
```

### Export to another project

By default the export writes to the project that owns the CX Insights data. To export elsewhere, the source says to give the CX Insights service account (`service-PROJECT_NUMBER@gcp-sa-contactcenterinsights.iam.gserviceaccount.com`) BigQuery access to the recipient project, granting it `roles/bigquery.admin` on that project with `gcloud projects add-iam-policy-binding`, and to put the recipient project ID in the `project_id` field of `BigQueryDestination`. The source adds: "If you want to restrict access further, you can also grant the service account access to a specific BigQuery dataset." Not in the official docs: a project-level `roles/bigquery.admin` grant reaches every dataset and table in that project, and whether a grant limited to the destination dataset is enough for the export is not stated in the official docs (not settled; see Notes). This page gives no grant command: whoever runs the export decides what to grant, and where, under their own access policy.

### Query the exported data

Adapted (not in the official docs): the table is named in full as `DESTINATION_PROJECT_ID:DATASET.TABLE_V19`, the REST export's table (use `TABLE_V3` if you exported with the Python example), instead of the source's `gcloud config set project PROJECT` followed by `bq show DATASET.TABLE`, so the command does not change your active gcloud project; `--format=prettyjson` (the BigQuery access-control pages' form with `bq show PROJECT_ID:DATASET`) is a global flag, so it comes before `show`.

```bash
bq --format=prettyjson show DESTINATION_PROJECT_ID:DATASET.TABLE_V19
```

Adapted (not in the official docs): the query names the table as `` `DESTINATION_PROJECT_ID.DATASET.TABLE_V19` `` (or `TABLE_V3`, as above) in single quotes, so the shell does not treat the backticks as command substitution, instead of the source's `"SELECT conversationName FROM DATASET.TABLE"`, `--project_id=JOB_PROJECT` is added, and `DISTINCT` lists a conversation once when `WRITE_APPEND` has exported it more than once. `JOB_PROJECT` (in `--project_id=JOB_PROJECT`, the bq global flag "Default project to use for requests.") is the project that runs and is billed for the query job.

```bash
bq --project_id=JOB_PROJECT query --use_legacy_sql=false \
   'SELECT DISTINCT conversationName FROM `DESTINATION_PROJECT_ID.DATASET.TABLE_V19`'
```

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: the first-export command sets the destination once, runs `bq mk --table --force=false` on it (the flag overrides a `.bigqueryrc` `force` setting; checked offline against bq in gcloud 593.0.0) and sends the body built from the same variables only if that succeeds.
- Adapted from the official docs: with `KMS_KEY` set, the first export requires a key with a version number (Cloud KMS: "Each version is assigned a version number, starting at `1`."), creates the table with `--destination_kms_key` without the version, and checks it with `bq show`. The source only says to add "the fully-qualified name of the KMS key protecting the table to the export request"; neither it nor Discovery `kmsKey` (revision 20261109, retrieved 2026-11-23) says the request sets the table's key. The check ignores a returned version suffix: the BigQuery page does not show the returned form, and terraform-provider-google handles both forms (`flattenEncryptionConfiguration`, tag v8.12.0, https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/google/services/bigquery/resource_bigquery_table.go). The BigQuery quote was retrieved 2026-11-23.
- Not in the official docs: a way to start with `WRITE_APPEND`. The request has no schema field (Discovery). The source allows a schema on the table ("if you do specify a schema, you must explicitly define the version") but gives no procedure, and the v19 schema page (bigquery-v19-schema.md) only lists columns.
- Adapted from the official docs: `insightsdata.export` returns `GoogleLongrunningOperation` (Discovery), so the example reports success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6 or 7 reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted. The body file is `export-request.json`, not the source's `request.json`; the command sends it only if `filter` is a non-blank string and top-level `writeDisposition` and `exportSchemaVersion` (Discovery, `ExportInsightsDataRequest`) are exactly `WRITE_APPEND` and `EXPORT_V19`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/export (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Adapted from the official docs: the source's REST body and Python request set no write disposition, so an existing table is truncated (`WRITE_DISPOSITION_UNSPECIFIED`: "Write disposition is not specified. Defaults to WRITE_TRUNCATE.", `google-cloud-contact-center-insights` 1.29.0); both append examples set `WRITE_APPEND`. The source's prose shows the shell variables `KMS_KEY='projects/<project>/locations/<location>/keyRings/<key_ring>/cryptoKeys/<key_name>'` and `WRITE_DISPOSITION='WRITE_APPEND'`, which none of its requests use; the examples set only the write disposition; for a CMEK-protected table add `kmsKey` yourself (see the CMEK step above).
- The source's command for the cross-project grant is `gcloud projects add-iam-policy-binding RECEIVER_PROJECT --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-contactcenterinsights.iam.gserviceaccount.com --role=roles/bigquery.admin`; the page describes it in prose and does not give it as a command to run.
- Not settled in the official docs: a least-privilege alternative to the project-level `roles/bigquery.admin` grant. The source only says "If you want to restrict access further, you can also grant the service account access to a specific BigQuery dataset."; it names no dataset-level role and no command, so which dataset-level role is enough for the export (for example `roles/bigquery.dataEditor`, which the BigQuery access control page describes for datasets) has not been verified.
- REST reference (`contactcenterinsights.v1` Discovery document): the request body also has `exportSchemaVersion` (enum `EXPORT_V1` to `EXPORT_V19` and `EXPORT_VERSION_LATEST_AVAILABLE`; unspecified defaults to `EXPORT_V3`), `kmsKey` (format `projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}/cryptoKeyVersions/{version}`) and `writeDisposition` (`WRITE_TRUNCATE`, `WRITE_APPEND`). The `dataset` and `table` must already exist or the call returns `INVALID_ARGUMENT`.
- Adapted from the official docs: the source gives the `FILTER_QUERY` example as `"agent_id=\\"007\\""`; written into the JSON body with two backslashes, `\\` is one literal backslash and the next `"` ends the string, so the request cannot be parsed. The page writes the body's filter with one backslash before each inner quote and uses the source's fuller Filter example (`FILTER='create_time>"2021-01-01T00:00:00-08:00" create_time<"2021-01-02T00:00:00-08:00" agent_id="007" turn_count>="10"'`), so the body matches the filter described above.
- Adapted from the official docs: the source uses `PROJECT_ID` for both the request path (and so the response's operation name) and `bigQueryDestination.projectId`, and `PROJECT` in the bq commands; the page uses `SOURCE_PROJECT_ID` for the CX Insights project and `DESTINATION_PROJECT_ID` for the BigQuery project (the same ID for an export within one project).
- Adapted from the official docs: the source uses one `TABLE` for every example; the page uses separate tables per schema version (`TABLE_V19`, `TABLE_V3`); the first-export and check commands use `TABLE_V19`.
- Source inconsistency: the source's prose gives the KMS key name as `projects/<project>/locations/<location>/keyRings/<key_ring>/cryptoKeys/<key_name>`, while the `contactcenterinsights.v1` Discovery document and the `google-cloud-contact-center-insights` 1.29.0 docstring give `kmsKey` as `projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}/cryptoKeyVersions/{version}`. The page follows the Discovery form and requires the version before `bq mk`, so an unversioned value leaves no empty table; the official docs do not say whether the API also accepts the form without a version.
- Snippet taken from https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption (`bq show --encryption_service_account --project_id=PROJECT_ID`, "Trigger creation of your service account"; the service account ID form `bq-PROJECT_NUMBER@bigquery-encryption.iam.gserviceaccount.com`); the CX Insights export page does not mention the BigQuery service account.
- Source: https://docs.cloud.google.com/kms/docs/resource-hierarchy (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source checks the table with `gcloud config set project PROJECT` and `bq show DATASET.TABLE` and queries `"SELECT conversationName FROM DATASET.TABLE"`; the page names the table in full (`DESTINATION_PROJECT_ID:DATASET.TABLE_V19`, and in backticks inside single quotes in the query), adds `--project_id=JOB_PROJECT` and `DISTINCT` to the query, and the REST body adds `"exportSchemaVersion": "EXPORT_V19"`, which the source's body does not set.
- Adapted from the official docs: the global flags `--location`, `--format` and `--project_id` go right after `bq`, before the command (bq reference, How to run commands); the source pages put them after it.
- Source: https://docs.cloud.google.com/bigquery/docs/reference/bq-cli-reference (fetched 2026-11-19; checked against bq in gcloud 593.0.0)
- Adapted from the official docs: the source's docstring example `my-dataset` is not a valid dataset name, so the page uses `my_dataset`. BigQuery allows "Letters (uppercase or lowercase), numbers, and underscores." (https://docs.cloud.google.com/bigquery/docs/datasets, retrieved 2026-11-23).
- Adapted from the official docs: the source's Python sample hard-codes `request.filter = 'agent_id="007"'`; the page takes the filter as the argument `filter_` and rejects an empty or whitespace-only value before calling `export_insights_data`. What an empty `filter` exports is not stated in the Discovery document or the export page.
- Source: https://pypi.org/project/google-cloud-contact-center-insights/1.29.0/ (`google/cloud/contact_center_insights_v1/types/contact_center_insights.py`, `ExportInsightsDataRequest.WriteDisposition` and `kms_key`; retrieved 2026-11-22 JST)
- The source's filter example is written as the shell variable `FILTER='create_time>"2021-01-01T00:00:00-08:00" ...'`; the page gives the filter string for the body instead.
- Source: https://docs.cloud.google.com/bigquery/docs/control-access-to-resources-iam (BigQuery Data Editor on a dataset; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- The source also shows PowerShell, Java and Node.js forms and the console. For the service account format see the source's known issues page.

## Related

- [bigquery-v19-schema.md](./bigquery-v19-schema.md)
- [regionalization.md](./regionalization.md)
- [cmek.md](./cmek.md)
- [pub-sub.md](./pub-sub.md)
