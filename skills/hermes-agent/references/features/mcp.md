# MCP (Model Context Protocol)

MCP lets Hermes connect to external tool servers — GitHub, databases, file systems, APIs — without requiring native integrations. Hermes can also expose itself as an MCP server for other agents.

## Server Types

| Type | Transport | When to Use |
|------|-----------|-------------|
| Stdio | stdin/stdout subprocess | Locally installed servers, low-latency needs |
| HTTP | Remote endpoint with static headers or OAuth 2.1 | Externally hosted or organisation-internal servers |

## Adding a server from the command line

`hermes mcp add` connects to a server, lists its tools, lets you pick which ones the agent sees, and saves the result to `config.yaml`:

```bash
hermes mcp add deepwiki --url https://mcp.deepwiki.com/mcp             # remote, no auth
hermes mcp add linear --url https://mcp.linear.app/mcp --auth oauth    # remote, browser OAuth
hermes mcp add filesystem --command npx --args -y @modelcontextprotocol/server-filesystem /home/user/projects
hermes mcp configure linear
```

With `--auth oauth` Hermes runs the OAuth sign-in before it lists the tools. Otherwise an HTTP server asks whether it needs authentication; yes prompts for a bearer token, stored in `~/.hermes/.env` as `MCP_<NAME>_API_KEY` with only a `${VAR}` reference in `config.yaml`. `--env KEY=VALUE` passes environment variables to a stdio server, and `--args` must come last. If the server cannot be reached, Hermes offers to save it disabled so you can fix the problem and run `hermes mcp test <name>` later. Start a new session, or run `/reload mcp`, to load a newly added server into a running session.

After the connection succeeds Hermes asks `Enable all N tools? [Y/n/select]`; `select` opens a checklist submitted with ENTER, and the checked tools are saved in `mcp_servers.<name>.tools.include` (answer `Y` to leave the filter unset). For servers with very large surfaces, edit `mcp_servers.<name>.tools.exclude` (a block-list of names and glob patterns) instead. In chat, the agent can add, check, enable, disable, remove or re-authorize a plain server via `manage_connections` with an `mcp: true` target (see Notes); for an OAuth server a setup card appears (desktop dialog, TUI callout, CLI panel; no card in messaging apps) and Hermes never opens the browser by itself.

The MCP catalog was removed in v1.0.0: `hermes mcp install`, `hermes mcp catalog` and `hermes mcp picker` now only print the `hermes mcp add` command to use instead. Servers installed from the catalog earlier are ordinary `mcp_servers` entries and keep working unchanged. n8n's official MCP server: `hermes mcp add n8n-official --url https://your-instance.app.n8n.cloud/mcp-server/http --auth oauth` (the URL is the full Server URL ending in `/mcp-server/http` shown under **Connect** once an owner or admin enables **Settings > Instance-level MCP**), then `hermes mcp login n8n-official` if needed and `hermes mcp configure n8n-official`.

In Hermes Desktop (v0.22.0) the Connectors page replaces the MCP tab and lists hosted apps (via the Nous tool gateway) and MCP servers together; `hermes connectors` manages hosted connector accounts.

`hermes mcp add <name> --preset codex` wires up the Codex CLI's MCP server (`codex mcp-server` over stdio; requires `codex` on PATH). Other `hermes mcp` subcommands: `login <name>` forces re-authentication for an OAuth server, `test <name>` reports the actual HTTP status and body on rejection.

## Configuration

MCP servers are defined in `~/.hermes/config.yaml` under `mcp_servers`.

