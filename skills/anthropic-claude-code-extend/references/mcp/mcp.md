<!-- source: https://code.claude.com/docs/en/mcp.md / last verified: 2026-12-10 -->

# Connect Claude Code to tools via MCP

Learn how to connect Claude Code to your tools with the Model Context Protocol (MCP). Full reference; see the MCP quickstart for a step-by-step walkthrough.

## Signature / Usage

```bash
# HTTP (recommended)
claude mcp add --transport http notion https://mcp.notion.com/mcp
claude mcp add --transport http secure-api https://api.example.com/mcp \
  --header "Authorization: Bearer your-token"

# stdio (local process)
claude mcp add --env AIRTABLE_API_KEY=YOUR_KEY --transport stdio airtable \
  -- npx -y airtable-mcp-server

# WebSocket / SSE (SSE deprecated, use HTTP where available)
claude mcp add-json events-server \
  '{"type":"ws","url":"wss://mcp.example.com/socket","headers":{"Authorization":"Bearer YOUR_TOKEN"}}'

claude mcp list
claude mcp get <name>
claude mcp remove <name>
/mcp   # inside a session: status, auth, tool inspection
```

Subscribe to MCP events (public beta, opt-in) on macOS, Linux or WSL:

```bash
CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1 claude
```

Windows PowerShell:

```powershell
$env:CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS = "1"
claude
```

Run an MCP skill (`<server>:<skill>`):

```text
/docs:pdf report.pdf
```

## Options / Props

| Scope | Loads in | Shared with team | Stored in |
| --- | --- | --- | --- |
| `local` (default) | Current project only | No | `~/.claude.json` (per-project entry) |
| `project` | Current project only | Yes, via `.mcp.json` in repo root | `.mcp.json` |
| `user` | All your projects | No | `~/.claude.json` (top-level `mcpServers`) |

| `claude mcp add` flag | Description |
| --- | --- |
| `--transport http\|sse\|stdio` | Transport (`-t`); WebSocket configured via `add-json` with `"type":"ws"` |
| `--header "Key: value"` | Static auth header (`-H`) |
| `--env KEY=value` | Environment variable for the server process (`-e`) |
| `--scope local\|project\|user` | Installation scope (`-s`) |
| `--callback-port <n>` | Fixed OAuth callback port |
| `--web <name> <https url>` | Add a remote server as a claude.ai connector (`claude mcp add --web notion https://mcp.notion.com/mcp`); needs a claude.ai login and v2.1.330+ on Pro / Max / Ultra (v2.1.332+ on Team / Enterprise); Claude Code configuration is unchanged |
| `--client-id` / `--client-secret` | Pre-configured OAuth credentials |

