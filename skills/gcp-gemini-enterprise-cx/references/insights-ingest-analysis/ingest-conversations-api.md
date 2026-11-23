---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/ingest-conversations-api
---

# Ingest conversations with the API

Import audio and transcript files with their metadata. Import a single file with the `UploadConversation` API, or bulk import all the files in a Cloud Storage bucket with the `IngestConversations` API. Both return a long-running operation.

## Signature / Usage

### Transcript formats

Chat transcripts must be supplied in JSON-formatted files, where each file contains data for a single conversation. Voice transcripts can be supplied in the conversation data format or as the returned speech recognition result of a Speech-to-Text API transcription. Not in the official docs: the create-analysis page says voice transcript files "must be the returned result of a Cloud Speech-to-Text API transcription" and that other formats "will result in an error during conversation analysis"; neither page says which import method or analysis path each statement covers, so if you will analyze imported voice transcripts, supply Speech-to-Text results (see Notes).

### Import a single audio file (`conversations:upload`)

An audio file is transcribed if the conversation contains only an `audio_uri` in the `DataSource`; otherwise the provided `transcript_uri` is read and used. Request JSON body:

Adapted (not in the official docs): the source's four string placeholders (`AUDIO_URI`, `DEIDENTIFY_TEMPLATE`, `INSPECT_TEMPLATE`, `RECOGNIZER_NAME`) are unquoted; they are quoted here, so the body is valid JSON before and after you replace them, and the block is tagged `json`.

```json
{ 
  "conversation": { 
    "data_source": { 
      "gcs_source": { "audio_uri": "AUDIO_URI" }
    }
  },
  "redaction_config": {
    "deidentify_template": "DEIDENTIFY_TEMPLATE",
    "inspect_template": "INSPECT_TEMPLATE"
  },
  "speech_config": {
    "speech_recognizer": "RECOGNIZER_NAME"
  }
}
```

Save the request body in `upload-request.json` and run:

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see regionalization.md in insights-quality-export-access. The bulk-ingest and settings commands below use `LOCATION` and choose the host from it.

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6, 7 or 26 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The command reads `upload-request.json` instead of the source's `request.json`.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @upload-request.json \
    "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/conversations:upload") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*|26:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

### Bulk import (`conversations:ingest`)

Request JSON body for transcripts. `MEDIUM` is `PHONE_CALL` or `CHAT` (default `PHONE_CALL` if unspecified); `GCS_BUCKET_URI` is "the Cloud Storage URI that points to the bucket containing the conversation transcripts. May contain a prefix. For example gs://BUCKET_NAME or gs://BUCKET_NAME/PREFIX. Wildcards are not supported." Not in the official docs: the source does not say how a prefix limits the import, so the flow below refuses that form; set `GCS_BUCKET_URI` to the root of a dedicated bucket (`gs://BUCKET_NAME`) that holds only the files to ingest; `AGENT_ID` is optional. Not in the official docs: save this body as `bulk-request.json`, not `upload-request.json`, so it is not confused with the single-file body above. The source says "Sensitive Data Protection does not redact transcripts unless you explicitly supply redaction configs in the project Settings, the UploadConversationRequest, or in the IngestConversationsRequest". Not in the official docs: choose one of two paths before you run the command. For files that are not de-identified, keep `redactionConfig` in the body and replace both placeholders with full template resource names, so the request itself carries them. For files you have already de-identified, remove `redactionConfig` and set `SOURCE_ALREADY_DEIDENTIFIED=yes` in the command.

Adapted (not in the official docs): `redactionConfig` is added to the source body, with the Discovery field names `RedactionConfig.deidentifyTemplate` and `inspectTemplate`, so the value you confirm is the value sent; the source says these settings "can also be set individually per request, which overrides the project settings."

```json
{
  "gcsSource":  {
    "bucketUri": "GCS_BUCKET_URI",
    "bucketObjectType": "TRANSCRIPT"
  },
  "transcriptObjectConfig": { "medium": "MEDIUM" },
  "conversationConfig": {"agentId": "AGENT_ID"},
  "redactionConfig": {
    "deidentifyTemplate": "DEIDENTIFY_TEMPLATE",
    "inspectTemplate": "INSPECT_TEMPLATE"
  }
}
```

