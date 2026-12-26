# CLI Interface

Overview of the Hermes Agent interactive CLI — startup modes, status bar, key bindings, slash commands, session management, context compression, and background sessions.

## Signature / Usage

```bash
# Interactive mode (default)
hermes

# Single query (non-interactive)
hermes chat -q "Hello"

# Specific model
hermes chat --model "anthropic/claude-sonnet-4"

# Provider selection
hermes chat --provider nous
hermes chat --provider openrouter

# Enable toolsets
hermes chat --toolsets "web,terminal,skills"

# Preload skills (rendered once into the session's prompt)
hermes chat -s codebase-inspection,github

# Resume most recent session
hermes --continue
hermes -c

# Resume specific session
hermes --resume <session_id>
hermes --resume "refactoring auth"
hermes -c "my thread" --create-if-missing  # Resume that titled session, creating it if absent
```

## Status Bar

The persistent status bar is displayed above the input area and updates in real time.

| Element | Description |
|---------|-------------|
| Model name | Currently active model |
| Token count | Tokens used / context maximum |
| Context fill indicator | Color-coded fill percentage |
| Session cost | Estimated cost so far |
| Elapsed duration | Time since session start |

The layout adapts to terminal width: full → compact → minimal.

**Context color thresholds:**

| Color | Range | Meaning |
|-------|-------|---------|
| Green | < 50% | Plenty of room |
| Yellow | 50–80% | Getting full |
| Orange | 80–95% | Approaching limit |
| Red | ≥ 95% | Near overflow |

## Key Bindings

| Key | Action |
|-----|--------|
| `Enter` | Send message |
| `Alt+Enter` / `Ctrl+J` / `Shift+Enter` | Insert newline (multi-line input) |
| `Alt+V` | Paste image from clipboard |
| `Ctrl+V` | Paste text and clipboard images |
| `Ctrl+B` | Start / stop voice recording |
| `Ctrl+G` | Open input buffer in external editor |
| `Ctrl+X Ctrl+E` | Alternate binding for the external editor (same as `Ctrl+G`) |
| `Ctrl+S` | Stash the prompt: parks the current draft; press again on an empty composer to restore it (repeated presses build a stack; 2+ stashed opens a browse panel; in-memory only) |
| `Ctrl+C` | Clear a typed draft first (even while the agent works); with an empty prompt, interrupt the agent (double-press within 2s to force exit) |
| `Ctrl+T` / `F6` | Open the full-screen live work monitor (subagents and background processes) without losing the draft; arrows select, `Enter` shows log, `s` steers a worker, `x` requests stop |
| `Ctrl+R` / `F7` | Toggle the live work dock between multi-row preview and a single summary line (fallback when macOS reserves the function-key row) |
| `Esc`, `Esc` | Backtrack (same as `/rewind`): on an idle, empty prompt the first `Esc` shows `esc again to edit previous message`, the second opens a transcript browser (`←`/`→` pick a prompt, `Enter` edits it, `f` forks, `Esc`/`q` closes). With a draft, `Esc Esc` discards it |
| `Ctrl+D` | Exit on an empty prompt (with text it deletes under the cursor). While the gateway runs a turn, it exits and leaves the turn running; use `Ctrl+C` to stop the turn instead |
| `Ctrl+Z` | Suspend to background (Unix; `fg` resumes; not supported on Windows) |
| `Tab` | Accept auto-suggestion or autocomplete; while the agent is working in the `modern` layout, `Tab` on a typed message queues it for the next turn |
| `Tab` / `→` on an empty prompt | Accept the suggested next prompt: after a turn the empty prompt can show a dim guess at your next message, and `Tab` or `→` turns it into an editable draft (never sent for you; `Enter` on an empty prompt does not send it). Typing hides it; the first `Esc` hides it until the next turn. Each guess is one extra request on the session's own model that reuses the turn's prompt cache. Providers that report no cache reads, models on a local server, cron and delegated runs get none; after 20 unused guesses in a row it guesses only every 10th turn until you take one. Turn it off with `hermes config set display.prompt_suggestions false` |
| `!<command>` | Shell mode: run a shell command without spending a model turn (see below) |

On Windows Terminal, `Alt+Enter` is captured by the terminal (fullscreen toggle); use `Ctrl+Enter` or `Ctrl+J` for a newline. On macOS, `F6`/`F7` need Fn (globe) or "Use F1, F2, etc. keys as standard function keys"; `Ctrl+T` / `Ctrl+R` are the reliable fallbacks.

### `!` Shell Mode

```
> !git status
> !pytest -x tests/hermes_cli
```

- The model is never invoked (no tokens); the command and output are not added to conversation history.
- Runs on the host where Hermes itself runs, in the session working directory; a remote or sandboxed `terminal.backend` is not used.
- Dangerous commands still go through the same approval prompt; non-zero exits print `! exited <code>`.
- CLI-only; gateway platforms and cron ignore it.

