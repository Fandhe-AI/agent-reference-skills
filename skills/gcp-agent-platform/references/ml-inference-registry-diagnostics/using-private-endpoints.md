---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints
---

# Private endpoints (private services access)

Private services access endpoints serve online inferences over a low-latency, secure connection by peering your network with the Agent Platform online inference service through VPC Network Peering. Only one model is supported per private endpoint; AutoML tabular and custom trained models are supported.

## Signature / Usage

Prerequisite: configure private services access to create peering connections between your network and Agent Platform (or reuse existing ones).

### Check peering status

Adapted (not in the official docs): added `--project=PROJECT_ID` (Notes).

```bash
gcloud compute networks peerings list --network NETWORK_NAME --project=PROJECT_ID
```

The state of your peering connections should be `ACTIVE`.

### Enable the necessary APIs

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the API is enabled in the intended project, not the one of the current gcloud configuration.

```bash
gcloud services enable aiplatform.googleapis.com --project=PROJECT_ID
gcloud services enable dns.googleapis.com --project=PROJECT_ID
```

### Create a private endpoint

Before creating one: private endpoints don't support SSL/TLS, you can use only one network for all private endpoints in a Google Cloud project, and the Private Service Access endpoint does not support tuned foundation models (Notes). For a tuned Gemini model, check the `Source inconsistency` line in Notes first: the Private Service Connect page says those models "can only be deployed to shared public endpoints, not Private Service Connect endpoints." Add the `--network` flag; without it you create a public endpoint. The network name is fully qualified, `projects/PROJECT_NUMBER/global/networks/NETWORK_NAME`.

Run this in the shell you deploy from.

Adapted (not in the official docs): added `--project=PROJECT_ID`, the display name is read from `endpoint-name.txt` (save it there first), and `ENDPOINT_ID` is set only from the `name` in this command's result; if the command fails, it is cleared (Notes).

```bash
ENDPOINT_ID=$(set -o pipefail; endpoint_name=$(cat endpoint-name.txt) && [ -n "$endpoint_name" ] &&
  gcloud beta ai endpoints create \
  --display-name="$endpoint_name" \
  --network=FULLY_QUALIFIED_NETWORK_NAME \
  --region=REGION \
  --project=PROJECT_ID \
  --format=json |
  jq -er '.name | capture("\\Aprojects/[^/]+/locations/[^/]+/endpoints/(?<id>[a-z0-9-]+)\\z").id') &&
[ -n "$ENDPOINT_ID" ] ||
{ echo "endpoint was not created" >&2; ENDPOINT_ID=; false; }
```

### Use an existing endpoint instead

Skip this if the create command succeeded. To deploy to an endpoint you already have, run this; it replaces any earlier `ENDPOINT_ID`. Write the network's full name with the project number, the format of `Endpoint.network`.

Adapted (not in the official docs): `--format=json` replaces the source's filter and format, both commands name `--project=PROJECT_ID`, the name is read from `endpoint-name.txt`, and `ENDPOINT_ID` is kept only if exactly one endpoint's `displayName` equals the name and `describe` shows that its `network` is `FULLY_QUALIFIED_NETWORK_NAME` with no Private Service Connect setting or deployed model; otherwise, or if `gcloud` fails (`pipefail` inside `$(...)`), it is cleared and the command returns non-zero (Notes).

```bash
ENDPOINT_ID=$(set -o pipefail
  endpoint_name=$(cat endpoint-name.txt) && [ -n "$endpoint_name" ] &&
  CANDIDATE=$(gcloud ai endpoints list \
          --region=REGION \
          --project=PROJECT_ID \
          --format=json |
    jq -er --arg n "$endpoint_name" '[.[] | select(.displayName == $n)] |
      if length == 1 then .[0].name | split("/")[-1] else empty end') &&
  gcloud beta ai endpoints describe "$CANDIDATE" \
    --region=REGION \
    --project=PROJECT_ID \
    --format=json |
    jq -er --arg net 'FULLY_QUALIFIED_NETWORK_NAME' 'select(.network == $net and
      .privateServiceConnectConfig == null and (.enablePrivateServiceConnect | not)) |
      if (.deployedModels // [] | length) > 0 then error("endpoint already has a model")
      else .name | split("/")[-1] end') &&
[ -n "$ENDPOINT_ID" ] ||
{ echo "expected one empty private endpoint on that network" >&2; ENDPOINT_ID=; false; }
```

