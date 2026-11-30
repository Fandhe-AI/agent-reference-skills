---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-quickstart
---

# Get started with Apigee and MCP

Expose your APIs as MCP tools by creating and deploying an Apigee proxy from the **MCP Discovery Proxy** template, optionally securing it, and then calling `initialize` and `tools/list` on its `/mcp` endpoint. The quickstart applies to Apigee and Apigee hybrid (complete the one-time cluster enablement for MCP first on hybrid); Apigee Edge is documented separately.

## Signature / Usage

### Set environment variables

```bash
export PROJECT_ID=PROJECT_ID
export REGION=REGION
export RUNTIME_HOSTNAME=RUNTIME_HOSTNAME
```

`PROJECT_ID` is the project with your Apigee instance, `REGION` the region of the instance (for hybrid, where your cluster is located), and `RUNTIME_HOSTNAME` the hostname of your Apigee runtime (for hybrid, the hostname registered on the environment group and served by the ingress gateway, for example `api.example.com`).

### OpenAPI 3.0.x specification (quickstart sample)

Create `mcp-quickstart-openapi.yaml` in the `oas` directory of the API proxy bundle. The sample has three operations: `GET /artists`, `POST /artists`, `GET /artists/{username}`.

```yaml
openapi: 3.0.3
info:
  title: Cymbal Group Products API
  description: This is the official API for managing the artists for Cymbal Group Products.
  version: 1.0.0
servers:
  - url: https://cymbal.products.com
    description: Cymbal Group Production Server
  - url: https://internal.products.com
    description: Cymbal Group internal Server
paths:
  /artists:
    get:
      description: Returns a list of artists
      operationId: listArtists
      parameters:
        - name: limit
          in: query
          description: Limits the number of items on a page
          schema:
            type: integer
        - name: offset
          in: query
          description: Specifies the page number of the artists to be displayed
          schema:
            type: integer
      responses:
        "200":
          description: An array of artists
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: "#/components/schemas/Artist"
    post:
      summary: Create a new artist
      operationId: createArtist
      tags:
        - artists
      requestBody:
        description: The artist to create.
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Artist"
      responses:
        "201":
          description: The newly created artist profile
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Artist"
        "400":
          description: Invalid username supplied
  /artists/{username}:
    get:
      summary: Info for a specific artist
      operationId: showArtistByUsername
      tags:
        - artists
      parameters:
        - name: username
          in: path
          required: true
          description: The username of the artist to retrieve
          schema:
            type: string
      responses:
        "200":
          description: Expected response to a valid request
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Artist"
        "404":
          description: Artist not found
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
    oauth2:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: /oauth/authorize
          tokenUrl: /oauth/token
          scopes:
            artists.read: Grants read access
            artists.write: Grants write access
  schemas:
    Artist:
      type: object
      required:
        - id
      properties:
        id:
          type: string
          format: uuid
          description: Unique identifier for the artist
```

### Initialize the MCP server (stateful protocol)

```bash
curl -X POST "https://MCP_ENDPOINT_URL/mcp" \
  -H "Content-Type: application/json" \
  -d '{
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
          "protocolVersion": "MCP_PROTOCOL_VERSION"
        }
      }' \
  -H "Authorization: Bearer TOKEN"
```

`MCP_ENDPOINT_URL` is your MCP endpoint base URI (for example `cymbal.products.com`), `MCP_PROTOCOL_VERSION` the MCP protocol version (for example `2025-11-25`), and `TOKEN` (optional) an OAuth 2.0 access token.

### List tools with the stateless MCP protocol

```bash
curl -X POST "https://MCP_ENDPOINT_URL/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {
          "_meta": {
            "io.modelcontextprotocol/protocolVersion": "2026-07-28",
            "io.modelcontextprotocol/clientCapabilities": {},
            "io.modelcontextprotocol/clientInfo": {
              "name": "CLIENT_NAME",
              "version": "CLIENT_VERSION"
            }
          }
        }
      }' \
  -H "Authorization: Bearer TOKEN"
```

## Options / Props

### Prerequisites

| Item | Requirement |
|---|---|
| Apigee organization | Subscription, Pay-as-you-go, or evaluation organization; Apigee hybrid version `1.17.0` and later. |
| Apigee hybrid only | Complete the cluster enablement (`enableMcpServer: true` as a top-level key in `overrides.yaml`, then `helm upgrade` of the `apigee-operator` and `apigee-org` charts). |
| API hub | An Apigee API hub instance in the project; an Apigee instance attached to the API hub service. Apigee Edge for Public Cloud and Apigee Edge for Private Cloud plugin instances in API hub are not supported with the MCP Discovery proxy. |
| IAM role | Apigee Admin (`roles/apigee.admin`) on the service account used to deploy Apigee proxies. |
| API | Apigee API enabled (`serviceusage.services.enable` permission needed to enable it). |
| Environment | The deployment environment must be a **Comprehensive** environment. |

### OpenAPI versions and hostname matching

| Item | Detail |
|---|---|
| Supported OpenAPI versions | 3.0.0, 3.0.1, 3.0.2, 3.0.3 |
| `servers.url` host | Must exactly match the environment group hostname of the environment where the MCP Discovery Proxy is deployed; otherwise `tools/list` / `tools/call` fail and deployment returns an error. |

## Notes

- Applies to Apigee and Apigee hybrid. Apigee Edge is documented separately.
- The source also shows the Console steps (creating the proxy from the **MCP Discovery Proxy** template, adding an OAuthV2 `VerifyAccessToken` policy at the start of the ProxyEndpoint PreFlow, deploying, filtering **Style > MCP** in API hub). Proxy creation can take up to ten minutes; deployment shows **Provisioning** and then **Deployed**. The default proxy endpoint has base path `/mcp` and the target `ORG_NAME.mcp.apigee.internal` (`mcp.apigee.internal` also supported for backward compatibility).
- Security: the source recommends securing the MCP Discovery Proxy with OAuth tokens or an API key. The curl samples treat `TOKEN` as optional, so an unsecured proxy accepts unauthenticated calls.
- Omitted blocks: the `gcloud auth login` / `gcloud config set project $PROJECT_ID` block, the `echo` check, the stateful `tools/list` request and responses for `initialize` / `tools/list`, and the stateless `tools/call` request (same `_meta` object, header `Mcp-Method: tools/call`, header `Mcp-Name` equal to `params.name`).
- Stateless `tools/list`: on Apigee hybrid `1.17.0` through `1.17.3` skip this step (stateless support starts at `1.17.4`). Results include `resultType`, `cacheScope`, and `ttlMs`.
- Related products: API hub and its ingestion are covered by `gcp-api-management`; hybrid enablement by `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-quickstart (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-mcp-overview.md](./apigee-mcp-overview.md)
- [manage-mcp-tool-access.md](./manage-mcp-tool-access.md)
