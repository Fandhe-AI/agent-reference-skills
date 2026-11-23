---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery
---

# Batch inference from BigQuery

Get Gemini batch inferences with BigQuery tables as input and output: prepare a table with a `request` column, submit a job (console, Google Gen AI SDK or REST), monitor it, and read results from the output table.

## Signature / Usage

### 1. Prepare inputs

Data access (not in the official docs): the source's `roles/bigquery.user` grant to a service account is not shown here (Notes). In Discovery (`aiplatform.v1`), a job runs as the account in `BatchPredictionJob.serviceAccount` if you set it; "If not specified, a system generated one will be used, which has minimal permissions", and this page doesn't support a custom service account (Corrected line in Notes). The access control page lists a Vertex AI Batch Prediction Service Agent role (`roles/aiplatform.batchPredictionServiceAgent`, "Vertex AI Batch Prediction Service Agent for serving batch prediction requests.") whose permissions include `bigquery.tables.getData` and `bigquery.tables.updateData`, with the warning "Do not grant service agent roles to any principals except service agents." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control). The IAM service agents reference gives that agent as `service-PROJECT_NUMBER@gcp-sa-vertex-bp.iam.gserviceaccount.com` and the primary AI Platform Service Agent as `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` (https://docs.cloud.google.com/iam/docs/service-agents); the source doesn't say which one a Gemini BigQuery batch job uses, so treat them only as candidates. To find the principal (not in the official docs for batch), run a small test job first; if it fails with a permission error, find the access-denied entry in Cloud Audit Logs and read `protoPayload.authenticationInfo.principalEmail` ("The email address of the authenticated user (or service account on behalf of third party principal) making the request.", https://docs.cloud.google.com/logging/docs/reference/audit/auditlog/rest/Shared.Types/AuditLog) and `methodName`. If the denied method is the job creation itself, that principal is the caller: check its permission to create batch jobs. If it is a data access by the created job, match `resourceName` and `methodName` to the job's input or output, then grant only that principal read access on the input table and, for the output, create and write access on the BigQuery dataset, or, for JSONL output to Cloud Storage, permission to create objects (`storage.objects.create`, which that service agent role includes) in the bucket, also in another project.

A `request` column is required and must be valid JSON matching a `GenerateContentRequest`. The source's example input row is a `GenerateContentRequest` with one user content ("Give me a recipe for banana bread.") and a system instruction ("You are a chef.").

### 2. Submit a job (REST)

Method `projects.locations.batchPredictionJobs.create`:

```text
POST https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```

```json
{
  "displayName": "my-bigquery-batch-inference-job",
  "model": "MODEL_PATH",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat": "OUTPUT_FORMAT",
    "DESTINATION": {
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  }
}
```

Save the body as `request.json`, then:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` instead of `ENDPOINT_PREFIX`; unless the value is `global` or exactly letters, `-`, letters, digits (such as `us-central1`), the command stops before the token fetch (Notes).

```bash
LOCATION="LOCATION"
API_HOST=
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
( set +x; set +a; unset TOKEN; [ -n "$API_HOST" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/batchPredictionJobs" )
```

### Submit and poll (Python, Google Gen AI SDK)

Before you run this example (not in the official docs for this page): `genai.Client()` connects to Agent Platform only when the environment selects it. Set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`, as the official SDK setup does ("Set environment variables to use the Google Gen AI SDK with Vertex AI", https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview), and set up Application Default Credentials, for example with `gcloud auth application-default login` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth). The google-genai 3.6.1 `Client` docstring says Agent Platform users can define "`GOOGLE_GENAI_USE_ENTERPRISE=true`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` environment variables"; the SDK also reads the older `GOOGLE_GENAI_USE_VERTEXAI`.

Tuned models (not in the official docs for this page): the batch inference page says "Batch inference is not supported for tuned Gemini 3 and later models." and "It doesn't support the global endpoint for tuned Gemini models." (see [batch-inference.md](./batch-inference.md)), so use a tuned model of an earlier generation, in its region, for the tuned-model line below and for the REST `MODEL_PATH`.

The sample reads the source's sample table `bq://storage-samples.generative_ai.batch_requests_for_multimodal_input`; replace `src` with your prepared input table, and set `GOOGLE_CLOUD_LOCATION` to the region of both the input and the output dataset (not in the official docs).

Adapted (not in the official docs): the `output_uri` line, which the source leaves commented out under "TODO(developer): Update and un-comment below line", is un-commented so that `output_uri` is defined (replace the table name with your own); the example-response comment lines after the polling loop are left out. Also added `JobState.JOB_STATE_EXPIRED` and `JobState.JOB_STATE_PARTIALLY_SUCCEEDED` to `completed_states` and moved `JobState.JOB_STATE_PAUSED` to a branch at the top of the loop that prints the job name and stops, so a paused job is not taken for a finished one. A `MAX_WAIT_SECONDS` target and a `get()` timeout roughly bound the wait (Notes). The commented tuned-model line `# model="projects/{PROJECT_ID}/locations/{LOCATION}/models/{MODEL_ID}` gets its missing closing quote and a trailing comma, so it can replace the `model=` line as is (replace the `{...}` placeholders).

```python
import time

from google import genai
from google.genai.types import CreateBatchJobConfig, GetBatchJobConfig, HttpOptions, JobState

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# TODO(developer): Update and un-comment below line
output_uri = f"bq://your-project.your_dataset.your_table"

job = client.batches.create(
    # To use a tuned model, set the model param to your tuned model using the following format:
    # model="projects/{PROJECT_ID}/locations/{LOCATION}/models/{MODEL_ID}",
    model="gemini-3.5-flash",
    src="bq://storage-samples.generative_ai.batch_requests_for_multimodal_input",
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
```

### 3. Monitor (REST)

Use `projects.locations.batchPredictionJobs.get` and read the `completionStats` field (type `CompletionStats`; Discovery `aiplatform.v1`: "Statistics on completed and failed prediction instances."):

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. It reuses `LOCATION` and rebuilds the host with the same check.

```bash
( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "$API_HOST" ] || exit 1
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/batchPredictionJobs/BATCH_JOB_ID" )
```

### 4. Retrieve output

Successful row (`response` column):

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "In a medium bowl, whisk together the flour, baking soda, baking powder."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.14057204,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.14270912
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 8,
    "candidatesTokenCount": 396,
    "totalTokenCount": 404
  }
}
```

## Notes

- REST replacements: `LOCATION` (a supported region that matches the input and output datasets, because "The dataset must be located in the same region as the batch inference job. Multi-region datasets are not supported."; the source also allows `global` with a blank `ENDPOINT_PREFIX`, but doesn't say how that meets this rule, so a region is the reliable choice; Adapted, see Notes); `PROJECT_ID`; `MODEL_PATH` (a publisher model name such as `publishers/google/models/gemini-3.5-flash`, or the tuned model's full resource name `projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID` (the source says "tuned endpoint name"; Corrected, Notes), within the tuned-model limits stated before the Python example); `INPUT_URI` (a BigQuery table such as `bq://myproject.mydataset.input_table` in the same region as the job; multi-region datasets are not supported); `OUTPUT_FORMAT` (`bigquery`, or `jsonl` for a Cloud Storage bucket); `DESTINATION` (`bigqueryDestination` or `gcsDestination`); `OUTPUT_URI_FIELD_NAME` (`outputUri` for BigQuery, `outputUriPrefix` for Cloud Storage); `OUTPUT_URI` (a BigQuery table such as `bq://myproject.mydataset.output_result` in the same region as the job, or `gs://mybucket/path/to/output`).
- Job states: `JOB_STATE_PENDING` (queued for capacity, up to 72 hours before entering the running state); `JOB_STATE_RUNNING` (input validated, the batch is being run); `JOB_STATE_SUCCEEDED` (completed, results ready); `JOB_STATE_FAILED` (input failed validation, or couldn't complete within 24 hours after entering `RUNNING`); `JOB_STATE_CANCELLING`; `JOB_STATE_CANCELLED`.
- Adapted from the official docs: the Python sample has `# output_uri = f"bq://your-project.your_dataset.your_table"` commented out, so `output_uri` is undefined when `CreateBatchJobConfig(dest=output_uri)` runs; the line is un-commented, as the sample's own TODO comment instructs.
- Don't use `response` or `status` as input column names; they are reserved for job outcome. Other columns (except array, struct, range, datetime, geography types) are ignored for generation but copied to the output table.
- The job and the table must be in the same region. Custom service account, live progress, CMEK and VPC Service Controls reports are not supported.
- For succeeded rows the model response is in the `response` column; otherwise error details are in the `status` column. Example failed request `{"contents":[{"parts":[{"text":"Explain how AI works in a few words."}],"role":"tester"}]}` (Adapted: `parts` is an array, so only `role` is invalid) returned `Bad Request` with "Please use a valid role: user, model.".
- Resume (for failed, cancelled or expired jobs only, not paused ones): if a job fails, is cancelled or expires, create a new job supplying the previous Cloud Storage output file or BigQuery output table as input; only incomplete or failed requests are processed and results are merged. The system doesn't validate whether the output file was modified before resuming.
- The Python sample is the source block through the polling loop; the `# Example response:` comment lines inside it (with the source's own `...`) are part of the source code.
- The source also shows Console steps, PowerShell, a REST response sample, and a Python `client.batches.get` sample (omitted: its indentation is inconsistent in the source).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Adapted from the official docs: the source's `completed_states` has `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED` and `JOB_STATE_PAUSED` only. The Discovery document (`aiplatform.v1`, `BatchPredictionJob.state`) also defines `JOB_STATE_EXPIRED` ("The job has expired."), and `JOB_STATE_PARTIALLY_SUCCEEDED` ("The job is partially succeeded, some results may be missing due to errors."); google-genai 3.6.1 has `JobState.JOB_STATE_EXPIRED` and `JobState.JOB_STATE_PARTIALLY_SUCCEEDED`. Both are terminal, and without them the loop polls an ended job forever. Neither is a success: check the final state, and for a partial success check the failed items, before you use the results. `JOB_STATE_PAUSED` is removed from the set, because a paused job "has been stopped, and can be resumed" (Discovery) and isn't complete; the loop stops on it with its own message, so it doesn't poll a paused job forever. The `batchPredictionJobs` resource has no resume method in the Discovery document (its methods are `cancel`, `create`, `delete`, `get` and `list`), so the example doesn't show one.
- Adapted from the official docs: the source's commented `# model="projects/{PROJECT_ID}/locations/{LOCATION}/models/{MODEL_ID}` line has no closing quote and no trailing comma; both are added.
- Corrected from the official docs: `projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID` is a Model resource name, not an endpoint name or ID; Discovery `BatchPredictionJob.model` is "The name of the Model resource that produces the predictions via this job" and "Exactly one of model, unmanaged_container_model, or endpoint must be set."
- Adapted from the official docs: the source's `MODEL_PATH` example is `publishers/google/models/gemini-2.0-flash-001`; the model versions page lists `gemini-2.0-flash` under "Retired models" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions), so the example uses `publishers/google/models/gemini-3.5-flash`, a model that the batch inference page lists among the Gemini models that support batch inference ("Gemini 3.5 Flash", https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference).
- Corrected from the official docs: the source's step 1 says "Your service account must have have appropriate BigQuery permissions. To grant the service account the BigQuery User role" and runs `gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" --role="roles/bigquery.user"`, while the same page says "Custom Service account, live progress, CMEK, and VPCSC reports are not supported." The command is removed because the job runs as the system-generated account, not that service account. The failed-request example's `"parts":{...}` object is written as an array.
- Adapted from the official docs: the source's replacements are `ENDPOINT_PREFIX` "The region of the model resource followed by `-`. For example, `us-central1-`. If using the global endpoint, leave blank." and `LOCATION` "A region that supports Gemini models. If using the global endpoint, enter `global`."; the REST replacements above prefer a region for that reason. The commands pick the host from `LOCATION` with a `case` check: `global`, or exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Adapted from the official docs: each `get()` starts about `GET_TIMEOUT_SECONDS` before `MAX_WAIT_SECONDS` (1 hour) ends, with that `HttpOptions.timeout`; the hour is approximate, as the timeout applies per httpx phase and a late `sleep()` wake-up can start a `get()` after it. Then it prints the last state and `job.name` (a timed-out `get()` raises). The job keeps running; to resume, run `job = client.batches.get(name="PRINTED_JOB_NAME")`, reset `deadline = time.monotonic() + MAX_WAIT_SECONDS`, and run the loop again.

## Related

- [batch-inference.md](./batch-inference.md)
