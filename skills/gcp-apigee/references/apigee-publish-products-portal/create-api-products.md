---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/create-api-products
---

# Managing API products

Create, edit and delete API products in the Apigee UI (Distribution > API products). This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). A product is configured from product details, operations, LLM operations, GraphQL operations, gRPC operations, payload operations and custom attributes.

## Signature / Usage

### Read a custom attribute at runtime

To refer to a custom attribute at runtime you must use a VerifyAPIKey policy in your API proxy. The attribute is then a flow variable:

```text
verifyapikey.POLICY_NAME.apiproduct.ATTRIBUTE_NAME
```

### Quota fields

Quota settings on a product or operation have three fields, all required for an operation: the maximum number of requests per developer app for the period (`<Allow>` in a Quota policy), the reset interval (`<Interval>`), and the reset period unit (`<TimeUnit>`), such as day, week or month. For example, 1000 requests per day is 1000, 1, day.

## Options / Props

### Product details

| Field | Required? | Description |
|---|---|---|
| `Name` | Required | Internal name used in Apigee API calls. Can include alphanumeric characters, spaces, and `_ - . # $ %`. Cannot be changed after creation. For Apigee monetization the name must not contain trailing spaces. |
| `Display name` | Required | Name shown in the Apigee UI; editable at any time; can include special characters. |
| `Description` | Optional | Free-text purpose of the product. |
| `Space` | Optional | If your organization has Apigee Spaces enabled, associate the product with a Space. |
| `Environment` | Optional | Environments the product allows access to; if none is specified all environments are allowed. Restricts access to proxies based on where they are deployed. |
| `Access` | Required | Access level (Public, Private, Internal only). |
| `Automatically approve access requests` | Optional (defaults to selected) | Disable it to require manual key approval (UI: Publish > Apps, select the app, edit, then Approve; API: Developer app keys API). |
| `API quota limit` | Optional | Request limit for the sum of all operations; superseded by operation-level quotas. Does not enforce limits unless the Quota policy is added to the proxies referenced by the product. |
| `LLM token quota limit` | Optional | Token quota over a period (minute, hour, day or month); set to Enabled and enter a value. See the LLMTokenQuota policy. |
| `Allowed OAuth scope` | Optional | Comma-separated list of OAuth scopes the product allows. |

### Operations (HTTP-based proxies)

| Field | Required? | Description |
|---|---|---|
| `API proxy` | Required | API proxy for this operation. |
| `Path` | Required | Resource path. With proxy `music` at base path `/music`, a path of `/venues` allows `/music/venues?name=paramount` and blocks `/music/artists?name=Jack%Johnson`. |
| `Methods` | Optional | HTTP methods; none selected allows any, and Apigee inserts `ALL` when saved. |
| `Quota` | Optional | Quota for this operation. |
| `Custom attributes` | Optional | Key/value pairs. |

### LLM Operations

| Field | Required? | Description |
|---|---|---|
| `Proxy` | Required | API proxy for the LLM operation. |
| `Path` | Required | Resource path, often a model path; with base path `/llm`, enter `/gemini-pro` for `/llm/gemini-pro`; wildcards allowed (`/models/*`). |
| `Models` | Required | LLM model; available models depend on the proxy configuration. |
| `Method` | Optional | Typically `POST`; none selected inserts `ALL`. |
| `LLM Token Quota` | Optional | Token-based limits such as per minute or per day. |
| `Custom attributes` | Optional | Key/value pairs. |

### GraphQL Operations

| Field | Required? | Description |
|---|---|---|
| `API proxy` | Required | API proxy for the operation. |
| `Operation name` | Required | Name of the operation. |
| `Operation type` | Optional | Query, mutation or both; none selected inserts `ALL`. |
| `Quota` | Optional | Supersedes the product quota. |
| `Custom attributes` | Optional | Key/value pairs. |

### gRPC Operations

