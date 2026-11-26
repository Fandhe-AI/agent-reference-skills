---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion
---

# Data ingestion

How to ingest data from Cloud Storage, Google Drive, Slack, Jira or SharePoint into a RAG corpus with the `ragFiles.import` method (v1beta1), which provides data connectors for these sources. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Import from Slack (curl)

Create a corpus first. To get messages from a specific channel, change `CHANNEL_ID`.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`, and double-quoted the URL. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). `REGION` is set at the top, and the host is built from it after a `case` check against the Supported regions in [rag-overview.md](./rag-overview.md), before the token is read (Notes). `PROJECT_ID` must be lowercase letters, digits and `-` (Notes).

```bash
PROJECT_ID=PROJECT_ID
REGION=REGION

( set +x; set +a; unset TOKEN API_HOST
case "${REGION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${REGION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported REGION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${REGION}/ragCorpora/RAG_CORPUS_ID/ragFiles:import" \
-d '{
  "import_rag_files_config": {
    "slack_source": {
      "channels": [
        {
          "apiKeyConfig": {
            "apiKeySecretVersion": "API_KEY_SECRET_VERSION"
          },
          "channels": [
            {
              "channel_id": "CHANNEL_ID"
            }
          ]
        }
      ]
    }
  }
}' )
```

Not in the official docs: each `ragFiles.import` request on this page returns a long-running operation (Discovery `aiplatform.v1beta1`); poll its `name` on the same host with `GET /v1beta1/OPERATION_NAME` (`operations.get`) until `done` is true, and stop on `error`; then read `response` (`ImportRagFilesResponse` in google-cloud-aiplatform 2.10.0; Discovery has no schema for it), whose int64 counts are JSON strings and may be absent when 0, and, reading a missing count as 0, stop if `failedRagFilesCount` is above 0, reading the failed files at `partialFailuresGcsPath` or `partialFailuresBigqueryTable` if a partial-failure sink was set, or if `importedRagFilesCount` and `skippedRagFilesCount` are both 0 (no file found); only then is the import complete. 0 imported with skipped files is an unchanged re-import (Data deduplication in Notes).

### Import from Jira (curl)

Provide `projects` or `customQueries`. `SERVER_URI` is `{YOUR_ORG_ID}.atlassian.net`; `EMAIL` is your Atlassian email. The example sends only `customQueries` (JQL). `projects` imports each listed project in its entirety (it is expanded to `project = JIRA_PROJECT`), so to import whole projects instead, replace `"customQueries": [($query | text("custom-query.txt"))],` with `"projects": ["JIRA_PROJECT"],` (`JIRA_PROJECT` is the project to import, for example `MyProject`, expanded to `project = MyProject`), delete the line that sets `QUERY`, and delete `"$QUERY"` from the `printf` and `.query as $query | ` from the `jq` filter that build `BODY`.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). The JQL query and `EMAIL` are read from `custom-query.txt` and `jira-email.txt` (UTF-8, trailing newlines dropped; U+FFFD, which `jq` writes for invalid bytes, or NUL stops it) in `RUN_DIR` (an empty directory made for this run only and not shared with another run), and the body is built with `jq --rawfile` and sent on standard input (Notes). Only `customQueries` is sent; the source sends `projects` as well (Notes). `REGION` is set at the top, and the host is built from it after a `case` check against the Supported regions in [rag-overview.md](./rag-overview.md), before the token is read (Notes). `PROJECT_ID` must be lowercase letters, digits and `-` (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
REGION=REGION

( set +x; set +a; unset TOKEN QUERY EMAIL BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${REGION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${REGION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported REGION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
QUERY=$(set -o pipefail; head -c 1048577 custom-query.txt | jq -n --rawfile v /dev/stdin '{query: $v}') || exit 1
EMAIL=$(set -o pipefail; head -c 1048577 jira-email.txt | jq -n --rawfile v /dev/stdin '{email: $v}') || exit 1
BODY=$(printf '%s\n' "$QUERY" "$EMAIL" | jq -s 'add | .query as $query | .email as $email | def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif . == "" then error("empty " + f) else . end;
{
  "import_rag_files_config": {
    "jiraSource": {
      "jiraQueries": [{
        "customQueries": [($query | text("custom-query.txt"))],
        "email": ($email | text("jira-email.txt")),
        "serverUri": "SERVER_URI",
        "apiKeyConfig": {
          "apiKeySecretVersion": "API_KEY_SECRET_VERSION"
        }
      }]
    }
  }
}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${REGION}/ragCorpora/RAG_CORPUS_ID/ragFiles:import" )
```

