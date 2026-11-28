---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint
---

# Create a public endpoint

Before deploying a model with the gcloud CLI or the API you create a public endpoint: a dedicated public endpoint (recommended, `dedicatedEndpointEnabled`) or a shared public endpoint. Skip this step if you already have a public endpoint.

## Signature / Usage

### Dedicated public endpoint with REST

`inferenceTimeout` is optional (default 10 minutes, maximum 3600 seconds).

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints
```

```json
{
  "display_name": "ENDPOINT_NAME",
  "dedicatedEndpointEnabled": true,
  "clientConnectionConfig": {
    "inferenceTimeout": "INFERENCE_TIMEOUT_SECSs"
  }
}
```

Save the request body in a file named `request.json`, and execute the following command:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints"
```

The response is a long-running operation; poll it until it includes `"done": true`.

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```

### Inference timeout with the SDK for Python

```python
timeout_endpoint = aiplatform.Endpoint.create(
    display_name="dedicated-endpoint-with-timeout",
    dedicated_endpoint_enabled=True,
    inference_timeout=1800,  # Unit: Seconds
)
```

### Request-response logging with the SDK for Python

```python
logging_endpoint = aiplatform.Endpoint.create(
    display_name="dedicated-endpoint-with-logging",
    dedicated_endpoint_enabled=True,
    enable_request_response_logging=True,
    request_response_logging_sampling_rate=1.0,  # Default: 0.0
    request_response_logging_bq_destination_table="bq://test_logging",
    # If not set, a new BigQuery table will be created with the name:
    # bq://{project_id}.logging_{endpoint_display_name}_{endpoint_id}.request_response_logging
)
```

### Shared public endpoint with gcloud

```bash
gcloud ai endpoints create \
    --region=LOCATION_ID \
    --display-name=ENDPOINT_NAME
```

The CLI might take a few seconds to create the endpoint.

## Notes

- Inference timeout: the default request timeout for a dedicated public endpoint is 10 minutes (600 seconds), applied when no explicit inference timeout is specified at creation; the maximum is 3600 seconds (1 hour). Set it with `clientConnectionConfig.inferenceTimeout` (REST) or `inference_timeout` (SDK for Python, in seconds).
- Request-response logging: enabled at creation with `enable_request_response_logging`; `request_response_logging_sampling_rate` defaults to 0.0; if `request_response_logging_bq_destination_table` is not set, a new BigQuery table `bq://{project_id}.logging_{endpoint_display_name}_{endpoint_id}.request_response_logging` is created. To comply with BigQuery limitations, payloads exceeding 10MB are excluded from the logs.
- Changing the inference timeout or the request-response logging settings after creation is done with `EndpointService.UpdateEndpointLongRunning`; `EndpointService.UpdateEndpoint` does not support these changes.
- The REST body mixes `display_name` (proto name) with camelCase fields; proto3 JSON accepts both forms.
- `INFERENCE_TIMEOUT_SECS` is the (optional) number of seconds in the `inferenceTimeout` field; the placeholder is followed by the `s` duration suffix in the body.
- Omitted: the source's first Python sample was left out because it passes `api_endpoint=ENDPOINT_NAME` (a display name) to `aiplatform.init` and references an undefined `DISPLAY_NAME`; the two snippets above show the same `Endpoint.create` parameters. The Python snippets are fragments that assume `aiplatform.init(...)` was called.
- The source also shows Console, Terraform (`google_vertex_ai_endpoint`), Java, Node.js, PowerShell and a shared-endpoint REST request.
- Name mapping: Vertex AI Online Inference is Gemini Enterprise Agent Platform Online Inference. Choosing an endpoint type and getting online predictions are covered by `gcp-agent-platform` (generative-AI side).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-model-console.md](./deploy-model-console.md)
- [configure-compute.md](./configure-compute.md)
- [undeploy-model.md](./undeploy-model.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/create
