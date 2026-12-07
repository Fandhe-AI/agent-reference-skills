---
source: https://geminicli.com/docs/cli/tutorials/automation
---

# Headless Mode: Extract Structured JSON

Get the model answer as JSON and parse the `response` field with `jq`.

## Signature / Usage

`generate_json.sh`:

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

```bash
chmod +x generate_json.sh
./generate_json.sh
```

Expected `data.json`:

```json
{
  "version": "1.0.0",
  "deps": {
    "react": "^18.2.0"
  }
}
```

## Notes

- `--output-format json` returns one JSON object with `response` (string), `stats` (object) and an optional `error` (object).
- A streaming variant returns newline-delimited JSON events: `init`, `message`, `tool_use`, `tool_result`, `error`, `result`.
- The model may wrap its answer in extra text; validate `data.json` before using it downstream.
- Source: https://geminicli.com/docs/cli/headless (v0.72.1)
- Source: https://geminicli.com/docs/cli/tutorials/automation (v0.72.1)

## Related

- [Headless mode](../references/features/headless-mode.md)
- [Automation tutorial](../references/tutorials/automation.md)
