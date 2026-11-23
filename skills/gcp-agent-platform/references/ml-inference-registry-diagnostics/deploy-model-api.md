---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api
---

# Deploy a model with gcloud or the API

To deploy a model to a public endpoint with the gcloud CLI or the API, get the ID of an existing endpoint and then deploy the model to it. A deployed model gets an ID that distinguishes it from other models on the endpoint.

## Signature / Usage

Display names may repeat (the `Endpoint` schema does not require them to be unique), so each listing below keeps `ENDPOINT_ID` only for one public endpoint with that exact name and no `deployedModels`, and the deploy commands stop without it. If names repeat or for a traffic split, identify the target by its full resource name (`name`), check its `deployedModels` with `gcloud ai endpoints describe ENDPOINT_ID --region=LOCATION_ID --project=PROJECT_ID`, and set `ENDPOINT_ID` yourself. After a failed `create`, these listings can still return an older public endpoint with the same name: if you just created the endpoint, use the ID from that result, and for a private endpoint use the checked steps on using-private-endpoints.md. Not in the official docs: the check and deploy are separate calls and `DeployModelRequest` (Discovery: only `deployedModel`, `trafficSplit`) has no `etag`, so the check cannot rule out a concurrent deploy; use a new endpoint that only this flow deploys to, and coordinate shared-endpoint deployments outside these examples.

### Get the endpoint ID (gcloud)

Adapted (not in the official docs): added `--project=PROJECT_ID`; `--format=json` and `jq --arg` replace the filter, so `ENDPOINT_ID` is set only for one public `displayName` match with no models. The name is read from `endpoint-name.txt` (save it there first) (Notes).

```bash
ENDPOINT_ID=$(set -o pipefail; endpoint_name=$(cat endpoint-name.txt) && [ -n "$endpoint_name" ] &&
  gcloud ai endpoints list \
      --region=LOCATION_ID \
      --project=PROJECT_ID \
      --format=json |
  jq -er --arg n "$endpoint_name" '[.[] | select(.displayName == $n and .network == null and .privateServiceConnectConfig == null and (.enablePrivateServiceConnect | not))] |
    if length == 1 and (.[0].deployedModels // [] | length) == 0 then .[0].name | split("/")[-1] else empty end') &&
[ -n "$ENDPOINT_ID" ] ||
{ echo "expected one public endpoint with that name and no deployed model" >&2; ENDPOINT_ID=; false; }
```

### Get the endpoint ID (REST)

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The name is read from `endpoint-name.txt` (save it there first). It sends no server-side filter: it reads every page (at most 100), and `ENDPOINT_ID` is kept only for one public `displayName` match with no models; a failed page, a repeated `nextPageToken` or the limit stops with no ID (Notes).

```bash
ENDPOINT_ID=$( set +x; set +a; endpoint_name=$(cat endpoint-name.txt) && [ -n "$endpoint_name" ] || exit 1
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
FOUND=; PAGE_TOKEN=; SEEN=' '; PAGES=0
while :; do
  PAGES=$((PAGES + 1)); [ "$PAGES" -le 100 ] || exit 1
  BODY=$(curl -q -sS --fail-with-body --get \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     ${PAGE_TOKEN:+--data-urlencode} ${PAGE_TOKEN:+"pageToken=$PAGE_TOKEN"} \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints") || exit 1
  HIT=$(printf '%s' "$BODY" | jq -er --arg n "$endpoint_name" 'objects | [.endpoints[]? | select(.displayName == $n and .network == null and .privateServiceConnectConfig == null and (.enablePrivateServiceConnect | not))] |
    if length > 1 or (.[0].deployedModels // [] | length) > 0 then error("duplicate or serving endpoint") else .[0].name // "" | sub(".*/"; "") end') || exit 1
  if [ -n "$HIT" ]; then [ -z "$FOUND" ] || exit 1; FOUND=$HIT; fi
  PAGE_TOKEN=$(printf '%s' "$BODY" | jq -er '.nextPageToken // ""') || exit 1
  [ -n "$PAGE_TOKEN" ] || break
  case "$SEEN" in (*" $PAGE_TOKEN "*) exit 1 ;; esac
  SEEN="$SEEN$PAGE_TOKEN "
done
printf '%s\n' "$FOUND" ) &&
[ -n "$ENDPOINT_ID" ] ||
{ echo "expected one public endpoint with that name and no deployed model" >&2; ENDPOINT_ID=; false; }
```

