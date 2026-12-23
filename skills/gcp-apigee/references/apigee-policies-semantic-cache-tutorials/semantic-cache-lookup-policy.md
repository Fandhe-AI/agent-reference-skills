---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-lookup-policy
---

# SemanticCacheLookup policy

The SemanticCacheLookup policy is an extensible policy that caches LLM responses by semantic similarity instead of exact match. It uses the Vertex AI Text embeddings API to embed the user prompt and Vector Search to find similar prompts, which reduces response times for repeated queries and cuts call volume to LLMs. It works together with the SemanticCachePopulate policy. Applies to Apigee and Apigee hybrid (Apigee hybrid version 1.15.1 and later); Apigee Edge is documented separately.

## Signature / Usage

### Policy syntax

```xml
<SemanticCacheLookup async="false" continueOnError="false" enabled="true" name="SCL-lookup">
  <DisplayName>SCL-lookup</DisplayName>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}</UserPromptSource>
  <Embeddings>
    <VertexAI>
      <URL>https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}:predict</URL>
    </VertexAI>
  </Embeddings>
  <SimilaritySearch>
    <VertexAI>
      <URL>https://{PUBLIC_DOMAIN_NAME}/v1/projects/{PROJECT_ID}/locations/{LOCATION}/indexEndpoints/{INDEX_ENDPOINT_ID}:findNeighbors</URL>
      <DeployedIndexID>{DEPLOYED_INDEX_ID}</DeployedIndexID>
      <Threshold>0.95</Threshold>
      <DistanceMeasureType>DOT_PRODUCT_DISTANCE</DistanceMeasureType>
    </VertexAI>
  </SimilaritySearch>
</SemanticCacheLookup>
```

### SimilaritySearch: public endpoint (REST)

```xml
<SimilaritySearch>
  <VertexAI>
    <URL>https://{PUBLIC_DOMAIN_NAME}/v1/projects/{PROJECT_ID}/locations/{LOCATION}/indexEndpoints/{INDEX_ENDPOINT_ID}:findNeighbors</URL>
    <Threshold>0.9</Threshold>
    <DeployedIndexID>{DEPLOYED_INDEX_ID}</DeployedIndexID>
    <DistanceMeasureType>DOT_PRODUCT_DISTANCE</DistanceMeasureType>
  </VertexAI>
</SimilaritySearch>
```

### SimilaritySearch: private endpoint (Private Service Connect, gRPC)

```xml
<SimilaritySearch>
  <VertexAI>
    <PrivateServiceConnect>
      <GrpcEndpoint>grpc://{TARGET_HOST}:10000</GrpcEndpoint>
    </PrivateServiceConnect>
    <Threshold>0.9</Threshold>
    <DeployedIndexID>{DEPLOYED_INDEX_ID}</DeployedIndexID>
  </VertexAI>
</SimilaritySearch>
```

### URL templating

```xml
<URL>https://{URL_VARIABLE}</URL>
```

### Example error response

```json
{
  "fault": {
    "faultstring": "SemanticCacheLookup[SC-lookup]: unable to resolve variable [variable_name]",
    "detail": {
      "errorcode": "steps.semanticcachelookup.UnresolvedVariable"
    }
  }
}
```

### Example fault rule

Adapted (not in the official docs): the conditions use the `semanticcachelookup.POLICY_NAME.failed` variable (policy `SCL-lookup`, defined above) and the `FailedToExtractUserPrompt` fault name from this page's tables; the step name is renamed to match.

```xml
<FaultRule name="SemanticCacheLookup Faults">
    <Step>
        <Name>SCL-CustomExtractPromptErrorResponse</Name>
        <Condition>(fault.name = "FailedToExtractUserPrompt")</Condition>
    </Step>
    <Condition>(semanticcachelookup.SCL-lookup.failed = true)</Condition>
</FaultRule>
```

## Options / Props

### `<SemanticCacheLookup>` attributes (common to all policies)

| Attribute | Default | Required? | Description |
|---|---|---|---|
| `name` | N/A | Required | Internal policy name; letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. |
| `continueOnError` | false | Optional | `false` returns an error when the policy fails; `true` continues flow execution. |
| `enabled` | true | Optional | `false` turns the policy off even if it stays attached to a flow. |
| `async` | false | Deprecated | This attribute is deprecated. |

### Child elements