Not in the official docs: use `SOURCE_ALREADY_DEIDENTIFIED=yes` only for files you have already de-identified. Without `redactionConfig`, the request "will default to the config specified in Settings" (Discovery, `IngestConversationsRequest.redactionConfig`), so do not use that path to rely on a project default.

Not in the official docs: the import reads the URIs, not the listed objects, so objects added after the listing are ingested too; use a dedicated bucket that holds only the objects to ingest and, when you set `metadataBucketUri`, a separate metadata bucket dedicated to this import. Stop writes to both buckets before the listing and keep them stopped until the long-running operation completes.

Not in the official docs: the masking evidence here covers transcripts ("Sensitive Data Protection does not redact transcripts unless you explicitly supply redaction configs"); Discovery (`RedactionConfig`) says "DLP settings are applied to conversations", and neither says whether metadata files are redacted. If you set `metadataBucketUri`, review those files before sending and remove personal data you do not need, whichever templates you use: the metadata example below includes `display_name` and a custom `custom_key` value.

Adapted (not in the official docs): run this in an access-restricted terminal without session recording or shared logs. Before the prompt, `gcloud storage ls --recursive --json` lists the source bucket and any metadata bucket, and `jq -a` prints every object name, then a count, as an ASCII-only JSON string (non-ASCII as `\uXXXX`), so control characters in a name cannot falsify this screen; those names may contain customer identifiers and stay in the terminal or session log even if you decline. Each listing must be one JSON array: first the bucket item (`type` `unknown`, `url` `BUCKET_URI/`), then only `cloud_object` and `prefix` items with a non-empty string `url`. Anything else stops before the prompt, and so does a `prefix` containing `*`, `?`, `[` or `]`, because gcloud can then omit that folder's objects. One flow lists the whole bucket that `gcsSource.bucketUri` in `bulk-request.json` names (needs `jq`, checked first), reads that file once and checks it in one `jq` call, stopping if that or the bucket-name step fails (exactly one object; only camelCase field names at every level, so a snake_case alias such as `gcs_source` or `bucket_uri` cannot send a second, unchecked source; a `redactionConfig` with full `deidentifyTemplate` and `inspectTemplate` names, unless `SOURCE_ALREADY_DEIDENTIFIED=yes` and the body has none; no `transcriptBucketUri` or `audioBucketUri`, which this flow would not list; `bucketObjectType` `TRANSCRIPT`, `BUCKET_OBJECT_TYPE_UNSPECIFIED` or omitted, so `AUDIO` stops before the listing; each URI the root of a bucket (`gs://BUCKET`, with no path or trailing slash) whose name follows the Cloud Storage naming rules, and a different bucket for metadata, so no wildcard reaches `gcloud` and the URI listed is the URI sent) and sends the same content with `--data-binary @-`, also lists the whole bucket of `gcsSource.metadataBucketUri` when it is set, stops if either listing fails, prints the object names from each listing, then the destination URL, the object type, the source URI, the metadata URI (or `none`) and the redaction setting the request carries (escaped the same way), and sends the bulk import only if the listing succeeds and you type the one-time code shown in the prompt at the terminal. The code (6 hex characters) is generated after the summary is printed and the whole line must match it, so text typed or pasted earlier makes the answer mismatch and stops the import. The answer is read from `/dev/tty`, so redirected or piped stdin cannot approve the import. If the code cannot be generated or the terminal cannot be opened or read, the flow prints the reason and sends nothing (status 1). The listing does not stop writes, so stop them on both buckets first, as described above. Status 0 only means the import request was accepted: the response is a long-running operation, so check it until `done` with no `error` (an operations get request, as on cmek.md in insights-quality-export-access, with this page's host) before you check for analyses and analyze only the conversations you reviewed (see the automatic analysis Source inconsistency in Notes). The subshell ends with status 0 after the import request succeeds, 2 if your answer is not the code, 1 for curl exit 5, 6 or 7 (not sent) or a 3xx or 4xx reply (not accepted), 3 for a 5xx, any other curl failure, or a 2xx without a non-empty operation `name`, after the request may have been sent (list operations, or check whether conversations were created, before you send it again), and 1 on any other error (the send runs as an `if` condition, so `set -e` does not skip this status or message); `exit` there leaves only the subshell, not your shell; it runs in a subshell, so you can paste it whole. the command reads `bulk-request.json` instead of the source's `request.json`, and, instead of the source's fixed `contactcenterinsights.googleapis.com` and `us-central1`, you replace `PROJECT_ID` and `LOCATION_ID` in `PARENT`. The flow refuses an unreplaced placeholder or a project ID outside the Resource Manager form, takes the location from that one value, sends to the same URL it shows, and a `case` allowlist of the regionalization page's resource locations chooses the host: `us-central1` uses the global `contactcenterinsights.googleapis.com`, each regional location uses `LOCATION-contactcenterinsights.googleapis.com`, and any other value stops the command before the listing. The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) prints neither the request nor the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a
command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
PARENT="projects/PROJECT_ID/locations/LOCATION_ID"
SOURCE_ALREADY_DEIDENTIFIED=no
LOCATION=$(jq -nr --arg p "$PARENT" '$p | capture("^projects/[a-z][a-z0-9-]{4,28}[a-z0-9]/locations/(?<loc>[a-z0-9-]+)\\z").loc') || LOCATION=""
case "$LOCATION" in
  us-central1) INSIGHTS_HOST=contactcenterinsights.googleapis.com ;;
  us-east1|us-west1|northamerica-northeast1|us|europe-west1|europe-west2|europe-west3|europe-west4|europe-west6|eu|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|asia-southeast2|australia-southeast1)
    INSIGHTS_HOST="${LOCATION}-contactcenterinsights.googleapis.com" ;;
  *) INSIGHTS_HOST=""; echo "invalid PARENT or unsupported location: ${PARENT}" >&2 ;;