The list response:

```json
{
  "endpoints": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints/ENDPOINT_ID",
      "displayName": "ENDPOINT_NAME",
      "etag": "AMEw9yPz5pf4PwBHbRWOGh0PcAxUdjbdX2Jm3QO_amguy3DbZGP5Oi_YUKRywIE-BtLx",
      "createTime": "2020-04-17T18:31:11.585169Z",
      "updateTime": "2020-04-17T18:35:08.568959Z"
    }
  ]
}
```

### Deploy the model (gcloud)

Deploys without GPUs and without splitting traffic between multiple `DeployedModel` resources. `--traffic-split=0=100` sends 100% of the traffic that the endpoint receives to the new `DeployedModel` (temporary ID `0`), so use this command only on an endpoint with no existing traffic. For an endpoint that is already serving, use the split example below instead.

Adapted (not in the official docs): added `--project=PROJECT_ID`, the display name is read from `deployed-model-name.txt` (save it there first), and it stops without `ENDPOINT_ID` or a name (Notes).

```bash
deployed_model_name=$(cat deployed-model-name.txt) && [ -n "$deployed_model_name" ] ||
{ echo "deployed-model-name.txt is missing or empty" >&2; false; } &&
gcloud ai endpoints deploy-model "${ENDPOINT_ID:?no unique endpoint}" \
  --region=LOCATION_ID \
  --project=PROJECT_ID \
  --model=MODEL_ID \
  --display-name="$deployed_model_name" \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=100
```

If the endpoint already has `DeployedModel` resources, split traffic, for example 20% to the new model and 80% to an older one. This example applies only to an endpoint whose sole deployed model is `OLD_DEPLOYED_MODEL_ID`: the split overwrites the endpoint's `trafficSplit`, and "If a DeployedModel's ID is not listed in this map, then it receives no traffic." On an endpoint with several, read the current `trafficSplit` with `gcloud ai endpoints describe` and list every deployed model to keep in `--traffic-split`.

Adapted (not in the official docs): removed a stray space after the line-continuation backslash on the `--display-name` line (it breaks the continuation in bash). Also added `--project=PROJECT_ID`, the display name is read from `deployed-model-name.txt` (save it there first), and it stops without `ENDPOINT_ID` or a name (Notes).

```bash
deployed_model_name=$(cat deployed-model-name.txt) && [ -n "$deployed_model_name" ] ||
{ echo "deployed-model-name.txt is missing or empty" >&2; false; } &&
gcloud ai endpoints deploy-model "${ENDPOINT_ID:?no unique endpoint}" \
  --region=LOCATION_ID \
  --project=PROJECT_ID \
  --model=MODEL_ID \
  --display-name="$deployed_model_name" \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=20,OLD_DEPLOYED_MODEL_ID=80
```

### Deploy the model (REST)

Request URL (`POST`):

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```

For the empty endpoint above, use `"trafficSplit": {"0": 100}` without the `DEPLOYED_MODEL_ID_*` keys. For a serving endpoint, read the current `trafficSplit` with `gcloud ai endpoints describe`, include every deployed model to keep, and make the values total 100: the request overwrites the endpoint's `trafficSplit`, and "If a DeployedModel's ID is not listed in this map, then it receives no traffic."

Adapted (not in the official docs): removed the trailing commas after the `dedicatedResources` and `trafficSplit` objects, which are not valid JSON; `ACCELERATOR_COUNT` (an integer) is unquoted; the `*_COUNT` / traffic placeholders are replaced by numbers before sending. The model path uses `PROJECT_ID` and `LOCATION_ID`, as the request URL does (Notes).

```text
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "dedicatedResources": {
       "machineSpec": {
         "machineType": "MACHINE_TYPE",
         "acceleratorType": "ACCELERATOR_TYPE",
         "acceleratorCount": ACCELERATOR_COUNT
       },
       "minReplicaCount": MIN_REPLICA_COUNT,
       "maxReplicaCount": MAX_REPLICA_COUNT,
       "requiredReplicaCount": REQUIRED_REPLICA_COUNT
     }
  },
  "trafficSplit": {
    "0": TRAFFIC_SPLIT_THIS_MODEL,
    "DEPLOYED_MODEL_ID_1": TRAFFIC_SPLIT_MODEL_1,
    "DEPLOYED_MODEL_ID_2": TRAFFIC_SPLIT_MODEL_2
  }
}
```

Save the body as `request.json` and run:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. It stops without `ENDPOINT_ID`.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/${ENDPOINT_ID:?no unique endpoint}:deployModel" )
```