| Field | Required? | Description |
|---|---|---|
| `API proxy` | Required | API proxy for the operation. |
| `Service name` | Required | For the current release there is no option to provide the target server name (the service name and the target server are the same). |
| `gRPC methods in service` | Optional | Comma-separated list of methods. |
| `Quota` | Optional | Supersedes the product quota. |
| `Custom attributes` | Optional | Key/value pairs. |

### Payload Operations

| Field | Required? | Description |
|---|---|---|
| `API proxy` | Required | The proxy must include a ParsePayload policy that extracts the operation name from the request body. |
| `Protocol` | Required | Currently `MCP` (JSON-RPC payloads from Model Context Protocol servers). |
| `Operation` | Required | One or more operations matched against the ParsePayload value. For MCP: `tools/list` lists tools the client may call; `tools/call/TOOL_NAME` invokes a named tool (for example `tools/call/get_weather`). |
| `Quota` | Optional | Supersedes the product quota. |
| `Custom attributes` | Optional | Key/value pairs. |

### Resource path rules

| Path | Meaning |
|---|---|
| `/` | Base path and all subpaths. |
| `/**` | All subpaths (not the base path). |
| `/*` | Only URIs one level down from the base path. |

### Default behavior of resource paths

Proxy base path `/v1/weatherapikey`; the product resource path applies to the suffix after the base path.

| Request URI | Allowed for `/` | Allowed for `/*` | Allowed for `/**` | Allowed for `/*/2/**` | Allowed for `/*/2/*` |
|---|---|---|---|---|---|
| `/v1/weatherapikey` | Yes | No | No | No | No |
| `/v1/weatherapikey/` | Yes | No | No | No | No |
| `/v1/weatherapikey/1` | Yes | Yes | Yes | No | No |
| `/v1/weatherapikey/1/` | Yes | Yes | Yes | No | No |
| `/v1/weatherapikey/1/2` | Yes | No | Yes | No | No |
| `/v1/weatherapikey/1/2/` | Yes | No | Yes | Yes | No |
| `/v1/weatherapikey/1/2/3/` | Yes | No | Yes | Yes | Yes |
| `/v1/weatherapikey/1/a/2/3/` | Yes | No | Yes | No | No |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- API product information (such as resource paths) is cached for approximately five minutes, so edits and deletes may not take effect immediately. Avoid concurrent update requests for the same resource.
- Custom attributes: up to 18 per product, including those set on operations. Do not name a custom attribute `access` (reserved; causes an error).
- Wildcards: `*` or `**` is allowed only as a full path segment (valid `/*/a`, `/abc/**`; invalid `/abc/*a`, `/abc*/a`). More inclusive paths take precedence (if you add `/` and `/**`, `/` wins). Resource paths on the product or its operations apply to all proxies in the product.
- If an operation has multiple HTTP methods the quota applies to all of them; define one operation per method for distinct quotas. If both the Quota policy and the product (UI/API) set values, the product settings take precedence.
- You cannot edit an existing API resource; delete it and add a new one. Deleted resources are removed from the product but remain usable by other products.
- Payload operations via REST: populate `payloadOperationGroup` on the product; each entry in `payloadOperationGroup.operationConfigs` has `apiSource` (the proxy), one or more `operations` and an optional `quota`. MCP system methods `initialize`, `notifications/initialized`, `ping` and `logging/setLevel` bypass payload operation matching (if not configured they are not blocked; default quota and security settings apply). A bodyless `GET` request that opens a server-sent events stream is also allowed.
- Deleting a product requires first removing associated developer apps (delete the apps or revoke the app API keys). Deletion is destructive; try it in a disposable organization first.
- With Apigee Monetization enabled you can add a rate plan when editing a product.
- The source also shows the Console steps for creating, editing and deleting products.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/create-api-products (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [what-api-product.md](./what-api-product.md)
- [creating-apps-surface-your-api.md](./creating-apps-surface-your-api.md)
- [enforce-monetization-limits.md](./enforce-monetization-limits.md)
