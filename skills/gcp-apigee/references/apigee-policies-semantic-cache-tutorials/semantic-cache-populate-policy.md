---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-populate-policy
---

# SemanticCachePopulate policy

The SemanticCachePopulate policy is an extensible policy that stores API responses in a Vector Search index (via upsert of datapoints) so that the SemanticCacheLookup policy can later find them by semantic similarity. It can reduce response times and LLM call volume. Applies to Apigee and Apigee hybrid (Apigee hybrid version 1.15.1 and later); Apigee Edge is documented separately.

## Signature / Usage

### Policy syntax

Adapted (not in the official docs): added the missing space between `continueOnError="false"` and `enabled="true"`, which makes the source's XML well-formed.

```xml
<SemanticCachePopulate async="false" continueOnError="false" enabled="true" name="SCP-populate">
  <DisplayName>SCP-populate</DisplayName>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <SimilaritySearch>
    <VertexAI>
      <URL>https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/indexes/{INDEX_ID}:upsertDatapoints</URL>
    </VertexAI>
  </SimilaritySearch>
  <TTLInSeconds>{EXPIRATION_TIME_IN_SECONDS}</TTLInSeconds>
</SemanticCachePopulate>
```

The source also gives the URL with plain placeholders (`LOCATION` is the region, `PROJECT_ID` the project that hosts the index, `INDEX_ID` the numeric index ID):

```xml
<URL>https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID:upsertDatapoints</URL>
```

The index must use streaming updates (`"indexUpdateMethod": "STREAM_UPDATE"`); SemanticCachePopulate cannot upsert to a `BATCH_UPDATE` index. Find the index ID (the number at the end of `name`):

```bash
gcloud ai indexes list --project=PROJECT_ID --region=LOCATION
```

| Identifier | Format | Policy element |
|---|---|---|
| Index ID | Numeric, assigned by Vector Search (`gcloud ai indexes list`) | SemanticCachePopulate `<URL>` `.../indexes/INDEX_ID:upsertDatapoints` |
| Index endpoint ID | Numeric (`gcloud ai index-endpoints list`) | SemanticCacheLookup `<SimilaritySearch>` `<URL>` `.../indexEndpoints/INDEX_ENDPOINT_ID:findNeighbors` (public endpoints; private ones use `<PrivateServiceConnect>`) |
| Deployed index ID | String you choose, starting with a letter (letters, digits, underscores; up to 128) | SemanticCacheLookup `<DeployedIndexID>` |

### URL templating

```xml
<URL>https://{URL_VARIABLE}</URL>
```

### Example error response

```json
{
"fault": {
  "faultstring": "SemanticCacheLookup[SC-populate]: unable to resolve variable [variable_name]",
  "detail": {
    "errorcode": "steps.semanticcachepopulate.UnresolvedVariable"
  }
}
}
```

### Example fault rule

Adapted (not in the official docs): the fault rule is renamed for this policy and its conditions use the `semanticcachepopulate.POLICY_NAME.failed` variable (policy `SCP-populate`, defined above) and the `VectorSearchUpsertAPIFailed` fault name from this page's tables.

```xml
<FaultRule name="SemanticCachePopulate Faults">
  <Step>
      <Name>SCP-CustomUpsertErrorResponse</Name>
      <Condition>(fault.name = "VectorSearchUpsertAPIFailed")</Condition>
  </Step>
  <Condition>(semanticcachepopulate.SCP-populate.failed = true)</Condition>
</FaultRule>
```

## Options / Props

### `<SemanticCachePopulate>` attributes (common to all policies)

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
| `<IgnoreUnresolvedVariables>` | Optional | False | `true` ignores unresolved variables and continues. Not applicable when `<DefaultValue>` is provided. |
| `<SimilaritySearch>` | Required | N/A | Holds `<VertexAI>` with the required `<URL>` used to upsert datapoints in the vector index. The expiration time for data points is `<TTLInSeconds>` from the time of entry. |
| `<TTLInSeconds>` | Optional | 60 (per description; the element table says N/A) | Time to live for cached responses, in seconds. |

### Flow variables (read-only)