The response is a long-running operation:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-19T17:53:16.502088Z",
      "updateTime": "2020-10-19T17:53:16.502088Z"
    }
  }
}
```

This only starts the deployment: use `name` to view its status (Notes), and send predictions only after `done` is `true` with no `error` (Discovery `GoogleLongrunningOperation`).

### Deploy the model (Python)

Adapted (not in the official docs): the source sample has no import lines although it uses `Optional`, `Dict`, `Sequence`, `Tuple`, `aiplatform` and `explain`; the imports were added (`from google.cloud import aiplatform` as in the source's endpoint-list sample, `explain` from `google.cloud.aiplatform.explain` in google-cloud-aiplatform 2.10.0).

```python
from typing import Dict, Optional, Sequence, Tuple

from google.cloud import aiplatform
from google.cloud.aiplatform import explain


def deploy_model_with_dedicated_resources_sample(
    project,
    location,
    model_name: str,
    machine_type: str,
    endpoint: Optional[aiplatform.Endpoint] = None,
    deployed_model_display_name: Optional[str] = None,
    traffic_percentage: Optional[int] = 0,
    traffic_split: Optional[Dict[str, int]] = None,
    min_replica_count: int = 1,
    max_replica_count: int = 1,
    accelerator_type: Optional[str] = None,
    accelerator_count: Optional[int] = None,
    explanation_metadata: Optional[explain.ExplanationMetadata] = None,
    explanation_parameters: Optional[explain.ExplanationParameters] = None,
    metadata: Optional[Sequence[Tuple[str, str]]] = (),
    sync: bool = True,
):
    """
    model_name: A fully-qualified model resource name or model ID.
          Example: "projects/123/locations/us-central1/models/456" or
          "456" when project and location are initialized or passed.
    """

    aiplatform.init(project=project, location=location)

    model = aiplatform.Model(model_name=model_name)

    # The explanation_metadata and explanation_parameters should only be
    # provided for a custom trained model and not an AutoML model.
    model.deploy(
        endpoint=endpoint,
        deployed_model_display_name=deployed_model_display_name,
        traffic_percentage=traffic_percentage,
        traffic_split=traffic_split,
        machine_type=machine_type,
        min_replica_count=min_replica_count,
        max_replica_count=max_replica_count,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        explanation_metadata=explanation_metadata,
        explanation_parameters=explanation_parameters,
        metadata=metadata,
        sync=sync,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    return model
```

## Notes

- Placeholders:
  - `LOCATION_ID`: The region where you are using Agent Platform
  - `PROJECT_ID`: Your project ID
  - `PROJECT_NUMBER`: Your project's automatically generated project number
  - `ENDPOINT_NAME`: The display name for the endpoint (the shell examples read it from `endpoint-name.txt`)
  - `ENDPOINT_ID`: The ID for the endpoint
  - `MODEL_ID`: The ID for the model to be deployed
  - `DEPLOYED_MODEL_NAME`: A name for the `DeployedModel`; you can use the display name of the `Model` (the gcloud examples read it from `deployed-model-name.txt`)
  - `MIN_REPLICA_COUNT`: Minimum number of nodes. The node count can be increased or decreased as required by the inference load, up to the maximum and never fewer than this number. REST: must be greater than or equal to 1
  - `MAX_REPLICA_COUNT`: Maximum number of nodes. If you omit `--max-replica-count` in gcloud, the maximum is set to the value of `--min-replica-count`
  - `REQUIRED_REPLICA_COUNT`: Optional (REST). Required number of nodes for the deployment to be marked successful; at least 1 and at most the minimum number of nodes; default is the minimum number of nodes
  - `MACHINE_TYPE`: Optional (REST). Machine resources for each node; default `n1-standard-2`
  - `ACCELERATOR_TYPE`: Type of accelerator attached; optional if `ACCELERATOR_COUNT` is unspecified or zero; not recommended for AutoML models or custom-trained models using non-GPU images
  - `ACCELERATOR_COUNT`: Optional. Accelerators per replica; zero or unspecified for AutoML models or custom-trained models using non-GPU images
  - `TRAFFIC_SPLIT_THIS_MODEL`: Percentage of endpoint traffic routed to the model being deployed; defaults to 100; all percentages must add up to 100
  - `DEPLOYED_MODEL_ID_N`: Optional. If other models are deployed, update their traffic split so all add up to 100
  - `TRAFFIC_SPLIT_MODEL_N`: Traffic split percentage for that deployed model ID key
  - `OLD_DEPLOYED_MODEL_ID`: ID of the existing `DeployedModel` (gcloud traffic split example)
- The deploy request is a long-running operation; use the operation name to view status or cancel it (see "Working with long-running operations" in the Agent Platform docs). The Python sample awaits it with `model.wait()`. That official call is unconditional and "blocks until all futures are complete" (google-cloud-aiplatform 2.10.0), so this sample waits for completion even with `sync=False`.
- Deploying creates billed compute resources; try it in a disposable project first and undeploy when finished.
- Adapted from the official docs: display names are not unique, so instead of reading an ID from the source's `--filter=display_name=ENDPOINT_NAME` list, the examples compare `displayName` with `jq --arg` and skip endpoints that set `network` or a Private Service Connect field, and stop on `deployedModels`; the REST form reads all pages, with a limit of 100 that is not from the docs. Needs `jq`. Display names are free text, so they are read from `endpoint-name.txt` and `deployed-model-name.txt` through a quoted variable, so spaces, apostrophes and `$(...)` in the name stay literal. Project, region, network and numeric IDs stay placeholders because their formats are restricted.
- The source also shows PowerShell, `cmd.exe`, Java and the Python endpoint-list snippet. The Python `Endpoint.list(filter='display_name=ENDPOINT_NAME', )` sample was left out because it assigns the returned list to `endpoint` and then reads `endpoint.name`.
- The Python deploy sample is indented (not fenced) in the source; it is shown dedented.
- Corrected from the official docs: the gcloud traffic-split sample writes `--display-name=DEPLOYED_MODEL_NAME` followed by a backslash and a space, so the backslash escapes the space instead of continuing the line and bash ends the command there; the space was removed.
- Corrected from the official docs: the source quotes the `acceleratorCount` placeholder; Discovery types `MachineSpec.acceleratorCount` as `integer (int32)`.
- Corrected from the official docs: the REST request body ends the `dedicatedResources` and `trafficSplit` objects with `},` (trailing commas); the commas were removed.
- Corrected from the official docs: the Python deploy sample (`def deploy_model_with_dedicated_resources_sample(` with `Optional[aiplatform.Endpoint]` and `Optional[explain.ExplanationMetadata]`) had no imports; `from typing import Dict, Optional, Sequence, Tuple`, `from google.cloud import aiplatform` and `from google.cloud.aiplatform import explain` were added.
- Adapted from the official docs: the source's REST body writes the model as `projects/PROJECT/locations/us-central1/models/MODEL_ID` while the request URL uses `PROJECT_ID` and `LOCATION_ID`; the example uses `PROJECT_ID` and `LOCATION_ID` in both, so the model and the endpoint are named in the same project and region.
- Inference logging defaults can be changed (see "online inference logging" in the Agent Platform docs).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the source's gcloud commands on this page have no `--project`, so they act on the active gcloud configuration's project; the examples name `--project=PROJECT_ID`, and pass the `--display-name` value through a quoted variable. In the Python sample, with `sync=False` the deploy call returns immediately and `model.wait()` blocks until it finishes, so call `wait()` later if you need control back first.
- Adapted from the official docs: the source puts `?filter=display_name=ENDPOINT_NAME` in the URL, so a name with a space or `&` breaks the query, and URL encoding would not escape a `"` inside the filter expression. The example sends no `filter` and compares the name only in `jq`.

## Related

- [get-online-predictions.md](./get-online-predictions.md)
- [using-private-endpoints.md](./using-private-endpoints.md)
- [using-dedicated-endpoints.md](./using-dedicated-endpoints.md)