### Import from Jira (Python)

Requires ADC (gcp-auth.md in overview-setup-sdk).

Adapted (not in the official docs): the source sample is indented by four spaces and has no import line; it was dedented and `from vertexai.preview import rag` was added, with `import vertexai` and the `vertexai.init(...)` call of the source's SharePoint Python sample on this page (in google-cloud-aiplatform 2.10.0 only `vertexai.preview.rag.import_files` takes `chunk_size` and `chunk_overlap`). Only the JQL query is sent: `jira_projects=[]` (Notes); for whole projects, set `jira_projects=["JIRA_PROJECT"]` and `custom_queries=[]`. The result is then checked: the example stops if any file failed or none was imported or skipped (Notes). `REGION` must be one of the Supported regions in [rag-overview.md](./rag-overview.md), or the example stops before `vertexai.init` (Notes).

```python
from vertexai.preview import rag
import vertexai

REGION = "REGION"
RAG_ENGINE_REGIONS = (
    "us-central1", "us-east4", "us-east1", "europe-west3", "europe-west4", "asia-east1",
    "asia-northeast1", "asia-northeast3", "asia-south1", "asia-southeast1", "europe-central2",
    "europe-north1", "europe-southwest1", "europe-west1", "europe-west2", "europe-west6",
    "europe-west8", "europe-west9", "us-east5", "us-south1", "us-west1", "us-west4",
)
if REGION not in RAG_ENGINE_REGIONS:
    raise SystemExit("unsupported REGION")

vertexai.init(
    project="PROJECT_ID",
    location=REGION,
)

# Jira Example
jira_query = rag.JiraQuery(
    email="EMAIL",
    jira_projects=[],
    custom_queries=["CUSTOM_QUERY"],
    api_key="API_KEY_SECRET_VERSION",
    server_uri="SERVER_URI"
)
source = rag.JiraSource(
    queries=[jira_query],
)

response = rag.import_files(
    corpus_name=(
        "projects/PROJECT_ID/locations/"
        f"{REGION}/ragCorpora/RAG_CORPUS_ID"
    ),
    source=source,
    chunk_size=512,
    chunk_overlap=100,
)
imported = (response.imported_rag_files_count or 0) if response else 0
failed = (response.failed_rag_files_count or 0) if response else 0
skipped = (response.skipped_rag_files_count or 0) if response else 0
print(f"imported={imported} failed={failed} skipped={skipped}")
if failed > 0 or imported + skipped == 0:
    raise SystemExit("Jira import failed or found no files")
```

### Locate the SharePoint Drive ID and folder ID

The source says to append `/_api/site/id/` to the SharePoint site URL and use the string after `Edm.Guid` as the Site ID. Not in the official docs: a Microsoft Graph site `id` is a composite of the hostname, the site collection GUID and the site GUID (Notes), so resolve the site with `GET https://graph.microsoft.com/v1.0/sites/{hostname}:/{server-relative-path}` (for example `contoso.sharepoint.com:/teams/1drvteam`) and use the response `id` as `SITE_ID`. The client making these Graph lookups needs its own Graph permission, separate from the connector permissions below. In the Graph permission tables (Notes), the site lookup takes `Sites.Read.All` (delegated or application); `/sites/SITE_ID/drive` takes `Files.Read` (delegated only; application is not supported); `/sites/SITE_ID/drives`, `/children` and `root:/...` take `Files.Read` (delegated) or `Files.Read.All` (application). With app-only authentication, skip the next request and use `/drives` below. Then make an authenticated request with Microsoft Graph Explorer or your API client:

```text
GET https://graph.microsoft.com/v1.0/sites/SITE_ID/drive
```

The `id` field of the JSON response is `SHAREPOINT_DRIVE_ID`. Not in the official docs: this returns only the site's default document library (Notes); with app-only authentication, or if the folder is in another library, list the site's libraries with `GET https://graph.microsoft.com/v1.0/sites/SITE_ID/drives` (follow `@odata.nextLink` until you find it or none is returned) and use the chosen library's `id` as `SHAREPOINT_DRIVE_ID`. To find a folder ID, list the root children and copy the `id` of the matching folder:

```text
GET https://graph.microsoft.com/v1.0/drives/SHAREPOINT_DRIVE_ID/root/children
```

