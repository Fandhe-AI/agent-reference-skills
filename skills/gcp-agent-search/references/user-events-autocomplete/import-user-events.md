---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/import-user-events
---

# Import Historical User Events

Bulk-import past user events with `userEvents.import` from Cloud Storage, BigQuery or inline local JSON. User events are required for media apps; for custom search and recommendations apps importing is recommended. Only import user events for documents already imported into your data store.

## Signature / Usage

All the examples below import at the location level (`locations/global/userEvents:import`), so each user event must carry the location-level fields: the `engine` field, and for each document its full resource name in `documents[].name`, not only `documents[].id` ([user-events.md](./user-events.md): "At location level, `name` is required (it carries the full path and identifies the data store); `id` is optional extra information.").

### From Cloud Storage (REST)

Create a data file with the input parameters, using `gcsSource` to point to your Cloud Storage bucket.

```json
{
"gcsSource": {
  "inputUris": ["INPUT_FILE_1", "INPUT_FILE_2"],
  "dataSchema": "user_event"
  },
  "errorConfig":{
      "gcsPrefix":"ERROR_DIRECTORY"
  }
}
```

Then POST to `userEvents:import` with the data file.

Adapted (not in the official docs): the data file path is read at the `DATA_FILE` prompt with `IFS= read -r` (nothing is sent if the input ends first or the line is empty; a relative path gets a leading `./`, so `-` or a name that starts with `-` is not read as standard input or an option) and sent as `--data-binary "@${DATA_FILE}"` instead of the source's `--data @DATA_FILE.json`, so the path stays one argument and the file is sent unchanged. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The source's `-v` option is removed, because verbose output prints the request headers, including the `Authorization` header with the token, to standard error. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN DATA_FILE EXTRA_LINE; printf '%s: ' DATA_FILE >&2 && IFS= read -r DATA_FILE && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "${DATA_FILE}" ] && case "${DATA_FILE}" in /*|./*) ;; *) DATA_FILE="./${DATA_FILE}" ;; esac && TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
    -H "Content-Type: application/json; charset=utf-8" \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    --data-binary "@${DATA_FILE}" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/global/userEvents:import" )
```

### From BigQuery (REST)

Use the value `user_event` for `dataSchema`.

Adapted (not in the official docs): the URL writes `projects/PROJECT_NUMBER` instead of the source's `projects/[PROJECT_NUMBER]`, because curl reads square brackets in a URL as globbing (`man curl`, `-g, --globoff`: "you can specify URLs that contain the letters {}[] without having curl itself interpret them") and the other import URLs on this page use `PROJECT_NUMBER` without brackets. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The source's `-v` option is removed, because verbose output prints the request headers, including the `Authorization` header with the token, to standard error. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body \
  -X POST \
  -H "Content-Type: application/json; charset=utf-8" \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  "https://discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/global/userEvents:import" \
  --data '{
      "bigquerySource": {
          "projectId":"PROJECT_ID",
          "datasetId": "DATASET_ID",
          "tableId": "TABLE_ID",
          "dataSchema": "user_event"
      }
    }' )
```

### As local JSON data

Put the user event data into a JSON file (`USER_EVENT_1` and `USER_EVENT_2` stand for user event objects).

Adapted (not in the official docs): each placeholder stands for a whole user event object (with its own braces), so the template lists them directly in `userEvents` instead of the source's `{ USER_EVENT_1 }, { USER_EVENT_2 }`, which gives doubled braces (invalid JSON) once whole objects are pasted in.

```text
{
  "inlineSource": {
    "userEvents": [
      USER_EVENT_1,
      USER_EVENT_2
    ]
  }
}
```

Adapted (not in the official docs): the file is passed as `--data-binary "@${JSON_FILE}"`, with the path read at the `JSON_FILE` prompt by `IFS= read -r` (nothing is sent if the input ends first or the line is empty; a relative path gets a leading `./`, so `-` or a name that starts with `-` is not read as standard input or an option), instead of the source's `--data @[JSON_FILE]`: the path is data, not shell code, and the quoted expansion keeps a path with spaces or shell characters as one argument; `--data-binary` "posts data exactly as specified with no extra processing whatsoever" (`man curl`). The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN JSON_FILE EXTRA_LINE; printf '%s: ' JSON_FILE >&2 && IFS= read -r JSON_FILE && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "${JSON_FILE}" ] && case "${JSON_FILE}" in /*|./*) ;; *) JSON_FILE="./${JSON_FILE}" ;; esac && TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    --data-binary "@${JSON_FILE}" \
  "https://discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/global/userEvents:import" )
```

Not in the official docs: each `userEvents:import` request above returns a long-running operation. Use the `name` field of the response as `OPERATION_NAME` and poll it as in "Poll an operation (REST)" on the long-running operations page of this skill (`references/agent-search-overview-setup/long-running-operations.md`) until the response shows `"done": true`. Then check that it has no `error` field, and check `metadata.failureCount` ("Count of entries that encountered errors while processing.") and `response.errorSamples` ("A sample of errors encountered while processing the request.") before you rely on the imported events (`discoveryengine.v1` Discovery document, `ImportUserEventsMetadata` and `ImportUserEventsResponse`).

## Options / Props

| Placeholder | Description |
|---|---|
| `PROJECT_NUMBER` | The number of the project that you import the user events into, in the request URL (`projects/PROJECT_NUMBER/locations/global/userEvents:import`; the source's BigQuery example writes `[PROJECT_NUMBER]`, see Notes). |
| `PROJECT_ID` | The project that contains the BigQuery source (`bigquerySource.projectId`), which can be another project than `PROJECT_NUMBER`. |
| `INPUT_FILE` | A file in Cloud Storage containing your user event data. Each user event must be on its own single line, with no line breaks. Format: `gs://<bucket>/<path-to-file>` (see Notes). |
| `ERROR_DIRECTORY` | Optional. A Cloud Storage directory for error information, for example `gs://<your-gcs-bucket>/directory/import_errors`. Google recommends leaving it empty so Agent Search creates a temporary directory automatically. |

## Notes

- Join behavior:
  - Custom search and recommendations: Asynchronous: events are joined after the batch import completes (generally within minutes).
  - Media: Synchronous: joining starts while the batch import is still in progress.
- Events listing documents in `UserEvent.documents` are automatically joined with those documents so clicks and views are attributed to the right result.
- If a search app has multiple data stores attached, import at the location level and include the `engine` field in each user event. When creating BigQuery tables use the schemas from the media or custom user events pages; each `search` event must include an `engine` field. For a location-level import, use the schema in [BigQuery table schema for `search` events](./user-events.md#bigquery-table-schema-for-search-events), which includes `documents[].name`; any other schema you use must include `documents[].name` (the full document resource name) and `engine`.
- BigQuery in a different project than the data store: in IAM & Admin of the data store's project select **Include Google-provided role grants** and copy the **Discovery Engine Service Account** (looks like `service-525@gcp-sa-discoveryengine.iam.gserviceaccount.com`; if not listed, start an import, let it fail on permissions, then return). Not in the official docs: grant it BigQuery Data Viewer (`roles/bigquery.dataViewer`) on the source table, for example `bq add-iam-policy-binding --member=serviceAccount:SERVICE_AGENT_EMAIL --role=roles/bigquery.dataViewer PROJECT_ID:DATASET_ID.TABLE_ID`, where `PROJECT_ID` is the project that contains the BigQuery source table, the same value as `bigquerySource.projectId` in the import request (the official bq command-line tool reference: it retrieves the IAM policy "for a table or view and add a binding to the policy, in one step."; it writes a table as `PROJECT:DATASET.TABLE` for the bq command-line tool and says "If you don't specify a project, then BigQuery uses the current project.", so a table name without the project could resolve to a table of the same name in another project), or on a dataset that holds only the import tables, instead of the whole BigQuery project; whether the import needs more than that is not stated in the official docs, so if it still fails on permissions, check the error before granting more.
- The source's steps for this case: "Switch to your BigQuery project (on the same **IAM & Admin** page) and click **Grant Access**." and "For **New principals** , enter the identifier for the service account and select the **BigQuery > BigQuery Data Viewer** role." (a grant on the whole BigQuery project).
- Console import (Cloud Storage or BigQuery) is available for media apps only; other app types import with the API only.
- The `inlineSource` request body is not valid JSON until `USER_EVENT_1` / `USER_EVENT_2` are replaced, so it is tagged `text`.
- Corrected from the official docs: the source's template wraps each placeholder in its own braces (`{ USER_EVENT_1 }`); with whole user event objects pasted in, that is invalid JSON, so the template lists the objects directly.
- Import runs against the `global` location in these examples (`locations/global/userEvents:import`).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` and `-H "Authorization: Bearer "$(gcloud auth print-access-token)""` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the source does not define `PROJECT_NUMBER` or `PROJECT_ID`. The `discoveryengine.v1` Discovery document describes `BigQuerySource.projectId` as "The project ID or the project number that contains the BigQuery source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request.", and `userEvents.import` is on `v1/projects/{projectsId}/locations/{locationsId}/userEvents:import`.
- Not in the official docs: `userEvents:import` returns a long-running operation, not the import result (its response is `GoogleLongrunningOperation` in the `discoveryengine` `v1` Discovery document). Poll the operation in the `name` field of the response as on the long-running operations page of this skill (`references/agent-search-overview-setup/long-running-operations.md`) until `done` is `true`, and check its `error` before you rely on the imported events; the method description also says "Note that it is possible for a subset of the items to be successfully inserted."
- Not in the official docs: the step after the import examples (poll the returned operation, then check `error`, `metadata.failureCount` and `response.errorSamples`) is added here; the field descriptions are from `ImportUserEventsMetadata` and `ImportUserEventsResponse` in the `discoveryengine.v1` Discovery document.
- Corrected from the official docs: the source's BigQuery import URL is `https://discoveryengine.googleapis.com/v1/projects/[PROJECT_NUMBER]/locations/global/userEvents:import`; the brackets would be read by curl as a URL glob, so the page uses `projects/PROJECT_NUMBER` as in its other import URLs.
- Corrected from the official docs: the source's local JSON import sends `--data @[JSON_FILE]`; the example reads the path at a `JSON_FILE` prompt and sends `--data-binary "@${JSON_FILE}"`, so the path is quoted and the file is sent unchanged.
- Corrected from the official docs: the source gives the `INPUT_FILE` format as `gs://<bucket>/<path-to-file>/`; a file URI has no trailing slash, so the row writes `gs://<bucket>/<path-to-file>`.
- Adapted from the official docs: the import from a data file reads its path at a `DATA_FILE` prompt and sends `--data-binary "@${DATA_FILE}"` instead of the source's `--data @DATA_FILE.json`, as the local JSON import does.
- Source: https://docs.cloud.google.com/bigquery/docs/reference/bq-cli-reference (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the bq reference example passes the table as `myDataset.myTable`; the `bq add-iam-policy-binding` example in the Notes passes `PROJECT_ID:DATASET_ID.TABLE_ID`, so that the grant is made on the table in the BigQuery source project and not in the current bq project.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/import-user-events (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `userEvents.Documents`; the field is `UserEvent.documents` (lower case) in the `discoveryengine` `v1` Discovery document ("List of Documents associated with this user event."), as in the request examples and the BigQuery schema.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the source's `-v` option is removed from the two `userEvents:import` requests, because curl's verbose output shows each request header line, so `> Authorization: Bearer ...` with the token is printed to standard error (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [user-events.md](./user-events.md)
- [record-user-events.md](./record-user-events.md)
- [manage-user-events.md](./manage-user-events.md)
