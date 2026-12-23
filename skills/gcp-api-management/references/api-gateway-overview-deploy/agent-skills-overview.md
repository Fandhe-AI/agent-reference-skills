---
source: https://docs.cloud.google.com/api-gateway/docs/agent-skills-overview
---

# API Gateway agent skills

Agent skills from the `google/skills` repository that give an AI agent reusable instructions and product knowledge for API Gateway: OpenAPI spec authoring, backend security and rate limiting, MCP server, and troubleshooting. The skills contain resources such as scripts, reference materials and templates.

## Signature / Usage

The four skills hand off tasks to each other. To install all four skills in a single command:

```bash
npx skills add google/skills --skill api-gateway-openapi-spec-authoring --skill api-gateway-backend-security-and-rate-limiting --skill api-gateway-mcp-server --skill api-gateway-troubleshooting
```

To install an individual skill:

```bash
npx skills add google/skills --skill api-gateway-troubleshooting
```

## Options / Props

| Skill | Instructions cover |
|---|---|
| `api-gateway-openapi-spec-authoring` | Writing and fixing OpenAPI documents for API Gateway: migrating OpenAPI 2.0 to 3.x, using the API Gateway extensions, fixing errors when you create an API config. Includes a script that checks an OpenAPI document before you create an API config. |
| `api-gateway-backend-security-and-rate-limiting` | Securing backend services and limiting requests: requiring API keys or JSON Web Tokens (JWTs), allowing only your gateway to call your Cloud Run or Cloud Run functions backend, setting quotas, fixing quota errors. |
| `api-gateway-mcp-server` | Exposing REST APIs as tools for AI agents with the gateway as a Model Context Protocol (MCP) server: migrating to OpenAPI 3.x, choosing which operations become tools, securing the tools, connecting an agent, fixing MCP errors. MCP support in API Gateway is in Preview. |
| `api-gateway-troubleshooting` | Diagnosing why requests through your gateway fail: reading request logs, distinguishing gateway errors from backend errors, fixing errors when you create or update a gateway, checking custom domains and TLS, preparing details for a support case. The skill doesn't change your project until you approve each change. |

## Notes

- Release note (December 02, 2026): the four skills are available in the public `google/skills` repository.
- The skills are code and instructions from a repository outside your project (`https://github.com/google/skills`), including scripts your agent can run. Review the content before you install it.
- Source: https://docs.cloud.google.com/api-gateway/docs/agent-skills-overview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/api-gateway/docs/release-notes (December 02, 2026; retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-dev-env.md](./configure-dev-env.md)
- [creating-api-config.md](./creating-api-config.md)
- [troubleshoot.md](../api-gateway-auth-ops/troubleshoot.md)