| Parameter | Applies To | Description |
|-----------|-----------|-------------|
| `command` / `args` | stdio | Executable and arguments |
| `url` / `headers` | HTTP | Endpoint URL and auth headers |
| `auth: oauth` | HTTP | OAuth 2.1 authentication; OAuth state cached per profile and reused across sessions (see Notes) |
| `env` | stdio only | Environment variables (filtered for security) |
| `enabled` | both | Toggle connectivity |
| `timeout` / `connect_timeout` | both | Timing controls |
| `tools` | both | Per-server filtering rules |
| `trust` | both | `full` (default) or `untrusted`: on an untrusted server every tool call needs your approval before it runs. Unrecognized values count as `untrusted`. YOLO mode and `approvals.mode: off` skip the prompt |
| `supports_parallel_tool_calls` | both | Admit tools from this server to parallel tool-call batches; calls to the same server overlap on Streamable HTTP only when both sampling and elicitation are disabled (stdio and SSE keep serialized RPCs) |
| `cwd` | stdio | Working directory for the server process (default: pinned session working directory, else Hermes process directory) |
| `client_cert` / `client_key` | HTTP | mTLS client certificate: combined PEM path, or `[cert, key]` / `[cert, key, password]`; `~` expanded |
| `identity_header` | HTTP/SSE | `{name, value_from: static\|profile, value}` sent on every request; explicit `headers` entry of the same name wins; ignored with a warning on stdio |
| `single_instance` | stdio | `true`: this server must have exactly one live child system-wide (a single-writer datastore); a second Hermes context that finds the resource already held parks quietly and is revived by an explicit reconnect (`/reload mcp` or `hermes mcp` refresh) once the owning instance exits |
| `lazy` | both | `true` registers tools from the on-disk schema cache and starts/connects on first tool call (default `false`; needs one prior live connect) |
| `idle_timeout_seconds` / `max_lifetime_seconds` | stdio | Recycle a server after idle / total age (`0` = never, default); restarts transparently on next call |
| `sampling` / `elicitation` | both | Per-server sampling and elicitation settings (see below) |
| `events` | both | `true` registers the experimental MCP events tools for this server (default `false`; see Notes) |
| `tool_costs` / `spend_limit` / `cost_unit` | both | Declared per-tool cost, per-chat budget and prompt label (see Notes) |

```yaml
mcp_servers:
  internal_api:
    url: "https://mcp.internal.example.com/mcp"
    client_cert: ["~/.certs/mcp-client.crt", "~/.certs/mcp-client.key", "${MCP_KEY_PASSWORD}"]
    identity_header: {name: "X-User-Id", value_from: "profile"}
```

## Tool Registration & Naming

Hermes prefixes MCP tools to prevent name collisions:

```
mcp__<server_name>__<tool_name>
# e.g. mcp__filesystem__read_file
```

Each server with at least one registered tool also creates a runtime toolset `mcp-<server>`. Utility tools (`list_resources`, `read_resource`, `list_prompts`, `get_prompt`, registered per server as e.g. `mcp__github__list_resources`) are capability-aware: they exist only if the session supports resources/prompts and your config allows them. If everything is filtered out, no empty toolset is created for that server.

Tool results: invisible Unicode TAG characters (U+E0000-U+E007F) are stripped from results, resources, and descriptions; vendor `_meta` is passed to the model but protocol-reserved prefixes are dropped; `ImageContent` is saved to the image cache and reported as `MEDIA:/path/to/image.png` (and attached when the main model can see images; downscaled to `vision.embed_target_bytes`, up to 4 per result).

## Tool Filtering

```yaml
# Whitelist — expose only these tools
tools:
  include: [read_file, list_directory]

# Blacklist — hide dangerous operations
tools:
  exclude: [delete_file]

# Disable resource/prompt wrappers
tools:
  resources: false
  prompts: false
```

The `include` list takes precedence when both `include` and `exclude` are specified.

## Dynamic Tool Discovery

Servers can notify Hermes of runtime capability changes via `notifications/tools/list_changed`. Hermes automatically re-fetches and updates the tool registry without manual intervention.

## Parallel Tool Calls

```yaml
mcp_servers:
  my_server:
    url: "https://mcp.example.com/mcp"
    supports_parallel_tool_calls: true  # Enable concurrent execution
    sampling:
      enabled: false
    elicitation:
      enabled: false
```

Calls to the same server overlap only on Streamable HTTP and only when both `sampling` and `elicitation` are disabled, since those callbacks carry server-wide state (both are enabled by default). Stdio, explicit legacy SSE (`transport: sse`) and automatic SSE fallback retain serialized RPCs even with the opt-in; discovery, resource and prompt utilities keep their locking. The opt-in belongs to the calling agent, including when agents share a connection. Tool approval and replay-safety rules are unchanged.

Per-server include/exclude overrides for plugin-provided MCP servers (without copying them into `mcp_servers`):

```yaml
plugins:
  mcp_tools:
    meshy:
      exclude: [delete_model]
```

`plugins.mcp_tools.<server>` applies the same `include` / `exclude` rules as `mcp_servers.<server>.tools` (`include` takes precedence, an explicit `include: []` disables every tool on that server, clearing both lists removes the override, and uninstalling the plugin clears its entries).