esac
URL="https://${INSIGHTS_HOST}/v1/${PARENT}/conversations:ingest"
REQ=$(jq -cs --arg src "$SOURCE_ALREADY_DEIDENTIFIED" 'def gs: type == "string" and test("^gs://[a-z0-9][a-z0-9._-]*[a-z0-9]\\z");
  def tmpl($k): (.[$k] | type) == "string" and (.[$k] | test("^projects/[^/\\s]+/(locations/[^/\\s]+/)?" + $k + "s/[^/\\s]+$"));
  if length == 1 and (.[0].gcsSource | type) == "object" then .[0] else error("need one request object with gcsSource") end
  | if ([paths | .[-1] | strings | test("_")] | any) then error("use camelCase field names, for example gcsSource and bucketUri") else . end
  | if (.gcsSource | has("transcriptBucketUri") or has("audioBucketUri")) then error("use only gcsSource.bucketUri for the source") else . end
  | if [.gcsSource.bucketObjectType] - [null, "TRANSCRIPT", "BUCKET_OBJECT_TYPE_UNSPECIFIED"] == [] then . else error("bucketObjectType must be TRANSCRIPT or omitted") end
  | if has("redactionConfig") then (if (.redactionConfig | type) == "object" and (.redactionConfig | tmpl("deidentifyTemplate") and tmpl("inspectTemplate")) then . else error("redactionConfig needs full deidentifyTemplate and inspectTemplate names") end)
    elif $src == "yes" then . else error("add redactionConfig, or set SOURCE_ALREADY_DEIDENTIFIED=yes for files already de-identified") end
  | if (.gcsSource.bucketUri | gs) and (.gcsSource.metadataBucketUri == null or ((.gcsSource.metadataBucketUri | gs) and (.gcsSource.metadataBucketUri == .gcsSource.bucketUri | not))) then . else error("use bucket-root URIs (gs://BUCKET, no path or prefix), with a different bucket for metadata") end' bulk-request.json) &&
OUT=$(printf '%s' "$REQ" | jq -r '[.gcsSource.bucketUri, (.gcsSource.metadataBucketUri // "")] | @tsv') &&
IFS=$(printf '\t') read -r SRC_URI META_URI <<<"$OUT" || SRC_URI=""
list_names() { L=$(gcloud storage ls --recursive --json "$1") && printf '%s' "$L" | jq -Mas --arg u "$1" 'if length == 1 and (.[0] | type == "array" and (.[0] | type == "object" and .type == "unknown" and .url == $u + "/") and all(.[1:][]; type == "object" and (.url | type == "string" and length > 0) and (.type == "cloud_object" or (.type == "prefix" and (.url | test("[*?\\[\\]]") | not))))) then .[0] | map(select(.type == "cloud_object") | .url) | .[], "\($u): \(length) objects" else error("unexpected listing") end'; }
rc=1
if [ -n "$INSIGHTS_HOST" ] && [ -n "$SRC_URI" ] && list_names "$SRC_URI" &&
   { [ -z "$META_URI" ] || list_names "$META_URI"; } &&
   printf '%s' "$REQ" | jq -Ma --arg url "$URL" '"Destination: " + $url, "Object type: " + (.gcsSource.bucketObjectType // "not set (API default TRANSCRIPT)"), "Source: " + .gcsSource.bucketUri, "Metadata: " + (.gcsSource.metadataBucketUri // "none"), "Redaction sent: " + (if has("redactionConfig") then (.redactionConfig | tojson) else "none in this request" end)'; then
  CODE=$(od -An -N3 -tx1 /dev/urandom | tr -d ' \n')
  jq -en --arg c "$CODE" '$c | test("\\A[0-9a-f]{6}\\z")' >/dev/null 2>&1 || { echo "no confirmation code; nothing sent" >&2; exit 1; }
  printf 'Ingest into this destination from the buckets above with this redaction? Type %s to proceed: ' "$CODE"
  if { IFS= read -r ans </dev/tty; } 2>/dev/null; then
    if [ "$ans" = "$CODE" ]; then
      if ( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
      R=$(printf '%s' "$REQ" | curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
           -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
           -H "Content-Type: application/json; charset=utf-8" \
           --data-binary @- \
           "$URL") && c=0 || c=$?
      S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
      case "$c:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$c:$S" in [567]:*) echo "request not sent (curl exit $c)" >&2; exit 1 ;; *:[34]??) exit 1 ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 3; } ); then rc=0; else rc=$?; fi
    else
      rc=2
    fi
  else
    echo "cannot read an answer from the terminal; nothing sent" >&2
  fi
