<!-- source: https://code.claude.com/docs/en/channels.md / last verified: 2026-11-14 -->

# Push events into a running session with channels

Use channels to push messages, alerts, and webhooks into a running Claude Code session from an MCP server. Forward CI results, chat messages, and monitoring events so Claude can react while you're away. Research preview: requires Anthropic authentication (claude.ai or Console API key), not available on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry, and Team/Enterprise orgs must explicitly enable it.

## Signature / Usage

```bash
# install a channel plugin, configure credentials, then enable it per session
/plugin install telegram@claude-plugins-official
/telegram:configure <token>
claude --channels plugin:telegram@claude-plugins-official

# several plugins, space-separated
claude --channels plugin:telegram@claude-plugins-official plugin:discord@claude-plugins-official

# fakechat quickstart (no external service, http://localhost:8787)
/plugin install fakechat@claude-plugins-official
claude --channels plugin:fakechat@claude-plugins-official
```

## Options / Props

| Item | Description |
| --- | --- |
| `--channels <entry> [<entry> ...]` | Opts channel servers into the session; entries are `plugin:<name>@<marketplace>`, space-separated for multiple |
| Supported plugins (research preview) | `telegram`, `discord`, `imessage` (macOS only, reads `~/Library/Messages/chat.db`), `fakechat` (local demo) |
| Requires | [Bun](https://bun.sh) runtime for the pre-built plugins |
| `channelsEnabled` | Org managed setting; master switch, must be `true` for any channel to deliver messages |
| `allowedChannelPlugins` | Org managed setting; replaces the Anthropic-maintained plugin allowlist when set |
| Credential storage | Saved to `~/.claude/channels/<plugin>/.env`; or set `TELEGRAM_BOT_TOKEN` / `DISCORD_BOT_TOKEN` in the shell before launching Claude Code |
| Sender allowlist commands | `/telegram:access pair <code>`, `/telegram:access policy allowlist`, `/discord:access pair <code>`, `/discord:access policy allowlist`, `/imessage:access allow <handle>` |

## Notes

- `--channels` and `--dangerously-load-development-channels` are hidden from `claude --help` during the preview; the flags work even though they aren't listed.
- `channelsEnabled` defaults differ by plan: claude.ai Team / Enterprise block channels by default until an Owner enables them (Organization settings > Claude Code > Channels, which requires the Owner role, or `channelsEnabled: true` in managed settings); on Console, channels are allowed unless the organization deploys managed settings, in which case they're blocked until the key is set. When off, it blocks all channels including the development flag.
- `allowedChannelPlugins: []` blocks all allowlisted channel plugins but `--dangerously-load-development-channels` can still bypass it for local testing; to block channels entirely (including the development flag), leave `channelsEnabled` unset in the deployed managed settings or turn it off; on Console without managed settings, channels are allowed by default (see the `channelsEnabled` note above). A plugin passed to `--channels` that isn't on the list doesn't register (Claude Code starts normally and the startup notice explains).
- Install troubleshooting: if the marketplace isn't found (`Marketplace "claude-plugins-official" not found`), run `/plugin marketplace add anthropics/claude-plugins-official` and retry the install.
- Pro, Max and Ultra users without an organization skip the org checks entirely and opt in per session with `--channels`. Owners enable channels at Organization settings > Claude Code > Channels (Owner role) or with `channelsEnabled: true`; with the setting off or unset the MCP server still connects and its tools work, but channel messages don't arrive and a startup warning says so. `allowedChannelPlugins` entries are `{ "marketplace": "...", "plugin": "..." }` objects and require `channelsEnabled: true`.
- On the v2 MCP client runtime, Claude Code doesn't register a channel server that negotiates protocol revision 2026-07-28, so a channel can fail to register for that reason (see the MCP page's "Push messages with channels").
- When Claude replies through a channel the terminal shows the inbound message, the tool call and a confirmation such as "sent", not the reply text. Install failures: `Plugin "<name>" not found in marketplace "claude-plugins-official"` means the local catalog is out of date (`/plugin marketplace update claude-plugins-official`). Choose user scope when the install asks. Discord needs Message Content Intent enabled and the bot invited with View Channels, Send Messages, Send Messages in Threads, Read Message History, Attach Files and Add Reactions; iMessage needs Full Disk Access for the launching terminal (otherwise it exits with `authorization denied`) and a macOS Automation prompt on the first reply. Fakechat serves `http://localhost:8787`; the model receives events as `<channel source="plugin:fakechat:fakechat">`.
- Permission relay: a channel that declares it can forward tool-approval prompts, so anyone who can reply through the channel can approve or deny tool use; only allowlist senders you trust with that authority. `--dangerously-skip-permissions` still leaves the actions no mode auto-approves.
- Source: https://code.claude.com/docs/en/channels.md (retrieved 2026-11-14)
- A channel is an MCP server that pushes events into the running session (inverts the normal "Claude queries the server" MCP model; a standard MCP server is queried during a task, or Claude subscribes to its MCP events). Two-way channels (chat bridges) let Claude reply back through the same tool call.
- Source: https://code.claude.com/docs/en/channels.md (retrieved 2026-12-23; only the items above that changed were re-checked, so last verified is unchanged)
- Events only arrive while the session is open; run Claude in a background process or persistent terminal for always-on delivery.
- Every approved channel plugin maintains a sender allowlist — only paired/allowlisted senders can push messages, others are silently dropped. Telegram/Discord bootstrap via a pairing code; iMessage self-chat bypasses the gate automatically.
- Being listed in `.mcp.json` is not enough to push messages — the server also has to be named in `--channels` for the session.
- Channel servers that declare the permission-relay capability can forward tool-approval prompts to a remote device (e.g. phone) so you can approve/deny while away from the terminal; see `channels-reference.md`.
- In non-interactive `-p` mode, tools that need terminal input (multiple-choice questions, plan mode approval) are disabled so a channel-driven session never stalls.
- This is a Claude Code CLI research-preview feature, distinct from the standard MCP server model in `mcp.md` (Claude queries on demand; nothing is pushed) and from `Remote Control` (you drive an existing session from claude.ai/mobile) — see "How channels compare" in the official docs for the full comparison table.
- Channels are a Claude Code CLI-only extension of the MCP server contract (`claude/channel` experimental capability). This is distinct from the Claude API's MCP connector / MCP tunnels, covered in the anthropic-api-tools-mcp skill, and from the Agent SDK's own MCP server configuration, covered in the anthropic-agent-sdk skill.

## Related

- [Channels reference (build your own channel)](./channels-reference.md)
- [Connect Claude Code to tools via MCP](../mcp/mcp.md)
- [Discover plugins](../plugins/discover-plugins.md)