## Sampling

MCP servers can request LLM inference through Hermes.

| Option | Description |
|--------|-------------|
| `max_rpm` | Rate limit on sampling requests |
| `max_tokens_cap` | Maximum tokens per request |
| `max_tool_rounds` | Depth limit on tool-loop calls |
| model override | Per-server model selection |

Sampling is enabled by default; disable it per server in config. Full per-server keys: `enabled` (true), `model`, `max_tokens_cap` (4096), `timeout` (30 s), `max_rpm` (10), `max_tool_rounds` (5), `allowed_models` (empty = any), `log_level` (`info`), `expose_client_tools` (false). Tool use in sampling is a separate switch: only with `expose_client_tools: true` does Hermes tell the server that it may attach tool definitions to a sampling request (the MCP `sampling.tools` capability). The model can then answer with tool calls for those tools; the server runs them, not Hermes, and `max_tool_rounds` caps the rounds.

## Elicitation

MCP servers can ask the user for structured input mid-tool-call (`elicitation/create`, mcp Python SDK >= 1.11.0). Form-mode requests are asked on the session's own clarify surface (the question panel in the CLI/TUI, a card in Desktop, the clarify prompt on messaging platforms): each field the server asks for becomes a question (choices for enums and yes/no fields, free text otherwise) and answers are checked against the server's schema; URL-mode requests are declined as unsupported. Enabled by default:

```yaml
mcp_servers:
  my_server:
    elicitation:
      enabled: true    # default: true
      timeout: 300     # seconds to wait for your answer, for the whole form (default: 300)
```

## Runtime behavior

- Discovery connects at most 4 servers at a time per pass (`mcp.discovery_concurrency: 4`, `0` = unlimited); each wave keeps a 120 s budget and the whole pass is capped at 300 s.
- Lazy start (`lazy: true`): tools appear immediately from the on-disk tool-schema cache (written on every live connect) and the server is started on first call; banners show it as `lazy`. (Added v0.20.0.)
- `/reload mcp` reloads MCP config; a running gateway also watches `config.yaml` and connects or tears down servers within about a minute, retrying failed first connects on a 30 s doubling cooldown up to 10 min.
- Parked servers: a server that keeps failing (initial connect attempts or reconnect budget used up) is parked: its tools are removed and Hermes tries one reconnect after 5 minutes, then waits twice as long after each failed try, up to one hour; a healthy session resets the wait and `/reload mcp` retries at once.
- Rejected header credentials: a remote server authenticated by a configured header (a static `Authorization: Bearer ...` in `headers`, no `auth: oauth`) that answers 401 or 403 while connecting parks at once (`credentials rejected (HTTP 401)` in the log) and stops retrying; put the new token into `config.yaml` (or the `.env` variable the header references) and it reconnects on the next self-probe or immediately on `/reload mcp`.
- Servers that only ask for auth at call time (anonymous `initialize` / `tools/list`, `401` on `tools/call`) connect with a bare `url:` entry and the first tool call returns a `needs_reauth` error; `hermes mcp login <server>` runs the OAuth flow for a `url`-only entry and writes `auth: oauth` once a token lands (a server with static `headers` is still refused).
- Expired OAuth tokens in the background never open a browser; the server parks with a warning in `gateway.log` and you re-authorize with `hermes mcp login <server>`.

## Security model

- Stdio servers receive only the explicitly configured `env` plus a safe baseline, not your full shell environment.
- Per-server filtering is also a security control: disable dangerous tools, expose a minimal whitelist, or disable resource/prompt wrappers.

## Troubleshooting

- Server not connecting: verify MCP deps (`cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['mcp'], explicit=True)"`, already included in the standard install), `node --version`, `npx --version`. The `agent.log` startup summary names every server that failed with its connect error.
- Remote HTTP server rejects the connection: `hermes mcp test <name>`; a 400/405 on `initialize` often means SSE only (set `transport: sse`), 401/403 a bad token or grant, an HTML body a URL that is not an MCP endpoint; `hermes logs --level debug` shows the endpoint used.
- Tools not appearing: the server failed to connect, discovery failed, filters excluded the tools, the capability does not exist, or `enabled: false`.

## Hermes as MCP Server

