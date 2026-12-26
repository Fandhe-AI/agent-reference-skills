---
source: https://antigravity.google/docs/learn/permissions-and-unattended-runs
---

# Permissions and unattended runs

Two questions set your comfort level: how much can Antigravity do without asking, and will you be watching while it runs? This guide helps you pick a permission level and a run mode.

## Signature / Usage

In-chat check-in with `/schedule`:

```prompt
/schedule every weekday at 9am, check meeting-notes for new files and list open action items with owners
```

Background task with `/automation` (not available in the CLI):

```prompt
/automation every Monday at 9am Pacific time, check my open pull requests and list any with failing checks
```

One-shot terminal run (put your prompt right after `-p`):

```bash
agy -p "Check README.md for broken relative file links and list any mismatches." \
  --sandbox \
  --output-format json \
  --print-timeout 10m
```

## Options / Props

### Pick a starting level

| Situation | Antigravity App | Antigravity CLI | What to expect |
| --- | --- | --- | --- |
| **Sensitive files** | **Request Review** | `default` | Asks before sensitive actions; add `Deny` rules for off-limits items. |
| **Everyday work** | **Request Review** _(App default)_ | `default` + `--sandbox` _(or `accept-edits`)_ | App runs sandboxed commands automatically when available and asks outside it; CLI confines commands to the sandbox but still asks before running them unless `toolPermission` is set to `proceed-in-sandbox` (`default` also asks before file edits). |
| **Faster supervised work** _(personal accounts)_ | **Auto** | `auto` _(CLI default where available)_ | Safe actions run automatically; risky ones pause to ask. |
| **Trusted, isolated spaces only** | **Turbo** | `--dangerously-skip-permissions` | Turns off the sandbox and skips most approval prompts; explicit `Deny` rules and sensitive browser prompts still apply. |

### Run modes

| Run mode | How long it lasts | Surfaces | Unapproved actions | Best for |
| --- | --- | --- | --- | --- |
| **Regular chat** | While you chat | App, CLI, IDE extensions (code editors) | Pauses and asks | Everyday writing, coding, questions. |
| **[`/goal`](../cli/command-goal.md)** | Until Antigravity verifies the goal is done | App, CLI, IDE extensions | Pauses and asks | Bigger tasks with clear finish lines. |
| **[`/schedule`](../cli/command-schedule.md)** | One-time timer or repeating schedule while chat stays open | App, CLI, IDE extensions | Current chat rules | Same-day reminders and check-ins. |
| **[`/automation`](../cli/command-automation.md)** | Survives App restarts and runs in the cloud; fresh chat each run | App, Web | Blocked automatically | Daily digests and weekly reports. |
| **[`agy -p`](../cli/headless.md)** | One-shot terminal run (no interactive chat); runs once, exits | CLI | Blocked automatically | Scripts and automated checks. |

## Notes

- Source: https://antigravity.google/docs/learn/permissions-and-unattended-runs (retrieved 2026-12-26)
- Antigravity permissions and scheduling are separate from the same-named concepts in Claude Code, OpenAI Codex, and OpenCode (see the anthropic-claude-code-admin, anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### How the controls stack

1. The starting preset or mode sets whether Antigravity edits files, runs commands, or uses tools on its own or asks first.
2. The [sandbox](../customize/sandbox.md) keeps terminal commands inside your project folder with no unapproved web access. If your computer doesn't support it, both the App and CLI ask before commands (`auto` stays hidden in the CLI).
3. Rules and [hooks](../customize/hooks.md) are automatic overrides and checks. Custom rules always win (**Deny** > **Ask** > **Allow**).

### Change permission levels quickly

- App: pick a global preset in **Settings** > **Permissions** > **Permission preset**, override per project in **Settings** > **Projects**, or switch from the permissions menu in the message box. Since `v2.39.0`, the separate sandboxed **Default** preset is part of **Request Review**. See [App permissions](../customize/permissions.md).
- CLI: press Shift + Tab to cycle through `default`, `accept-edits` (auto-approves file edits), `auto`, and `plan` (outlines a plan before editing). You can also pass `--mode` or `--sandbox` for one run, or edit rules with [`/permissions`](../cli/command-permissions.md). See [Execution modes](../cli/modes.md).

### Run modes in practice

- Neither `/automation` nor `agy -p` stalls waiting for a click; anything unapproved is blocked automatically. `agy -p` logs blocked actions to error output and still exits with `0`, so scripts should check its output.
- `/schedule`: ask Antigravity anytime to list or cancel a schedule. In the CLI it stays active while that terminal session remains open; active schedules show in the task count at the bottom of the screen and in `/tasks`, where Enter shows details and k stops one.
- `/automation`: pick how often it runs, your timezone, and an optional test run. New jobs start **Paused** in the **Automations** tab so you can review saved permissions first. In the CLI, use `/schedule` during an open chat, or trigger `agy -p` from your system scheduler.
- If you embed Antigravity in Python, use the [SDK policies](../sdk/policy-builders.md).

### Keep unattended runs safe

- Keep the sandbox on so commands stay inside your project folder without unapproved internet access.
- Approve only the specific actions a task needs, and inspect a paused automation's permissions before enabling it.
- Pass `--print-timeout` (plus a specific mode and model) in `agy -p` scripts, since there's no default timeout.
- Sign in once interactively with `agy` before scripting, and check error output for blocked actions.
- Save **Turbo** and `--dangerously-skip-permissions` (the CLI equivalent) for isolated, trusted spaces only. Both turn off the sandbox, though explicit `Deny` rules and sensitive browser steps like file uploads still apply.

### Differences between official pages

- This guide says work and enterprise accounts don't have **Auto** yet. The Permissions page is more specific: the App's **Auto** works in `v2.30.0+` for Google Cloud pay-as-you-go and `v2.37.0+` when enabled in Gemini Admin Console, and the CLI's `auto` in `v1.5.6+` for Google Cloud project pay-as-you-go. See [App permissions](../customize/permissions.md) and [Execution modes](../cli/modes.md).
- This guide says explicit `Deny` rules and sensitive browser prompts still apply under **Turbo** and `--dangerously-skip-permissions`. The settings and Permissions pages add that explicit `Ask` rules still prompt too, while the headless page says that the flag approves all tool calls. See [CLI settings](../cli/reference-settings.md) and [Headless options](../cli/headless-options.md).
- This guide lists `/automation` as App-only with a fresh chat each run. The command page also lists Antigravity Web (cloud automations on Remote Agents) and a **Same conversation each run** option for local automations; see [/automation](../cli/command-automation.md).

## Related

- [Verification and guardrails](./verification-and-guardrails.md)
- [Working remotely](./working-remotely.md)
- [Headless options](../cli/headless-options.md)
- [Learn overview](./overview.md)
