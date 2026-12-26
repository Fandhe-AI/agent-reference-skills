# Tools Reference

Authoritative list of Hermes built-in tools, grouped by toolset. Availability varies by platform, credentials, and enabled toolsets; the exact number of tools depends on the platform, your configuration and installed plugins.

## Signature / Usage

```text
mcp__<server>__<tool>     # MCP tools are loaded dynamically with this prefix
mcp__github__create_issue
```

```bash
hermes chat --toolsets web,file,terminal
```

## Options / Props

| Toolset | Tools | Notes |
|---------|-------|-------|
| `browser` | `browser_exec`, `browser_vault` | `browser_exec` drives a real browser by running Python with pre-imported helpers (`new_tab`, `goto_url`, `wait_for_load`, `page_info`, `js`, `fill_input`, `click_at_xy`, `capture_screenshot`, `cdp`, `ensure_real_tab`); browser state persists across calls, Python variables do not; `session` isolates concurrent work; `timeout_s` defaults to 300 (max 1800); requires the `terminal` toolset. `browser_vault` uses saved logins, passwords, cards, addresses and one-time codes without secrets entering the conversation (actions `list`, `fill`, `save_login`, `enter_code`, `unlock`) |
| `browser` (CDP-gated) | `browser_cdp`, `browser_dialog` | Offered only while a CDP endpoint is configured (`/browser connect`, `BROWSER_CDP_URL` or `browser.cdp_url`); absent for launched and cloud sessions. `browser_dialog(action='accept'\|'dismiss')` takes `prompt_text` for `prompt()` and `dialog_id` when several are queued |
| `clarify` | `clarify` | Takes `questions` (1-5 entries); each is single-select (up to 4 choices), multi-select (`multi_select=true`) or open-ended. Result `{responses, outcome}`; outcome is `submitted`, `cancelled`, `timed_out` or `undelivered` |
| `connections` | `manage_connections` | Hosted connector accounts (via the Nous gateway) and plain MCP servers (`{"name": "linear", "mcp": true}`). Plain MCP server actions work on every install; hosted actions need a Nous Portal account with connectors enabled (otherwise `status` reports them as unavailable). See "`manage_connections` actions" below |
| `code_execution` | `execute_code` | Run a Python script that calls Hermes tools programmatically |
| `cronjob` | `cronjob_manage` | `action` = `create`, `list`, `update`, `pause`, `resume`, `run`, `cancel`, `remove` |
| `delegation` | `delegate_task` | Spawn isolated subagents; `tasks` takes one entry per subagent; `action` = `spawn` (default), `list`, `steer`, `stop`, `continue` |
| `feishu_doc` / `feishu_drive` | `feishu_doc_read`, `feishu_drive_add_comment`, `feishu_drive_list_comments`, `feishu_drive_list_comment_replies`, `feishu_drive_reply_comment` | No longer built-in in v1.0: they come from the official `feishu` plugin (`hermes plugins install feishu`), offered only once Feishu's App ID and App Secret are set |
| `file` | `patch`, `read_file`, `search_files`, `write_file` | `read_file` returns numbered text or lists a directory: `offset` starts at 1 (negative counts back from the end), `limit` bounds lines, `next_offset` continues a truncated result, supported documents return extracted text. `write_file` refuses to overwrite an existing file without a current full read; `patch` uses fuzzy matching |
| `computer_use` | `computer_use` | Background desktop control via `cua-driver` (must be on `$PATH`); macOS, Windows, Linux |
| `image_gen` | `image_generate` | Backends FAL.ai, OpenAI, OpenAI Codex auth, xAI, Krea; model is user-configured |
| `kanban` | `kanban_show`, `kanban_list`, `kanban_complete`, `kanban_block`, `kanban_schedule`, `kanban_request_review`, `kanban_request_changes`, `kanban_heartbeat`, `kanban_comment`, `kanban_create`, `kanban_link`, `kanban_unblock`, `kanban_attach`, `kanban_attach_url`, `kanban_attachments` | Registered for dispatcher-spawned workers (`HERMES_KANBAN_TASK`) or profiles that enable the toolset; `kanban_list` / `kanban_unblock` are orchestrator-only. `kanban_schedule` parks the current task as `scheduled` and ends the run: with an `until` deadline (or a `SCHEDULED_UNTIL=<ISO 8601>` marker in `reason`) the dispatcher wakes it once the deadline passes, without one an orchestrator must unblock it; an unreadable deadline is refused |
| `mobile_device` | `mobile_devices`, `mobile_request_result`, `mobile_calendar_events`, `mobile_calendar_create`, `mobile_reminders_list`, `mobile_reminder_create`, `mobile_reminder_complete`, `mobile_reminder_update`, `mobile_health_summary`, `mobile_health_log`, `mobile_location`, `mobile_contacts_search`, `mobile_alarms_list`, `mobile_alarm_create`, `mobile_timer_start`, `mobile_alarm_cancel` | From the official Hermes Mobile plugin (`hermes-mobile-app-connector`, installed by default); see Notes |
| `onboarding` | `setup_beat` | First-run setup card; only in the desktop app's onboarding chat, cannot be enabled elsewhere |
| A2A tools | `a2a_discover`, `a2a_list`, `a2a_history`, `a2a_call`, `a2a_orchestrate` | Read a peer's Agent Card, list known peers and conversations, recall a saved conversation by context ID, message one peer, route a request by advertised capability. Send only content you intend to share with the receiving agents |
| `project` | `desktop_project` | `create` (the chat stays where it is, active project unchanged) / `list` / `switch` desktop Projects; in a Desktop or TUI chat `switch` lands when the turn ends (`moved: "pending"`); GUI sessions |
| `memory` | `memory` | Persistent cross-session memory |
| `catalog` | `manage_catalog` | Desktop sessions only; `search` / `install` plugins and hub skills |
| `session_search` | `session_search` | FTS5 search of past sessions: discovery (`query`), scroll, read, browse; `after` / `before` accept ISO dates or `7d`, `24h`, `2w` |
| `skills` | `skill_manage`, `skill_view`, `skills_list` | Skill CRUD and browsing |
| `terminal` | `terminal`, `process_manage` | `background=true`, `notify_on_complete=true`, `heartbeat=N` (min 60 s); `process_manage` actions `list`, `poll`, `log`, `wait`, `kill`, `write` |
| `desktop_ui` | `read_terminal`, `close_terminal`, `desktop_preview`, `drive_preview`, `annotate_preview`, `read_window_below`, `focus_pane`, `react_to_message`, `gui_tour`, `show_tip`, `set_theme` | Desktop-app sessions only |
| `todo` | `todo_list` | Session task list; items may nest via `parent` |
| `vision` | `vision_analyze` | Native pixels on vision-capable models, auxiliary vision model otherwise |
| `video` | `video_analyze` | Opt-in (`--toolsets video`) |
| `video_gen` | `video_generate`, `xai_video_edit`, `xai_video_extend` | Opt-in; backends xAI Grok-Imagine, FAL.ai, OpenRouter, DeepInfra; pass `image_url` to animate a still. The model is user-configured (`video_gen.model`), not selectable by the agent. See Notes for the optional inputs |
| `web` | `web_search`, `web_extract` | `web_search` `limit` 1-100 (default 5); `web_extract` max 5 URLs per call, PDF URLs supported |
| `x_search` | `x_search` | Read-only X search via xAI; off by default; needs `XAI_API_KEY` or xAI Grok OAuth |
| `tts` | `text_to_speech` | Returns a `MEDIA:` path; CLI saves to `~/voice-memos/` |
| `discord` / `discord_admin` | `discord`, `discord_admin` | Gateway-only on `hermes-discord`; need `DISCORD_BOT_TOKEN` (admin also needs bot permissions) |