fi
case "$rc" in 0) ;; 3) echo "the import request may have been sent; check operations before retrying" >&2 ;; *) echo "not ingested" >&2 ;; esac
exit "$rc"
)
```

### Configure project redaction and speech defaults

Save the request body (a `Settings` object with the fields named in `updateMask`; the source does not show one) as `settings-request.json` and run. Not in the official docs: this command updates only `redactionConfig`, and the speech default is a separate step below; the source notes that "you can replace the updateMask with `redaction_config`, `speech_config`, or `analysis_config` `upload_conversation_analysis_percentage` to modify only those fields", and the analysis rules page says "CX Insights denies any updates to the old analysis configuration settings, and that configuration is disregarded in favor of the analysis rules.", so set the analysis percentage with an analysis rule ([analysis-rule.md](./analysis-rule.md)).

Adapted (not in the official docs): a minimal `Settings` body with only `redactionConfig`, the field in the mask, using the `contactcenterinsights.v1` Discovery field names (`Settings.redactionConfig`, `RedactionConfig.deidentifyTemplate` and `inspectTemplate`); the source shows no body. Replace the placeholders with the resource names in the Discovery formats `projects/{project}/deidentifyTemplates/{template}`, `projects/{project}/locations/{location}/inspectTemplates/{template}` and, for the recognizer, `projects/{project}/locations/{location}/recognizers/{recognizer}` (plural `recognizers`; use the `Recognizer.name` that the Speech-to-Text API returns; see Notes).

```json
{
  "redactionConfig": {
    "deidentifyTemplate": "DEIDENTIFY_TEMPLATE",
    "inspectTemplate": "INSPECT_TEMPLATE"
  }
}
```

Adapted (not in the official docs): the source sends `-X POST`; the `contactcenterinsights.v1` Discovery document defines `projects.locations.updateSettings` as `PATCH`, so the command uses `-X PATCH`. The `updateMask` keeps only `redaction_config` of the source's mask (see above), is written in lowerCamelCase (`redactionConfig`, see Notes), and the body is read from `settings-request.json`; `LOCATION` and the host allowlist are the same as in the bulk-ingest command above. Before the bulk ingest, confirm the settings with a `GET` to the same URL without `?updateMask=...`. Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0 and a 2xx status (a 3xx exits 0 in curl); otherwise it prints the status and exits non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
LOCATION=us-central1
case "$LOCATION" in
  us-central1) INSIGHTS_HOST=contactcenterinsights.googleapis.com ;;
  us-east1|us-west1|northamerica-northeast1|us|europe-west1|europe-west2|europe-west3|europe-west4|europe-west6|eu|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|asia-southeast2|australia-southeast1)
    INSIGHTS_HOST="${LOCATION}-contactcenterinsights.googleapis.com" ;;
  *) INSIGHTS_HOST=""; echo "unsupported LOCATION: ${LOCATION}" >&2 ;;
esac
[ -n "$INSIGHTS_HOST" ] &&
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X PATCH \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @settings-request.json \
    "https://${INSIGHTS_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/settings?updateMask=redactionConfig") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) ;; *) echo "request failed (HTTP $S)" >&2; exit 1 ;; esac )
```