Not in the official docs: this lists only the top level. For a nested folder, list each parent's children with `GET https://graph.microsoft.com/v1.0/drives/SHAREPOINT_DRIVE_ID/items/ITEM_ID/children` until you reach it (for these and the root list, follow `@odata.nextLink` until you find the item or none is returned), or get it by path with `GET https://graph.microsoft.com/v1.0/drives/SHAREPOINT_DRIVE_ID/root:/FOLDER/PATH`, and use its `id` (Notes). In the path forms (`sites/{hostname}:/...` and `root:/...`), percent-encode each path segment and keep `/` (a space as `%20`, `#` as `%23`, `%` as `%25`, other non-ASCII characters as UTF-8 bytes), and before using a returned `id`, check that the item's `name` and location are the folder you meant. If you cannot identify the folder, do not import: without a folder ID the whole drive is imported.

### Import from SharePoint (curl)

`sharepoint-site-name.txt` holds `SHAREPOINT_SITE_NAME`: the source says "Use *{YOUR_ORG_ID}.sharepoint.com*", and Discovery `sharepointSiteName` "can be the site name or the site id"; the composite `SITE_ID` above is for the Graph paths. `sharepoint-folder-id.txt` holds `SHAREPOINT_FOLDER_ID`.

Adapted (not in the official docs): the source wrote `"sharePointSource"` for the array key and `"apiKeyConfig"` for the client secret; in the v1beta1 Discovery document `SharePointSources` has the array `sharePointSources` and `SharePointSource` has `clientSecret` (an `ApiAuthApiKeyConfig`), so both keys were renamed. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`, and double-quoted the URL. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). `REGION` is set at the top, and the host is built from it after a `case` check against the Supported regions in [rag-overview.md](./rag-overview.md), before the token is read (Notes). `SHAREPOINT_SITE_NAME` and `SHAREPOINT_FOLDER_ID` are read from `sharepoint-site-name.txt` and `sharepoint-folder-id.txt` (UTF-8, trailing newlines dropped; U+FFFD, which `jq` writes for invalid bytes, or NUL stops it) in `RUN_DIR` (an empty directory made for this run only and not shared with another run); an empty folder ID stops it, since without one the whole drive is imported. The body is built with `jq --rawfile` and sent on standard input (Notes). `PROJECT_ID` must be lowercase letters, digits and `-` (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
REGION=REGION

( set +x; set +a; unset TOKEN SITE FOLDER API_HOST BODY
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${REGION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${REGION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported REGION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
SITE=$(set -o pipefail; head -c 1048577 sharepoint-site-name.txt | jq -n --rawfile v /dev/stdin '{site: $v}') || exit 1
FOLDER=$(set -o pipefail; head -c 1048577 sharepoint-folder-id.txt | jq -n --rawfile v /dev/stdin '{folder: $v}') || exit 1
BODY=$(printf '%s\n' "$SITE" "$FOLDER" | jq -s 'add | .site as $site | .folder as $folder | def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif . == "" then error("empty " + f) else . end;
{
  "import_rag_files_config": {
    "sharePointSources": {
      "sharePointSources": [{
        "clientId": "CLIENT_ID",
        "clientSecret": {
          "apiKeySecretVersion": "API_KEY_SECRET_VERSION"
        },
        "tenantId": "SHAREPOINT_TENANT_ID",
        "sharepointSiteName": ($site | text("sharepoint-site-name.txt")),
        "sharepointFolderId": ($folder | text("sharepoint-folder-id.txt")),
        "driveId": "SHAREPOINT_DRIVE_ID"
      }]
    }
  }
}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${REGION}/ragCorpora/RAG_CORPUS_ID/ragFiles:import" )
```

## Options / Props

| Name | Type | Default | Description |
|---|---|---|---|
| `import_result_sink` | — | — | Optional SDK parameter (a Cloud Storage path or a BigQuery table); with it, successful and failed file results are written to the sink. Not in the official docs: it is a parameter of `vertexai.rag.import_files`; `vertexai.preview.rag.import_files` has `partial_failures_sink` instead (google-cloud-aiplatform 2.10.0), and the REST fields are `importResultGcsSink` and `importResultBigquerySink` (Discovery `aiplatform.v1beta1`). |

## Notes

