---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions
---

# Get online inferences

Get online (real-time) inferences from custom trained models with the Google Cloud CLI or the Agent Platform API. Four request types exist: `predict`, `rawPredict`, `explain` and `invoke`.

## Signature / Usage

### Format instances as JSON

The `instances` field of the request body is a JSON array of instances. The accepted form of each instance depends on the model: the source's general rules and its TensorFlow and XGBoost formats differ (Notes).

```json
{"instances": [
  {"values": [1, 2, 3, 4], "key": 1},
  {"values": [5, 6, 7, 8], "key": 2}
]}
```

Other TensorFlow request shapes (the first is a request body template, not valid JSON):

```text
{
  "instances": [
    <value>|<simple/nested list>|<object>,
    ...
  ]
}
```

XGBoost: zero is `0.0`, a missing feature is `"NaN"`:

```json
{"instances": [[0.0, 1.1, "NaN"]]}
```

Response body:

```text
{
  "predictions": [
    {
      object
    }
  ],
  "deployedModelId": string
}
```

On failure of any instance the response contains a single error entry instead of inferences:

This form is from the guide; Discovery does not define it (Notes). Check the HTTP status separately from this body.

```text
{
  "error": string
}
```

### Predict on a shared public endpoint (gcloud)

Write the request to `request.json`:

```text
{
 "instances": INSTANCES
}
```

Adapted (not in the official docs): added `--project=PROJECT_ID` (Notes).

```bash
gcloud ai endpoints predict ENDPOINT_ID \
  --region=LOCATION_ID \
  --project=PROJECT_ID \
  --json-request=request.json
```

### Predict (REST)

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict
```

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict" )
```

```text
{
  "predictions": PREDICTIONS,
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

### Predict on a dedicated public endpoint (Python)

```text
endpoint.predict(instances=instances, use_dedicated_endpoint=True)
```

### Raw inference (gcloud)

Adapted (not in the official docs): added `--project=PROJECT_ID`, and the request body is read from `raw-request.json` (save it there first) (Notes).

```bash
[ -s raw-request.json ] || { echo "raw-request.json is missing or empty" >&2; false; } &&
 gcloud ai endpoints raw-predict ENDPOINT_ID \
     --region=LOCATION_ID \
     --project=PROJECT_ID \
     --request=@raw-request.json
```

With an image file and the matching `Content-Type` header:

Adapted (not in the official docs): added `--project=PROJECT_ID` (Notes).

```bash
 gcloud ai endpoints raw-predict ENDPOINT_ID \
     --region=LOCATION_ID \
     --project=PROJECT_ID \
     --http-headers=Content-Type=image/jpeg \
     --request=@image.jpeg
```

### Explanation (gcloud)

Adapted (not in the official docs): added `--project=PROJECT_ID` (Notes).

```bash
gcloud ai endpoints explain ENDPOINT_ID \
  --region=LOCATION_ID \
  --project=PROJECT_ID \
  --json-request=request.json
```

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:explain
```

### Invoke (Python, dedicated endpoint, Preview)

Adapted (not in the official docs): the source sample has no import lines although it uses `Dict`, `Any`, `aiplatform` and `json`; the imports were added (`aiplatform` is `google.cloud.aiplatform`, whose `Endpoint.invoke(request_path, body, headers, deployed_model_id=None, stream=False, timeout=None)` is defined in google-cloud-aiplatform 2.10.0).

```python
import json
from typing import Any, Dict

from google.cloud import aiplatform


def invoke_tabular_sample(
    project: str,
    location: str,
    endpoint_id: str,
    request_path: str,
    http_request_body: Dict[str, Any],
    stream: bool = False,
):
    aiplatform.init(project=project, location=location)

    dedicated_endpoint = aiplatform.Endpoint(endpoint_id)
    if stream:
        for chunk in dedicated_endpoint.invoke(
            request_path=request_path,
            body=json.dumps(http_request_body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            stream=True,
        ):
            print(chunk)
    else:
        response = dedicated_endpoint.invoke(
            request_path=request_path,
            body=json.dumps(http_request_body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        print(response)
```

## Options / Props

### gcloud flags

| Name | Type | Default | Description |
|---|---|---|---|
| `--json-request` | — | — | File with the request JSON (`predict`, `explain`). |
| `--request` | — | — | Raw request contents; `@file` reads a file (`raw-predict`). |
| `--http-headers` | — | — | `HEADER=VALUE` pairs for `raw-predict`. |
| `--deployed-model-id` | — | — | Optional (`explain`): target a specific `DeployedModel` on the endpoint. |

## Notes