| Element | Required? | Default | Description |
|---|---|---|---|
| `<DisplayName>` | Optional | policy `name` | Label for the policy in the proxy editor. |
| `<IgnoreUnresolvedVariables>` | Optional | false | `true` ignores unresolved variables and continues. Not applicable when `<DefaultValue>` is provided. |
| `<UserPromptSource>` | Optional | `{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}` | Message template locating the user prompt text; only string text values are supported. |
| `<Embeddings>` | Required (child table) / Optional (element table) | N/A | Holds `<VertexAI>` with a required `<URL>` used to generate text embeddings. `<PrivateServiceConnect>` is not supported here. |
| `<SimilaritySearch>` | Required | N/A | Holds `<VertexAI>` with exactly one transport: `<URL>` (public endpoint, REST `:findNeighbors`) or `<PrivateServiceConnect>` (private endpoint, gRPC). |

### `<SimilaritySearch>/<VertexAI>` children

| Element | Required? | Description |
|---|---|---|
| `<URL>` | Required (either `<URL>` or `<PrivateServiceConnect>`) | Public Vector Search index endpoint over REST. The highest matching data point, based on the similarity threshold, is the only data point used. Supports URL templating. |
| `<PrivateServiceConnect>` | Required (either `<URL>` or `<PrivateServiceConnect>`) | Private endpoint. Supported on Apigee, and on Apigee hybrid 1.16.11 and later, and 1.17.0 and later. Single child `<GrpcEndpoint>`. |
| `<GrpcEndpoint>` | Required inside `<PrivateServiceConnect>` | Format `grpc://TARGET_HOST:PORT`; the scheme must be `grpc://` (`grpcs://` is not supported in this version). `TARGET_HOST` is the endpoint attachment IP address or a private DNS record in a peered Cloud DNS zone. Port is `10000` for Vector Search Private Service Connect data-plane endpoints. |
| `<Threshold>` | Optional | Value a nearest neighbor must reach to count as a match; default 0.9 (suits `DOT_PRODUCT_DISTANCE`). |
| `<DeployedIndexID>` | Required | ID of the index deployed on the index endpoint. |
| `<DistanceMeasureType>` | Optional | Valid values `DOT_PRODUCT_DISTANCE` (default), `COSINE_DISTANCE`, `SQUARED_L2_DISTANCE`, `L1_DISTANCE`, matched exactly; any other value causes the deployment to fail. |

### Threshold comparison by distance measure

| Distance measure | Cache threshold |
|---|---|
| `DOT_PRODUCT_DISTANCE` (default) | `value >= threshold` |
| `COSINE_DISTANCE` | `value <= threshold` |
| `SQUARED_L2_DISTANCE` | `value <= threshold` |
| `L1_DISTANCE` | `value <= threshold` |

### Flow variables (read-only)