## Slash Commands

Type `/` to open the autocomplete dropdown. Commands are case-insensitive.

| Command | Description |
|---------|-------------|
| `/help` | Show command help |
| `/model` | Show or change the current model |
| `/tools` | List available tools |
| `/skills browse` | Browse the skills hub |
| `/bg <prompt>` | Run a separate background session |
| `/btw <question>` | Ask a side question without interrupting the current conversation |
| `/status` | Session info followed by a local Session recap block (no LLM call) |
| `/context [all]` | Context-usage breakdown by category (`all` adds per-skill and per-toolset costs) |
| `/skin` | Switch CLI skin |
| `/voice on` | Enable voice mode |
| `/voice tts` | Toggle spoken playback |
| `/reasoning high` | Increase reasoning effort |
| `/title <name>` | Name the current session |
| `/resume` | List recent sessions; type a number (or `/resume <number, title or id>`) to resume one (replaces `/sessions` in v1.0) |
| `/compress` | Manually trigger context compression |
| `/rollback` | Restore to a previous filesystem checkpoint |
| `/verbose` | Cycle tool display mode (off → new → all → verbose) |

Installed skills automatically register as additional slash commands. The full list of built-in CLI and messaging slash commands is in the Slash Commands reference.

## Quick Commands

Custom commands that run shell commands instantly without invoking the LLM; they work in both the CLI and messaging platforms. Defined in `~/.hermes/config.yaml`:

```yaml
quick_commands:
  svc:
    type: exec
    command: systemctl status hermes-agent
  gpu:
    type: exec
    command: nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader
  plat:
    type: alias
    target: /platforms list
```

Then type `/svc`, `/gpu`, or `/plat` in any chat. The CLI runs a built-in command before a quick command of the same name, so give quick commands names that do not match a built-in such as `/status` or `/restart`.

## Preloading Skills at Launch

```bash
hermes -s codebase-inspection,github
hermes chat -s github -s codebase-inspection
```

Each named skill is loaded into the session prompt before the first turn (interactive and single-query mode). To load skills at the start of every new session (CLI, TUI, gateway, cron, API), set `skills.auto_load` in `config.yaml`:

```yaml
skills:
  auto_load:
    - hermes-agent-dev
    - github
```

The list is resolved once when the system prompt is first built (prompt caching stays intact); missing or disabled skills log a warning and are skipped. `--ignore-rules` / `HERMES_IGNORE_RULES=1` skips auto-load, but explicit `-s` skills still load. The setting is profile-scoped.

## Skill Slash Commands

Every installed skill in `~/.hermes/skills/` is registered as a slash command named after the skill (e.g. `/excalidraw sketch the request flow for our API`). The bare skill name (`/excalidraw`) loads it and lets the agent ask what you need.

## Session Management

### Resuming Sessions

```bash
hermes --continue              # Most recent CLI session
hermes -c                      # Short form
hermes --resume <session_id>   # Specific session by ID
hermes --resume "auth fix"     # Session by title
hermes -c "auth fix" --create-if-missing  # Same, creating the titled session if none exists
hermes sessions list           # Browse past sessions
hermes sessions rename <id> <title>
```

Resuming restores full conversation history (messages, tool calls) from SQLite.

### Session Storage

Sessions are stored in `~/.hermes/state.db` (SQLite). The database holds session metadata, message history, lineage tracking, and full-text search indexes.

## Context Compression

Long conversations are automatically summarized when approaching the context limit. Configuration:

```yaml
compression:
  enabled: true
  threshold: 0.50
auxiliary:
  compression:
    model: ""   # empty = main chat model; or pin a cheap fast model
```

The first 3 turns and last 20 turns are preserved; middle content is summarized.

## Background Sessions

Run isolated prompts as separate daemon threads without blocking the foreground session.

```
/bg Analyze the logs in /var/log and summarize any errors from today
```

| Property | Behavior |
|----------|----------|
| Isolation | Completely separate agent session |
| Context | Receives only the provided prompt — no access to session history |
| Inheritance | Inherits model, provider, and configuration settings |
| Blocking | Non-blocking; foreground session remains interactive |
| Concurrency | Multiple tasks can execute simultaneously |
| Results | Displayed as terminal panels when complete |
| History | Tasks do not appear in the main conversation history |

## Input and Interruption