- Request types:
  - Inference request: REST method: `predict`; Description: Online inference with the documented JSON input format
  - Raw inference request: REST method: `rawPredict`; Description: Arbitrary HTTP payload. Use for custom containers with non-standard requests/responses, lower latency (skips serialization and forwards directly to the inference container), or NVIDIA Triton
  - Explanation request: REST method: `explain`; Description: Same request format as `predict`; responses add feature attributions. Requires the `Model` configured for Vertex Explainable AI
  - Invoke request: REST method: `invoke`; Description: Forwards an arbitrary request to the model server (`/invoke/foo/bar` is forwarded as `/foo/bar`). Public preview; HTTP calls on dedicated endpoints only
- Source inconsistency: the "Format instances as JSON strings" section says "The top level of instance data must be a JSON object" and "You may not mix string and numerical values.", while the same page gives the TensorFlow format `<value>|<simple/nested list>|<object>` and the XGBoost example `{"instances": [[0.0, 1.1, "NaN"]]}`. The section also says instances "can be either plain lists of values or members of a JSON object", and the TensorFlow section says "The structure of each element of the instances list is determined by your model's input definition." The source does not say which text takes precedence, so it does not resolve the conflict. All are kept as written, and the general rules are not a validator for every model.
- Input rules (the first three are the source's general rules; see the Source inconsistency line above):
  - Top level of an instance: JSON object (dictionary of key-value pairs)
  - Values: Strings, numbers or lists; JSON objects can't be embedded
  - Lists: Only items of the same type; no mixing strings and numbers
  - Python SDK: Pass the list of instances without the `instances` field
  - Binary data (TensorFlow only): Base64-encode as a JSON object with the single key `b64`; name binary input/output tensor aliases ending with `_bytes`
  - XGBoost: Sparse representation is not supported; zero as `0.0`, missing as `"NaN"`
  - PyTorch prebuilt container: TorchServe default handlers expect each instance wrapped in a `data` field
  - Custom containers: Input must be JSON; an additional `parameters` field is available
- Dedicated endpoint APIs and gRPC:
  - Supported APIs: Predict, RawPredict, StreamRawPredict, Chat Completion (Gemini Enterprise Agent Platform Model Garden only), Invoke
  - Protocols: HTTP and gRPC (`Invoke`: HTTP only); the `x-vertex-ai-endpoint-id` header is mandatory for gRPC
  - URL path: `dedicatedEndpointDns` (REST) or `Endpoint.dedicated_endpoint_dns` (Python SDK)
  - Source inconsistency: the source says "a new URL path"; the REST field is "DNS of the dedicated endpoint", format `https://{endpoint_id}.{region}-{uid}.prediction.vertexai.goog`.
- Raw inference response headers:
  - `X-Vertex-AI-Endpoint-Id`: ID of the `Endpoint` that served this inference
  - `X-Vertex-AI-Deployed-Model-Id`: ID of the Endpoint's `DeployedModel` that served this inference
- Preview: "Send an online invoke request" is subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- A custom container whose requests or responses differ from the guidelines isn't compatible with Vertex Explainable AI or Gemini Enterprise Agent Platform Model Monitoring.
- Not copied: the PyTorch request sample (it has a stray comma and is not valid JSON), the TensorFlow CSV and base64 examples (their escaping and `...` elisions are not reproducible as valid blocks), the Java and Node.js predict samples (the Java block in the twin is corrupted), and PowerShell / Python predict, raw-predict and explain samples.
- The raw gcloud blocks end with a whitespace-only line in the source; that line is not copied.
- The dedicated-endpoint `endpoint.predict(...)` line is a fragment in the source (it defines neither `endpoint` nor `instances`; `Endpoint.predict` takes `use_dedicated_endpoint` in google-cloud-aiplatform 2.10.0), so it is shown as text.
- Corrected from the official docs: the invoke sample (`def invoke_tabular_sample(` with `http_request_body: Dict[str, Any]`, `aiplatform.init(...)` and `json.dumps(...)`) had no imports; `import json`, `from typing import Any, Dict` and `from google.cloud import aiplatform` were added.
- Source inconsistency: the guide's `predict` failure body is `{"error": string}`, but Discovery `PredictResponse` has no `error`; neither states an HTTP error format.
- Online inference over a shared endpoint is limited to 60 seconds and 1.5 MB payloads; see `choose-endpoint-type.md`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the source's gcloud commands on this page have no `--project`, so they act on the active gcloud configuration's project; the examples name `--project=PROJECT_ID`. `--request=@raw-request.json` replaces the inline `REQUEST`, so quotes and `$(...)` in the body never reach the shell (gcloud 593.0.0: "the rest should be a file name to read the request from").

## Related

- [deploy-model-api.md](./deploy-model-api.md)
- [choose-endpoint-type.md](./choose-endpoint-type.md)
- [using-dedicated-endpoints.md](./using-dedicated-endpoints.md)
- [get-predictions.md](./get-predictions.md)