| Variable name | Description |
|---|---|
| `response.content` | Full content of the API response. |
| `SemanticCachePopulate.policy_name.upsert_index_request` | Request payload sent to the Vertex AI Vector Search API to update the vector index. |
| `SemanticCachePopulate.policy_name.upsert_index_response` | Response from the Vertex AI Vector Search API, indicating success or failure of the index update. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.semanticcachepopulate.VectorSearchUpsertServiceUnavailable` | `400` | The Vector Search Upsert Datapoints API is unavailable. |
| `steps.semanticcache.populate.VectorSearchUpsertAPIFailed` | `500` | The Vector Search Upsert Datapoints API call fails. `INVALID_ARGUMENT`: `INDEX_ID` is a deployed index ID or display name, or embedding dimensions differ. `FAILED_PRECONDITION`: `INDEX_ID` is the index endpoint ID, or the index uses `BATCH_UPDATE`. See `SemanticCachePopulate.POLICY_NAME.upsert_index_response` in Debug. |
| `steps.semanticcache.populate.AuthenticationFailure` | `500` | The service account does not have the required permissions. |
| `steps.semanticcache.populate.CalloutError` | `500` | The Vertex AI service call failed. |
| `steps.semanticcache.populate.InternalError` | `500` | Unexpected error within the `<SemanticCachePopulate>` policy. |

### Deployment errors

| Error name | Cause |
|---|---|
| `The SimilaritySearch/VertexAI/PrivateServiceConnect element is not supported in SemanticCachePopulate.` | `<PrivateServiceConnect>` is used in `<SemanticCachePopulate>`. |
| `The SimilaritySearch/VertexAI/URL element is required.` | The `<URL>` in `<SimilaritySearch>` is empty. |
| `The SimilaritySearch URL {url} is invalid.` | The `<URL>` in `<SimilaritySearch>` is empty or invalid. |
| `The scheme {http-scheme} of SimilaritySearch URL {url} must be one of http, https.` | The `<URL>` scheme is invalid. |
| `The TTLInSeconds element must be >= 0.` | If the value is set to zero or a negative number, deployment of the API proxy fails. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="FAULT_NAME"` | `FAULT_NAME` is the name of the fault, as listed in Runtime errors; the last part of the fault code. | `fault.name Matches "VectorSearchUpsertAPIFailed"` |
| `semanticcachepopulate.POLICY_NAME.failed` | `POLICY_NAME` is the user-specified name of the policy that threw the fault. | `semanticcachepopulate.SC-populate.failed = true` |

## Notes

- Corrected from the official docs: the source's fault rule on this page is `<FaultRule name="SemanticCacheLookup Faults">` with a step `SCL-CustomSetVariableErrorResponse`, `<Condition>(fault.name = "SetVariableFailed")</Condition>` and `<Condition>(semanticcachelookup.failed = true)</Condition>`. These do not match this page's error contract (fault variable `semanticcachepopulate.POLICY_NAME.failed`; `FAULT_NAME` is the last part of a runtime fault code such as `steps.semanticcache.populate.VectorSearchUpsertAPIFailed`), so the rule uses `semanticcachepopulate.SCP-populate.failed` (`SCP-populate` is the policy name in the source's syntax samples on this page; the fault variables table uses `SC-populate`) and `VectorSearchUpsertAPIFailed`. Replace the name with that of your own SemanticCachePopulate policy.
- Prerequisites: a Vertex AI project, a Vector Search index configured for streaming updates (`STREAM_UPDATE`), a Vector Search index endpoint with the index deployed to it, and a SemanticCachePopulate policy. Role: AI Platform User (`roles/aiplatform.user`) on the service account used to deploy Apigee proxies. Enable the Compute Engine, Vertex AI and Cloud Storage APIs.
- Extensible policy: use might have cost or utilization implications depending on your Apigee license.
- Forward proxy: outbound calls to Vertex AI are routed through a configured forward proxy with no policy-level configuration (Apigee and Apigee hybrid 1.16.10 and later, and 1.17.0 and later).
- Corrected from the official docs: the source writes `continueOnError="false"enabled="true"`; a space was added between the attributes.
- Source inconsistency: the example error response and fault rule in the source refer to `SemanticCacheLookup` names (`SC-lookup`-style) and the `semanticcachelookup.failed` variable although they appear on the populate policy page; the error response is kept verbatim and the fault rule is corrected (see the Corrected line). The source's runtime error codes also mix two prefixes (`steps.semanticcachepopulate.VectorSearchUpsertServiceUnavailable` and `steps.semanticcache.populate.*`), and the example error code `steps.semanticcachepopulate.UnresolvedVariable` is not in the runtime errors table.
- Source inconsistency: the deployment error message reads "The TTLInSeconds element must be >= 0." but its cause says "If the value is set to zero or a negative number, then deployment of the API proxy fails."
- Renamed: Vertex AI is now Agent Platform (Gemini Enterprise Agent Platform), covered by `gcp-agent-platform` (see `gcp-services-index`), and `roles/aiplatform.user` is titled "Agent Platform User" on https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform (retrieved 2026-11-14): "Grants access to use all resource in Agent Platform." The "Vertex AI" and "AI Platform User" names on this page are kept as in the source.
- The Default Policy block (TTL 60) and the Example block are omitted: both repeat the syntax block with the same missing-space defect. The `<DisplayName>` blocks contain `...`.
- For error handling, trap the `errorcode` part of the error response, not the `faultstring`.
- The Vertex AI side (Vector Search, embeddings) belongs to `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/semantic-cache-populate-policy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the fault variables table's `fault.name` example is `fault.name Matches "UnresolvedVariable"`, but `UnresolvedVariable` is not in this page's runtime errors table; the example uses `VectorSearchUpsertAPIFailed`, which is.
- Composite cache key: release notes say both semantic cache policies support a configurable composite `<CacheKey>` that isolates cache partitions across tenants, users and models (Apigee `1-18-0-apigee-11`; Apigee hybrid 1.16.16 and 1.17.7). The policy reference pages do not document its syntax (checked 2026-12-23), so none is shown here. Source: https://docs.cloud.google.com/apigee/docs/release-notes (retrieved 2026-12-23).

## Related

- [semantic-cache-lookup-policy.md](./semantic-cache-lookup-policy.md)