### `manage_connections` actions

| Target | Actions |
|--------|---------|
| Hosted connector (`"gmail"` or `{"name": "gmail"}`) | `display` (desktop app only), `status`, `connect`, `reconnect` (`force: true` restarts a working one), `rename`. `{"name": "gmail", "alias": "work"}` names an account. It cannot disconnect or revoke an account; the user does that from the desktop app or the Nous Portal |
| Plain MCP server (`mcp: true`) | `install` (adds or updates: `url`, or `command` with `args` / `cwd`, plus optional `headers`, `env`, `env_keys`, `auth`), `enable`, `disable`, `remove` (also clears its stored OAuth tokens), `authorize` (OAuth), `status` (`transport`, `state`, `tool_count`, `next_action`; filter by `kind`, `state`, `query`) |

- Secrets are named in `env_keys` and referenced as `${VAR}`, never passed as raw values. A server that needs API keys cannot be installed where no card can collect them.
- Every change asks the user first. Cron jobs and other runs with nobody to approve can only call `status`. On surfaces with no card (messaging, scripted dispatch) hosted targets return a `connect_url`, and an MCP change asks through that surface's approval prompt.
- One call waits at most five minutes. MCP servers provided by an installed plugin are not plain servers; manage them through the plugin.

## Notes

- `mobile_device` tools reach a phone paired with the Hermes Agent mobile app. They are registered whether or not a phone is paired, but every agent starts with no device access: the user grants each capability (Calendar, Reminders, Health, Contacts, location, alarms) per agent on the phone and can narrow or revoke it there. Limits: 50 events over at most 31 days, Health over up to two years, 1 to 20 Health samples per log, 10 contacts, location foreground only; Reminders are iOS only (Android answers `unavailable`), and `mobile_reminder_update` is offered only when a paired device supports it. A tool waits up to 20 seconds (`wait_seconds`), then returns a pending status to check with `mobile_request_result`; requests expire after five minutes, and `notify_when_ready` (default on) schedules one follow-up reply.
- `video_generate` optional inputs, on models that support them: `end_image_url`, `camera_motion`, `reference_image_urls` / `reference_video_urls` / `reference_audio_urls`, `video_url` (edit a clip, optionally with the earlier result's `request_id` as `source_request_id`), `audio_url` (talking avatar from `image_url` plus speech). An edit or avatar takes none of the reference, end-frame or camera inputs. Inputs the configured model can't take are refused, never silently dropped.
- `video_generate` on FAL (Nous gateway or `FAL_KEY`): Grok Imagine 1.5 edits only the first 8 s of a clip and takes only `resolution` (`auto` / `480p` / `720p`); Infinitalk takes `resolution` (default `480p`), `duration` 2-28 s and `seed`. Kling 4.5 Preview runs 3-45 s at $0.049/s (480p) or $0.197/s (1080p); without `duration` and a supported `resolution` it renders 10 s at 1080p, about $1.97. On the Nous subscription route, source media must be a local file or an earlier result named by `source_request_id`; other URLs are refused before billing.
- Honcho tools, Home Assistant tools (`ha_*`) and Spotify tools (`spotify_*`) are no longer built-in; they come from catalog plugins (`hermes plugins install honcho|homeassistant|spotify`).
- The `desktop_ui` toolset also exposes the `data-tour` HTML attribute convention for stable tour targets; `gui_tour` and `show_tip` can be switched off with `display.in_app_tours` / `display.in_app_tips`.
- Yuanbao tools (`yb_query_group_info`, `yb_query_group_members`, `yb_send_dm`, `yb_search_sticker`, `yb_send_sticker`, toolset `yuanbao`) are no longer built-in; they come from the `yuanbao` Hermes Labs plugin (`hermes plugins install yuanbao`).
- v1.1.1: video generation on FAL adds Muse Video 2 (`muse-video-2`, 4-30 s at 720p with sound, $0.08/s; source clips for an edit are billed at the same rate). The model you choose decides what `video_generate` can do (replace an object, continue a clip with `model_options.task` / `operation`, Kling O3 timed shots, FLUX 3 keyframes); `model_options` carries model-specific controls. Use media you have permission to share; the managed route uploads local files to vendor storage.
- Source: https://hermesagent.com/docs/reference/tools-reference (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

Migration (v0.22 -> v0.23): the per-action browser tools listed in v0.22 (`browser_back`, `browser_click`, `browser_console`, `browser_get_images`, `browser_navigate`, `browser_press`, `browser_scroll`, `browser_snapshot`, `browser_type`, `browser_vision`) are no longer in the tools reference; the `browser` toolset is `browser_exec`, `browser_cdp`, `browser_dialog` and `browser_vault`, and disabling the toolset turns browsing off. 

## Related

- [Toolsets Reference](./toolsets-reference.md)
- [MCP Config Reference](./mcp-config-reference.md)
- [Environment Variables](./environment-variables.md)