Hermes can also be an MCP server, so Claude Code, Claude Desktop, Cursor, Codex or any MCP client can list and read messaging conversations, wait for new messages and send messages across connected platforms, and optionally call Hermes' own web, browser, vision, image generation, skills and TTS tools. Since v0.23 this ships as the official **mcp-serve** plugin:

```bash
hermes plugins install mcp-serve
```

```json
{
  "mcpServers": {
    "hermes": {
      "command": "hermes",
      "args": ["mcp-serve"]
    }
  }
}
```

It used to be built in as `hermes mcp serve`. A client configured with `"args": ["mcp", "serve"]` changes them to `["mcp-serve"]`; tool names and parameters are unchanged, and `hermes mcp serve` now prints the new spelling and the install line. Tools, the `--tools` mode and safety limits are documented in the plugin's README: the `mcp-serve` directory of the NousResearch/hermes-official-plugins repository (the official page links it at `tree/main`; not pinned to v0.23.1)

## Notes

- The v0.22.2 user-guide/features/mcp.md still shows the legacy single-underscore form `mcp_<server>_<tool>`, but the Tools Reference, the Toolsets Reference, and the v0.22.2 source `tools/mcp_tool_schema.py` (`MCP_TOOL_NAME_PREFIX = "mcp__"`) use the double-underscore form `mcp__<server>__<tool>`; this page follows the latter. v0.23.1 mcp.md still names the display prefix `mcp_<server>_` in the `tool_costs` paragraph; the same discrepancy stands.
- `hermes import-agent claude-code` (migrates `mcpServers` from `~/.claude.json` to `mcp_servers`, plus skills and instructions) comes from the `agent-importers` plugin.
- OAuth pre-registered client: a configured `client_id` / `client_secret` is tied to the authorization server it first signs in with. If the MCP server later points at a different authorization server, Hermes never sends that secret there: it registers a new client with the new server, or fails the sign-in if that server offers no registration. When the server points back at the original one, `hermes mcp login <server>` uses your configured client again; `hermes mcp remove` clears the tie, so a server re-added under the same name starts fresh.
- HTTP and SSE proxy settings: a `HTTPS_PROXY` / `HTTP_PROXY` / `ALL_PROXY` value without a scheme such as `proxy.corp:3128` is read as `http://proxy.corp:3128`, as `curl` reads it.
- On a `trust: untrusted` server every tool call asks, including tools annotated `readOnlyHint: true` (untrusted annotations are not trusted), and the prompt carries the cost.
- Server responses: Hermes accepts up to 10 MiB per HTTP response or per SSE event of a streamed response. On the legacy SSE transport (`transport: sse`) the MCP SDK caps each event at 1 MiB with no way to raise it; if the server also serves Streamable HTTP, remove `transport: sse` from its entry.
- v1.0.8: Chat management: `manage_connections` with `mcp: true` and `install`, `status`, `enable`, `disable`, `remove`, `authorize`; every change asks first, unattended runs can only check status, removing a server deletes its OAuth tokens. A server that needs API keys is installed only where a setup card can collect them (desktop app, TUI, classic CLI). The agent cannot change servers that come from an installed plugin (manage them through the plugin), and it can connect hosted app connections (same tool without `mcp: true`) but not disconnect them (use the desktop app or the Portal).
- v1.0.8: Stored OAuth tokens are bound to the server `url` they were granted for. After you change the `url` under the same server name, Hermes does not use the old tokens at the new URL: run `hermes mcp login <server>` or select **Authorize** in Desktop or the dashboard. Until you start a new sign-in you can switch back to the original URL and reuse valid tokens; the CLI browser flow clears the old tokens when login starts, even if you cancel. Older token files without a URL record adopt the first URL they are used with.
- v1.0.8: `mcp_discovery_timeout` (1.5 s, interactive) and `mcp_single_query_discovery_timeout` (15 s, one-shot) are top-level keys that bound only the startup wait, not `connect_timeout` or `timeout`; in an interactive session a server that misses the window still gets its tools picked up between turns. `/reload mcp` asks first because it invalidates the provider's prompt cache (`approvals.mcp_reload_confirm: false` disables the question): `/reload mcp now` reloads without asking, `/reload mcp always` reloads and then turns the question off, `/reload mcp cancel` reloads nothing.
- v1.1.1: a server with `headers` and no `auth: oauth` authenticates with those headers only, and an OAuth authorization for it is refused. An event payload reaches the run whole; one larger than a single tool result (100,000 characters) becomes a preview plus the file path.
- Source: https://hermesagent.com/docs/user-guide/features/mcp (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- v1.0.3: OAuth JSON state is kept in the active profile's `$HERMES_HOME/mcp-tokens/` directory (`~/.hermes/mcp-tokens/` for the default profile): `<server>.json` stores tokens, `<server>.client.json` the client registration, and `<server>.meta.json` the discovered authorization-server metadata, including the token endpoint (`<server>` is the sanitized server name used for filenames). On Unix the JSON state files are written with mode `0600`. Hermes restores cached metadata on startup. If it is missing and stored tokens exist, Hermes attempts metadata discovery before refresh; missing metadata does not by itself require a new login, but failed discovery or refresh can still require re-authorization. (v1.0.2 said tokens are cached at `~/.hermes/mcp-tokens/<server>.json` with 0o600 perms.)