Scope/duplicate precedence when the same server name/endpoint appears in multiple sources: local > project > user > plugin-provided servers > claude.ai connectors. The three scopes are matched by name; plugins and connectors are matched by endpoint (URL spellings count as the same endpoint when they differ only in scheme/host letter case, the scheme's default port such as `:443`, or a trailing slash; a different path, query, userinfo or non-default port makes two servers). A server your organization provides through the `managedMcpServers` managed setting ranks above all of these (v2.1.259+). The whole entry from the winning source is used; fields are not merged.

## Notes

- Precedence for MCP config in this skill is the Claude Code **CLI** connection surface. For the Agent SDK's own MCP configuration (in-process/subprocess servers passed programmatically), see the anthropic-agent-sdk skill. For the Claude API's MCP connector / MCP tunnels (server-side, not CLI), see anthropic-api-tools-mcp.
- `${VAR}` and `${VAR:-default}` expansion is supported in `command`, `args`, `env`, `url`, and `headers` of `.mcp.json` entries.
- Reserved server names (`workspace`, `claude-in-chrome`, `computer-use`, `Claude Preview`, `Claude Browser`) cannot be registered by users.
- `claude mcp login <name>` / `claude mcp logout <name>` run and clear OAuth flows from the shell without opening `/mcp`. `claude mcp login` prints the authorization URL when no local browser is available; `--no-browser` forces the URL prompt (paste the redirect URL back; use `ssh -t`). `oauth.scopes` (a single space-separated string) pins the scopes requested during authorization and takes precedence over `authServerMetadataUrl` and discovered scopes.
- A JSON entry with a `url` but no `type` is a configuration error (an entry with no `type` is read as stdio); add `"type": "http"` (or `sse` / `ws`).
- MCP client runtimes: v1 (MCP TypeScript SDK 1.x) and v2 (SDK 2.0, adds MCP protocol revision 2026-07-28). Where feature flags are fetched, v2 is used on v2.1.232+; where they aren't (Bedrock / Claude Platform on AWS / Google Cloud's Agent Platform / Microsoft Foundry, Claude apps gateway, telemetry or flag fetching turned off) v2 is the default on v2.1.274+. Pick with `MCP_SDK_GENERATION` (`v1` | `v2`); `MCP_PROTOCOL_NEGOTIATION` (`auto` | `legacy`) decides whether Claude Code asks servers about the newer revision. On v2, a channel server that connects on the newer revision is not registered as a channel, and OAuth credentials are sent only to HTTPS (or `localhost` / `127.0.0.1` / `::1`) token endpoints.
- Disabling servers: toggling a server off in `/mcp` records it per project in `~/.claude.json` in `disabledMcpServers` (user-configured, plugin, managed-provided, fetched claude.ai connectors, default-on built-ins) or, for default-off built-ins such as `computer-use`, `enabledMcpServers` (opt-in). Neither list overrides the other, and both are unrelated to `enabledMcpjsonServers` / `disabledMcpjsonServers` (approval of `.mcp.json` servers).
- `disableClaudeAiConnectors: true` in any settings scope turns off the claude.ai connectors Claude Code fetches itself (not those a cloud host or the desktop app delivers).
- Text results with no image content longer than 50,000 characters are saved to a file regardless of `MAX_MCP_OUTPUT_TOKENS`; a server can raise a tool's threshold with `_meta["anthropic/maxResultSizeChars"]` (hard ceiling 500,000). From 2.1.346 (changelog), results of background MCP tools over 50,000 characters are also saved to a file.
- `_meta["anthropic/alwaysLoad"]` on a tool and `alwaysLoad` on a server entry (all server types) control whether tools load upfront or stay deferred behind tool search; `"alwaysLoad": false` at the server level keeps all of a server's tools deferred (v2.1.287+).
- `headersHelper` runs a script to generate dynamic auth headers (e.g. Kerberos, short-lived tokens) at connection time; can't reference `${user_config.*}` (shell-executed).
- MCP tool output over 10,000 tokens triggers a warning; output is capped at 25,000 tokens by default (`MAX_MCP_OUTPUT_TOKENS` to raise it).
- Long-running tool calls (>2 min) in the main conversation move to a background task automatically (`CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS` to tune, `0` to disable).
- MCP events (v2.1.345+, public beta, may change): Claude subscribes to a server's event (for example a finished build) and starts working when it arrives. Requires a claude.ai sign-in on Pro, Max or Ultra; a local interactive terminal session with Code Mode off; no LLM gateway and feature-flag fetching on; a model that supports auto mode; and an HTTP or stdio server on protocol revision 2026-07-28 that you added (claude.ai connectors aren't supported yet). Claude can't subscribe in some permission modes, such as `bypassPermissions` and `dontAsk`. If Claude has no tool for events, set `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` to `0` and start a new session. Ask Claude which events it can subscribe to, name one and approve the permission prompt. Stop with `/tasks` and `x` (or ask Claude); exiting or `/clear` also ends it. Claude stops responding to events after 20 responses without a message from you; send a message to resume.
- MCP events warning: subscribe only to events from servers you trust. An event can contain text that other people wrote to steer Claude (prompt injection), and Claude can act on it with your current permissions while you're away.
- The changelog lists MCP event subscriptions as added in 2.1.349 (opt-in beta), while the page says v2.1.345 or later; 2.1.352 (changelog) stopped subscriptions ending after 30 minutes in Remote Control, VS Code and Claude Desktop sessions.
- MCP skills (v2.1.331+; v2.1.347+ for claude.ai connectors; generally available since 2.1.353 per the changelog): a connector, added server or plugin server provides skills, invoked as `<server>:<skill>` (find them with `/` or `/skills`). Supported in the VS Code extension, local Desktop sessions, terminals (including JetBrains) and cloud sessions started at claude.ai/code or in the Desktop or mobile app. Not supported in `claude -p`, GitHub Actions or the Agent SDK, among others (see the official "Where MCP skills are supported" list). Needs a Fable model, or Claude Opus 4.8, Sonnet 5, Haiku 5.5 or later, and, outside cloud providers, a direct connection to Anthropic with feature-flag fetching on. Each server shows up to 100 skills.
- MCP skill availability: on for `/login` on Pro / Max / Ultra and for API key or Console sign-ins (with these, off if the organization uses zero data retention or customer-managed encryption keys, or has product feedback turned off); off for `/login` on Team / Enterprise until the organization turns them on, and off on cloud providers until an administrator sets `disableDirectMcpSkills` to `false` in managed settings. On January 21, 2027 they turn on by default for Team and Enterprise `/login` members, except that the default stays off for organizations with a compliance setting such as HIPAA, zero data retention or customer-managed encryption keys. To keep them off elsewhere, an Owner selects **Keep disabled** for **Skills over MCP** (connectors) and you set `disableDirectMcpSkills: true` (other servers) before that date.
- MCP skill safety: skills can direct Claude to run code and servers can change them at any time, so add only servers you trust. Anthropic scans skills only from some connectors, with exceptions, and doesn't scan directory servers added with `claude mcp add`. Permission rules: `deny` `Skill(mcp__docs__*)` blocks a server's skills; `ask` / `allow` work the same way (the `allow` rule works from user or managed settings and not for connectors, `.mcp.json` or plugin servers).
- MCP tasks (v2.1.304+ in terminal CLI, Agent SDK and GitHub Actions; v2.1.331+ with feature flags in the VS Code extension and local desktop app sessions; also in the cloud with claude.ai connectors): a long job the server runs itself via the MCP tasks extension. Claude's tool call returns once the server accepts the job, the footer shows a count such as `1 MCP task`, and the result arrives when it ends; a task on a remote server keeps running after you exit (`runs on the server; survives exiting this session` in `/tasks`). A call becomes a task only if the server supports tasks, is HTTP / stdio / claude.ai connector on protocol revision 2026-07-28 (not `MCP_SDK_GENERATION=v1` or `MCP_PROTOCOL_NEGOTIATION=legacy`), and comes from the main conversation or, in an interactive terminal session that fetches feature flags (v2.1.331+), from a non-fork subagent that the main conversation started. With feature-flag fetching off (Bedrock, telemetry off), an interactive terminal session on v2.1.317+ is needed. Stop a task in `/tasks` with `x` (`Esc` doesn't stop it). Task answers may omit `createdAt`, `lastUpdatedAt`, `ttlMs` since v2.1.317.
- Make Claude wait for an MCP task in an interactive session by setting `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS` to `0` (waits for every MCP tool call) or `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` to `1` (waits for the task's result; the call moves to a plain background call after two minutes by default). In Agent SDK or `claude -p --input-format stream-json` sessions, tasks also need `CLAUDE_AUTO_BACKGROUND_TASKS=1`, `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` not `1`, and `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS` not `0`; a one-shot `claude -p "<prompt>"` run gets no MCP tasks. A task that asks for input opens an elicitation dialog (not served in non-interactive sessions, where Claude Code asks the server to cancel).
- 2.1.347 (changelog): MCP tasks were added in forks, in subagents in VS Code and Claude Desktop, and in both apps on Bedrock, Vertex and Foundry. This is wider than the page's requirement list (a non-fork subagent in an interactive terminal session; VS Code and desktop sessions that fetch feature flags); the two disagree.
- 2.1.319: MCP tasks moved to the background right away in the terminal and work without feature-flag fetching (Bedrock, Vertex, Foundry, LLM gateways, `DISABLE_TELEMETRY`); `CLAUDE_CODE_DISABLE_MCP_TASKS=1` turns them off. For an interactive terminal session with feature-flag fetching off, the page requires v2.1.317+ while the changelog dates this to 2.1.319; the two disagree. 2.1.325: Esc on a background MCP task's question means "answer later" (nothing is sent to the server; the question stays in `/tasks`), and Claude is told when a task is waiting for your answer.
- 2.1.323: project (`.mcp.json`) MCP server approvals now match the server's exact name; an approval entry written in another spelling asks again. `MCP_SDK_GENERATION=v1` now runs the v2 MCP client in a compatibility mode (earlier handshake, relaxed OAuth sign-in checks) because the v1 client is removed. The tool Claude uses to finish an MCP server sign-in asks you to confirm, even in bypass and auto modes (use `/mcp` where nobody can be asked, e.g. `dontAsk`).
- `.mcp.json` approvals: `enableAllProjectMcpServers` / `enabledMcpjsonServers` committed to the project's `.claude/settings.json` are ignored in an untrusted folder (the server stays `Pending approval`); approvals from `~/.claude/settings.json`, managed settings and `--settings` still apply, and a `disabledMcpjsonServers` entry in any settings file still rejects the server.
- Per-call limits: per-server `timeout` (ms, hard wall-clock, values below 1000 ignored) or `MCP_TOOL_TIMEOUT` (default about 28 hours); idle timeout 5 minutes for HTTP / SSE / WebSocket / claude.ai connector servers and 30 minutes for stdio (`CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT`, `0` disables). Calls from subagents, IDE servers and non-interactive runs (unless `CLAUDE_AUTO_BACKGROUND_TASKS=1`) never auto-background.
- Server authors: `_meta["anthropic/requiresUserInteraction"]: true` on a `tools/list` entry forces a permission prompt on every call (denied in `dontAsk`); `annotations.idempotentHint` / `readOnlyHint` let Claude Code repeat a call that was pending when a connection closed. Tools whose input schema breaks the API rules (top-level property names must be 1 to 64 chars of ASCII letters, digits, `_`, `.`, `-`; draft 2020-12 validity) are excluded (v2.1.216+; `/mcp` shows the count, 2.1.323), root-level `anyOf` / `oneOf` / `allOf` schemas are flattened, and tools with full names over 128 characters are left out.
- `/mcp reconnect all` retries every failed or unauthenticated server (v2.1.284+). An SSE-only server added with `--transport http` is switched to SSE automatically (v2.1.265+).
- `claude mcp add --web`: the connector lives on your claude.ai account. On a Team or Enterprise plan the address is checked against the organization's connectors and the connector directory; for an address that is not listed, add it at claude.ai/customize/connectors (or ask an Owner), then run `/reload-plugins` or start a new session. Use `--transport http` instead for a server that claude.ai's servers cannot reach (an `http://` address, for example).
- `claude mcp add-json <name> -` reads the server JSON from stdin (`cat server.json | claude mcp add-json <name> -`), keeping tokens off the command line; run it outside a Claude Code session; requires v2.1.327+.
- `claude mcp get` shows secret header and environment values, such as `Authorization` tokens, as `[REDACTED]` (2.1.346, changelog).
- 2.1.349 (changelog): a sign-in prompt appears when an MCP server or claude.ai connector asks for authentication during a tool call. 2.1.352 (changelog): the experimental `CLAUDE_CODE_ENABLE_XAA` sign-in (`claude mcp xaa`, `--xaa`, `oauth.xaa`, `xaaIdp`) was removed, so those servers use the normal OAuth sign-in in `/mcp`; `/mcp` lists a project's `.mcp.json` servers that are pending approval or were rejected.
- 2.1.354 (changelog): MCP sign-ins that Claude starts finish from your browser, without the second question in Claude Code that 2.1.353 had added.
- 2.1.347 (changelog): `/logout` and `claude auth logout` ask MCP servers to revoke recently used logins where possible (some servers also sign you out on your other computers) and warn, naming the logins that couldn't be revoked.
- 2.1.354 (changelog, Windows): `.mcp.json` files, project agents and commands that link to a network share load once the folder is trusted.
- 2.1.341 (changelog): if your OAuth provider accepts only one port, set it with `--callback-port`. 2.1.335 (changelog): `/mcp enable` and `/mcp disable` with no server name open the MCP screen; type `all` to change every server.
- Sending a local file to a connector (beta, v2.1.333+): ask Claude and name the file. Needs an interactive local session started in the terminal or VS Code; feature-flag fetching on, Code Mode off and no custom `ANTHROPIC_BASE_URL`; a connector added in claude.ai from the Anthropic Directory (Google Drive, Gmail and Microsoft 365 use their own file tools instead); files up to 499 MiB. On Team and Enterprise, an Owner also turns on **File uploads to connectors** (this setting can't block uploads to Google Drive, Gmail or Microsoft 365).
- Approval for sent files: a permission prompt appears before the first transfer to each connector other than Google Drive, Gmail and Microsoft 365, even in auto or `bypassPermissions` mode; in `dontAsk` mode that first transfer fails, so approve it in another mode. Other files can go without a prompt, as your permission mode and rules allow, including files sent in later sessions on the same computer and every upload to Google Drive, Gmail and Microsoft 365.
- 2.1.354 (changelog): lists file sending as added in that version, also in the desktop app (not `-p`), and names the owner setting File transfers; the page says v2.1.333+, terminal or VS Code, and File uploads to connectors, so the two disagree. The same release saves files that connectors offer to `connector-downloads` under `~/.claude/projects` (terminal, VS Code, desktop app; not `-p`; on Team and Enterprise, an owner turns on File transfers).
- Source: https://code.claude.com/docs/en/mcp.md (retrieved 2026-12-10)
- Source: https://code.claude.com/docs/en/changelog.md (2.1.304, 2.1.317, 2.1.319, 2.1.323, 2.1.325, 2.1.335, 2.1.341, retrieved 2026-12-10)
- Source: https://code.claude.com/docs/en/mcp.md and https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.319, 2.1.346 – 2.1.354, retrieved 2026-12-23; only the items above that changed were re-checked, so last verified is unchanged)
- Servers from claude.ai (connectors, added at claude.ai/customize/connectors) are auto-available when logged in with a claude.ai subscription account; not loaded when API-key or third-party-provider auth is active.
- Organizations can set per-tool `ask`/`blocked` controls on claude.ai connector tools, enforced locally by Claude Code.

## Related

- [Connect to MCP servers (quickstart)](./mcp-quickstart.md)
- [Control MCP server access for your organization](./managed-mcp.md)
