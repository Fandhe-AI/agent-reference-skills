# Slack

Hermes Agent connects to Slack as a bot over Socket Mode (slack-bolt / slack_sdk), so no public URL is needed.

## Signature / Usage

```bash
# ~/.hermes/.env
SLACK_BOT_TOKEN=xoxb-your-bot-token-here
SLACK_APP_TOKEN=xapp-your-app-token-here
SLACK_ALLOWED_USERS=U01ABC2DEF3              # Comma-separated Member IDs
SLACK_HOME_CHANNEL=C01234567890              # optional, cron/scheduled messages
```

```bash
hermes slack manifest --agent-view --write   # writes ~/.hermes/slack-manifest.json
hermes gateway setup                          # select Slack
hermes gateway
```

Setup: create the app (from the generated manifest, or from scratch), add bot token scopes, enable Socket Mode (app-level token with `connections:write`), subscribe to events, enable the App Home Messages Tab, install to the workspace, then `/invite @Hermes Agent` into each channel.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Bot scopes | list | `chat:write`, `app_mentions:read`, `channels:history`, `channels:read`, `groups:history`, `im:history`, `im:read`, `im:write`, `mpim:history`, `mpim:read`, `users:read`, `files:read`, `files:write` (optional `groups:read`, `assistant:write`) |
| Bot events | list | `message.im`, `message.mpim`, `message.channels` (required), `message.groups` (recommended), `app_mention` (required) |
| `platforms.slack.reply_to_mode` | `off` / `first` (default) / `all` | Threading of multi-part replies |
| `extra.reply_in_thread` / `reply_broadcast` | bool (default `true` / `false`) | Thread replies / also post to channel |
| `extra.unfurl_links` / `unfurl_media` | bool | Control link/media previews |
| `extra.rich_blocks` | bool (default `false`) | Send Block Kit blocks with plain-text fallback |
| `extra.feedback_buttons` | bool (default `false`) | Feedback controls (needs `rich_blocks`) |
| `extra.native_task_cards` | bool (default `false`) | Live tool calls as native plan/task cards (need a thread) |
| `extra.suggested_prompts` | list | Up to four `{title, message}` prompts |
| `extra.assistant_thread_titles` | bool (default `true`) | Title Agent/Assistant DM threads |
| `extra.allow_bots` / `SLACK_ALLOW_BOTS` | `none` (default) / `mentions` / `all` | Messages from other bots |
| `extra.api_human_users` / `SLACK_API_HUMAN_USERS` | list | User IDs whose user-token Web-API posts count as human |
| `extra.cron_continuable_surface` | `thread` (default) / `in_channel` | Continuable cron delivery surface |
| `platforms.slack.typing_status_text` | string (default `"is thinking..."`) | Working-state status line (needs `assistant:write`) |
| `display.live_status` | `full` (default) / `verb` / `off` | Per-tool live status |
| `slack.require_mention` / `strict_mention` / `thread_require_mention` / `require_mention_channels` / `ignore_other_user_mentions` | bool / list | Mention gating options (compose; see Notes) |
| `slack.allow_silence` | bool | v1.0: let a bare silence token stand in every Slack chat (including relay-fronted Slack and DMs); set under `platforms.slack` |
| `slack.thread_followup_silence` / `SLACK_THREAD_FOLLOWUP_SILENCE` | bool (default `false`) | New in v0.23. Let a bare silence marker stand on unaddressed replies in a channel thread the bot follows; otherwise Hermes posts the "model returned only a silence marker" notice. DMs (1:1 and group), @mentions of the bot and flat (`reply_in_thread: false`) channels are unaffected |
| `slack.free_response_channels` / `SLACK_FREE_RESPONSE_CHANNELS` | list | Channels exempt from @mention |
| `slack.mention_patterns` | list | Extra triggers (v1.0: the `reply_prefix` outgoing-prefix key is no longer in the official example) |
| `slack.reaction_triggers` / `reaction_trigger_target` | bool or list / string | Route reactions to the agent (needs `reactions:read`, `reaction_added` / `reaction_removed`) |
| `slack.allowed_channels` / `SLACK_ALLOWED_CHANNELS` | list | Channel allowlist (1:1 DMs exempt, group DMs not) |
| `slack.ignored_channels` / `SLACK_IGNORED_CHANNELS` | list (env: comma-separated) | Channel IDs the bot never responds in |
| `slack.disable_dms` / `SLACK_DISABLE_DMS` | bool | `true` ignores 1:1 direct messages to the bot |
| `slack.reactions` / `SLACK_REACTIONS` | bool (default `true`) | `false` turns off the `:eyes:` / outcome reactions |
| `slack.unauthorized_dm_behavior` | `pair` (default) / `ignore` | Unauthorized DM handling |
| `slack.channel_prompts` | mapping | Ephemeral per-channel system prompts |
| `slack.channel_skill_bindings` | list | `id` + `skills` (or `skill`) loaded at session start |
| `group_sessions_per_user` | bool (default `true`) | Per-user session isolation |

