---
source: https://geminicli.com/docs/reference/configuration
---

# output

The `output` category controls the format of the CLI output.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (inline code in the command-line arguments section).

```text
--output-format json
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `output.format` | enum | `"text"` | The format of the CLI output. Can be `text` or `json`. Values: `"text"`, `"json"` |

## Notes

- The `--output-format` command-line argument additionally accepts `stream-json` for non-interactive mode.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [command-line-arguments](./command-line-arguments.md)