If it already has a model, use a new endpoint or send predictions to that model.

### Deploy and get the inference URI

Deploy the model to this `ENDPOINT_ID`, with the gcloud command on deploy-model-api.md but without the `--traffic-split` line and the `\` before it: private endpoints do not support traffic splitting (Notes). Skip that page's steps that look up `ENDPOINT_ID`, and use `REGION` as its `LOCATION_ID`. Use the ID the command prints ("Id of the deployed model") as `DEPLOYED_MODEL_ID` below.

Adapted (not in the official docs): added `--project=PROJECT_ID`, the ID comes from `ENDPOINT_ID` and the command stops without it, and `PREDICT_URI` keeps the `predictHttpUri` of the deployed model `DEPLOYED_MODEL_ID`, or is cleared with a non-zero status (Notes).

```bash
PREDICT_URI=$(set -o pipefail; gcloud beta ai endpoints describe "${ENDPOINT_ID:?no unique endpoint}" \
  --region=REGION \
  --project=PROJECT_ID \
  --format=json |
  jq -r --arg id "DEPLOYED_MODEL_ID" \
    '.deployedModels[]? | select(.id == $id) | .privateEndpoints.predictHttpUri // empty') &&
[ -n "$PREDICT_URI" ] && echo "$PREDICT_URI" ||
{ echo "no predictHttpUri for DEPLOYED_MODEL_ID" >&2; PREDICT_URI=; false; }
```

### Send an inference

Create a Compute Engine instance in the same VPC network peered with Agent Platform, connect by SSH, then send to the `predictHttpUri` that the command above prints ("use the inference URL obtained from model deployment"):

Adapted (not in the official docs): added `-q --noproxy '*'` (no `.curlrc` or proxy), `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success, and `Content-Type: application/json`; the URI is `PREDICT_URI` (on the VM, set it to the value printed above), passed with `--url` only if it has a documented shape; otherwise nothing is sent and the command returns non-zero (Notes).

```bash
if case "${PREDICT_URI:-}" in *[[:space:]]*) false ;; esac &&
  printf '%s\n' "${PREDICT_URI:-}" | LC_ALL=C grep -Eqx 'http://([a-z0-9-]+\.aiplatform\.googleapis\.com/v1/models/[0-9]+|aiplatform[[:alnum:]]{6}\.googleapis\.com/v1/models/[[:alnum:]]{10}-[[:alnum:]]{10}):predict'; then
  curl -q --noproxy '*' --fail-with-body -X POST -H "Content-Type: application/json" -d@PATH_TO_JSON_FILE --url "$PREDICT_URI"
else
  echo "Set PREDICT_URI to the URI printed by the describe step" >&2; false
fi
```

### Shared VPC example

