---
source: https://geminicli.com/docs/tools/internal-docs
---

# Internal documentation tool (`get_internal_docs`)

The `get_internal_docs` tool lets Gemini CLI access its own technical documentation to provide more accurate answers about its capabilities and usage.

## Signature / Usage

Example path argument value for a documentation file:

```text
reference/commands.md
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `path` | string, optional | The relative path to a specific documentation file (for example, `reference/commands.md`). If omitted, the tool returns a list of all available documentation paths. |

## Notes

- Used when Gemini CLI needs to verify specific details about its internal features, built-in commands, or configuration options. It provides direct access to the Markdown files in the `docs/` directory.
- The tool is used exclusively by Gemini CLI. You cannot invoke this tool manually.
- Behavior: capability discovery (look up how a feature works), reference lookup (verify slash command sub-commands or specific setting names), and self-correction (correct its understanding of Gemini CLI's system logic).
- Source: https://geminicli.com/docs/tools/internal-docs (v0.72.1, retrieved 2026-12-07)

## Related

- [tools-reference.md](./tools-reference.md)
- [slash-commands-general.md](./slash-commands-general.md)
