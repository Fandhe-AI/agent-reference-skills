---
source: https://antigravity.google/docs/cli/headless
---

# Headless agy CLI

Run `agy` non-interactively with `-p`, capture output, and constrain the answer with a JSON schema.

## Signature / Usage

Run a single prompt:

```bash
agy -p "In one sentence, what is a git rebase?"
```

Capture only the model response:

```bash
# Capture only the model response; diagnostics still print to the terminal.
answer=$(agy -p "Name three popular version control systems, comma-separated.")
```

JSON envelope output:

```bash
agy -p "In one sentence, what is a git rebase?" --output-format json | jq
```

Structured output with `--json-schema`:

```bash
agy -p "Parse the semantic version string v2.14.3 into an object with integer fields major, minor, and patch." \
  --output-format json \
  --json-schema '{"type":"object","properties":{"major":{"type":"integer"},"minor":{"type":"integer"},"patch":{"type":"integer"}},"required":["major","minor","patch"]}' | jq
```

## Notes

- The response goes to stdout; diagnostics, authentication prompts, and permission notices go to stderr.
- Headless mode uses cached credentials: authenticate once with an interactive `agy` session first, or an unauthenticated non-interactive run exits with `authentication required`.
- `--output-format` accepts `text` (default), `json`, and `stream-json` (NDJSON events: `init`, `step_update`, `result`).
- The parsed schema output appears in `structured_output` of the JSON envelope; `--json-schema` accepts a schema string, a `.json` file path, or a primitive type name.
- `agy` is the Antigravity CLI, not Claude Code (`claude -p`), Codex, or Gemini CLI headless mode (see the anthropic-claude-code, openai-codex, and google-gemini-cli skills).
- Source: https://antigravity.google/docs/cli/headless (retrieved 2026-12-07)

## Related

- [Headless](../references/cli/headless.md)
- [Headless options](../references/cli/headless-options.md)
- [Install the CLI](../references/get-started/install-cli.md)
