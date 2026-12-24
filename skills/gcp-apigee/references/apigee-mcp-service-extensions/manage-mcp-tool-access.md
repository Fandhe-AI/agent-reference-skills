---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/manage-mcp-tool-access
---

# Manage MCP tool access with API products

Use Apigee API products to authenticate MCP clients, apply per-tool quotas, and filter tool visibility, whether the proxy fronts the Apigee MCP Discovery Proxy or your own MCP server. MCP uses one endpoint (for example `/mcp`) and embeds the operation in the JSON-RPC body, so the ParsePayload policy extracts it for the standard policies. Applies to Apigee and Apigee hybrid (policies are authored on the control plane and enforced by the Message Processor in your cluster); Apigee Edge is documented separately.

## Signature / Usage

Steps: add ParsePayload, configure an API product with MCP tool operations, register a developer app, add authentication (API key or OAuth 2.0), add a Quota policy, and test tool filtering. Place the policies in the request PreFlow in this order: ParsePayload, authentication, Quota.

### Add the ParsePayload policy

```xml
<ParsePayload name="ParsePayload-MCP">
    <DisplayName>Parse MCP Payload</DisplayName>
    <Source>request</Source>
    <PayloadType>JSON-RPC-2.0</PayloadType>
    <Protocol>MCP</Protocol>
</ParsePayload>
```

### Create an API product with MCP tool operations

```bash
curl -X POST \
  "https://apigee.googleapis.com/v1/organizations/ORG_NAME/apiproducts" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "PRODUCT_NAME",
    "displayName": "PRODUCT_DISPLAY_NAME",
    "approvalType": "auto",
    "payloadOperationGroup": {
      "operationConfigs": [
        {
          "apiSource": "MCP_PROXY_NAME",
          "operations": [
            { "operation": "tools/call/get_stock_price" },
            { "operation": "tools/call/get_company_news" }
          ],
          "quota": {
            "limit": "100",
            "interval": "1",
            "timeUnit": "minute"
          }
        },
        {
          "apiSource": "MCP_PROXY_NAME",
          "operations": [
            { "operation": "tools/list" }
          ],
          "quota": {
            "limit": "300",
            "interval": "1",
            "timeUnit": "minute"
          }
        }
      ]
    }
  }'
```

### Allow `server/discover` for stateless MCP clients

Stateless clients (protocol `2026-07-28`) call `server/discover` instead of `initialize`. With API-product-based authentication it must be listed in the client's API product, otherwise the request gets `401 Unauthorized`. Append to the existing `operationConfigs` array:

```json
{
  "apiSource": "MCP_PROXY_NAME",
  "operations": [
    { "operation": "server/discover" }
  ],
  "quota": { "limit": "1000", "interval": "1", "timeUnit": "minute" }
}
```

Products that serve only stateful clients do not need it. Apigee hybrid supports it from `1.17.4`; on `1.17.0` to `1.17.3` ParsePayload rejects `server/discover` with HTTP `400` `policies.parsepayload.InvalidPayloadFormat`.

### Authentication policies (choose one)

```xml
<VerifyAPIKey name="VerifyAPIKey-1">
    <DisplayName>Verify API Key</DisplayName>
    <APIKey ref="request.queryparam.apikey"/>
</VerifyAPIKey>
```

```xml
<OAuthV2 name="OAuthV2-VerifyAccessToken">
    <DisplayName>Verify OAuth Access Token</DisplayName>
    <Operation>VerifyAccessToken</Operation>
</OAuthV2>
```

### Per-tool Quota policy

```xml
<Quota name="Quota-PerToolLimit">
    <DisplayName>Per-Tool Quota</DisplayName>
    <UseQuotaConfigInAPIProduct stepName="AUTH_POLICY_STEP_NAME"/>
    <Distributed>true</Distributed>
</Quota>
```

`AUTH_POLICY_STEP_NAME` is the `name` attribute of the authentication policy (`VerifyAPIKey-1` or `OAuthV2-VerifyAccessToken`), not its `<DisplayName>`.

### Complete request PreFlow

```xml
<ProxyEndpoint name="default">
    <PreFlow>
        <Request>
            <Step>
                <Name>ParsePayload-MCP</Name>
            </Step>
            <Step>
                <Name>VerifyAPIKey-1</Name>
            </Step>
            <Step>
                <Name>Quota-PerToolLimit</Name>
            </Step>
        </Request>
    </PreFlow>
    <HTTPProxyConnection>
        <BasePath>/mcp</BasePath>
    </HTTPProxyConnection>
    <RouteRule name="default">
        <TargetEndpoint>default</TargetEndpoint>
    </RouteRule>
</ProxyEndpoint>
```

### Per-tool logic with conditional flows

