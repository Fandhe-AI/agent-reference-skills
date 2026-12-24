---
source: https://docs.cloud.google.com/service-health/docs/agent-skills-overview
---

# Service Health agent skill and MCP server

The agent skill `servicehealth-incident-correlation` tells an AI agent how to check whether a Google Cloud incident affects a project and how to report the published symptoms and workarounds. The Personalized Service Health remote MCP server gives AI applications read access to the events.

## Signature / Usage

### Install the agent skill

```bash
npx skills add google/skills --skill servicehealth-incident-correlation
```

### Tool arguments

List active events (`list_project_events`):

```json
{
  "parent": "projects/ecommerce-prod/locations/global",
  "filter": "state=ACTIVE"
}
```

List the resources that an incident affects (`list_project_impacts`, Preview):

```json
{
  "parent": "projects/ecommerce-prod/locations/global",
  "filter": "events:\"projects/ecommerce-prod/locations/global/events/YXFBQBKWLAER\""
}
```

## Options / Props

### MCP server

| Item | Value |
|---|---|
| Endpoint | `https://servicehealth.googleapis.com/mcp` |
| Transport | Streamable HTTP |
| Enablement | Enabled when you enable the Personalized Service Health API |
| Roles | On the project: MCP Tool User (`roles/mcp.toolUser`), which has `mcp.tools.call`, and a role that can read the events, such as Personalized Service Health Viewer (`roles/servicehealth.viewer`); see [manage-access.md](./manage-access.md) |
| Authentication | OAuth 2.0 with IAM |
| OAuth scope | `https://www.googleapis.com/auth/servicehealth.read-only` |

### MCP tools

| Tool | Stage |
|---|---|
| `list_project_events` | |
| `get_project_event` | |
| `list_project_impacts` | Preview |
| `get_project_impact` | Preview |

### Reference files in the skill

| Topic |
|---|
| Supported products and resource-level impact coverage |
| REST API and Google Cloud CLI fallback |
| Errors and resolutions |
| Report examples |
| Usage attribution |

## Notes

- An empty `list_project_impacts` response doesn't mean that the project is unaffected: `Impact` records exist only for incidents where the affected resources can be identified. Use the relevance of the event to decide whether an incident affects the project ([concepts.md](./concepts.md)).
- The MCP server page lists only MCP Tool User as a required role. The Google Cloud MCP access control page adds "the required roles for any Google Cloud products or services that you access", so the table also lists the Service Health role.
- The source recommends a separate identity for agents that use MCP tools, so that access can be controlled and monitored.
- If you use Model Armor with this MCP server: requests go through cross-jurisdictional routing, which might break data residency commitments, and with logging enabled Model Armor logs the entire payload, which might expose sensitive information.
- The skill is installed from the `google/skills` repository on GitHub. Review its content before you give an agent access to a project.
- Source: https://docs.cloud.google.com/service-health/docs/agent-skills-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/service-health/docs/use-service-health-mcp (MCP server, tools and tool arguments; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/mcp/access-control (roles for MCP tools; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/service-health/docs/manage-access (Viewer role; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/service-health/docs/release-notes (November 19, 2026 entry; retrieved 2026-12-24)

## Related

- [overview.md](./overview.md)
- [concepts.md](./concepts.md)
- [list-events.md](./list-events.md)
- [manage-access.md](./manage-access.md)
