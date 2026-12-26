# MCP Config Reference

Reference for Hermes Agent `mcp_servers` configuration keys, tool filtering, OAuth, and tool naming (Hermes as MCP client).

## Signature / Usage

```yaml
mcp_servers:
  <server_name>:
    command: "..."      # stdio servers
    args: []
    env: {}

    # OR
    url: "..."          # HTTP servers
    headers: {}

    ssl_verify: true                  # bool or path to a CA bundle (PEM)
    client_cert: "/path/to/cert.pem"  # mTLS
    enabled: true
    timeout: 120
    connect_timeout: 60
    supports_parallel_tool_calls: false
    tools:
      include: []
      exclude: []
      resources: true
      prompts: true
```

Reload after changes with `/reload mcp` (was `/reload-mcp` before v1.0).

## Options / Props

| Key | Type | Applies to | Meaning |
|-----|------|-----------|---------|
| `command` / `args` / `env` | string / list / mapping | stdio | Executable, arguments, subprocess environment |
| `url` / `headers` | string / mapping | HTTP | Remote endpoint and request headers |
| `ssl_verify` | bool or string | HTTP | `true` (default) system CAs, `false` disables verification (insecure), or path to a PEM CA bundle |
| `client_cert` | string or list | HTTP | mTLS cert. String = PEM with cert + key; `[cert, key]`; `[cert, key, password]` |
| `client_key` | string | HTTP | Private key path when `client_cert` is a string |
| `enabled` | bool | both | Skip the server entirely when false |
| `timeout` | number | both | Tool call timeout in seconds (default 300) |
| `connect_timeout` | number | both | Initial connection timeout in seconds (default 60) |
| `protocol` | string | both | Protocol-era negotiation: `auto` (default; probes the 2026-07-28 `server/discover` stateless endpoint first, falls back to the legacy `initialize` handshake), `stateless` (aliases `modern`, `2026-07-28`; same probe-first with legacy fallback), or `legacy` (alias `handshake`; `initialize` handshake only, no `server/discover` probe) |
| `supports_parallel_tool_calls` | bool | both | Allow tools from this server to run concurrently |
| `skip_preflight` | bool | HTTP | Bypass the content-type probe (default false) |
| `transport` | string | HTTP | `sse` to use SSE instead of Streamable HTTP |
| `keepalive_interval` | number | both | Liveness ping cadence in seconds (floor 5; HTTP default 180; stdio off unless set) |
| `lazy` | bool | both | Register tools from the schema cache at startup, connect on first call (default false; needs one prior live connect) |
| `idle_timeout_seconds` / `max_lifetime_seconds` | number | stdio | Recycle the server after idle time / age (`0` disables); may live under `lifecycle:` |
| `tools` | mapping | both | Filtering and utility-tool policy |
| `auth` | string | HTTP | `oauth` enables OAuth 2.1 with PKCE |
| `sampling` / `elicitation` | mapping | both | Server-initiated LLM requests / user-input requests (`elicitation.enabled` default true, `timeout` default 300) |
| `events` | bool | both | Experimental MCP events client with webhook delivery (default `false`). Registers `list_event_types`, `subscribe_event` and `unsubscribe_event` for this server; needs `platforms.webhook.extra.public_url` (HTTPS) and a running gateway. With `lazy: true` or `idle_timeout_seconds` a subscription can lapse until the next connection resubscribes it |
| `single_instance` | bool | stdio | Only one live child may exist system-wide (single-writer datastore); a second context that finds the resource held parks quietly (no timed self-probe) and revives on an explicit reconnect |
| `trust` | string | both | `full` (default) or `untrusted`; untrusted servers require approval for every tool call; a self-declared `readOnlyHint: true` annotation from an untrusted server is ignored for both approval and session-expiry replay (v0.23.1: tools with that hint skipped the prompt). The prompt offers Allow Once, Session (that tool, for the chat) and Always (written to `command_allowlist` as `mcp:<server>/<tool>`); YOLO and `approvals.mode: off` skip this prompt, but a declared `spend_limit` still asks. Unrecognized values are treated as `untrusted` |
| `tool_costs` | mapping | both | What each tool spends, keyed by the MCP tool name: a non-negative number, a `[min, max]` range, or `{credits: <number or range>, note: "per animation"}`. The approval prompt names the cost and the chat's running total; undeclared and zero-cost tools are unaffected |
| `spend_limit` | number | both | Per-chat budget for this server's costed tools (`0`/absent = no limit). A costed call that would take the chat past it asks first, even on a `trust: full` server, and is refused where nobody can answer (cron, `chat -q`) |
| `cost_unit` | string | both | Label shown with costs and totals (default `credits`) |

