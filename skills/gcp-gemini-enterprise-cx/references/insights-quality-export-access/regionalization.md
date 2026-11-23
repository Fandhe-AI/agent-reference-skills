---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/regionalization
---

# Regionalization

Specifying a region helps when regulatory or policy requirements govern where data must reside, or when keeping data in the same region as your customers improves network latency (for example, customers in Belgium using `europe-west1`). To use a regional instance you change both the URL host and the resource location.

## Signature / Usage

### REST (regional analysis example)

Requires the `contactcenterinsights.analyses.create` permission. Placeholders: `PROJECT_ID`, `LOCATION_ID` (regional location), `CONVERSATION_ID` (the ID returned in the `createConversation` response). Request: `POST https://LOCATION_ID-contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/analyses`.

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6 or 7 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The body runs only the sentiment annotator; set the annotators you need.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{"annotatorSelector":{"runSentimentAnnotator":true}}' \
     "https://LOCATION_ID-contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/analyses") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

Response:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID"
}
```

### Python client

With the Python client, both the host and the resource location must be updated to point to the regional instance.

Not in the official docs: this client uses ADC. With `CLOUDSDK_CONFIG` set as it was for the setup login (before-you-begin.md in insights-ingest-analysis), run it as `GOOGLE_APPLICATION_CREDENTIALS="${CLOUDSDK_CONFIG:-$HOME/.config/gcloud}/application_default_credentials.json" python3 your_script.py`, so it uses the same file as the setup check; otherwise an existing `GOOGLE_APPLICATION_CREDENTIALS` wins and it can run as another principal.

Adapted (not in the official docs): the source's fragment gets its imports, a `project_id` placeholder and the `client.list_conversations(request=request)` call that sends the request, and is tagged `python`.

```python
from google.api_core.client_options import ClientOptions
from google.cloud import contact_center_insights_v1

project_id = "PROJECT_ID"

options = ClientOptions(api_endpoint="us-east1-contactcenterinsights.googleapis.com" )
request = contact_center_insights_v1.ListConversationsRequest(
    parent=f"projects/{project_id}/locations/us-east1",
)
client = contact_center_insights_v1.ContactCenterInsightsClient(client_options=options)
for conversation in client.list_conversations(request=request):
    print(conversation.name)
```

## Options / Props

### Available regions

| Country grouping | Geographical location | Endpoint | Resource Location |
|---|---|---|---|
| Global | Global serving, data-at-rest in US | `contactcenterinsights.googleapis.com` | `us-central1` |
| Americas | South Carolina | `us-east1-contactcenterinsights.googleapis.com` | `us-east1` |
| Americas | Oregon | `us-west1-contactcenterinsights.googleapis.com` | `us-west1` |
| Americas | Montréal | `northamerica-northeast1-contactcenterinsights.googleapis.com` | `northamerica-northeast1` |
| Americas | USA (multi-region) | `us-contactcenterinsights.googleapis.com` | `us` |
| Europe | Belgium | `europe-west1-contactcenterinsights.googleapis.com` | `europe-west1` |
| Europe | London | `europe-west2-contactcenterinsights.googleapis.com` | `europe-west2` |
| Europe | Frankfurt | `europe-west3-contactcenterinsights.googleapis.com` | `europe-west3` |
| Europe | Netherlands | `europe-west4-contactcenterinsights.googleapis.com` | `europe-west4` |
| Europe | Zurich | `europe-west6-contactcenterinsights.googleapis.com` | `europe-west6` |
| Europe | EU (multi-region) | `eu-contactcenterinsights.googleapis.com` | `eu` |
| Asia Pacific | Tokyo | `asia-northeast1-contactcenterinsights.googleapis.com` | `asia-northeast1` |
| Asia Pacific | Seoul | `asia-northeast3-contactcenterinsights.googleapis.com` | `asia-northeast3` |
| Asia Pacific | Mumbai | `asia-south1-contactcenterinsights.googleapis.com` | `asia-south1` |
| Asia Pacific | Singapore | `asia-southeast1-contactcenterinsights.googleapis.com` | `asia-southeast1` |
| Asia Pacific | Jakarta | `asia-southeast2-contactcenterinsights.googleapis.com` | `asia-southeast2` |
| Asia Pacific | Sydney | `australia-southeast1-contactcenterinsights.googleapis.com` | `australia-southeast1` |

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `conversations.analyses.create` returns `GoogleLongrunningOperation` (Discovery), so the example reports success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6 or 7 reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted.
- Adapted from the official docs: the source sends an empty body (`-d ""`), and Discovery (revision 20261109, retrieved 2026-11-23) says of `annotatorSelector` "If not specified, all annotators will be run." The example sets only `runSentimentAnnotator` and still starts an analysis; other annotators are under Configure an analysis on create-analyze-conversation-api.md in insights-ingest-analysis.
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/regionalization (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Calls to the `global` region might have higher latency when called from outside of the US; select a region closer to your services and end users if possible.
- For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` used by newer APIs.
- You need to change both the host and the resource location, for example host `us-east1-contactcenterinsights.googleapis.com` with a resource location of `us-east1`.
- The source table lists the `eu` endpoint twice, in the rows "Multi Region" and "EU (multi-region)", with the same host `eu-contactcenterinsights.googleapis.com` and resource location `eu`; the table above keeps only the "EU (multi-region)" row.
- CMEK is available in all locations except `global`, the global configuration (`contactcenterinsights.googleapis.com` with the resource location ID `us-central1`, see above); use a regional host and location for CMEK. A BigQuery dataset in the `EU` multi-region can only receive exports from `europe-*` locations (see the export page).
- Adapted from the official docs: the source's Python snippet is a fragment that assumes `ClientOptions`, `contact_center_insights_v1` and `project_id` are defined and never sends `request`; the page adds the imports, `project_id` and `ContactCenterInsightsClient.list_conversations(request=...)`, which returns a pager that "will yield results and resolve additional pages automatically" (`google-cloud-contact-center-insights` 1.29.0). The source also shows PowerShell and says to see the Cloud Logging documentation on regionalized logs to control the region where your logs are stored.

## Related

- [cmek.md](./cmek.md)
- [export.md](./export.md)
- [pub-sub.md](./pub-sub.md)