**Multi-line input:**
- `Alt+Enter` / `Ctrl+J` — insert newline
- End a line with `\` to continue on the next line

## Redirecting the Agent Mid-Turn

- Type a new message and press `Enter` to redirect the active turn; completed tool work and reasoning already shown stay in context, and a running tool reaches its safe boundary before the correction applies.
- `Ctrl+C` interrupts the current operation (twice within 2s to force exit); if the prompt holds a draft, the first press clears it and the turn keeps running.
- `/stop` cancels the turn and its foreground work.

The `display.busy_input_mode` config (also `/busy queue|steer|interrupt|status`) controls what Enter does while the agent is working:

| Value | Behavior |
|-------|----------|
| `"interrupt"` (default) | Message redirects the active turn; a running foreground terminal command is moved to the background (not killed) |
| `"queue"` | Message is queued as the next turn; the queue lives on the gateway (crash-durable, visible to every attached client) |
| `"steer"` | Message is injected via `/steer`, arriving after the next tool call; falls back to queue if the agent has not started or images are attached |

`/queue <prompt>` queues explicitly; `/queue list`, `/queue rm N`, `/queue edit N <new prompt>`, `/queue move A B` act on the pending queue even mid-run.

## Tool Progress Display

The CLI shows a thinking animation during API calls and a tool execution feed (`┊ 💻 terminal \`ls -la\` (0.3s)`). `/verbose` cycles `off → new → all → verbose`. `display.tool_preview_length` (default `0` = no limit) truncates tool previews.

## Quiet Mode

By default the CLI runs in quiet mode (suppresses verbose tool logging, kawaii-style feedback). The v0.22.2 `hermes chat --verbose` debug switch is refused by the v0.23.1 gateway-client classic CLI (see Notes).

## Notes

- The banner shown at startup displays model, terminal backend, working directory, available tools, and installed skills.
- `display.tool_preview_length` controls truncation length for tool previews in the feed (default: `0` = no limit).
- Personalities (tone presets: helpful, concise, technical, creative, teacher, kawaii, pirate, etc.) can be selected or custom-defined in configuration.
- `--quiet` / `-Q` suppresses UI elements.
- `--tui` launches the terminal UI mode.
- `--ignore-user-config` skips personal config loading; `--ignore-rules` skips auto-injection of context files (AGENTS.md, SOUL.md, etc.).
- A one-shot run (`hermes chat -q` without a terminal, `-Q`, `hermes -z`) that has to start the gateway itself starts a sessions-only one, like the dashboard does: it runs your query but does not connect the agent's messaging platforms or run scheduled jobs, and it exits on its own once idle. A gateway that is already running is used as it is, an installed gateway service is started as the full gateway, and starting the full gateway later (the service, `hermes gateway run`, Hermes Desktop, `hermes webapp`) replaces the sessions-only one (v1.0.3).
- `hermes -z "<prompt>"` returns only the final response text with no cosmetic output — useful for shell script integration.
- Status bar extras: `🗜️ N` (compression count), `▶ N` (active `/bg` tasks), `📌 N` (stashed drafts), session title badge, and `⚠ YOLO` when YOLO mode is on. A `~` marks a local estimate. Layout: full at 76+ columns, compact at 52–75, minimal below 52.
- `hermes --tui --native` (alias `--tui-native`; `display.tui_native: true` makes it the default) keeps the TUI conversation in your terminal's native scrollback instead of the alternate screen, with mouse tracking turned off.
- Opt-in vim keys in the prompt, a git-branch status-bar field, and a bell and desktop notification when waiting were introduced in v0.22.0 per the release notes; their exact config keys are not in the CLI page, so check `hermes --help` / configuration.
- Background sessions: the command is `/bg`. `/background`, listed here before, is not a command: it is absent from the registry (`hermes_cli/commands.py`) at v0.21.7, v1.0.3 and v1.0.8. `display.bell_on_complete` rings the bell on completion.
- Layout styles: `display.cli_layout` picks how the classic CLI draws. The default `modern` prints plain scrollback rows (a 40-column bar opens each user message, answer and reasoning block; `❯` your message, `📖`/`💻` tool rows, `│` diffs, `☤` the answer), puts live activity on the composer's top rule and a status line under the composer; `display.cli_layout: classic` keeps the boxed panels and the status bar above the input.
- Answer wrapping: in both layouts the answer's prose wraps between words at the window width. Code blocks, indented code, tables and links are printed whole, so mouse copy gives the original line; a copied wrapped paragraph includes its line breaks, and `/copy` copies the answer as written. With `display.final_response_markdown: render` (and for the classic boxed answer when streaming is off) the markdown renderer wraps the answer itself and may split a long link. Answers already on screen keep their wrapping when the window narrows. `display.answer_wrap: terminal` prints every answer line whole and lets the terminal wrap it (whole-line mouse copy, but breaks can land inside a word).
- Inline images: `display.inline_images: auto | kitty | iterm | unicode | off` draws attached images and local images produced by tools (`vision_analyze`, `image_generate`, screenshots) in the transcript. `auto` uses kitty/Ghostty graphics, and in the classic CLI iTerm2, WezTerm and Konsole protocols; everything else gets truecolor half-blocks. Only local files are drawn. The same setting drives the TUI.
- Worktree cleanup: `hermes -w` sessions create disposable worktrees under `<repo>/.worktrees/`. A sweep runs at `hermes -w` startup and every 6 hours from the cron ticker: idle clean+merged trees are removed, and idle trees with uncommitted changes or unpushed commits are archived then removed (restorable). Commands: `hermes worktree list [--json]`, `hermes worktree prune [--dry-run] [--older-than DAYS] [--trees-only] [--branches-only]`, `hermes worktree restore <name> [--path DIR]`. `prune` also deletes merged local branches (`--trees-only` leaves branches alone). Ignored files such as `.env` copies are not archived and are deleted with the tree. Inside a session, `/worktree prune [--dry-run]`.
- v1.1.1: you can type the first message as soon as `hermes chat` is launched. One line with a single Enter is sent when the prompt is up; several lines, a corrected or still-being-typed line, a `!` command, text typed around a startup question or with `-q`, and lines over about 1,000 characters wait for your own Enter.
- Source: https://hermesagent.com/docs/user-guide/cli (pinned to v1.0.3, retrieved 2026-12-13; example skill names updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- v1.0: a lost terminal (closed tab, dropped SSH or VS Code remote link, SIGHUP/SIGTERM) is a disconnect: the session's background subagents keep running and their results still reach the session; `/exit`, `/quit`, `/new` and Ctrl+D close the chat and stop them. The `-w` startup sweep also deletes a redundant worktree-less `hermes/hermes-*` / `pr-*` branch only once the session that created it is archived (kept while live or unknown; with no recorded session, until idle 24 hours).