| Variable name | Description |
|---|---|
| `request.content` | Full content of the incoming API request. |
| `request.url` | URL of the incoming API request. |
| `SemanticCacheLookup.policy_name.user_prompt` | Components extracted from the request prompt, used for embeddings or similarity search. |
| `SemanticCacheLookup.policy_name.embeddings_request` | Request payload sent to the Vertex AI Embeddings API. |
| `SemanticCacheLookup.policy_name.embeddings_response` | Response from the Vertex AI Embeddings API. |
| `SemanticCacheLookup.policy_name.dense_embeddings` | Numerical embedding values generated by the Vertex AI Embeddings API. |
| `SemanticCacheLookup.policy_name.is_nearest_neighbor_hit` | Whether a nearest neighbor was found and meets the similarity threshold. |
| `SemanticCacheLookup.policy_name.cache_hit` | Whether the response was found in the semantic cache. |
| `SemanticCacheLookup.policy_name.cached_llm_response` | Response retrieved from the semantic cache (on a cache hit). |
| `semanticcache.lookup.policy_name.nearest_neighbor_measure` | Raw value the index returned for the nearest neighbor; set on hits and misses whenever a neighbor was returned. |
| `semanticcache.lookup.policy_name.measure_type` | Distance measure the policy applied, including when it fell back to the default; set whenever a neighbor was returned. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.semanticcache.lookup.MessageTemplateExtractionFailed` | `400` | Failed to extract data from the request using the JSON Path expression. |
| `steps.semanticcache.lookup.FailedToExtractUserPrompt` | `500` | Unable to extract the user prompt from the API request. |
| `steps.semanticcache.lookup.EmbeddingsServiceUnavailable` | `400` | The Vertex AI Embeddings service is currently unavailable. |
| `steps.semanticcache.lookup.EmbeddingsAPIFailed` | `400` | The Vertex AI Embeddings service failed. |
| `steps.semanticcache.lookup.VectorSearchServiceUnavailable` | `400` | The Vertex AI Vector Search service is currently unavailable. |
| `steps.semanticcache.lookup.VectorSearchAPIFailed` | `400` | The Vertex AI Vector Search service failed. |
| `steps.semanticcache.lookup.AuthenticationFailure` | `500` | The service account doesn't have required permissions. |
| `steps.semanticcache.lookup.InternalError` | `500` | An unexpected error occurred within the SemanticCacheLookup policy. |
| `steps.semanticcache.lookup.CalloutError` | `500` | The Vertex AI service call failed. |

### Deployment errors

| Error name | Cause |
|---|---|
| `The Embeddings/VertexAI element is required.` | The `<VertexAI>` element in `<Embeddings>` is empty. |
| `The SimilaritySearch/VertexAI element is required.` | The `<VertexAI>` element in `<SimilaritySearch>` is empty. |
| `Embeddings/VertexAI cannot have both URL and PrivateServiceConnect elements.` | Both `<URL>` and `<PrivateServiceConnect>` are specified in `<Embeddings>`. |
| `SimilaritySearch/VertexAI cannot have both URL and PrivateServiceConnect elements.` | Both are specified in `<SimilaritySearch>`. |
| `Embeddings/VertexAI/URL or Embeddings/PrivateServiceConnect/GrpcEndpoint element is required.` | Neither `<URL>` nor `<GrpcEndpoint>` is specified in `<Embeddings>`. |
| `SimilaritySearch/VertexAI/URL or SimilaritySearch/PrivateServiceConnect/GrpcEndpoint element is required.` | Neither is specified in `<SimilaritySearch>`. |
| `The Embeddings/VertexAI/PrivateServiceConnect element is not supported. Use URL instead.` | `<PrivateServiceConnect>` is used in `<Embeddings>`. |
| `Embeddings URL {url} is invalid.` | The `<URL>` in `<Embeddings>` is empty or invalid. |
| `The SimilaritySearch URL {url} is invalid.` | The `<URL>` in `<SimilaritySearch>` is empty or invalid. |
| `The scheme {http-scheme} of Embeddings URL {url} must be one of http, https.` | The Embeddings `<URL>` scheme is invalid. |
| `The scheme {http-scheme} of SimilaritySearch URL {url} must be one of http, https.` | The SimilaritySearch `<URL>` scheme is invalid. |
| `The SimilaritySearch /VertexAI/PrivateServiceConnect/GrpcEndpoint {grpc-endpoint} must be in the format "grpc://TARGET_HOST:PORT".` | `<GrpcEndpoint>` is not in the format `grpc://TARGET_HOST:PORT`. |
| `The scheme {grpc-scheme} of SimilaritySearch /VertexAI/PrivateServiceConnect/GrpcEndpoint {grpc-endpoint} must be "grpc".` | The `<GrpcEndpoint>` scheme is invalid. |
| `SimilaritySearch/Threshold element must not be NaN.` | `<Threshold>` is `NaN`. `Infinity` and `-Infinity` are permitted. |
| `Invalid DistanceMeasureType {value}. Supported values are DOT_PRODUCT_DISTANCE, COSINE_DISTANCE, SQUARED_L2_DISTANCE and L1_DISTANCE` | `<DistanceMeasureType>` is not one of the four supported values; matching is exact. |
| `SimilaritySearch/DeployedIndexID element is required.` | `<DeployedIndexID>` is empty. |
| `SimilaritySearch/DeployedIndexID element must not contain spaces.` | `<DeployedIndexID>` contains spaces. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="FAULT_NAME"` | `FAULT_NAME` is the name of the fault, as listed in Runtime errors; the last part of the fault code. | `fault.name Matches "FailedToExtractUserPrompt"` |
| `semanticcachelookup.POLICY_NAME.failed` | `POLICY_NAME` is the user-specified name of the policy that threw the fault. | `semanticcachelookup.SC-lookup.failed = true` |

## Notes

- Corrected from the official docs: the source's fault rule uses `<Condition>(fault.name = "SetVariableFailed")</Condition>` in a step named `SCL-CustomSetVariableErrorResponse` and `<Condition>(semanticcachelookup.failed = true)</Condition>`. Neither matches this page's error contract (fault variable `semanticcachelookup.POLICY_NAME.failed`; `FAULT_NAME` is the last part of a runtime fault code such as `steps.semanticcache.lookup.FailedToExtractUserPrompt`), so the rule uses `semanticcachelookup.SCL-lookup.failed` (`SCL-lookup` is the policy name in the source's syntax samples on this page; the fault variables table uses `SC-lookup`) and `FailedToExtractUserPrompt`. Replace the name with that of your own SemanticCacheLookup policy.
- Prerequisites: a Vertex AI project, a Vector Search index, a Vertex AI endpoint for the index, and a SemanticCachePopulate policy. Role: AI Platform User (`roles/aiplatform.user`) on the service account used to deploy Apigee proxies. Enable the Compute Engine, Vertex AI and Cloud Storage APIs.
- Extensible policy: use might have cost or utilization implications depending on your Apigee license.
- Forward proxy: outbound calls to Vertex AI are routed through a configured forward proxy with no policy-level configuration (Apigee and Apigee hybrid 1.16.10 and later, and 1.17.0 and later).
- `<DistanceMeasureType>` is available in Apigee `1-18-0-apigee-4` and later, and in Apigee hybrid version 1.17.0 and later. On earlier versions the element is accepted and silently ignored, and the threshold is compared as though the measure were `DOT_PRODUCT_DISTANCE`. Check `semanticcache.lookup.policy_name.measure_type` in a debug session to confirm.
- Semantic caching strongly encourages all vectors to be normalized. `L1_DISTANCE` with L2 normalization (`featureNormType: UNIT_L2_NORM`) is discouraged. To find the measure your index was built with, run `gcloud ai indexes describe INDEX_ID --region=REGION` and read `distanceMeasureType`.
- Security: the gRPC hop to a Private Service Connect endpoint is plaintext and unauthenticated; the source says it is secured by network isolation.
- For error handling, trap the `errorcode` part of the error response, not the `faultstring`.
- Source inconsistency: the Source's element table says `<Embeddings>` is Optional while the child element table says Required; the source's sample `<Threshold>` is 0.95 in the syntax block and 0.9 in the default policy.
- The Default Policy block and the `<DisplayName>` blocks are omitted (the Default Policy block has `continueOnError="false"enabled="true"` with no space between attributes, so it is not well-formed XML; the `<DisplayName>` blocks contain `...`).
- Policy schemas (`.xsd`) are available at https://github.com/apigee/api-platform-samples/tree/master/schemas/policy. The Vertex AI side (Vector Search, embeddings) belongs to `gcp-agent-platform`.
- Source inconsistency: the source's example error response uses "steps.semanticcachelookup.UnresolvedVariable" and its example fault rule uses `SetVariableFailed` and `(semanticcachelookup.failed = true)`, while every runtime error code in the source starts with `steps.semanticcache.lookup.`, neither `UnresolvedVariable` nor `SetVariableFailed` is listed there, and the fault variables table gives `semanticcachelookup.POLICY_NAME.failed`. The fault rule above is corrected (see the Corrected line); the error response example is kept verbatim.
- Renamed: Vertex AI is now Agent Platform (Gemini Enterprise Agent Platform), covered by `gcp-agent-platform` (see `gcp-services-index`), and `roles/aiplatform.user` is titled "Agent Platform User" on https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform (retrieved 2026-11-14): "Grants access to use all resource in Agent Platform." The "Vertex AI" and "AI Platform User" names on this page are kept as in the source.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-lookup-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the fault variables table's `fault.name` example is `fault.name Matches "UnresolvedVariable"`, but `UnresolvedVariable` is not in this page's runtime errors table; the example uses `FailedToExtractUserPrompt`, which is.
- Composite cache key: release notes say both semantic cache policies support a configurable composite `<CacheKey>` that isolates cache partitions across tenants, users and models (Apigee `1-18-0-apigee-11`; Apigee hybrid 1.16.16 and 1.17.7). The policy reference pages do not document its syntax (checked 2026-12-23), so none is shown here. Source: https://docs.cloud.google.com/apigee/docs/release-notes (retrieved 2026-12-23).

## Related

- [semantic-cache-populate-policy.md](./semantic-cache-populate-policy.md)
- [using-model-armor-policies.md](./using-model-armor-policies.md)
