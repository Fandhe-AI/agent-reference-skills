---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings
---

# Batch embeddings inference

Send many non-latency-sensitive embedding requests in one asynchronous batch job: you set an output location, add input, and responses are populated into the output location. Gemini embedding models (`gemini-embedding-001`, `gemini-embedding-2`) use Gemini Batch Inference with a JSONL schema in Cloud Storage; legacy text embedding models use a different workflow (JSONL or BigQuery).

## Signature / Usage

### Gemini embedding: input rows (`gemini-embedding-001`)

Each line is one JSON object with a `request` field; `key` is optional but recommended so output vectors can be mapped back to input rows. `task_type` and `title` go inside `embed_content_config`.

```text
{"key": "id_1", "request": {"content": {"parts": [{"text": "Hello World"}]}, "embed_content_config": {"output_dimensionality": 768, "title": "some_title", "task_type": "RETRIEVAL_DOCUMENT"}}}
{"key": "id_2", "request": {"content": {"parts": [{"text": "Hello World again"}]}, "embed_content_config": {"output_dimensionality": 768, "title": "some_title_2", "task_type": "RETRIEVAL_DOCUMENT"}}}
```

### Gemini embedding: input rows (`gemini-embedding-2`)

Task type and title are inlined in the prompt text; if `task_type` or `title` are passed inside `embed_content_config`, they are silently ignored.

```text
{"key": "id_1", "request": {"content": {"parts": [{"text": "title: sample | text: Hello World"}]}, "embed_content_config": {"output_dimensionality": 768}}}
{"key": "id_2", "request": {"content": {"parts": [{"fileData": {"fileUri": "gs://cloud-samples-data/generative-ai/image/benchmark.jpeg", "mimeType": "image/jpeg"}}]}, "embed_content_config": {"output_dimensionality": 768}}}
```

### Create a Gemini embedding batch job (REST)

Adapted (not in the official docs): the host is written `API_HOST` (no prefix for `global`, `LOCATION-` for a region) instead of the source's `ENDPOINT_PREFIXaiplatform.googleapis.com` (Notes).

```text
POST https://API_HOST/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```

```json
{
  "displayName": "BP_JOB_NAME",
  "model": "publishers/google/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    }
  }
}
```

