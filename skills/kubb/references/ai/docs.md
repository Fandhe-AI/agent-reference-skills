# Give AI assistants the Kubb docs

Context7 or `llms.txt` / `llms-full.txt` let an AI assistant read the latest Kubb documentation, so it writes a correct `kubb.config.ts` for v5.

## Signature / Usage

| Option | Works with | Context it loads |
| --- | --- | --- |
| Context7 | Assistants with the Context7 MCP server or skill | The pages that match the prompt |
| `llms.txt` | Assistants that read a URL or pasted text | An index, or all the docs in one file |

### Context7

Context7 indexes the Kubb docs under the library ID `/kubb-labs/kubb`. Setup asks you to pick your assistant.

```shell
npx ctx7 setup
```

Connect Context7 over MCP or install its docs skill, depending on your choice. Put `use context7` in the prompt. The library ID lets you skip the library lookup.

```text
Create a kubb.config.ts that generates TypeScript types, a Fetch client, and React Query hooks
from ./petStore.yaml. Use Context7 library /kubb-labs/kubb.
```

### llms.txt

| File | Holds |
| --- | --- |
| `https://kubb.dev/llms.txt` | A table of contents with a one-line description per page |
| `https://kubb.dev/llms-full.txt` | All the docs in one file |

Use the full file when you want everything covered.

```text
Read https://kubb.dev/llms-full.txt and answer questions about Kubb.
```

Use the index when the context is small, and let the assistant fetch the pages it needs.

```text
Use https://kubb.dev/llms.txt to find relevant pages, then read them.
```

## Notes

- Consider adding a rule to the assistant's instructions to use Context7 for every Kubb question.
- Migration (5.20 → 5.40): the former `ai/context7` and `ai/llmstxt` pages were merged into this one page. The tables and prompts are unchanged ([context7.md](./context7.md) / [llmstxt.md](./llmstxt.md) are kept as a record of the old paths).
- Source: https://kubb.dev/docs/5.x/ai/docs (kubb@5.40.0, docs/5.x/ai/docs.md, retrieved 2026-12-10)

## Related

- [context7.md](./context7.md)
- [llmstxt.md](./llmstxt.md)
- [studio.md](./studio.md)
