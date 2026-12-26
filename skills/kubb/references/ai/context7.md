# Context7

## Signature / Usage

[Context7](https://context7.com) loads the pages that match your prompt from two libraries:

| Library ID           | Holds                                     |
| -------------------- | ----------------------------------------- |
| `/kubb-labs/kubb`    | Core docs: configuration, CLI, `kubb/kit` |
| `/kubb-labs/plugins` | Each official plugin's options and guides |

### Set up Context7

Run the setup, pick your assistant, and choose MCP or the docs skill:

```shell [Terminal]
npx ctx7 setup
```

### Ask with Context7

Include `use context7` in your prompt. Naming the library IDs skips the search:

```text [Prompt]
Create a kubb.config.ts that generates TypeScript types, a Fetch client, and React Query hooks
from ./petStore.yaml. Use Context7 libraries /kubb-labs/kubb and /kubb-labs/plugins.
```

> [!TIP]
> Add a rule to your assistant's instructions to use Context7 for Kubb questions.

## Notes

- Source: https://kubb.dev/docs/5.x/ai/docs#context7 (`docs/5.x/ai/docs.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [llmstxt.md](./llmstxt.md)
