# Tool Search

Progressive-disclosure layer, active by default (`tools.tool_search.enabled: auto`, currently an alias of `on`) whenever at least one deferred tool exists: MCP and plugin tools (and explicitly named cold built-ins) are replaced in the model-visible tools array by three bridge tools, and the model loads each tool's schema on demand. Set `enabled: off` to keep every tool eager.

## Signature / Usage

```text
tool_search(queries, limit?)   search the deferred-tool catalog (one or more queries)
tool_describe(names)           load the full schemas for one or more tools
tool_call(calls)               invoke deferred tools; `calls` is an array of {name, arguments}
```

```yaml
tools:
  tool_search:
    enabled: auto       # auto (default), on, or off
    threshold_pct: 5
    search_default_limit: 5
    max_search_limit: 25
    listing: auto
    listing_max_tokens: 4000
    defer:              # replaces the curated default; [] keeps every tool eager
      - computer_use
      - session_search
```

## Options / Props

| Key | Default | Meaning |
| --- | --- | --- |
| `enabled` | `auto` | `auto` / `on` activate whenever at least one deferred tool exists (`auto` is currently an alias of `on`); `off` keeps everything eager |
| `threshold_pct` | `5` | Listing budget as a percentage of context length (0-100) |
| `search_default_limit` | `5` | Hits per query when `limit` is omitted |
| `max_search_limit` | `25` | Upper bound per query (1-50) |
| `listing` | `auto` | Embed a grouped name + first-sentence manifest (60 characters max); `on` / `off` force |
| `listing_max_tokens` | `4000` | Absolute cap on the embedded listing (200-60000) |
| `defer` | curated list | Tool names replaced by the bridge; an explicit list replaces the curated default |
| `tools.connectors.enabled` | `true` | `false` never touches connector routes |
| `nous.guest` | (default on) | `false` opts out of the free Nous identity created for connectors |

Legacy form: `tools: {tool_search: true}` equals `{enabled: auto}`.

## Tiers

| Tier | Condition | What the model sees |
| --- | --- | --- |
| 0 | No deferred tools | Every tool eager, no bridge |
| 1 | Deferred catalog listing fits the budget | Bridge + manifest of every deferred tool (degrades per server to names-only or a summary line) |
| 2 | Listing exceeds the budget even names-only | Bare bridge + one line per server (name + tool count) |

The budget is `min(threshold_pct% of context, listing_max_tokens)`, re-evaluated each time the tools array is built.

## Notes

- `auto` is reserved for future mode changes, so set `on` / `off` explicitly to fix the behavior.
- Core working-set tools (`terminal`, `read_file`, `write_file`, `patch`, `search_files`, `memory`, `browser_exec`, `web_search`, `web_extract`, `clarify`, `execute_code`, `delegate_task`, ...) stay eager by default; the curated `defer` list covers cold built-ins such as `computer_use` and `session_search`.
- `tool_call` unwraps the bridge: hooks, guardrails and approvals run against the real tool name. A batch holds up to 10 entries. Per the Connectors section, local deferred tools stay one entry per `tool_call`: a multi-entry batch that names a local tool is rejected with a correction restating the valid shape, while connector entries in a batch are dispatched as separate gateway requests in input order. The Bridge tools section separately describes the agent splitting a batch containing local tools into one call per entry; the v0.22.2 docs state both.
- Retrieval is BM25 over tool name, source name, description and parameter names with English Snowball stemming. A tool matches only if it contains the query's rarest token and at least half of the query's answerable terms (floor engages from four answerable terms). Queries with no match return `available_sources`.
- Connectors (remote tools served by the managed tool gateway) are named `connectors__<connector>__<tool>`, discovered by `tool_search` (30-second gateway bound), and need a Nous identity; a missing link returns `CONNECTION_REQUIRED`. The `manage_connections` tool lists connectors and starts authorization; the model cannot disconnect an account.
- A deferred tool the model calls by its real name is rewritten into a `tool_call` first, so it runs through the same checks instead of failing as an unknown tool. A built-in tool's own maximums and list-length limits are left to its handler (which cuts or refuses the value as on a direct call); minimums, fixed-length lists, limits that come from the active backend, and every limit of an MCP or plugin tool are still checked locally.
- Trade-offs: one extra round trip for cold tools, no system-prompt cache benefit for deferred schemas, local argument validation instead of provider-native validation, dependence on model query quality, and toolset edits invalidate the prompt cache.
- The catalog is scoped to the session's granted toolsets, so subagents and restricted sessions cannot discover or call outside them.
- Nous identity for connectors: with no Nous account, the first `manage_connections` action (or connecting an app from the desktop Connectors page) creates a free Nous identity on every surface. Merely opening the Connectors page creates none; until an identity exists it lists the hosted apps from the Nous Portal's public catalog, which needs no sign-in. It does not change your model provider. Until it exists, `tool_search` sends nothing to the gateway and its result says hosted connectors are not set up yet. Opt out with `nous.guest: false`.
- v1.0.8: the curated default defers `computer_use`, `session_search`, `image_generate`, `todo_list`, `process_manage`, `cronjob_manage`, `browser_vault`, `text_to_speech`, `manage_catalog` and the desktop-app helpers.
- Source: https://hermesagent.com/docs/user-guide/features/tool-search (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23)

### Migration (v0.22 -> v0.23)

- Opening the desktop Connectors page no longer creates the free Nous identity (v0.22.2 said it did); connecting an app does.
## Related

- [MCP](./mcp.md)
- [Tool Gateway](./tool-gateway.md)
- [Tools](./tools.md)