- Adapted from the official docs: the Jira Python example keeps the returned `ImportRagFilesResponse` (google-cloud-aiplatform 2.10.0, `aiplatform_v1beta1`) and stops if `failed_rag_files_count` is above 0 or no file was imported or skipped. Unlike rag-quickstart.md, which imports into a new corpus, 0 imported is not a failure here: re-importing unchanged files only skips them (Data deduplication).
- Adapted from the official docs: the Jira REST and Python examples send both `projects` and `customQueries`. Discovery `aiplatform.v1` describes `projects` as "A list of Jira projects to import in their entirety.", so the examples here send only the JQL query; Python passes `jira_projects=[]` because `rag.JiraQuery` in google-cloud-aiplatform 2.10.0 is a dataclass with no field defaults.
- Data sources:
  - Local file: Single-file upload with `upload_file`, up to 25 MB; a synchronous call.
  - Cloud Storage: Import file(s) from Cloud Storage.
  - Google Drive: Import a directory from Google Drive. Grant the **Agent Platform RAG Data Service Agent** service account (IAM page, **Include Google-provided role grant**) `Viewer` on the Drive folder or file; otherwise no files are imported and no error message displays. The Drive resource ID is in the web URL.
  - Slack: Data connector. App permissions: `channels:history`, `groups:history`, `im:history`, `mpim:history`; install to the workspace; store the API token in Secret Manager.
  - Jira: Data connector. API token from the Atlassian site; stored in Secret Manager. `projects` expand to queries (`MyProject` becomes `project = MyProject`); `customQueries` use JQL.
  - SharePoint: Azure app registration (**Accounts in this organizational directory only**, empty redirect URIs). Permissions: SharePoint `Sites.Read.All` and Microsoft Graph `Files.Read.All`, with admin consent; add them as **Application** permissions (not Delegated): the connector has no signed-in user (not in the official docs; Notes). The source also lists Microsoft Graph `BrowserSiteLists.Read.All` as required but does not say why (Notes); it reads the organization's browser site lists, and none of the steps shown read them. A drive name or drive ID is required; a folder path or folder ID is optional (otherwise all folders and files on the drive are imported).
- Not in the official docs: neither the source nor Discovery says source-app permissions (Slack, Jira, SharePoint, Drive) apply at retrieval; treat imported files as readable by anyone who can query the corpus, keep content for different audiences in separate corpora, and query only those the authenticated user may read.
- Import result sink:
  - Cloud Storage: Format: `gs://my-bucket/my/object.ndjson`; Behavior: The object must not exist. Each line is a JSON object with an operation ID, a create timestamp, a filename, a status and a file ID.
  - BigQuery: Format: `bq://my-project.my-dataset.my-table`; Behavior: The table need not exist (it is created); if it exists, the schema is verified.