To change the speech default as a separate step, save the body below as `speech-settings-request.json` and run the command above with `-d @speech-settings-request.json` and `?updateMask=speechConfig.speechRecognizer`. The official docs do not confirm that this method accepts this subfield mask, and it was not sent to the live API. If the request is rejected, do not widen it to `speechConfig`: the protobuf default merges a sub-message named last in the mask, but the official docs do not say this method follows that default, so `disableWordTimeOffsets` could change.

Adapted (not in the official docs): a `Settings` body with only `speechConfig` (`SpeechConfig.speechRecognizer`), and a mask that names only that subfield, so this step does not change the redaction default or `SpeechConfig.disableWordTimeOffsets`.

```json
{
  "speechConfig": {
    "speechRecognizer": "RECOGNIZER_NAME"
  }
}
```

### Metadata file

Adapted (not in the official docs): added the two missing commas after `"custom_key": "custom value"` and `"conversation_id": "custom-conversation-id"` so the example is valid JSON, and replaced the source's `start_time` value, the format string `"%Y-%m-%d%ET%H:%M:%E*S%Ez"`, with an example timestamp in that format, `"2026-01-15T09:30:00.000Z"`. The format is a date, `T`, the time with fractional seconds, and the UTC offset (`Z` or `+HH:MM`).

```json
{
  "customer_satisfaction_rating": 5,
  "agent_info": [
    {
      "agent_id": "123456",
      "display_name": "Agent Name",
      "team": "Agent Team",
      "disposition_code": "resolved"
    }
  ],
  "custom_key": "custom value",
  "conversation_id": "custom-conversation-id",
  "start_time": "2026-01-15T09:30:00.000Z"
}
```

## Options / Props

### Request command capabilities