## Notes

- The app-level token (`xapp-`) cannot come from a manifest; always generate it manually with `connections:write`.
- New apps must use Agent view (`--agent-view`); Agent view cannot be reverted to Assistant view. Classic (RTM) Slack apps were fully deprecated in March 2025.
- Changing scopes or events requires reinstalling the app. Missing `message.channels` / `message.groups` is the most common reason the bot works in DMs but not channels.
- Slack blocks native slash commands inside threads; use the `!cmd` prefix (e.g. `!stop`, `!approve`). Native slash replies are ephemeral.
- Channels require @mention by default; DMs always respond; once active in a thread, replies need no mention. Group DMs (MPIM) are shared surfaces and obey channel gating.
- Multi-workspace: comma-separated `SLACK_BOT_TOKEN`, or `~/.hermes/slack_tokens.json` mapping team IDs to `{token, team_name}`; first token is primary for Socket Mode.
- Cron `deliver:` targets: `slack`, `slack:C0123456789`, `slack:U0123456789` (DM, needs `im:write`).
- For Codex-backed peer-agent channels prefer `agent.reasoning_effort: high` or lower; `xhigh` can spend the whole turn in hidden reasoning.
- Always set `SLACK_ALLOWED_USERS`; without it the gateway denies all messages.
- `slack.channel_prompts` (v0.23): the ephemeral prompt also applies to slash-command turns (`/hermes <question>` and native `/<command>`). `slack.channel_skill_bindings`: a session started by a slash command (`/hermes <question>`) loads the binding too.
- Mention gating keys also have env forms (`SLACK_STRICT_MENTION`, `SLACK_THREAD_REQUIRE_MENTION`, `SLACK_IGNORE_OTHER_USER_MENTIONS`, `SLACK_REQUIRE_MENTION_CHANNELS`) for the agent's `.env`; `mention_patterns` has `SLACK_MENTION_PATTERNS` (JSON list, or newline/comma-separated regexes).
- Source: https://hermesagent.com/docs/user-guide/messaging/slack (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
- v1.0.3 (slash replies): live text replies to a native slash command are ephemeral ("Only visible to you"). Slack allows 5 posts per command's response URL; a reply that does not fit is closed with a truncation notice, replies after those posts go through `chat.postEphemeral`, and if the response URL fails Hermes uses `chat.postEphemeral`; a slash reply is never posted publicly as a fallback. In a channel this covers replies delivered while the command runs (such as `/plan`'s acknowledgement and answer), and queued commands use their own private lane while the gateway runs. Not covered, and they may post in the channel: a command still waiting in the session queue when the gateway restarted, a reply the session queue replays after a restart, a command Hermes runs again after the conversation ran out of room and could not be compressed, and files, streamed replies and interactive prompts the command sends. A channel slash command interrupted by a gateway restart is not resumed or redelivered; run it again. In a DM, only a first reply within two minutes replaces the placeholder. Commands typed as regular messages (`!cmd` in threads, `@Hermes /cmd`) reply as normal visible messages.

## Related

- [Messaging Gateway](./messaging.md)
- [Discord](./discord.md)