Create the peering connections in the host project, then the endpoint in the client project using the host project's network name, and send requests from the client project's Compute Engine instance (it must be in the host project's custom Shared VPC subnet, in the same region as the deployed model).

```bash
gcloud services vpc-peerings connect \
  --service=servicenetworking.googleapis.com \
  --network=HOST_SHARED_VPC_NAME \
  --ranges=PREDICTION_RESERVED_RANGE_NAME \
  --project=HOST_PROJECT_ID
```

Adapted (not in the official docs): `--network` is the host network's full name, the display name is read from `endpoint-name.txt`, and `ENDPOINT_ID` is set only from this command's result, as in the create step above (Notes).

```bash
ENDPOINT_ID=$(set -o pipefail; endpoint_name=$(cat endpoint-name.txt) && [ -n "$endpoint_name" ] &&
  gcloud beta ai endpoints create \
  --display-name="$endpoint_name" \
  --network=projects/HOST_PROJECT_NUMBER/global/networks/HOST_SHARED_VPC_NAME \
  --region=REGION \
  --project=CLIENT_PROJECT_ID \
  --format=json |
  jq -er '.name | capture("\\Aprojects/[^/]+/locations/[^/]+/endpoints/(?<id>[a-z0-9-]+)\\z").id') &&
[ -n "$ENDPOINT_ID" ] ||
{ echo "endpoint was not created" >&2; ENDPOINT_ID=; false; }
```

Use `HOST_PROJECT_ID` only for the peering command. The endpoint is in the client project, so create, deploy and query it with `CLIENT_PROJECT_ID`: run the deploy and `describe` steps above with `CLIENT_PROJECT_ID` as `PROJECT_ID`. To reuse an existing endpoint, also use `projects/HOST_PROJECT_NUMBER/global/networks/HOST_SHARED_VPC_NAME` as `FULLY_QUALIFIED_NETWORK_NAME`.

## Notes

- Limitations of private endpoints:
  - Traffic splitting: Not supported; workaround: deploy to multiple private endpoints and split traffic among the resulting inference URLs
  - SSL/TLS: Not supported
  - Access logging: To enable, contact vertex-ai-feedback@google.com
  - Networks: Only one network for all private endpoints in a Google Cloud project; to change, contact `vertex-ai-feedback@google.com`
  - Retries: Client side retry on recoverable errors is highly recommended: empty response (HTTP error code `0`, possibly a transient broken connection) and HTTP `5xx`
  - HTTP 429: System overloaded; slow down traffic instead of retrying
  - Prediction service clients: Requests from `PredictionServiceClient` (Python, Java) aren't supported
  - Tuned foundation models: Not supported on private services access endpoints; this page says to deploy via a Private Service Connect endpoint, but tuned Gemini models are not supported there, so check support for other tuned models individually (`Source inconsistency` in Notes)
  - Deployment: Any deployment option except traffic splitting and manually enabling access logging
- Cloud Monitoring metrics:
  - `aiplatform.googleapis.com/prediction/online/private/response_count`: Number of inference responses; filter by `deployed_model_id` or HTTP response code
  - `aiplatform.googleapis.com/prediction/online/private/prediction_latencies`: Latency of the inference request in milliseconds; filter by `deployed_model_id`, only for successful requests
- Inference URI format:
  - Current: `http://ENDPOINT_ID.aiplatform.googleapis.com/v1/models/DEPLOYED_MODEL_ID:predict`
  - Older private endpoints: `http://aiplatformHASH_ID.googleapis.com/v1/models/DEPLOYED_MODEL_HASH_ID:predict` (`HASH_ID`: six alphanumeric characters; `DEPLOYED_MODEL_HASH_ID`: 21 characters, two sets of 10 alphanumeric characters connected by a hyphen)
- Private endpoints do not support SSL/TLS (encryption in transit: None per the endpoint comparison), so the `http://` URI is used inside the peered VPC network; the example sends no credentials.
- If you undeploy the current model and redeploy a new one, the domain name is reused but the path includes a different deployed model ID.
- Undeploy models and delete private endpoints the same way as for public endpoints; undeploying and deleting are destructive, so try them in a disposable project first.
- Create the model first with `gcloud ai models upload` or deploy an existing model.
- Snippets use `gcloud beta ai endpoints create` as the source writes it (the flag `--network` also exists on the GA command in gcloud 593.0.0).
- Corrected from the official docs: `gcloud services enable` had no `--project` and used the project of the current gcloud configuration; `--project` is a gcloud-wide flag of the command (gcloud 593.0.0 help).
- Source inconsistency: this page says "The Private Service Access endpoint does not support tuned foundation models. For a tuned foundation model, deploy it using a Private Service Connect endpoint.", while the Private Service Connect page says "Tuned Gemini models can only be deployed to shared public endpoints, not Private Service Connect endpoints." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect, retrieved 2026-11-23) and the endpoint comparison on choose-endpoint-type.md has `Tuned Gemini model deployment` as `No` for Private Service Connect. The docs do not state whether "tuned foundation models" includes tuned Gemini models or how these statements relate. Both are kept as written.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`. These examples need curl 7.76.0 or later (`--fail-with-body`); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.".
- Corrected from the official docs: the source's `--format="value(ENDPOINT_ID.scope())"` names no field of the endpoint resource and prints an empty value; the endpoint ID is the last segment of `name` (`projects/.../endpoints/ENDPOINT_ID`), which the `jq` filter extracts.
- Adapted from the official docs: the Shared VPC endpoint example passes `--network=HOST_SHARED_VPC_NAME`, while the same page says to use "the fully qualified network name: `projects/PROJECT_NUMBER/global/networks/NETWORK_NAME`" and the gcloud 593.0.0 help for `beta ai endpoints create` describes `--network` as "The full name of the Google Compute Engine network to which the endpoint should be peered."; the example uses `projects/HOST_PROJECT_NUMBER/global/networks/HOST_SHARED_VPC_NAME`. `gcloud services vpc-peerings connect` keeps the short name.
- Adapted from the official docs: the source's private endpoint `create`, `list` and `describe` commands have no `--project`, so they use the current gcloud configuration's project; the examples name `--project=PROJECT_ID`, as the `services enable` commands do. Display names are free text, so `--display-name` comes from `endpoint-name.txt` through a quoted variable, so spaces, apostrophes and `$(...)` in the name stay literal. Project, region, network and numeric IDs stay placeholders because their formats are restricted.
- Adapted from the official docs: the source assigns `ENDPOINT_ID=$(...)` and then runs `describe ENDPOINT_ID` with the literal name; the example passes `"${ENDPOINT_ID:?no unique endpoint}"`. The source looks up the ID "After you deploy the endpoint"; here the ID is obtained first because the deploy command on deploy-model-api.md needs it.
- The source's Shared VPC steps use `--project=HOST_PROJECT_ID` for peering and `--project=CLIENT_PROJECT_ID` for `create`, and show no deploy step. Deploy, `describe` and inference use `CLIENT_PROJECT_ID` because `ENDPOINT_ID` names no project and the endpoint's resource name is `projects/{project}/locations/{location}/endpoints/{endpoint}` in the project where it was created.
- Adapted from the official docs: the source's `create` keeps no ID and its lookup compares only the display name, so after a failed `create` it could return an existing public endpoint or one on another VPC. gcloud 593.0.0 `ai endpoints create` waits for the operation and returns its `response` (`Operation.response`: "If the original method is standard `Get`/`Create`/`Update`, the response should be the resource"), and the example reads the ID from that `name`. For an existing endpoint it requires, from `describe`, the intended `network` and neither `privateServiceConnectConfig` nor `enablePrivateServiceConnect`, and no `deployedModels` (one model only). `Endpoint.network` (aiplatform v1 and v1beta1): "If left unspecified, the Endpoint is not peered with any network", format `projects/{project}/global/networks/{network}`, "Where `{project}` is a project number"; "network and private_service_connect_config are mutually exclusive."
- Adapted from the official docs: display names are not unique, so the example clears `ENDPOINT_ID` and prints an error when the list matches zero or several endpoints, instead of passing several IDs to `describe`.
- Adapted from the official docs: the source filters with `displayName:ENDPOINT_DISPLAY_NAME`; in gcloud filters `:` matches words ("True if simple-pattern matches any word in key") and `=` "behaves differently for different Google APIs" (gcloud 593.0.0 `topic filters`), so the example drops the filter and compares `.displayName` exactly with `jq --arg`.
- Adapted from the official docs: the request is plaintext HTTP, so `-q --noproxy '*'` skips `.curlrc` and proxy settings such as `http_proxy` (`man curl` 8.7.1: `-q` must be "the first parameter"; `*` "matches all hosts").
- Adapted from the official docs: the source's inference `curl` sends the JSON file with `-d` and no `Content-Type`; `man curl` (8.7.1) says `-d` sends "application/x-www-form-urlencoded", so the example sets `Content-Type: application/json`.
- Adapted from the official docs: the source's `curl` builds `http://ENDPOINT_ID.aiplatform.googleapis.com/...`, which does not fit the older URI format above; the example sends to the `predictHttpUri` the endpoint reports (`PrivateEndpoints.predictHttpUri`: "Http(s) path to send prediction requests.", aiplatform v1) for the deployed model whose `id` is `DEPLOYED_MODEL_ID` (`deployedModels` is a list, so the source's `value(...)` format joins every model's URI with `;`). The check accepts the two URI formats above (`endpointId`: `[a-z0-9-]`; `DeployedModel.id`: digits, aiplatform v1); another endpoint's URI also fits, so compare it with the printed value.

## Related

- [choose-endpoint-type.md](./choose-endpoint-type.md)
- [deploy-model-api.md](./deploy-model-api.md)