Save the body as `request.json`, then create the job and poll its status. Set `LOCATION` to a location that the supported models table lists for `MODEL_ID`: `global` (only if data residency allows worldwide routing; otherwise a location that meets it for both the model and the batch API), `us` or `eu` for `gemini-embedding-2`, or a listed region such as `us-central1` for `gemini-embedding-001`; the create and get commands pick the host from it, but check only the host name's form, so they also send a region-like value that the table doesn't list (such as `us-central9`); check the table yourself. For `us` / `eu`, the commands use this page's `us-` / `eu-` prefix (see Notes):

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. Inside the subshell, a `case` check maps `LOCATION` to the host before the token is fetched: `global` to `aiplatform.googleapis.com`, `us` / `eu` or an exact region name (letters, `-`, letters, digits) to `${LOCATION}-aiplatform.googleapis.com` (this page's `ENDPOINT_PREFIX`); any other value prints "unsupported LOCATION" and exits, so the token is sent only to these hosts. This replaces the source's `ENDPOINT_PREFIX` prefix; `LOCATION` is also used in the path (Notes).

```bash
LOCATION="LOCATION"

( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us|eu) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) echo "unsupported LOCATION" >&2; exit 1 ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
  *) echo "unsupported LOCATION" >&2; exit 1 ;;
esac
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
curl -q --fail-with-body -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/batchPredictionJobs" )
```

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. Inside the subshell, a `case` check maps `LOCATION` to the host before the token is fetched: `global` to `aiplatform.googleapis.com`, `us` / `eu` or an exact region name (letters, `-`, letters, digits) to `${LOCATION}-aiplatform.googleapis.com` (this page's `ENDPOINT_PREFIX`); any other value prints "unsupported LOCATION" and exits, so the token is sent only to these hosts. This replaces the source's `ENDPOINT_PREFIX` prefix; `LOCATION` is also used in the path (Notes).

```bash
LOCATION="LOCATION"

( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us|eu) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) echo "unsupported LOCATION" >&2; exit 1 ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
  *) echo "unsupported LOCATION" >&2; exit 1 ;;
esac
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
curl -q --fail-with-body -X GET \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/batchPredictionJobs/BATCH_JOB_ID" )
```

### Python (Google Gen AI SDK)

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): the line `# output_uri = "gs://your-bucket/your-prefix"` is un-commented, as the sample's own `TODO(developer): Update and un-comment below line` says; commented out, `output_uri` is undefined when `CreateBatchJobConfig(dest=output_uri)` runs. Also added `JobState.JOB_STATE_EXPIRED` and `JobState.JOB_STATE_PARTIALLY_SUCCEEDED` to `completed_states` and moved `JobState.JOB_STATE_PAUSED` to a branch at the top of the loop that prints the job name and stops, so a paused job is not taken for a finished one. A `MAX_WAIT_SECONDS` target and a `get()` timeout roughly bound the wait (Notes). The `job.error` check moves from inside the loop to after it, so it also runs when the job is already `JOB_STATE_FAILED` before the loop.

```python
import time

from google import genai
from google.genai.types import CreateBatchJobConfig, GetBatchJobConfig, JobState, HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
# TODO(developer): Update and un-comment below line
output_uri = "gs://your-bucket/your-prefix"

# See the documentation: https://googleapis.github.io/python-genai/genai.html#genai.batches.Batches.create
job = client.batches.create(
    model="gemini-embedding-001",
    # Source link: https://storage.cloud.google.com/cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl
    src="gs://cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl",
    config=CreateBatchJobConfig(dest=output_uri),
)
print(f"Job name: {job.name}")
print(f"Job state: {job.state}")
# Example response:
# Job name: projects/.../locations/.../batchPredictionJobs/9876453210000000000
# Job state: JOB_STATE_PENDING

# See the documentation: https://googleapis.github.io/python-genai/genai.html#genai.types.BatchJob
completed_states = {
    JobState.JOB_STATE_SUCCEEDED,
    JobState.JOB_STATE_FAILED,
    JobState.JOB_STATE_CANCELLED,
    JobState.JOB_STATE_EXPIRED,
    JobState.JOB_STATE_PARTIALLY_SUCCEEDED,
}

MAX_WAIT_SECONDS = 60 * 60
GET_TIMEOUT_SECONDS = 10
deadline = time.monotonic() + MAX_WAIT_SECONDS
while job.state not in completed_states:
    if job.state == JobState.JOB_STATE_PAUSED:
        print(f"The job is paused: {job.name}")
        break
    remaining = deadline - time.monotonic()
    if remaining <= GET_TIMEOUT_SECONDS:
        print(f"Still {job.state} at the {MAX_WAIT_SECONDS} s limit: {job.name}")
        break
    time.sleep(min(30, remaining - GET_TIMEOUT_SECONDS))
    job = client.batches.get(
        name=job.name, config=GetBatchJobConfig(http_options=HttpOptions(timeout=GET_TIMEOUT_SECONDS * 1000))
    )
    print(f"Job state: {job.state}")

if job.state == JobState.JOB_STATE_FAILED:
    print(f"Error: {job.error}")

# Example response:
# Job state: JOB_STATE_PENDING
# Job state: JOB_STATE_RUNNING
# Job state: JOB_STATE_RUNNING
# ...
# Job state: JOB_STATE_SUCCEEDED
```

### Retrieve Gemini batch output

Output JSONL files are written to the Cloud Storage output directory (`...` elisions are in the source):

```text
{"key": "id_1", "request": {...}, "response": {"tokenCount": "2", "embedding": {"values": [-0.015, 0.024, ...]}}}
{"key": "id_2", "request": {...}, "response": {"tokenCount": "3", "embedding": {"values": [-0.075, 0.031, ...]}}}
```

### Legacy models: JSONL input

```text
{"content":"Give a short description of a machine learning model:"}
{"content":"Best recipe for banana bread:"}
```

### Legacy models: create a BigQuery batch job (REST)

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```

Adapted (not in the official docs): the source's `"name": "BP_JOB_NAME",` line is removed, because `name` is output-only; `displayName` stays. The job `name` that you poll comes from the create response (Notes).

```json
{
    "displayName": "BP_JOB_NAME",
    "model": "publishers/google/models/text-embedding-005",
    "inputConfig": {
      "instancesFormat":"bigquery",
      "bigquerySource":{
        "inputUri" : "INPUT_URI"
      }
    },
    "outputConfig": {
      "predictionsFormat":"bigquery",
      "bigqueryDestination":{
        "outputUri": "OUTPUT_URI"
    }
  }
}
```

Save this body as `legacy-request.json`, a different file from the Gemini job's `request.json`, then (not in the official docs):

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The body file is `legacy-request.json` instead of the source's `request.json` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @legacy-request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" )
```

## Options / Props

### Gemini embedding batch: supported models and locations

| Model | Model ID | Supported locations |
|---|---|---|
| Gemini Embedding 001 | `gemini-embedding-001` | `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west4`, `europe-west1`, `europe-west4` |
| Gemini Embedding 2 | `gemini-embedding-2` | Global (`global`), US multi-region (`us`), EU multi-region (`eu`) |

## Notes

- Gemini embedding batch limits (from the source): "Inputs and outputs must be formatted as JSON Lines (JSONL) files stored in Cloud Storage. (BigQuery tables are not supported for Gemini embedding models.)" "Each batch job supports up to **1,000,000 rows** and an input file size of up to **1 GB**." "There are no predefined concurrency quotas. Batch jobs are dynamically scheduled based on resource availability and can remain queued for up to 72 hours, with a target turnaround time of under 24 hours."
- REST placeholders (Gemini embedding batch): `ENDPOINT_PREFIX` is "The region or multi-region prefix followed by `-` (for example, `us-central1-`, `us-`, or `eu-`). If using the `global` endpoint, leave blank (`aiplatform.googleapis.com`)."; `INPUT_URI` is the Cloud Storage URI of the input JSONL file (for example, `gs://my-bucket/path/to/input.jsonl`); `OUTPUT_URI_PREFIX` is the Cloud Storage bucket and directory prefix where output JSONL files are written (for example, `gs://my-bucket/path/to/output/`); `LOCATION` is "A supported location for the model (for example, `us-central1` for `gemini-embedding-001`, or `global`, `us`, or `eu` for `gemini-embedding-2`)"; `MODEL_ID` is the publisher model ID (`gemini-embedding-001` or `gemini-embedding-2`).
- Legacy models (`text-embedding-004`, `text-embedding-005`, `text-multilingual-embedding-002`) are "built on a different architecture than Gemini embedding models". "All stable versions of legacy text embedding models support batch inferences and are fully supported for production environments." Legacy input is a list of prompts in a BigQuery table or a JSONL file in Cloud Storage; "Each request can include up to 30,000 prompts." For legacy jobs, `INPUT_URI` is "either a BigQuery table URI or a JSONL file URI in Cloud Storage." In the BigQuery body above it must be a `bq://` table; a Cloud Storage JSONL input needs `"instancesFormat": "jsonl"` and `gcsSource.uris` instead (Discovery `BatchPredictionJobInputConfig`), as in the Gemini embedding batch body (not in the official docs).
- Corrected from the official docs: the Python sample has `# output_uri = "gs://your-bucket/your-prefix"` commented out under "TODO(developer): Update and un-comment below line"; the line is un-commented here so `output_uri` is defined. Replace the value with your own Cloud Storage prefix.
- `gemini-embedding-2` batch input: multimodal limits are in "Multimodal Embeddings API limits" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#api-limits). Configuration options: `gemini-embedding-001` in get-text-embeddings.md, `gemini-embedding-2` in the multimodal guide; batch features and quotas: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.
- Legacy BigQuery output has `content`, `predictions`, `status` columns; legacy JSONL output rows carry `instance`, `predictions[].embeddings.{statistics,values}` and `status` (the source's output samples contain `....` elisions and are not reproduced).
- Omitted: the source also shows Go, Java, Node.js, PowerShell, the full JSON response examples, and a legacy-model example curl.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Adapted from the official docs: the source's `completed_states` has `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED` and `JOB_STATE_PAUSED` only. The Discovery document (`aiplatform.v1`, `BatchPredictionJob.state`) also defines `JOB_STATE_EXPIRED` ("The job has expired."), and `JOB_STATE_PARTIALLY_SUCCEEDED` ("The job is partially succeeded, some results may be missing due to errors."); google-genai 3.6.1 has `JobState.JOB_STATE_EXPIRED` and `JobState.JOB_STATE_PARTIALLY_SUCCEEDED`. Both are terminal, and without them the loop polls an ended job forever. Neither is a success: check the final state, and for a partial success check the failed items, before you use the results. `JOB_STATE_PAUSED` is removed from the set, because a paused job "has been stopped, and can be resumed" (Discovery) and isn't complete; the loop stops on it with its own message, so it doesn't poll a paused job forever. The `batchPredictionJobs` resource has no resume method in the Discovery document (its methods are `cancel`, `create`, `delete`, `get` and `list`), so the example doesn't show one.
- Adapted from the official docs: the source saves both the Gemini job body and the legacy-model BigQuery body as `request.json`; the legacy example uses `legacy-request.json`, so running the sections in order does not resubmit the Gemini job body.
- Corrected from the official docs: the source's legacy BigQuery body sets both `"name"` and `"displayName"`. In the Discovery document (`aiplatform.v1`), `BatchPredictionJob.name` is "Output only. Resource name of the BatchPredictionJob." and `displayName` is "Required. The user-defined name of this BatchPredictionJob."; the body keeps only `displayName`, and the `name` for polling comes from the create response.
- Source inconsistency, kept as written: for Gemini embedding models the batch inference page says "each project supports up to 10,000 concurrent batch jobs in the queue", while the Gemini embedding batch page says "There are no predefined concurrency quotas." How they relate is not settled.
- Source inconsistency, kept as written: this page's `ENDPOINT_PREFIX` gives multi-region hosts as "`us-`, or `eu-`" (`us-aiplatform.googleapis.com`), while the Priority PayGo page says "For REST requests, you must also replace the `aiplatform.googleapis.com` hostname with `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo). The batch pages give no `rep.googleapis.com` host, so the examples follow this page (`us-aiplatform.googleapis.com` / `eu-aiplatform.googleapis.com`); check the batch API's locations page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations) before you use a multi-region endpoint.
- Adapted from the official docs: the source builds the host as `ENDPOINT_PREFIXaiplatform.googleapis.com`; the examples choose the whole host name from `LOCATION` with a `case` check inside the subshell (`global`, `us`, `eu` or exactly lowercase letters, `-`, lowercase letters, digits, otherwise stop), so the access token goes only to those Google API hosts. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Adapted from the official docs: each `get()` starts about `GET_TIMEOUT_SECONDS` before `MAX_WAIT_SECONDS` (1 hour) ends, with that `HttpOptions.timeout`; the hour is approximate, as the timeout applies per httpx phase and a late `sleep()` wake-up can start a `get()` after it. Then it prints the last state and `job.name` (a timed-out `get()` raises). The job keeps running; to resume, run `job = client.batches.get(name="PRINTED_JOB_NAME")`, reset `deadline = time.monotonic() + MAX_WAIT_SECONDS`, and run the loop again.

## Related

- [get-text-embeddings.md](./get-text-embeddings.md)
- [task-types.md](./task-types.md)
- [embeddings.md](./embeddings.md)
