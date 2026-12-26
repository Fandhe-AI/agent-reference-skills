# Give AI assistants the Kubb docs

## Signature / Usage

An assistant that reads the current docs writes a `kubb.config.ts` for Kubb v5.

### Context7

[Context7](https://context7.com) loads the pages that match your prompt from two libraries:

| Library ID           | Holds                                     |
| -------------------- | ----------------------------------------- |
| `/kubb-labs/kubb`    | Core docs: configuration, CLI, `kubb/kit` |
| `/kubb-labs/plugins` | Each official plugin's options and guides |

#### Set up Context7

Run the setup, pick your assistant, and choose MCP or the docs skill:

```shell [Terminal]
npx ctx7 setup
```

#### Ask with Context7

Include `use context7` in your prompt. Naming the library IDs skips the search:

```text [Prompt]
Create a kubb.config.ts that generates TypeScript types, a Fetch client, and React Query hooks
from ./petStore.yaml. Use Context7 libraries /kubb-labs/kubb and /kubb-labs/plugins.
```

> [!TIP]
> Add a rule to your assistant's instructions to use Context7 for Kubb questions.

### llms.txt

Any assistant that reads URLs can use these files:

| File                                                               | Holds                                        |
| ------------------------------------------------------------------ | -------------------------------------------- |
| [`https://kubb.dev/llms-full.txt`](https://kubb.dev/llms-full.txt) | The complete docs in one file                |
| [`https://kubb.dev/llms.txt`](https://kubb.dev/llms.txt)           | One line per page, for small context windows |

```text [Prompt]
Read https://kubb.dev/llms-full.txt and answer questions about Kubb.
```

## Notes

- Migration (5.20 → 5.40): the former `ai/context7` and `ai/llmstxt` pages were merged into this one page. The tables and prompts are unchanged ([context7.md](./context7.md) / [llmstxt.md](./llmstxt.md) are kept as a record of the old paths).
- Source: https://kubb.dev/docs/5.x/ai/docs (`docs/5.x/ai/docs.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [context7.md](./context7.md)
- [llmstxt.md](./llmstxt.md)
- [studio.md](./studio.md)