| Request command | Number of files | Speech-to-Text | Redaction | Metadata ingestion | Automatic analysis |
|---|---|---|---|---|---|
| UploadConversation | 1 | ✔ | ✔ | ✔ | With analysis rules (Adapted; the source also lists the legacy upload conversation analysis percentage in project settings, which is rejected on update; see Notes) |
| IngestConversations | All files in a bucket | ✔ | ✔ | ✔ | With analysis rules only (sources conflict; check for an analysis after ingest, see Notes) |

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `conversations.upload` and `conversations.ingest` return `GoogleLongrunningOperation` (Discovery), whose `name` is "The server-assigned name, which is only unique within the same service that originally returns it.", so their examples report success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6 or 7 (or 26 with a body file) reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted; the bulk flow exits 1 if not sent or on a 3xx/4xx, and 3 when acceptance is unknown, including a 2xx without a `name`. `updateSettings` returns `Settings`, so its example needs curl exit 0 and a 2xx status. The body file is `upload-request.json`, not the source's `request.json`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/ingest-conversations-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104; `RedactionConfig` quote: revision 20261109, retrieved 2026-11-23)
- Adapted from the official docs: the bulk-ingest and settings commands choose the host with a `case` allowlist of the resource locations on the regionalization page (the global `contactcenterinsights.googleapis.com` for `us-central1`, `LOCATION-contactcenterinsights.googleapis.com` for the 16 regional locations), so the token is sent only to a listed Google API host; the source uses the fixed global host. The command also reads `bulk-request.json` instead of the source's `request.json`.
- Adapted from the official docs: the bulk-import flow first runs `gcloud storage ls --recursive --json` (gcloud 593.0.0; objects have `type` `cloud_object` and the name in `url`) on the whole buckets named by `gcsSource.bucketUri` and `metadataBucketUri` in `bulk-request.json` and sends the import only if each listing succeeds in that shape (gcloud 593.0.0 lists managed and HNS folders as `prefix`; run offline against a fake API, it listed the prefix `a[x]b/` but not the object `a[x]b/c.json`) and you type a one-time code at the terminal (`/dev/tty`, not stdin; generated after the summary, exact match). The listing prints every object name in those buckets before the prompt, so names that contain identifiers stay in the terminal or session log even if you decline. The source says the URI "May contain a prefix", but its table says "All files in a bucket" and the official docs do not state how a prefix limits the import, so this example does not use that form: it refuses any URI with a path and needs a dedicated bucket, plus a dedicated metadata bucket when `metadataBucketUri` is set. Because the import reads the URIs, writes to both must stop before the listing and stay stopped until the long-running operation completes.
- Source inconsistency: the `contactcenterinsights.v1` Discovery document says of `bucketUri` "Avoid passing this. Pass this through one of `transcript_bucket_uri` or `audio_bucket_uri`.", while the source's bulk body uses `bucketUri`. The body stays as in the source, and the flow refuses a body that also sets `transcriptBucketUri` or `audioBucketUri`.
- Adapted from the official docs: the bulk-import body adds `redactionConfig`, and the flow stops unless it names both templates or `SOURCE_ALREADY_DEIDENTIFIED=yes` is set with no `redactionConfig`, so a later change to the project default does not affect a request that carries its own value. Discovery marks neither template field as required and the official docs do not say one alone is enough, so the flow requires both, as the source's single-file body sets them. Names follow the `projects/...` form of `RedactionConfig`, with the optional `locations/LOCATION` segment of the `dlp.v2` Discovery document (revision 20261031). The check shows only that the request names the templates, not that they detect all sensitive data; the source says "To ensure that you don't import any personally identifiable information to CX Insights, you should sanitize your data yourself before you import it."
- Source: https://dlp.googleapis.com/$discovery/rest?version=v2 (Discovery document `dlp.v2`, revision 20261031; `deidentifyTemplates` and `inspectTemplates` `name` patterns)
- Adapted from the official docs: the speech step's mask is `speechConfig.speechRecognizer` instead of the source's `speech_config`, because the body does not set `disableWordTimeOffsets` and the official docs do not say whether this method merges or replaces a message named in the mask. The protobuf `field_mask.proto` default says "new value will be merged into the existing sub-message", which describes the format, not this method. The source's own settings mask also uses a nested path (`analysis_config.upload_conversation_analysis_percentage`), but no official source names `speechConfig.speechRecognizer`, so the docs do not confirm the API accepts it. This mask was not sent to the live API.
- Adapted from the official docs: the source metadata example lacks the commas after `"custom_key": "custom value"` and `"conversation_id": "custom-conversation-id"`; they were added so the block is valid JSON, and the `start_time` format string `"%Y-%m-%d%ET%H:%M:%E*S%Ez"` is replaced with the example timestamp `"2026-01-15T09:30:00.000Z"`.
- Adapted from the official docs: the bulk-import flow is transcript-only. Discovery `bucketObjectType`: `BUCKET_OBJECT_TYPE_UNSPECIFIED` "will default to `TRANSCRIPT`"; client 1.29.0 parses an omitted or null field as that value, so both are accepted. Other values stop, including `2` (`AUDIO`).
- Adapted from the official docs: the source's single-file upload body leaves `AUDIO_URI`, `DEIDENTIFY_TEMPLATE`, `INSPECT_TEMPLATE` and `RECOGNIZER_NAME` unquoted; the page quotes them so the body is valid JSON.
- Prerequisites: enable the Cloud Storage, Speech-to-Text, Sensitive Data Protection and CX Insights APIs; save dual-channel audio and transcript files in a Cloud Storage bucket with the standard storage class, in a location nearest to you; give the Speech-to-Text and CX Insights service agents access to the bucket objects. Metadata files must be in their own bucket with names matching the conversation file (`gs://transcript-bucket-name/conversation.mp3` and `gs://metadata-bucket-name/conversation.json`).
- `IngestConversations` does not support importing transcripts together with audio or linking audio with transcripts: store audio and transcripts in separate buckets. Audio ingest skips JSON files in the bucket.
- Source inconsistency: the create-analysis page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/create-analyze-conversation-api) says of voice transcripts "The transcript files must be the returned result of a Cloud Speech-to-Text API transcription. ... Other transcription formats are unsupported and will result in an error during conversation analysis.", while this page says "Voice transcripts can be supplied in the conversation data format or as the returned speech recognition result of a Speech-to-Text API transcription." Neither page says which import method or analysis path the restriction applies to; see [create-analyze-conversation-api.md](./create-analyze-conversation-api.md).
- Audio is transcribed with Speech-to-Text batch recognition. If no recognizer is set in Settings or the request, CX Insights creates a default `ccai-insights-recognizer` in the project; it transcribes English speech with the telephony model, default language en-US. Word-time offsets are required.
- Not in the official docs: the source allows a prefix in `GCS_BUCKET_URI` ("May contain a prefix"), but the official docs do not say how it limits which objects are ingested (the table says "All files in a bucket"), so the confirmed flow on this page accepts only bucket-root URIs.
- Redaction: Sensitive Data Protection does not redact transcripts unless you supply redaction configs in project Settings, the `UploadConversationRequest` or the `IngestConversationsRequest` (inspection and de-identification templates are supported). Sanitize data yourself to avoid importing personally identifiable information. Speech and redaction settings can be overridden per request. Speech recognition: "If you don't specify any speech settings, CX Insights will use the default speech settings" (`speech_config`). Redaction is a separate setting: "Sensitive Data Protection does not redact transcripts unless you explicitly supply redaction configs in the project Settings, the UploadConversationRequest, or in the IngestConversationsRequest", so transcripts are redacted only when `redaction_config` is set in the project settings or in the request. (The source's speech sentence ends "and won't redact the transcripts", which describes the case where no redaction config is set either.)
- Corrected from the official docs: the `contactcenterinsights.v1` Discovery document gives the `SpeechConfig.speechRecognizer` format as `projects/{project_id}/locations/{location}/recognizer/{recognizer}` (singular `recognizer`), while the Speech-to-Text v2 Discovery document (revision 20261112) gives `Recognizer.name` as "The resource name of the Recognizer. Format: `projects/{project}/locations/{location}/recognizers/{recognizer}`."; the page uses the plural form and the `Recognizer.name` value the API returns.
- Source: https://docs.cloud.google.com/storage/docs/buckets (Bucket names; retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://speech.googleapis.com/$discovery/rest?version=v2 (Discovery document `speech.v2`, revision 20261112; `Recognizer.name`)
- Adapted from the official docs: the bulk-import flow builds `PARENT` once, shows the POST URL built from it, and sends to that URL. The project part follows `Project.projectId` in the `cloudresourcemanager.v3` Discovery document ("It must be 6 to 30 lowercase ASCII letters, digits, or hyphens. It must start with a letter. Trailing hyphens are prohibited."), so a project number or a domain-scoped ID is refused.
- Source: https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v3 (Discovery document `cloudresourcemanager.v3`, revision 20261107; `Project.projectId`)
- Source: https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto (tag v33.1; "Field Masks in Update Operations")
- Corrected from the official docs: the source writes the settings `updateMask` in snake_case (`redaction_config,speech_config,...`); in a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions." The page sends `updateMask=redactionConfig` and, as a separate step, `updateMask=speechConfig.speechRecognizer`.
- Corrected from the official docs: the source settings command reads `curl -X POST \` for `.../settings?updateMask=redaction_config,speech_config,analysis_config.upload_conversation_analysis_percentage`; the Discovery document has no `POST` method on `settings` and uses `PATCH v1/projects/{projectsId}/locations/{locationsId}/settings` (`updateSettings`). The source shows no request body for this command. If other fields are set, the source says the `updateMask` can be reduced to `redaction_config`, `speech_config` or `analysis_config.upload_conversation_analysis_percentage`.
- Adapted from the official docs: the analysis rules page says CX Insights denies updates to the old analysis configuration settings in favor of analysis rules, so the page's `updateMask` leaves out `analysis_config.upload_conversation_analysis_percentage`, and it sends `redactionConfig` and `speechConfig.speechRecognizer` in separate requests (the source: "you can replace the updateMask with `redaction_config`, `speech_config`, or `analysis_config` `upload_conversation_analysis_percentage` to modify only those fields"); the two official pages are not reconciled.
- Adapted from the official docs: the source's Automatic analysis column reads "With analysis rules or the upload conversation analysis percentage in project settings" for `UploadConversation`, but the analysis rules page says "CX Insights denies any updates to the old analysis configuration settings", which include `analysis_config.upload_conversation_analysis_percentage` (see the settings section above). That table cell follows the analysis rules page: set the analysis rate of uploaded conversations with an analysis rule.
- Source inconsistency (automatic analysis): this page's table says "With analysis rules only" for `IngestConversations`, but the analysis rules page ([analysis-rule.md](./analysis-rule.md)) says "CX Insights does not support automatic analysis for conversations uploaded with the following methods:" and lists the `IngestConversations` API ("Also referred to as bulk upload."). Not in the official docs: after the import is done, list candidates with the read-only `conversations.list` and the filter `create_time>"IMPORT_START" -latest_analysis:"*"` (Conversation filtering page: `create_time` is when the conversation was imported, `-latest_analysis:"*"` is "Has not been analyzed"; the export page's sample joins terms with spaces). This listing does not identify this import: it can include other imports since `IMPORT_START`, and no field of the `Conversation` schema in Discovery names the import (the operation's `sampledConversations` covers only "ingest sampling operations"). So do not pass this filter to `BulkAnalyzeConversations`: it could also match conversations added after your review. Review the list and analyze only the conversations you reviewed, one at a time, with `conversations.analyses.create` and an explicit `annotatorSelector` (create-analyze-conversation-api.md, Configure an analysis, with this page's host and location). The docs do not say whether a running analysis counts as analyzed, and `CreateAnalysis` "always analyzes the conversation" (analysis-rule.md), so one analyzed after your listing is analyzed again.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/filtering (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- `contactcenterinsights.settings.update` is needed to change project settings. The source says: "The `analysis_percentage` configured in an analysis rule overrides the `upload_conversation_analysis_percentage` configured through project settings." Not in the official docs: the analysis rules page says CX Insights denies updates to the old analysis configuration settings and disregards that configuration in favor of analysis rules ([analysis-rule.md](./analysis-rule.md)), so this precedence describes earlier behavior; automatic analysis of single uploads is configured only with an active analysis rule.
- Permissions: `contactcenterinsights.conversations.upload` for single import, `contactcenterinsights.conversations.create` for bulk import.
- Bulk import limits: conversations already ingested are skipped in later attempts (contents are not scanned for duplicates), and CX Insights allows only one bulk import operation.
- Metadata: set `gcs_source.metadata_bucket_uri` (bulk; in this page's `bulk-request.json` write `gcsSource.metadataBucketUri`, because the command rejects snake_case names) or `data_source.metadata_uri` (single). Custom conversation ID: set the key `ccai_insights_conversation_id` as Cloud Storage custom metadata, or `conversation_id` in the metadata file. Custom keys listed in `custom_metadata_keys` are stored as conversation labels (up to 100). The source also shows quality metadata included directly in a single-file `conversations:upload` curl call (not reproduced here; the source command embeds a literal access-token placeholder).
- Speech-to-Text quotas: `BatchRecognize` and `GetOperation`, each per-minute per-region. One `UploadConversation` consumes one `BatchRecognize` and possibly more `GetOperation` requests; a bulk import consumes 100 requests of each type.
- Both requests return a long-running operation: poll it until complete. The examples use the `us-central1` location of the global instance; see the regionalization page for regional instances.
- The source ingest body also shows an `AUDIO` variant with `agentChannel` and `customerChannel` as strings; the `contactcenterinsights.v1` Discovery document types both as int32 (1 or 2), and the source response example (an Operation with `IngestConversationsMetadata`) is not reproduced. The source also shows PowerShell.

## Related

- [conversation-data-format.md](./conversation-data-format.md)
- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
- [analysis-rule.md](./analysis-rule.md)
- [bulk-analyze-api.md](./bulk-analyze-api.md)
