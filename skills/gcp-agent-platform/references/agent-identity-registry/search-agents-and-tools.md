---
source: https://docs.cloud.google.com/agent-registry/search-agents-and-tools
---

# Search for agents, tools and skills in Agent Registry

Agent Registry lets you search registered agents, A2A skills, standalone skills and MCP servers by keyword, prefix or natural language (in gcloud and the API, natural-language (semantic) search is for standalone skills only; see below), from the Google Cloud console, the gcloud CLI or the Agent Registry API. Keyword and prefix searches match names, identifiers and metadata; semantic search finds conceptually related capabilities by intent. Which method applies to which target (not in the official docs): in gcloud 593.0.0 and the `agentregistry.v1` API, semantic search (`--search-type=semantic`, `searchType`) exists only for standalone skills (`gcloud agent-registry skills search`, `SearchSkillsRequest`); agents and MCP servers are searched only with `--search-string` / `searchString` expressions (`agents search` and `mcp-servers search`; `SearchAgentsRequest` and `SearchMcpServersRequest` have no search type). Whether the console offers semantic search for agents or MCP servers is not confirmed in the official docs. You can't use search queries to discover endpoints; list and filter them by metadata instead.

## Signature / Usage

### Search agents and MCP servers by keyword (gcloud)

Keyword queries accept free-text strings and the operators `AND`, `OR` and `NOT`. `REGION` is the registry region or `global`.

```bash
gcloud agent-registry agents search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string="flight OR booking"
```

```bash
gcloud agent-registry agents search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string='skills.tags:incident OR skills.examples:"rollout"'
```

```bash
gcloud agent-registry mcp-servers search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string="database"
```

### Search by keyword (REST)

Send a `POST` request to `agents:search` or `mcpServers:search` with the `searchString` field.

These REST requests send the access token of the gcloud CLI's active account (`gcloud auth print-access-token` without `ACCOUNT`: "If not specified, the current active account will be used."), not the Application Default Credentials (ADC) that the SDK examples use. Run `gcloud auth login` and check the active account with `gcloud auth list` ("shows which account is active"), or use `gcloud auth application-default print-access-token` ("print an access token for your current Application Default Credentials") in its place to send the ADC token (gcloud 593.0.0 help); with user ADC, also send `X-Goog-User-Project: QUOTA_PROJECT_ID` with the request, and the caller needs `serviceusage.services.use` on that project (system parameters: "A caller-specified project for quota and billing purposes. The caller must have `serviceusage.services.use` permission on the project.", https://docs.cloud.google.com/apis/docs/system-parameters; not in the official docs for this page). The examples below do not add this header. Also check `gcloud config get auth/impersonate_service_account`: while the `auth/impersonate_service_account` property is set in the active configuration, "all API requests will be made as the given service account or target service account in an impersonation delegation chain instead of the currently selected account" (`gcloud config set` help), so the token and the IAM permissions that apply to the search can be the service account's, not the active account's (not in the official docs; the `print-access-token` help does not state this).

All REST examples on this page use the same handling (not in the official docs) and need Bash or Zsh (for the `<(...)` process substitution) and curl 7.76.0 or later (for `--fail-with-body`; Notes): `--fail-with-body` makes `curl` exit non-zero on an HTTP error instead of looking like success; the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`; and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

Adapted (not in the official docs): `--fail-with-body`, the `TOKEN` header file, `-q` and the subshell, as described before the first REST example (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json" \
    -d '{"searchString": "flight OR booking"}' \
    "https://agentregistry.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/agents:search" )
```

