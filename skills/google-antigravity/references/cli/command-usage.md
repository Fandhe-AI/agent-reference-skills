---
source: https://antigravity.google/docs/cli/commands/usage
---

# /usage

View your active model quota usage (alias `/quota`) and refresh your model configuration from the backend in the interactive Models & Quota panel.

## Signature / Usage

```text
/usage
```

Check quota from your shell without starting an interactive session (`v1.5.22` and later):

```bash
agy usage
```

For scripts:

```bash
agy usage --json
```

## Options / Props

Panel contents:

| Item | Description |
| --- | --- |
| Model quotas | Your remaining quota for each model group, such as Gemini models (Gemini Flash and Gemini Pro) and Claude and GPT models. The models in a group share a weekly limit and a five-hour limit. |
| Active refresh | The CLI automatically triggers a fresh check of your quotas on disk and from the backend service when you open the panel. |

Navigation controls:

| Key | Action |
| --- | --- |
| ↑ / ↓ (or J / K) | Scroll up or down by one line. |
| PgUp / PgDn | Scroll up or down by one page. |
| G / Shift + G | Jump to the top or bottom of the list. |
| Esc (or Q) | Close the panel and return to the prompt. |

## Notes

- Available on: Antigravity CLI. Alias: `/quota`.
- `agy usage` prints one row per quota limit, showing the model group, the limit, how much is left (a percentage or a count), and when it resets. For scripts, add `--json` or `--output-format` (`text`, `json`, or `stream-json`). It produces the same output as `agy -p "/usage"`.
- `agy usage` isn’t available when you sign in with a Gemini API key. Check your key’s usage in Google AI Studio instead: https://aistudio.google.com/usage
- Settings, rendering, and keybindings (default models and credit usage preferences): https://antigravity.google/docs/cli/settings
- Source: https://antigravity.google/docs/cli/commands/usage (retrieved 2026-12-07)

## Related

- [command-credits.md](./command-credits.md)
- [credits.md](./credits.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