```xml
<Flows>
    <Flow name="ListTools">
        <Condition>(parsepayload.ParsePayload-MCP.operation = "tools/list")</Condition>
        <Request/>
    </Flow>
    <Flow name="GetStockPrice">
        <Condition>(parsepayload.ParsePayload-MCP.operation = "tools/call/get_stock_price")</Condition>
        <Request>
            <Step>
                <Name>SpikeArrest-StockPrice</Name>
            </Step>
        </Request>
    </Flow>
    <Flow name="GetCompanyNews">
        <Condition>(parsepayload.ParsePayload-MCP.operation = "tools/call/get_company_news")</Condition>
        <Request>
            <Step>
                <Name>SpikeArrest-CompanyNews</Name>
            </Step>
        </Request>
    </Flow>
</Flows>
```

### Test tool filtering

```bash
curl -X POST "https://RUNTIME_HOSTNAME/mcp?apikey=API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "tools/list",
    "id": 1
  }'
```

## Options / Props

### ParsePayload elements

| Element | Description |
|---|---|
| `<Source>` | The message to parse. Defaults to `request`. |
| `<PayloadType>` | The payload format. Must be `JSON-RPC-2.0`. |
| `<Protocol>` | The protocol used for parsing. Must be `MCP` for MCP servers. |

### Flow variables set by ParsePayload (policy named `ParsePayload-MCP`)

| Flow variable | Description | Example value |
|---|---|---|
| `parsepayload.ParsePayload-MCP.operation` | The derived operation name used for API product matching and quota enforcement. | `tools/call/get_weather` |
| `parsepayload.ParsePayload-MCP.json-rpc.request.method` | The JSON-RPC `method` field from the request. | `tools/call` |
| `parsepayload.ParsePayload-MCP.json-rpc.request.id` | The JSON-RPC `id` field from the request. | `1` |
| `parsepayload.ParsePayload-MCP.json-rpc.request.params.name` | The `params.name` field from the request. | `get_weather` |

### API product fields (`payloadOperationGroup`)

| Field | Description |
|---|---|
| `payloadOperationGroup.operationConfigs[].apiSource` | Name of the API proxy that serves the MCP tools (Apigee MCP Discovery Proxy or a proxy with your own MCP server as backend). |
| `payloadOperationGroup.operationConfigs[].operations[].operation` | A tool operation such as `tools/call/get_stock_price` or `tools/list`. |
| `payloadOperationGroup.operationConfigs[].quota` | Optional quota (`limit`, `interval`, `timeUnit`) for that set of operations. |

### Limitations

| Limitation |
|---|
| ParsePayload supports only `JSON-RPC-2.0` as the payload type. |
| API product `payloadOperationGroup` entries support the `tools/call`, `tools/list` and `server/discover` method names; `tools/list` filtering applies only to `tools/call` operations configured in the API product. |
| ParsePayload parses the full request body: default request body size limit 10 MB, configurable up to 30 MB with the `request.payload.parse.limit` property. |
| ParsePayload with MCP parses only JSON-RPC request payloads (with `method` and `params`); response payloads are not parsed. |
| `tools/list` filtering requires ParsePayload and an authentication policy in the request PreFlow. |

## Notes

- Applies to Apigee and Apigee hybrid. Apigee Edge is documented separately.
- A tool not listed in the client's API product gets `401 Unauthorized`. Include `tools/list` in the API product if clients must be able to discover tools. Filtering is on by default when ParsePayload, an authentication policy (VerifyAPIKey or OAuthV2), `tools/list` in `payloadOperationGroup`, and the allowed tool operations are in place; no dedicated filtering policy is required. In a debug session the `McpToolsFilterExecution` step shows `mcp_flow_info.mcp.allowed.tools`.
- Per-tool quotas: the source sets `get_stock_price` to 300 per minute and `get_company_news` to 3 per minute as an example; each limit is enforced separately. Multiple API products with different tool subsets give tiered access.
- Security: the API key example reads the key from a query parameter (`request.queryparam.apikey`), and the source also shows reading it from the header `request.header.x-api-key`; keys in URLs can appear in logs. The example `curl` calls pass `API_KEY` / `ACCESS_TOKEN` as placeholders.
- The source also shows the Console steps (API product Payload Operation panel, debug screenshots), the registration of an app developer and developer app to get a consumer key, per-tool quota JSON (limits 300 and 3 per minute), the `curl` calls for API key and OAuth 2.0 requests, and the filtered `tools/list` JSON response; they are omitted here.
- Distance line: API products and developer apps are covered in `gcp-apigee` pages for the developer portal; the OAuthV2, VerifyAPIKey, and Quota policy references are covered by the policy pages of `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/manage-mcp-tool-access (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-mcp-overview.md](./apigee-mcp-overview.md)
- [apigee-mcp-quickstart.md](./apigee-mcp-quickstart.md)