### Migration (v0.22 -> v0.23)

Migration (v0.22 -> v0.23): the classic CLI (`hermes chat`, and bare `hermes` when `display.interface` is `cli`) is now a gateway client. It discovers or starts the profile's gateway (`hermes gateway ensure`), creates or resumes the session there and attaches over the gateway's local WebSocket, so the same session can be open in Desktop, the TUI or a Telegram topic at once. Closing the terminal detaches (`Detached; accepted work continues at the gateway.`) without cancelling the turn. Working directory, `--model`, `--provider`, `--reasoning`, `--toolsets`, `--max-turns`, `--skills`, `--checkpoints`, `--yolo`, `--accept-hooks`, `--pass-session-id`, `--ignore-rules`, `--base-url`/`--api-key` and `--safe-mode`/`--ignore-user-config` are frozen into the session at creation; `--resume` may repeat the same values but cannot change them. `--resume <id-or-title>` and `-c <title>` resolve a title on the gateway (exact id first, then the latest `"<title> #N"` continuation); with no match the CLI prints `No session found matching '…'` and exits 1; bare `-c` and `--resume latest` resume this workspace's most recent CLI session. Options that need an in-process agent (`--image`, `--worktree`/`-w`, `--no-restore-cwd`, `--run-budget`, `--verbose`/`-v`, `--compact`, and `--create-if-missing` without `-c <name>`) are refused up front (`Unsupported gateway CLI options: …`, exit 2). A `--safe-mode` / `--ignore-user-config` launch must name a model. Slash surface in this mode: `/stop`, `/approve <id> <choice>`, `/answer <id> <text>`, `/discard <admission_id>`, `/branch [title]`, `/model <model> [--provider name]`, `/compress [here [N] | <focus>] [--preview]`, `/yolo [on|off]`, `/help`, `/quit`; use the TUI (`hermes --tui`) for the full slash registry. If a running turn loses its owner while a finite CLI query is queued, the CLI exits with code `3`; resume the printed session and use `/discard <admission_id>` before continuing.

- Official-page discrepancy (both kept verbatim): the "Slash surface in this mode" list above (from the CLI guide) is limited to a few commands and points to the TUI for the full registry, while the Slash Commands Reference documents classic-CLI behaviour for commands such as `/save`, `/rewind` and `/backup snapshot restore` (see slash-commands.md). Treat the reference as authoritative per command and the list above as the CLI guide's statement of the gateway-client surface; verify on the installed version.

Migration (v0.22 -> v0.23): the v0.22.2 examples `hermes -w` and `hermes chat --verbose` no longer apply to the classic CLI (both flags are refused, see above); the v0.23.1 guide names `hermes --tui -w` for worktrees.

Migration (v0.22 -> v0.23): `hermes worktree prune` now runs the stale-worktree sweep (archive then remove) instead of only removing clean merged trees, and `--older-than DAYS` also narrows what the sweep archives. Uncommitted changes and unique unpushed commits are never deleted without a restorable archive (`refs/hermes/archive/<tree>`); with `worktrees.archive_dirty: false` they are never deleted at all.

## Related

- [CLI Commands Reference](./commands.md)
