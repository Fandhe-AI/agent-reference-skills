# Toolsets Reference

Toolsets are named bundles of tools that control what the agent can do, per platform, session, or task. Every tool belongs to exactly one toolset.

## Signature / Usage

```bash
hermes chat --toolsets web,file,terminal
hermes chat --toolsets debugging        # composite - expands to file + terminal + web
hermes chat --toolsets all              # everything
hermes tools                            # curses UI to enable/disable per platform
```

```yaml
# config.yaml
toolsets:
  - hermes-cli
platform_toolsets:
  cli: [file, terminal, code_execution, web, vision]
```

In-session: `/tools list`, `/tools disable browser`, `/tools enable discord`.

## Options / Props

Kinds: **Core** (one group of related tools, e.g. `file`), **Composite** (combines core sets), **Platform** (full config for a deployment target).

| Toolset | Kind | Contents |
|---------|------|----------|
| `browser` | core | Core browser automation: `browser_cdp`, `browser_dialog`, `browser_exec`, `browser_vault`. `browser_exec` drives the browser by running Python with pre-imported helpers (offered only to sessions that also have `terminal`); `browser_vault` is deferred behind tool search by default. Disabling this toolset turns browsing off. `web_search` is deliberately not a member |
| `clarify`, `code_execution`, `cronjob`, `delegation`, `memory`, `session_search`, `skills`, `terminal`, `todo`, `tts`, `vision`, `web`, `image_gen`, `video_gen`, `x_search`, `file` | core | One-to-one with the tools of the same area (see Tools Reference) |
| `connections`, `computer_use`, `discord`, `discord_admin`, `kanban`, `desktop_ui`, `project`, `catalog`, `video`, `search`, `context_engine` | core | Specialized sets; `search` is `web_search` only; `context_engine` is populated by the active context-engine plugin |
| `coding` | composite | `file` + `terminal` + `search` + `web` + `skills` + `browser` + `todo` + `memory` + `session_search` + `clarify` + `code_execution` + `delegation` + `vision` |
| `debugging` | composite | `file` + `terminal` + `web` |
| `safe` | composite | `image_generate`, `vision_analyze`, `web_extract`, `web_search`; no file writes, terminal, or code execution |

Platform toolsets:

| Toolset | Differences from `hermes-cli` |
|---------|-------------------------------|
| `hermes-cli` | Full set; default for interactive CLI |
| `hermes-acp` | Drops `clarify`, `cronjob`, `image_generate`, `text_to_speech`, `computer_use`, kanban tools |
| `hermes-api-server` | Drops `clarify`, `text_to_speech`, `computer_use`, kanban tools |
| `hermes-discord` | Adds `discord` and `discord_admin` |
| `hermes-webhook` | Restricted: only `web_search`, `web_extract`, `vision_analyze`, `clarify` |
| `hermes-gateway` | Internal union of every `hermes-<platform>` toolset |
| `hermes-cron`, `-telegram`, `-slack`, `-whatsapp`, `-signal`, `-matrix`, `-mattermost`, `-email`, `-sms`, `-bluebubbles` | Same as `hermes-cli` |

Dynamic toolsets:

| Kind | Behaviour |
|------|-----------|
| MCP server | Each `mcp_servers` entry creates `mcp-<server>`; the bare server name works as an alias. A server named like a built-in (`browser`, `web`) resolves to both |
| Plugin | Registered via `ctx.register_tool()` |
| Custom | No `config.yaml` key defines a named bundle: list toolsets with `--toolsets` per session or under `platform_toolsets` per platform (plugins can create toolsets with `ctx.register_tool()`) |
| Wildcard | `all` or `*` expands to every registered toolset |

## Notes

- `all` / `*` does not enable capability-gated tools unless their backend or credential is configured, and does not enable `kanban` (list it explicitly or be a dispatcher-spawned worker) or `catalog`.
- `hermes tools` works at tool level (finer than toolsets), persists to `config.yaml`, and disabled tools are filtered out even when their toolset is enabled.
- Plugin-provided platforms get an implicit `hermes-<platform>` bundle that is not part of `hermes-gateway` (e.g. `hermes-homeassistant`, `hermes-yuanbao`, `hermes-dingtalk`, `hermes-feishu`, `hermes-wecom` / `hermes-wecom-callback`, `hermes-weixin` and `hermes-qqbot` after installing the matching catalog plugin (`weixin` is installed by default); none is a built-in toolset any more in v1.0). The `feishu_doc` / `feishu_drive` toolsets moved to the `feishu` plugin.
- In `platform_toolsets.<platform>`, a list that names no MCP server gets every enabled server, a list that names servers gets only those, and `no_mcp` drops them all; an explicitly empty list (`email: []`) gets no MCP servers.
- Source: https://hermesagent.com/docs/reference/toolsets-reference (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23)
- v1.0.3: `discord` and `discord_admin` are not user switches: `hermes tools` and the Desktop/dashboard toolset lists leave them out (the official page still shows `/tools enable discord` as an in-session example; both are kept as published). `context_engine` is on whenever `context.engine` names a plugin engine and is not a switch, so choose the engine instead (`hermes plugins`, or the agent's Memory & Context page in Desktop).

### Migration (v0.22 -> v0.23)

Migration (v0.22 -> v0.23): the built-in `yuanbao` toolset and the `hermes-yuanbao` platform toolset (which added the five `yb_*` tools) are removed from core; they resolve only once the `yuanbao` catalog plugin is installed. The `browser` toolset no longer lists the per-action `browser_*` tools of v0.22.

### v1.0.8 additions

- Toolsets include `connections` (`manage_connections`) and `mobile_device` (Hermes Mobile plugin). `onboarding` is internal and not enabled by hand.

## Related

- [Tools Reference](./tools-reference.md)
- [MCP Config Reference](./mcp-config-reference.md)