`tools` keys:

| Key | Type | Meaning |
|-----|------|---------|
| `include` | string or list | Whitelist of server-native tools (exact names or fnmatch globs) |
| `exclude` | string or list | Blacklist (same semantics) |
| `resources` | bool-like | Enable `list_resources` + `read_resource` |
| `prompts` | bool-like | Enable `list_prompts` + `get_prompt` |

Variable interpolation in string values: `${VAR}` / `${env:VAR}` (resolved from the profile's secret scope, then process env), plus `${userHome}`, `${workspaceFolder}`, `${workspaceFolderBasename}`, `${pathSeparator}` / `${/}`.

OAuth (`auth: oauth`) optional keys under `oauth:`: `client_metadata_url`, `cimd` (`false` forces DCR), `user_agent`, `flow` (`device`), `client_id`, `client_secret`, `token_endpoint_auth_method`, `scope`, `timeout` (default 300).

```bash
hermes mcp login protected_api --flow device   # RFC 8628 device-code login
```

Add-to-Hermes deep link: `hermes://mcp/install?name=NAME&config=BASE64` (`name` matches `^[A-Za-z0-9._-]{1,64}$`, config is base64url JSON, max 32KB; the desktop app always asks for confirmation).

## Notes

- If both `include` and `exclude` are set, `include` wins. If filtering removes every native tool and no utility tools register, no empty MCP toolset is created.
- Utility tools register only when the server actually exposes resources / prompts capability. The event utilities (`list_event_types`, `subscribe_event`, `unsubscribe_event`) are the exception: the MCP SDK drops a server's `events` capability while parsing it, so Hermes registers them whenever `events: true` is set.
- Tool names become `mcp__<server>__<tool>`; non letter/digit/underscore characters in server and tool names become `_`. Write `include` / `exclude` filters with the original MCP tool name, not the sanitized one.
- An unset (or empty) `${VAR}` keeps its literal placeholder, with two exceptions. In a remote server's `url` or `headers` the connect fails closed instead of sending the literal placeholder. A stdio server's `env` entry whose whole value is one reference to an unset variable (`GHIDRA_INSTALL_DIR: "${GHIDRA_INSTALL_DIR}"`) is treated as if the entry weren't there; a value that merely contains a reference (`"${OPT_DIR}/bin"`) is still passed with the placeholder, and a variable that is set is always passed as is.
- OAuth state persists in the active agent's `$HERMES_HOME/mcp-tokens/` (a named agent normally uses `~/.hermes/profiles/<name>/mcp-tokens/`). Stored grants are reused and refreshed automatically when possible; a grant that can no longer be used requires re-authorization. Hermes pins the CIMD callback to ports `27890`-`27894` unless the flow reverts to a random port.
- `ssl_verify: false` should not be used with real services.
- v1.1.1: the MCP OAuth Client ID Metadata Document is `https://hermesagent.com/oauth/client-metadata.json` (it is the `client_id`). Logins made with the earlier `https://nousresearch.github.io/hermes-agent/docs/oauth/client-metadata.json` keep that `client_id`; `hermes mcp login <server>` moves one to the new one.
- Source: https://hermesagent.com/docs/reference/mcp-config-reference (pinned to v1.0.3, retrieved 2026-12-13; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- v1.0.3 persisted OAuth state: in the active profile's `$HERMES_HOME/mcp-tokens/` (`~/.hermes/mcp-tokens/` for the default profile), `<server>.json` stores tokens, `<server>.client.json` stores client registration, and `<server>.meta.json` stores discovered authorization-server metadata, including the token endpoint. A server configured with `oauth.client_id` also gets `<server>.client-binding.json`, which records the authorization server that client first signed in with so its secret is never presented to a different one. Internal lock, marker, or backup files may also be present.
- v1.0.3 pre-seeding another machine: stop Hermes processes using that server on the source first, then copy whichever of these JSON files exist (including `<server>.client-binding.json`) into the destination profile's `mcp-tokens/` directory. Keep the same server configuration, restrict file access to the Hermes service account, and use mode `0600` on Unix. Do not share refresh tokens between concurrently running machines.
- v1.0.3: Hermes restores cached metadata on startup. If it is missing and stored tokens exist, Hermes attempts metadata discovery before refresh; missing metadata does not by itself require a new login, but failed discovery or refresh can still require re-authorization.

## Related

- [Toolsets Reference](./toolsets-reference.md)
- [Tools Reference](./tools-reference.md)
