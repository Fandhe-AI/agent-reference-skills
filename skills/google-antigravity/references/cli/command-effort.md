---
source: https://antigravity.google/docs/cli/commands/effort
---

# /effort

Adjust your active model’s reasoning effort budget to balance response speed and reasoning depth.

## Signature / Usage

Open the interactive **Set Effort** timeline gauge, pre-positioned on your active effort level:

```text
/effort
```

Set effort directly:

```text
/effort low
/effort medium
/effort high
```

Inspect effort in headless mode (read-only, takes no arguments):

```bash
agy -p "/effort"
agy -p "/effort" --output-format json
```

Override effort for one run:

```bash
agy -p "Summarize the changes in the last commit" --effort low
```

## Options / Props

Supported effort levels, ordered from lightest to heaviest:

| Level | Description |
| --- | --- |
| `low` | Faster responses and lighter reasoning, well suited for quick lookups, syntax checks, and straightforward edits. |
| `medium` | Balanced speed and reasoning quality for everyday software engineering tasks. |
| `high` | Deeper reasoning for complex architecture, subtle bug investigations, and multi-file refactoring. |
| `xhigh` | Extra-high reasoning, available only for models that publish an `xhigh` variant. |
| `max` | The highest reasoning budget, available only for models that publish a `max` variant. |

Keys in the timeline gauge:

| Key | Action |
| --- | --- |
| ← / → | Slide the selector between the effort levels available for your model. |
| Enter | Confirm the highlighted effort level and save it as your default. |
| Esc | Cancel and return to the prompt without changing the effort level. |

## Notes

- Available on: Antigravity CLI.
- When you select a new effort level, the CLI switches to that model variant for the current session and persists your choice as the default for future sessions. The status line displays the active effort level beside your selected model name.
- The set of levels depends on your active model. Most adjustable models offer `low`, `medium`, and `high`; only some also expose `xhigh` or `max`. With a fixed reasoning budget model, such as Orchestrator (https://antigravity.google/docs/models#orchestrator), the CLI reports that effort isn’t adjustable for the current model.
- Argument validation has two stages: an unrecognized name lists valid names (for example, `Invalid effort "turbo" (valid: low, medium, high, xhigh, max)`); a valid level the current model doesn’t offer lists the available levels (for example, `<model> has no "max" effort (available: low, medium, high)`).
- In headless mode (`-p` or `--print`), `/effort` is read-only and takes no arguments; `agy -p "/effort low"` fails with `/effort takes no arguments`. It prints whether the active model’s effort is adjustable along with the current and available tiers.
- Unlike interactive `/effort <level>`, the `--effort` flag applies only to the current invocation and doesn’t change the default saved in your settings. It can also be passed when starting an interactive session (for example, `agy --effort low`) for that session only.
- Source: https://antigravity.google/docs/cli/commands/effort (retrieved 2026-12-07)

## Related

- [command-statusline.md](./command-statusline.md)
- [headless-options.md](./headless-options.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
