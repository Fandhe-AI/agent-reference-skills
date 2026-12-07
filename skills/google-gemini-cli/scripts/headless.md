---
source: https://geminicli.com/docs/cli/tutorials/automation/
---

# Headless Mode

Commands for non-interactive runs, piping input, and structured JSON output in scripts.

## Signature / Usage

### Run a single prompt

```bash
gemini -p "Write a poem about TypeScript"
```

### Pipe input

```bash
cat error.log | gemini -p "Explain why this failed"
```

```powershell
Get-Content error.log | gemini -p "Explain why this failed"
```

```bash
git diff | gemini -p "Write a commit message for these changes"
```

### Generate documentation for each file

```bash
#!/bin/bash

# Loop through all Python files
for file in *.py; do
  echo "Generating docs for $file..."

  # Ask Gemini CLI to generate the documentation and print it to stdout
  gemini -p "Generate a Markdown documentation summary for @$file. Print the
  result to standard output." > "${file%.py}.md"
done
```

### Extract structured JSON

```bash
#!/bin/bash

# Ensure we are in a project root
if [ ! -f "package.json" ]; then
  echo "Error: package.json not found."
  exit 1
fi

# Extract data
gemini --output-format json "Return a raw JSON object with keys 'version' and 'deps' from @package.json" | jq -r '.response' > data.json
```

### Smart commit function

```bash
function gcommit() {
  # Get the diff of staged changes
  diff=$(git diff --staged)

  if [ -z "$diff" ]; then
    echo "No staged changes to commit."
    return 1
  fi

  # Ask Gemini to write the message
  echo "Generating commit message..."
  msg=$(echo "$diff" | gemini -p "Write a concise Conventional Commit message for this diff. Output ONLY the message.")

  # Commit with the generated message
  git commit -m "$msg"
}
```

## Notes

- Headless mode runs when stdin is not a TTY or when `-p` / `--prompt` is given. `--output-format` accepts `text`, `json`, `stream-json`.
- JSON output has `response`, `stats`, and optional `error`. Stream events: `init`, `message`, `tool_use`, `tool_result`, `error`, `result`.
- Exit codes: `0` success, `1` general error or API failure, `42` input error, `53` turn limit exceeded.
- `gcommit` commits whatever the model returns; review generated messages before relying on them.
- This is Google's Gemini CLI headless mode, separate from Claude Code, OpenAI Codex, and OpenCode non-interactive modes.
- Source: https://geminicli.com/docs/cli/tutorials/automation/ (v0.72.1); https://geminicli.com/docs/cli/headless/ (v0.72.1)

## Related

- [cli-flags.md](./cli-flags.md)
- [authentication.md](./authentication.md)