- Data deduplication: a file is skipped when it has been imported, hasn't changed, and its chunking configuration hasn't changed; `response.skipped_rag_files_count` is the number of skipped files. The system checks path, filename and `version_id` (a file hash of the content); a content update to the same filename and path reindexes the file.
- Corrected from the official docs: the source reads import results and times from `response.metadata`, but `rag.import_files` returns `ImportRagFilesResponse` (no `metadata`) with `imported_rag_files_count`, `failed_rag_files_count` and `skipped_rag_files_count`. With REST the operation's `metadata` (`ImportRagFilesOperationMetadata`) has `genericMetadata.createTime` / `updateTime` and `progressPercentage` (google-cloud-aiplatform 2.10.0 `aiplatform_v1beta1` types; Discovery types it as `any`).
- Adapted from the official docs: the source's `curl` samples send the token to `https://ENDPOINT/...` without defining `ENDPOINT`. The examples set `REGION` at the top and send the token only to `REGION-aiplatform.googleapis.com` (the `LOCATION-aiplatform.googleapis.com` host of the other pages of this category) for one of the 22 regions of the Supported regions table in [rag-overview.md](./rag-overview.md) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview); anything else stops with "unsupported REGION" before the token is read. The Jira Python example stops with `SystemExit` before `vertexai.init` for the same values.
- `API_KEY_SECRET_VERSION` (and `client_secret` in the SharePoint SDK form) is a Secret Manager secret version resource name, not the token itself. Grant **Secret Manager Secret Accessor** to your project's RAG Engine service account so it can read the stored secret (not in the official docs: on that secret, not on the project).
- The introduction names SharePoint as a data source, but the source's "Data sources supported for RAG" list omits it.
- Corrected from the official docs: the source's code span is wrapped across a line and renders as `Browser SiteLists.Read.All`; the Microsoft Graph permission is `BrowserSiteLists.Read.All` ("Read all browser site lists for your organization"; "Allows an app to read all browser site lists configured for your organization, without a signed-in user."), which reads browser site lists, not SharePoint content. It is kept, in its own sentence, as an unexplained source requirement: the source lists it as required for the connector but does not say why, and none of the steps shown read browser site lists. The same reference lists Graph `Files.Read.All` and `Sites.Read.All`; the SharePoint API `Sites.Read.All` is not in it. Source: https://learn.microsoft.com/en-us/graph/permissions-reference (`microsoftgraph/microsoft-graph-docs-contrib` commit `b3f17d6c390add0437ac482cf8f9f849f8a5eb60`, `concepts/permissions-reference.md`)
- Corrected from the official docs: the Jira Python sample (`jira_query = rag.JiraQuery(` and the following lines) is indented by four spaces and does not import `rag`; it was dedented and `from vertexai.preview import rag` was added. `rag.JiraQuery` (`email`, `jira_projects`, `custom_queries`, `api_key`, `server_uri`) and `rag.JiraSource(queries=...)` match google-cloud-aiplatform 2.10.0. The source's Jira sample does not call `vertexai.init(...)`; the example adds `import vertexai` and the `vertexai.init(project="PROJECT_ID", location="REGION")` call from the SharePoint sample, with `REGION` set and checked first and used in `corpus_name`.
- Corrected from the official docs: the SharePoint curl body wrote `"sharePointSource": [{` and `"apiKeyConfig": {` inside `sharePointSources`; the v1beta1 Discovery document names the repeated field `sharePointSources` and the secret field `clientSecret` (an `ApiAuthApiKeyConfig`), so both keys were renamed.
- Omitted: the Slack Python sample (it uses `protobuf.timestamp_pb2` and `SlackChannel` without importing them) and the SharePoint Python sample (`from vertexai.preview import rag`, `resources.SharePointSources`, `vertexai.init`). The source also shows Console steps.
- Supported document types and file size limits: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-documents
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: Microsoft Graph documents that "A **site** is identified by a unique ID that is a composite of the following values": "Site collection hostname (contoso.sharepoint.com)", "Site collection unique ID (GUID)" and "Site unique ID (GUID)" (https://learn.microsoft.com/en-us/graph/api/resources/site?view=graph-rest-1.0), and gives `GET /sites/{hostname}:/{server-relative-path}` to "Access a site by server-relative URL"; its example response `id` is `contoso.sharepoint.com,2C712604-1370-44E7-A1F5-426573FDA80A,2D2244C3-251A-49EA-93A8-39E1C3A060FE` (https://learn.microsoft.com/en-us/graph/api/site-get?view=graph-rest-1.0). Checked against `microsoftgraph/microsoft-graph-docs-contrib` commit `b3f17d6c390add0437ac482cf8f9f849f8a5eb60` (`api-reference/v1.0/`). The source's `/_api/site/id/` step is kept as written above. Graph gives `GET /sites/{siteId}/drive` "To access a Site's default document library" (https://learn.microsoft.com/en-us/graph/api/drive-get?view=graph-rest-1.0) and `GET /sites/{siteId}/drives` "To list the document libraries for a site" (https://learn.microsoft.com/en-us/graph/api/drive-list?view=graph-rest-1.0). It gives `GET /drives/{drive-id}/items/{item-id}/children` (https://learn.microsoft.com/en-us/graph/api/driveitem-list-children?view=graph-rest-1.0) and `GET /drives/{drive-id}/root:/{item-path}` (https://learn.microsoft.com/en-us/graph/api/driveitem-get?view=graph-rest-1.0). The list-children page says: "If a collection exceeds the default page size (200 items), the `@odata.nextLink` property is returned in the response to indicate more items are available and provide the request URL for the next page of items." The drive-list page does not mention paging. Permissions: the `site-get`, `site-getbypath`, `drive-*` and `driveitem-*` tables in https://github.com/microsoftgraph/microsoft-graph-docs-contrib/tree/b3f17d6/api-reference/v1.0/includes/permissions.
- Not in the official docs: least-privileged permissions in the Graph tables (same commit, `api-reference/v1.0/includes/permissions/`): site-get: `Sites.Read.All` (delegated work or school account, and application); drive-get: `Files.Read` (delegated), application "Not supported."; drive-list, driveitem-get, driveitem-list-children: `Files.Read` (delegated), `Files.Read.All` (application). https://learn.microsoft.com/en-us/graph/permissions-reference gives each Application form "without a signed in user".
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the Slack and SharePoint URLs unquoted; the examples double-quote them.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: `CUSTOM_QUERY` (JQL, free text) is read from `custom-query.txt` by `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, instead of the single-quoted `-d '...'` body, and quotes stay literal; the Jira `EMAIL` (`jira-email.txt`) and the SharePoint `SHAREPOINT_SITE_NAME` (`sharepoint-site-name.txt`) and `SHAREPOINT_FOLDER_ID` (`sharepoint-folder-id.txt`) are read and inserted the same way, and an empty or missing file stops the command.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is lowercase letters, digits and `-`, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [vector-db-choices.md](./vector-db-choices.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
- [use-embedding-models.md](./use-embedding-models.md)