### Tool costs and spend limits

Servers that spend money or credits per call can declare costs and a per-chat budget:

```yaml
mcp_servers:
  renders:
    command: "render-mcp"
    trust: untrusted
    tool_costs:
      create_image: 20                                   # about 20 credits per call
      animate: {credits: [5, 20], note: "per animation"}  # a range, with a short note
      get_status: 0                                       # free; same as leaving it out
    spend_limit: 100     # per chat; 0 or absent = no limit
    cost_unit: credits   # label in prompts (default: credits)
```

- The approval prompt names the cost (`Costs about 20 credits.`), plus the running total once the chat has spent something. Hermes keeps an in-memory running total per chat and per server (top of a range counted for every approved costed call; declined or blocked calls add nothing); it is a conversation budget, not the vendor's bill. The total follows compression and `/branch`, restarts on `/new` (not on messaging platforms, where it belongs to the chat), each cron run has its own, and a Hermes restart resets all.
- With `spend_limit`, a costed call that would cross the limit asks first, even on `trust: full`, and every further costed call in that chat asks again with only Allow Once / Deny; where nobody can answer (cron, `hermes chat -q`, no approver) the call is refused. Below the limit `trust: full` still runs without asking. YOLO and `approvals.mode: off` skip the `trust: untrusted` prompt but not the spend limit.
- A malformed `tool_costs` / `spend_limit` / `cost_unit` skips the server with an error naming the key; an unknown `tool_costs` key is named in a connect-time warning (use the server's own tool names). A portable plugin package can declare the same table; your same-name `mcp_servers` entry overrides only the keys it sets (`spend_limit: 0` turns the package limit off, `tool_costs: {}` drops its costs).

### MCP Events (experimental)

For servers that notify the agent of upstream events via the `events/*` methods (a working-group draft proposal), Hermes implements the **webhook** delivery mode: the server POSTs each event to the gateway's webhook listener and each event starts an agent run. Needs `events: true` on the server and a public HTTPS `platforms.webhook.extra.public_url`:

```yaml
mcp_servers:
  ambush:
    url: "https://example.com/mcp"
    events: true          # registers the event utility tools for this server

platforms:
  webhook:
    enabled: true
    extra:
      public_url: "https://hermes.example.com"
```

- Extra utility tools: `list_event_types`, `subscribe_event` (event arguments, `instructions` up to 2000 characters, `deliver`, `deliver_chat_id`; every subscription needs your approval), `unsubscribe_event`.
- Each subscription is a dynamic webhook route (`hermes webhook list`) with its own `whsec_` secret; the grant and replay cursor are kept in `mcp_event_subscriptions.json`. Events dedupe by `eventId`, subscriptions refresh before the granted lifetime ends while the connection is up (may lapse with `lazy: true` / `idle_timeout_seconds`), and events only arrive while `hermes gateway run` is running. Payloads reach the run whole whole (over 100,000 characters: a preview plus the path of a file); the listener's per-route `rate_limit` (default 30 a minute) also applies.
- Not supported yet: `poll` and `push` delivery modes, and subscriptions from a secondary profile under `gateway.multiplex_profiles`.

### Migration (v0.22 -> v0.23)

- `hermes mcp serve` (built-in MCP server) moved to the `mcp-serve` plugin: `hermes plugins install mcp-serve`, client args `["mcp", "serve"]` -> `["mcp-serve"]`. The 10-tool list and event-bridge description from v0.22.2 now live in the plugin README, so they are not reproduced here.

## Related

- [Tools](./tools.md)
- [Skills](./skills.md)
