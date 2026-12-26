# Slash Commands Reference

Hermes has two slash-command surfaces driven by a central `COMMAND_REGISTRY` in `hermes_cli/commands.py`: interactive CLI slash commands (dispatched by `cli.py`) and messaging slash commands (dispatched by `gateway/run.py`). Installed skills are also exposed as dynamic slash commands on both surfaces.

## Signature / Usage

```yaml
# ~/.hermes/config.yaml — user-defined quick commands
quick_commands:
  status:
    type: exec
    command: systemctl status hermes-agent
  inbox:
    type: alias
    target: /gmail unread
```

Type `/` in the CLI to open the autocomplete menu. Built-in commands are case-insensitive. Prefix matching applies (`/h` -> `/help`, `/mod` -> `/model`); on ambiguity the first match in registry order wins, and full names / registered aliases always beat prefix matches.

## Options / Props

### Interactive CLI commands

#### Session

| Command | Description |
|---------|-------------|
| `/new [name]` (alias `/reset`) | Start a new session. Optional name sets the title. `now` / `--yes` / `-y` skips the confirmation modal. |
| `/clear` | Clear screen and start a new session |
| `/history` | Show conversation history (respects `/timestamps`) |
| `/save <json\|md\|html> [filename] [redact]` | Export the current session as a JSON snapshot, a Markdown transcript, or a standalone HTML page (`markdown` and `snapshot` are accepted aliases). `redact` scrubs API keys, tokens and credentials, and always comes last, after the optional filename (`/save md notes.md redact`). CLI and TUI: `filename` resolves against the current directory, otherwise the file is auto-named under `~/.hermes/sessions/saved/`; Desktop opens a save dialog. A bare `/save` prints usage in the classic CLI and saves JSON in the TUI and Desktop |
| `/prompt` (alias `/compose`) | Compose the next prompt in `$EDITOR` |
| `/retry` | Resend the last message |
| `/undo` | Remove the last user/assistant exchange |
| `/rewind [N \| fork N]` | Backtrack (classic CLI; also `Esc`, `Esc` on an idle, empty prompt). Opens a transcript browser with the latest prompt selected: `←`/`→` (`h`/`l`) pick a prompt, `Enter` puts it back in the composer so sending the edit cuts the session back to just before it, `f` forks a new branched session holding only the history before that prompt, `Esc`/`q` closes. `/rewind N` edits prompt N directly and `/rewind fork N` forks before it |
| `/title` | Set a title for the current session |
| `/compress [here [N] \| focus topic \| --preview]` | Manually compress context. `here [N]` keeps the most recent N exchanges (default 2) verbatim; `--preview` (or `--dry-run`) shows what would be compressed without changing the conversation. |
| `/rollback` | List or restore filesystem checkpoints (`/rollback [number]`) |
| `/diff [staged\|all\|session] [--stat] [path...]` | Show git changes; `session` is the cumulative diff of everything Hermes changed (requires checkpoints) |
| `/backup [snapshot\|export\|import]` | CLI only. One command for state snapshots and agent archives; bare `/backup` lists the three |
| `/backup snapshot [create\|restore <id>\|prune]` | CLI only. Create or restore state snapshots of Hermes config/state |
| `/stop` | Interrupt the running turn, then end this session's running background processes and its background subagents |
| `/pause [reason \| off]` | Global emergency stop (in-session form of `hermes pause`): holds new cron, kanban and gateway work until `/pause off`; in-flight work finishes |
| `/discard <admission_id>` | Drop a turn the gateway lost in a restart without re-running it (recorded as interrupted) |
| `/queue <prompt>` (alias `/q`) | Queue a prompt for the next turn; `list`, `edit N`, `rm N`, `move A B`, `clear`, `add <prompt>` manage the queue |
| `/steer <prompt>` | Inject a mid-run note delivered after the next tool call (no interrupt) |
| `/goal <text>` | Set a standing goal worked across turns; judged after each turn. Subcommands: `status`, `show` (print the completion contract), `pause`, `resume [N]` / `continue [N]` (start a fresh round of N turns after a pause; the bare form reuses the goal's own budget), `clear`, `draft <text>` (draft a completion contract and set it), `add <criterion>`, `subgoals`, `remove <N\|all>`, `gate add <cmd>` (quality gate that must pass first), `wait <pid>` (park the loop until a background process exits), `unwait`. Use `/goal -- <text>` for goal text that starts with a control word. Default budget 250 turns (`goals.max_turns`). |
| `/loop [interval] <prompt> [--times N] [--forever] [--later] [--until <condition>]` | Re-run a prompt on an interval in this session (no interval: self-paced). `--times N` caps runs (default cap 100, `loops.max_ticks`); `--forever` removes the cap; `--later` holds the first run one interval; `--until` lets a judge stop it. Subcommands `status`, `pause`, `resume`, `stop`. Replaces `/heartbeat` (`/loop 10m <prompt> --later --forever`). |
| `/refine [focus]` | Run the memory/skill self-improvement review now |
| `/review [instructions]` | Spawn an independent reviewer subagent (model via `auxiliary.review`) |
| `/moa <prompt>` | Run one prompt through the default Mixture of Agents preset |
| `/resume [name\|id\|number]` | The one way back into an earlier conversation: bare `/resume` lists recent sessions, `/resume <name, id or number>` switches. TUI: `/resume new` starts another live session. Replaces `/sessions`. |
| `/redraw` | Force a full UI repaint |
| `/status` | Session info plus a local Session recap block; the Docker egress proxy status block follows when the proxy is enabled or set up (replaces `/egress`) |
| `/context [all]` (alias `/ctx`) | Context-window breakdown; `all` adds per-skill and per-toolset costs |
| `/agents` (alias `/tasks`) | Show active agents and running tasks |
| `/bg <prompt>` | Run a prompt in a separate background session |
| `/btw <question>` | Side question about the current conversation without interrupting it |
| `/branch [--here] [name]` (alias `/fork`) | Branch the current session into an independent copy |
| `/worktree [new [--anyway] [name]\|list\|prune [--dry-run]]` | CLI only. Inspect, create or prune isolated git worktrees mid-session (`prune` removes safe clean, merged trees and fully merged local branches, never the tree this session uses; `--dry-run` previews). On a nearly full disk `new` refuses (`worktree_min_free_gb`); `--anyway` creates the tree regardless |
| `/handoff <platform>` | CLI only. Hand the session off to a messaging platform (requires running gateway and a home channel) |
| `/journey [list\|delete <id>\|edit <id>]` (aliases `/learning`, `/memory-graph`) | Learning journey timeline of learned skills and memories |

#### Configuration

| Command | Description |
|---------|-------------|
| `/config` | Show current configuration |
| `/model [model-name]` | Show or change the model. Forms: `provider:model`, `custom:model`, `custom:name:model`, `custom`, `@preset/<slug>`, user aliases. Flags: `--global`, `--session`, `--once`, `--refresh`, `--provider <name>`, `--reasoning <level>`. `/model reset` (no flags) drops this session's pick and goes back to `config.yaml`'s model without losing the conversation. No args opens the interactive picker. |
| `/model --runtime` | Toggle the optional Codex app-server runtime (replaces `/codex-runtime`; `auto`, `codex_app_server`, `on`, `off`) |
| `/personality` | Set a predefined personality (`none` / `default` / `neutral` clears) |
| `/verbose [off\|new\|all\|verbose]` | Cycle or set tool progress display. `/verbose focus [on\|off\|status]`: focus view (display-only reduced output; replaces `/focus`) |
| `/fast [normal\|fast\|auto\|cold\|ultrafast\|status] [--global]` | Fast mode (OpenAI Priority Processing / Anthropic Fast Mode; v1.0.8 adds `ultrafast`, shorthand `ultra`, for OpenAI Ultrafast, offered only on supported OpenAI models). Default `normal` (off). Changes apply to the session; `--global` saves to `config.yaml` |
| `/reasoning [level\|show\|hide\|full\|clamp] [--global]` | Reasoning effort (`none` ... `ultra`) and display |
| `/skin` | Show or change the display skin/theme |
| `/backup export [profile] [-o out.tar.gz]` | CLI only. Pack an agent into a `.tar.gz` (credentials stripped). By default the active agent goes to `profile-exports/<name>-<timestamp>.tar.gz` under the default Hermes home; fallback paths are in [Profile Commands](./profile-commands.md) |
| `/backup import <archive.tar.gz> [--name <name>]` | CLI only. Install an agent archive as a new agent |
| `/statusbar` (alias `/sb`) | Toggle the context/model status bar. `/statusbar battery [on\|off\|status]` battery read-out; `/statusbar indicator [kaomoji\|emoji\|unicode\|ascii]` (CLI-only) busy-indicator style |
| `/voice [on\|off\|tts\|status]` | CLI voice mode (record key `voice.record_key`, default `Ctrl+B`) |
| `/yolo` | Toggle YOLO mode (skip dangerous-command approvals) |
| `/approvals [manual\|smart\|off\|preapproved]` | Show or set the persistent approval mode; `preapproved` applies to this chat only (prompts are refused at once and listed) |
| `/footer [on\|off\|status]` | Runtime-metadata footer on final replies |
| `/busy [queue\|steer\|interrupt\|status]` | Behavior when messaging while Hermes is working |
| `/autoprune [on\|off\|later\|status]` | Decide automatic pruning of old ended sessions (off by default). Hermes asks once when the disk holding `state.db` runs low; `on`/`off` save `sessions.auto_prune`, `later` reminds you in a week. Works in the CLI, TUI, Desktop and messaging gateway (Slack: `/hermes autoprune`) |
| `/timestamps [on\|off\|status]` | CLI-only: `[HH:MM]` timestamps |
| `/wake [on\|off\|status]` | CLI-only: "Hey Hermes" wake word |

#### Tools and Skills

| Command | Description |
|---------|-------------|
| `/tools [list\|disable\|enable] [name...]` | Manage tools for the session (disable/enable resets the session) |
| `/toolsets` | List available toolsets |
| `/browser [connect\|disconnect\|status]` | Manage a local Chromium-family CDP connection (default `http://127.0.0.1:9222`) |
| `/skills` | Search, install, inspect, manage skills; also `pending`, `diff <id>`, `approve <id>`, `reject <id>`, `approval on\|off` for the write-approval gate |
| `/memory [pending\|approve\|reject\|approval] [id\|all\|on\|off]` | Review pending memory writes (`memory.write_approval`): `/memory approve <id\|all>`, `/memory reject <id\|all>`; `/memory approval on\|off` toggles the gate |
| `/bundles` | List configured skill bundles |
| `/learn <what to learn from>` | Distill a reusable skill from a directory, URL, workflow, or notes |
| `/plan [task]` | Write a markdown plan to `.hermes/plans/` (planning only) |
| `/init [notes]` | Generate or update `AGENTS.md` from a repo scan |
| `/cron` | Manage scheduled tasks |
| `/suggestions [accept\|dismiss N\|catalog\|clear]` (alias `/suggest`) | Review suggested automations |
| `/blueprint [name] [slot=value ...]` (alias `/bp`) | Set up an automation from a blueprint template |
| `/curator` | Background skill maintenance (`status`, `run`, `pin`, `archive`) |
| `/kanban <action>` | Drive the multi-profile collaboration board (`list`, `show`, `create`, `comment`, `unblock`, `dispatch`, `boards ...`) |
| `/connectors` | TUI-only. Connector accounts list (keys: up/down, `r`, `a`, `c`, `x`, Tab, Esc/`q`) |
| `/reload [mcp\|skills]` | Bare `/reload` reloads `.env` into the running session; `/reload mcp` reloads MCP servers (asks first: invalidates the prompt cache); `/reload skills` re-scans `~/.hermes/skills/` |
| `/mcp` | CLI only. Interactive MCP server picker: inspect servers, toggle tools live, reconnect, enable/disable, authenticate OAuth servers |
| `/plugins [update\|auto-update [on\|off]]` | List installed plugins and status; `update` updates every plugin that has an update, `auto-update` shows or sets unattended plugin updates |
| `/pet [toggle\|list\|scale <n>\|hatch <description>\|<slug>]` | Toggle or adopt a petdex mascot; `scale <n>` resizes the pet on every surface (saved as `display.pet.scale`); `hatch` generates a new pet from a description (replaces `/hatch`) |

#### Info and Exit

| Command | Description |
|---------|-------------|
| `/help` | Show commands by category; `/help skills`, `/help <text>` filter |
| `/palette` | Fuzzy command palette (also `Ctrl+P`) |
| `/version` | Hermes Agent version, build, environment |
| `/whoami` | Slash command access level (admin / user) |
| `/usage [reset [--force]]` | Token usage, cost, duration, and Account limits when available. On `openai-codex`, `/usage reset` redeems a banked ChatGPT usage-limit reset; Hermes refuses while your limits are not exhausted unless you add `--force` |
| `/billing [topup\|upgrade]` | Nous balance and plan (`topup` manages billing on the portal, `upgrade` changes the plan; replaces `/topup` and `/subscription`) |
| `/login` | Sign in with a Nous account |
| `/insights` | Usage insights (last 30 days) |
| `/update` | Update Hermes Agent |
| `/platforms [list\|pause <name>\|resume <name>]` | Messaging platform status on every surface; in a chat, `pause`/`resume` stop retrying / re-queue a failing adapter (replaces `/platform`) |
| `/paste` | Attach a clipboard image |
| `/copy [number]` | Copy the last (or Nth-from-last) assistant response. CLI-only. |
| `/image <path>` | Attach a local image for the next prompt |
| `/debug [upload\|nous upload\|local]` | Bare `/debug` shows the privacy notice and uploads nothing; `upload` sends an allowlisted summary to a public paste; `nous upload` sends to Nous-internal storage (classic CLI only); `local` prints the report |
| `/profile` | Show active profile name and home directory |
| `/quit` (also `/exit`) | Exit the CLI |

#### Dynamic commands

| Command | Description |
|---------|-------------|
| `/<skill-name>` | Load an installed skill on demand (e.g. `/youtube-content`) |
| `/skills ...` | Search, browse, inspect, install, audit, publish, configure skills |

### Messaging commands

Supported inside Telegram, Discord, Slack, WhatsApp, Signal, Email, Home Assistant, and Teams. On Slack, native slash commands are blocked inside threads; use the `!` prefix instead (`!stop`, `!new`, `!status`).

| Command | Description |
|---------|-------------|
| `/start` | Platform handshake; acknowledged silently |
| `/new [name]` (alias `/reset`), `/status`, `/stop`, `/retry`, `/undo`, `/title`, `/resume [all] [full] [search <query> \| <number\|name\|id>]` | Session control (`/resume all` is admin only) |
| `/pause [reason \| off]` | Global emergency stop for new cron, kanban and gateway work |
| `/discard` | Drop a turn Hermes lost in a restart so this chat's queued messages run again; the lost turn is not re-run (recorded as interrupted). On Slack use `/hermes discard` |
| `/save <json\|md\|html> [filename] [redact]` | Export the current session as JSON, Markdown, or HTML and send the file into the chat as a document; bare `/save` shows usage, `redact` scrubs secrets first |
| `/model` (`--runtime`), `/personality`, `/fast`, `/reasoning`, `/voice [... join\|channel\|leave]`, `/footer`, `/verbose`, `/yolo` | Configuration (`/verbose` off by default; needs `display.tool_progress_command: true`; `/yolo` on takes a gateway admin in a DM or per-user session) |
| `/sethome` | Mark the chat as the platform home channel |
| `/mute [duration]` | Toggle silence for this chat; while muted the gateway drops incoming messages (no turn, no reply); slash commands still work. `/mute 30m`, `/mute 2h`, `/mute 1d` mute for that long |
| `/compress` (same forms as in the CLI, `--preview` included), `/rollback`, `/diff`, `/context`, `/agents` | Context and state inspection |
| `/topic [off\|help\|session-id]` | Telegram DM only. Multi-session topic mode |
| `/usage [reset [--force]]`, `/billing [topup\|upgrade]`, `/login`, `/whoami`, `/insights [days]` | Usage and account |
| `/bg`, `/btw`, `/queue`, `/steer`, `/goal`, `/loop`, `/refine`, `/review`, `/moa`, `/branch` | Background and multi-turn control. `/goal` takes the CLI subcommands, but `/goal gate add <cmd>` requires a configured gateway admin; `status` / `pause` / `clear` are safe mid-run, setting a new goal needs `/stop` first |
| `/init`, `/learn`, `/plan`, `/bundles`, `/reload skills`, `/curator`, `/suggestions`, `/blueprint`, `/memory [pending\|approve\|reject\|approval] [id\|all\|on\|off]`, `/skills [pending\|approve\|reject\|diff\|approval]`, `/kanban`, `/reload mcp` | Skills, memory, automation |
| `/platforms [list\|pause <name>\|resume <name>]` | Operate a running gateway platform adapter (a connected adapter cannot be paused) |
| `/approve [session\|always]`, `/deny [all] [reason]` | Approve a pending dangerous command, or reject the oldest pending one (`/deny all` rejects every pending one; an optional one-line reason is relayed to the agent) |
| `/update`, `/restart`, `/debug [upload\|local]`, `/help [page]` | Maintenance (`/help <page>` browses all commands and skills; replaces `/commands`). `/debug local` is refused from a messaging chat, because the report cannot stay on your machine there |
| `/<skill-name>` | Invoke an installed skill |

### Custom model aliases

```yaml
model_aliases:
  fav:
    model: claude-sonnet-4.6
    provider: anthropic
  ollama-qwen:
    model: qwen3-coder:30b
    provider: custom
    base_url: http://localhost:11434/v1
```

```bash
hermes config set model.aliases.fav anthropic/claude-opus-4.6
```

Use with `/model fav`, `/model grok --global`, or `hermes chat --model <alias>`. An alias with `base_url` may carry a credential via `api_key` (literal or `"${VAR}"`) or `key_env`; `api_key` wins. User aliases take precedence over built-in short names; names are case-insensitive.

## Notes

### Renamed commands (v1.0)

A renamed command runs nothing: typing the old name answers one line pointing at the new one.

| Old | New |
|---|---|
| `/set-home` | `/sethome` |
| `/platform`, `/gateway` | `/platforms` |
| `/snapshot`, `/snap` | `/backup snapshot` |
| `/export`, `/import` | `/backup export`, `/backup import` |
| `/sessions`, `/session`, `/switch` | `/resume` (`/sessions all` -> `/resume all`, `/sessions search <q>` -> `/resume search <q>`) |
| `/reload-mcp`, `/reload-skills` | `/reload mcp`, `/reload skills` |
| `/focus` | `/verbose focus` |
| `/battery`, `/indicator` | `/statusbar battery`, `/statusbar indicator` |
| `/egress` | `/status` |
| `/codex-runtime` | `/model --runtime` |
| `/hatch`, `/generate-pet` | `/pet hatch` |
| `/subgoal` | `/goal add` (list: `/goal subgoals`, `/goal remove <N>`, `/goal remove all`) |
| `/commands` | `/help` (`/help <page>`) |
| `/topup`, `/subscription`, `/upgrade` | `/billing topup`, `/billing upgrade` |
| `/heartbeat`, `/hb` | `/loop ... --later --forever` |
| `/proactive` | `/loop` |

- Per-command `user_allowed_commands` keys: folded forms keep their own key (`goal-add`, `model-runtime`, `status-egress`, `help-pages`); a list naming an old command grants its new key, and `topup` grants `billing`. `reload-mcp` and `reload-skills` still admit `/reload mcp` and `/reload skills` (one each); `reload` admits both.
- Messaging-only commands are now `/sethome`, `/restart`, `/approve`, `/deny`, `/topic`, `/mute`, `/start`; `/discard` works in the CLI (`/discard <admission_id>`) and in chats.

- Admin/user split: platforms with a per-user allowlist give admins every command; regular users get only `user_allowed_commands` plus the always-allowed `/help` and `/whoami`. Configure `allow_admin_from` / `user_allowed_commands` (and `group_allow_admin_from` / `group_user_allowed_commands`) in the platform's `extra:` block of `~/.hermes/config.yaml`. If `allow_admin_from` is unset, all allowed users can run every command.
- A skill whose name matches a built-in command or alias never gets its own `/<name>`; use `/skill <name>`.
- Quick commands are resolved at dispatch time and may not appear in autocomplete/help. In the CLI a built-in command runs before a quick command of the same name (CLI guide), so avoid names such as `status`. String-only prompt shortcuts are not supported.
- CLI-only: `/skin`, `/backup`, bare `/reload` (`.env`), `/tools`, `/mcp`, `/toolsets`, `/browser`, `/config`, `/cron`, `/paste`, `/image`, `/statusbar`, `/plugins`, `/wake`, `/journey`, `/redraw`, `/clear`, `/history`, `/copy`, `/handoff`, `/prompt`, `/pet`, `/timestamps`, `/quit`.
- Messaging-only: `/sethome`, `/restart`, `/approve`, `/deny`, `/topic`, `/mute`, `/start` (typed in the CLI they answer that they run in messaging chats; `/approve` and `/deny` also answer a pending approval in the TUI and Desktop). TUI-only: `/connectors`.
- Switching models mid-conversation resets the prompt cache.
- Destructive commands (`/clear`, `/new` / `/reset`, `/undo`, `/exit --delete` / `/quit --delete`) open a modal: Approve Once, Always Approve (persists `approvals.destructive_slash_confirm: false`), or Cancel. Append `now`, `--yes`, or `-y` to skip once; set `approvals.destructive_slash_confirm: false` to disable globally.
- On the gateway's session, prompts queued mid-run with `/queue` live in the gateway's shared queue: `list`/`rm`/`edit`/`clear` act on every prompt queued there (other windows' too), and `move` is refused for prompts the gateway holds. In classic `hermes chat`, `/backup snapshot restore` closes the local readers and drains the local gateway before restoring offline, then reconnects with the restored history. `/worktree` on exit asks keep / archive / remove for a dirty or unpushed tree. In messaging, `/model reset` clears this chat's session override (memory, persisted copy, any pending `--once` restore) so `channel_overrides` / `config.yaml` decide again. `/refine` works on an idle chat and posts its result in the same chat.
- Source: https://hermesagent.com/docs/reference/slash-commands (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26). This page is condensed; the official page carries the full per-command descriptions.

### Migration (v0.22 -> v0.23)

Migration (v0.22 -> v0.23): `/save` is no longer CLI-only. It now takes `<json|md|html> [filename] [redact]` and also works on messaging platforms, where it sends the exported file into the chat; it was a bare "save the current conversation" command in v0.22.

## Related

- [CLI Interface](./interface.md)
- [CLI Commands Reference](./commands.md)
- [TUI](./tui.md)
- [Profile Commands](./profile-commands.md)
