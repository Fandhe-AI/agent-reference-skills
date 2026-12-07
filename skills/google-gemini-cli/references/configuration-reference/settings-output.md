---
source: https://geminicli.com/docs/reference/configuration
---

# output

The `output` category controls the format of the CLI output.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/cli/tutorials/automation (the "Extract data" step of the structured JSON script; `--output-format json` on the command line, used with `jq` to read the `response` field).

```bash
gemini --output-format json "Return a raw JSON object with keys 'version' and 'deps' from @package.json" | jq -r '.response' > data.json
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `output.format` | enum | `"text"` | The format of the CLI output. Can be `text` or `json`. Values: `"text"`, `"json"` |

## Notes

- The `--output-format` command-line argument additionally accepts `stream-json` for non-interactive mode.
- The example passes the prompt as a positional argument; the automation tutorial states that positional arguments without `-p` default to interactive mode unless the input or output is piped or redirected, as it is here (`| jq`).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/cli/tutorials/automation (v0.72.1, retrieved 2026-12-07)

## Related

- [command-line-arguments](./command-line-arguments.md)