Adapted (not in the official docs): `--fail-with-body`, the `TOKEN` header file, `-q` and the subshell, as described before the first REST example (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json" \
    -d '{"searchString": "database"}' \
    "https://agentregistry.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/mcpServers:search" )
```

The two commands above are the one example per endpoint. The source shows each of the following request bodies as its own `curl` command; to run one, put it in the `-d` argument of the example for the same endpoint (not in the official docs; the bodies are verbatim from the source, except the `Prod_Server_*` row, as noted there):

| `-d` body (from the source) | Endpoint | What it matches (the source's description) |
|---|---|---|
| `{"searchString": "flight OR booking"}` | `agents:search` | "search for an agent that can handle flight bookings" |
| `{"searchString": "database"}` | `mcpServers:search` | "Search for an MCP server that provides database tools" |
| `{"searchString": "displayName:Best_A2A_*"}` | `agents:search` | "search for agents whose display name begins with `Best_A2A_*`" |
| `{"searchString": "displayName:Prod_Server_*"}` | `mcpServers:search` | "search for MCP servers whose display name begins with `Prod_Server_*`"; the expression is from the source's gcloud example, and this REST body is not in the official docs |
| `{"searchString": "agentId:\"urn:agent:googleapis.com:*\""}` | `agents:search` | "Built-in Google agents" |
| `{"searchString": "agentId:\"urn:agent:projects-*\""}` | `agents:search` | "Project-scoped agents"; the source says to use `urn:agent:projects-PROJECT_NUMBER:*` "to target a specific project" |

### Search by prefix

Prefix searches use the `*` suffix wildcard and are optimized for low latency (for example autocomplete).

```bash
gcloud agent-registry agents search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string="displayName:Best_A2A_*"
```

```bash
gcloud agent-registry mcp-servers search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string="displayName:Prod_Server_*"
```

Over REST, pass the prefix expression in `searchString`: `agents:search` for agents and `mcpServers:search` for MCP servers (see the table in Search by keyword (REST)). The official docs show a REST prefix example for agents only; for MCP servers they show the prefix only in the gcloud example above.

### Find components by source prefix

URN prefix search with `agentId` applies to agents. For MCP servers, the searchable fields table below marks `mcpServerId` as not supporting prefix search; you target it with the `:` operator like any field filter, and it "also supports exact matches with `=`". To find MCP servers by prefix, use a `displayName` prefix (not in the official docs).

Built-in Google agents and Google and Google Cloud remote MCP servers use `urn:agent:googleapis.com:` or `urn:mcp:googleapis.com:`. Project-scoped components use `urn:agent:projects-` or `urn:mcp:projects-` followed by the project number, for example `urn:agent:projects-PROJECT_NUMBER:`. Use the `agentId` field for agents.

```bash
gcloud agent-registry agents search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string='agentId:"urn:agent:googleapis.com:*"'
```

```bash
gcloud agent-registry agents search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string='agentId:"urn:agent:projects-*"'
```

```bash
gcloud agent-registry agents search \
    --project=PROJECT_ID \
    --location=REGION \
    --search-string='agentId:"urn:agent:projects-PROJECT_NUMBER:*"'
```

Over REST, pass the `agentId` prefix in `searchString` of the `agents:search` request (see the table in Search by keyword (REST)).

### Search across a management boundary (Preview)

From the management project, a search covers the "auto-discovered agents and MCP servers in the specified location from all member projects in the management boundary, alongside any registered `Service` resources created in that location in the management project" (the source's words); components registered manually in a member project stay in that project and don't appear (Notes). Search agents:

```bash
gcloud agent-registry agents search \
    --project=MANAGEMENT_PROJECT_ID \
    --location=LOCATION \
    --search-string="analytics"
```

Adapted (not in the official docs): the same search for MCP servers, with `gcloud agent-registry mcp-servers search` and the same `--project`, `--location` and `--search-string` flags (gcloud 593.0.0 help).

```bash
gcloud agent-registry mcp-servers search \
    --project=MANAGEMENT_PROJECT_ID \
    --location=LOCATION \
    --search-string="analytics"
```

Narrow to a member project by its project number in the agent identifier:

```bash
gcloud agent-registry agents search \
    --project=MANAGEMENT_PROJECT_ID \
    --location=LOCATION \
    --search-string='agentId:"urn:agent:projects-MEMBER_PROJECT_NUMBER:*"'
```

### Search for standalone skills

Skill search uses `--query` and `--search-type` in gcloud. Keyword search:

```bash
gcloud agent-registry skills search \
    --project=PROJECT_ID \
    --location=REGION \
    --query="displayName:cloud-* AND description:database" \
    --search-type=keyword
```

Semantic search:

```bash
gcloud agent-registry skills search \
    --project=PROJECT_ID \
    --location=REGION \
    --query="manage and configure relational databases" \
    --search-type=semantic
```

Search for skills from a verified Google-managed publisher:

```bash
gcloud agent-registry skills search \
    --project=PROJECT_ID \
    --location=REGION \
    --query="publisher:cloud.google.com" \
    --search-type=keyword
```

## Options / Props

### Agent and MCP server search fields

| Field filter | Agentic component | Prefix search supported | Description |
|---|---|---|---|
| `displayName` | Agents and MCP servers | Yes | Display name of the agent or MCP server. |
| `name` | Agents and MCP servers | Yes | Resource name of the agent or MCP server. |
| `agentId` | Agents | Yes | Agent identifier URN (also supports exact matches with `=`). |
| `mcpServerId` | MCP servers | No | MCP server identifier URN (also supports exact matches with `=`). |
| `description` | Agents | No | Description of the agent. |
| `skills` | Agents | No | Searches across all inline A2A skill fields extracted from the Agent Card. |
| `skills.id`, `skills.name`, `skills.description`, `skills.tags`, `skills.examples` | Agents | No | Targets a specific inline A2A skill field extracted from the Agent Card. |

### Skill search fields

| Field name | Case behavior | Prefix search | All-fields search | Description |
|---|---|---|---|---|
| `displayName` | Case insensitive | Yes | Yes | The display name of the skill. Use this field to search for common names. |
| `description` | Case insensitive | No | Yes | The detailed description of the skill's purpose and functionality. Use this field to search for keywords. |
| `name` | Case insensitive | Yes | Yes | The resource name of the skill. Use this field to search by resource name. |
| `skillId` | Case insensitive | Yes | Yes | The skill identifier of the skill. Use this field to find a specific publisher's assets. For example, the format for Google-managed skills is `urn:skill:PUBLISHER_ID:NAMESPACE:SKILL_ID`. |
| `publisher` | Case insensitive | Yes | No | The publisher associated with the skill. Use this field to filter by the publishing organization. |
| `frontmatter.name` | Case insensitive | No | No | The name of the skill defined in the front matter of the `SKILL.md` file. |
| `frontmatter.description` | Case insensitive | No | No | The description of the skill defined in the front matter of the `SKILL.md` file. |
| `frontmatter.compatibility` | Case insensitive | No | No | The compatibility of the skill defined in the front matter of the `SKILL.md` file. |
| `frontmatter.license` | Case insensitive | No | No | The license of the skill defined in the front matter of the `SKILL.md` file. |
| `frontmatter.allowed_tools` | Case insensitive | No | No | The allowed tools of the skill defined in the front matter of the `SKILL.md` file. |
| `frontmatter.metadata.KEY` | Case insensitive | No | No | A custom metadata key-value entry defined in `metadata` in the front matter of the `SKILL.md` file. Supports the `:` operator in search queries and exact matches (`=` and `!=`) in filters. |
| `state` | Case insensitive | No | No | The current lifecycle state of the skill, such as `ACTIVE`, `DRAFT`, `DISABLED`, `DEPRECATED`, or `DECOMMISSIONED`. This field is only available in filters and supports exact matches (`=` and `!=`). |
| `targetState` | Case insensitive | No | No | The target lifecycle state of the skill, such as `ACTIVE`, `DRAFT`, `DISABLED`, `DEPRECATED`, or `DECOMMISSIONED`. This field is only available in filters and supports exact matches (`=` and `!=`). |
| `defaultRevisionFindingCount` | Not applicable | No | No | The number of security findings detected in the skill's default revision. This field is only available in filters and supports exact matches (`=` and `!=`) and range operators (`<`, `<=`, `>`, and `>=`), such as `defaultRevisionFindingCount = 0` or `defaultRevisionFindingCount > 0`. |
| `createTime` | Not applicable | No | No | The timestamp when the skill was created. This field is only available in filters. Supports range operators, such as `<`, `>`, and exact matches. |
| `updateTime` | Not applicable | No | No | The timestamp when the skill was last updated. This field is only available in filters. Supports range operators, such as `<`, `>`, and exact matches. |

## Notes

- Agent and MCP server field filters: use the `:` operator to narrow to one field, for example `skills.tags:incident` (the source: "To narrow your search to a specific field, use the `:` operator"). Operators per field in the Agent and MCP server search fields table: `:` targets any field in the table; the `*` suffix wildcard ("Prefix searches use the `*` suffix wildcard symbol to search for the beginning of a word") works only on the fields whose Prefix search supported column says Yes (`displayName`, `name` and `agentId`); `agentId` and `mcpServerId` also support exact matches with `=` (the table cells: "also supports exact matches with `=`"). The table names no exact-match operator for the other fields. Without a field filter, the source says "Agent Registry checks all indexed fields on the agentic component's discovery resource, including inline A2A skills on agents and tool names and descriptions on MCP servers"; MCP tool names and descriptions have no field filter of their own in the search fields table, so they are matched only by a search without a field filter (not in the official docs).
- Keyword skill search (`--search-type=keyword`) scans only basic metadata attributes such as display name, description, resource name and skill identifier; it is optimized for low-latency searches, exact lookups and name autocomplete.
- Semantic skill search (`--search-type=semantic`): the source says it "automatically indexes the complete contents of the `SKILL.md` payload, including natural language instructions, scripts, and metadata assets"; it identifies conceptual themes and is optimized for orchestrator agents discovering capability bundles by intent.
- The source also shows the skill searches as `curl -X POST` requests to `.../skills:search` with a JSON body (`searchString`, `searchType` `KEYWORD` / `SEMANTIC`). Those REST blocks are left out: the Agent Registry Discovery documents (`agentregistry` v1 and v1alpha) define `skills.search` as `GET` with `searchString`, `searchType`, `filter`, `pageSize` and `pageToken` as query parameters and no request body. `agents:search` and `mcpServers:search` are `POST` with a `searchString` body, as shown above. The method is `agentregistry.projects.locations.skills.search` in the v1 Discovery document (https://agentregistry.googleapis.com/$discovery/rest?version=v1): `GET https://agentregistry.googleapis.com/v1/{+parent}/skills:search`, with `searchString` and `searchType` as query parameters (URL-encode their values in the request URL; not in the official docs). The Agent Registry REST reference (https://docs.cloud.google.com/agent-registry/reference/rest) has no page for it: `https://docs.cloud.google.com/agent-registry/reference/rest/v1/projects.locations.skills/search` returned HTTP 404 on 2026-11-22.
- Console keyword searches need at least three characters (for example `flight`, `database`, or a field filter such as `Name:booking`).
- What each search covers: the Agent and MCP server search fields table lists the fields you can target with a field filter (for agents `displayName`, `name`, `agentId`, `description` and the inline A2A `skills` fields from the Agent Card; for MCP servers `displayName`, `name` and `mcpServerId`), while a search without a field filter checks all indexed fields, which on MCP servers also include tool names and descriptions (previous items); keyword skill search scans the basic metadata attributes, and semantic skill search the whole `SKILL.md` payload, as the two items above say. The source's overview sentence is "Search queries evaluate agent, MCP server, and skill capability descriptions, tool schemas, and skill instructions."; the page does not say which of these a given search type covers beyond the items above (not in the official docs). The source says "Custom fields inside the Agent Card and transport `protocols` aren't indexed for search. Instead, you can inspect that information by using filters for metadata when you list or describe agents." Not in the official docs: `list --filter` narrows a list by metadata such as `protocols.type` (example below), while `gcloud agent-registry agents describe` has no `--filter` flag (gcloud 593.0.0) and returns one agent's full Agent Card, whose custom fields you read in the returned card. `Endpoint` resources don't support search queries: use the Endpoints tab, `gcloud agent-registry endpoints list --filter` or the `endpoints.list` REST method. To filter lists, use `--filter` in `gcloud agent-registry agents list`, `mcp-servers list` or `skills list`. The source's example is for agents only: "include `--filter='protocols.type="A2A_AGENT"'` to the `gcloud agent-registry agents list` command to show only A2A agents, and run `gcloud agent-registry agents describe` to view an agent's full Agent Card and `protocols` endpoints". For standalone skills, the Skill search fields table marks `state`, `targetState`, `defaultRevisionFindingCount`, `createTime` and `updateTime` as "only available in filters" and gives `defaultRevisionFindingCount = 0` and `defaultRevisionFindingCount > 0` as expressions; the page does not say whether these apply to `gcloud agent-registry skills list --filter` or to the skill search `filter`, and gives no `skills list --filter` example (not in the official docs).
- `REGION` / `LOCATION` can be a region such as `us-central1`, a multi-region such as `us` or `eu`, or `global` (the registry location). With a management boundary, a search from the management project covers auto-discovered agents and MCP servers in that same location from all member projects, and `Service` resources registered in that location in the management project itself; manually registered resources in member projects are not included (see the next item).
- Management boundary search (Preview) is subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support. In search results from the management project each resource name uses the project in the request URL and keeps the registered ID; the registry identifier retains the member project. The source says "manually registered `Service` resources and `Binding` resources created in a member project remain scoped to that member project and don't appear in management project search results. To make them visible across the management boundary, create them in the management project." The searches on this page return agents and MCP servers (and skills); Bindings are not returned by them (not in the official docs). To inspect Bindings, list them with `gcloud agent-registry bindings list --project=MANAGEMENT_PROJECT_ID --location=LOCATION`; use the management project's ID for Bindings created in the management project, or the member project's ID for Bindings created in a member project, which stay scoped to it as quoted above (`--project` sets the project of the location resource: "provide the argument --project on the command line"; gcloud 593.0.0: "Enumerate connections between source agents and target resources (downstream agents, MCP servers, endpoints) or auth providers in a targeted location.") or the REST `projects.locations.bindings.list` method (`GET v1/projects/{projectsId}/locations/{locationsId}/bindings`, Discovery `agentregistry.v1`).
- Skill search runs against the default skill revision and filters results by IAM: "A search request returns only the skills for which you have the `agentregistry.skills.get` permission, whether granted at the project level or through a resource-level IAM policy on the skill" (resource-level skill access: https://docs.cloud.google.com/agent-registry/manage-skills#manage-skill-access). The Required roles item below lists the roles that the page asks for on the governance project to search; the page does not say whether agent and MCP server results are filtered the same way (not in the official docs). Not in the official docs: `roles/agentregistry.viewer` and `roles/agentregistry.user` both include `agentregistry.skills.search` and `agentregistry.skills.get` (IAM roles page), so either role granted on the project lets the principal view every skill in the project. (a) Project-wide viewing: grant one of them on the project. (b) Per-skill viewing, as a configuration to verify and not a confirmed minimum: on the project grant only the search permission (`agentregistry.skills.search`), for example with a custom role, and grant view access on individual skills through their resource-level IAM policy. The official docs say results are filtered by `agentregistry.skills.get` (quoted above) but don't state which permission authorizes the search request itself, so test this setup with a principal before relying on it; before relying on it, check the principal's effective permissions on the project, including the automatic `roles/agentregistry.viewer` grant to agent workloads in projects under an organization (manage-skills page) and grants inherited from folders or the organization, and verify with that principal that a skill you have not shared is neither returned by search nor retrievable. The documented options are the following. The manage-skills page says "To share a skill with other users, groups, service accounts, or agent identities without granting project-wide access, you can manage the resource-level IAM policy on the `Skill` resource", for example granting "the Agent Registry API Viewer role so a principal can view, search, and download the skill", and "You can also configure IAM Conditions on project-level IAM bindings to restrict access to specific `Skill` and `SkillRevision` resources." It also says that when you register a skill, "If your project belongs to an organization, Agent Registry also grants the Agent Registry API Viewer (`roles/agentregistry.viewer`) role to your agent workloads in the project." (https://docs.cloud.google.com/agent-registry/manage-skills). Syntax elements: boolean operators `AND` / `OR` / `NOT`, field filters with `:` (for example `displayName:database`) and the `*` suffix wildcard for prefixes (for example `displayName:cloud-*`).
- Google-managed skills are discoverable from any project; the list is in the `google/skills` repository on GitHub (https://github.com/google/skills/tree/main).
- Required roles on the governance project: the source names Agent Registry API Viewer (`roles/agentregistry.viewer`) to "Search for agents, tools, and skills" and Agent Registry User (`roles/agentregistry.user`) to "Search for and view standalone skills". The IAM roles page for Agent Registry (https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry) lists `agentregistry.skills.search`, `agentregistry.skills.get` and `agentregistry.skills.list` in both roles, so either role, granted on the project, can search and view every standalone skill in it (for per-skill access, see the item above); the User role ("Create, update, and delete skills and skill revisions.") adds `agentregistry.skills.create`, `agentregistry.skills.update` and `agentregistry.skills.delete`.
- Source inconsistency: this page lists `roles/agentregistry.user` for "Search for and view standalone skills", while the Agent Registry setup page defines `roles/agentregistry.viewer` as able to "view and search agents, MCP servers, tools, standalone skills, skill revisions, publishers, endpoints, and bindings" and `roles/agentregistry.user` as adding create, update and delete on skills (setup.md; https://docs.cloud.google.com/agent-registry/setup, retrieved 2026-11-21).
- Agent Registry skills (`SKILL.md` packages and `skillId` URNs) are Google Cloud registry resources, not Claude Code Agent Skills.
- The source also shows the Console search bar steps. REST requests go to https://agentregistry.googleapis.com/v1; searchable-field details are in https://docs.cloud.google.com/agent-registry/reference/rest.
- Source: https://docs.cloud.google.com/agent-registry/search-agents-and-tools (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin). The run requirements are stated before the first REST example; for them, `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0." (`-H @file` needs 7.55.0). `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

- Adapted from the official docs: the management boundary section adds a `gcloud agent-registry mcp-servers search` example next to the source's `agents search`, because the source says the search covers "auto-discovered agents and MCP servers"; the command and its flags (`--location`, `--search-string`, global `--project`) are from the gcloud 593.0.0 help and pass the parse check.
## Related

- [concepts.md](./concepts.md)
- [setup.md](./setup.md)
- [overview.md](./overview.md)
