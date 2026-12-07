---
source: https://geminicli.com/docs/cli/tutorials/web-tools
---

# Web search and fetch

Use the `google_web_search` and `web_fetch` tools to research new technologies, read specific URLs, and apply the knowledge to code.

## Signature / Usage

Search for documentation:

```text
Search for the 'Bun 1.0' release notes and summarize the key changes.
```

Fetch a specific page:

```text
Read https://example.com/fixing-memory-leaks and explain how to apply it to my code.
```

Compare multiple pages:

```text
Compare the pagination patterns in https://api.example.com/v1/docs and https://api.example.com/v2/docs.
```

Troubleshoot an error:

```text
I'm getting 'Error: hydration mismatch' in Next.js. Search for recent solutions.
```

## Notes

- Prerequisites: Gemini CLI installed and authenticated; an internet connection.
- `google_web_search` finds relevant pages and synthesizes an answer; this "grounding" keeps the agent from hallucinating features. Another example prompt: `Find the documentation for the 'React Router v7' loader API.`
- `web_fetch` feeds a specific URL into the agent's context; Gemini retrieves the page content (stripping ads and navigation).
- Workflow combining web tools with file editing: Search ("How do I implement auth with Supabase?"), Fetch ("Read this guide: https://supabase.com/docs/guides/auth."), Implement ("Great. Now use that pattern to create an `auth.ts` file in my project.").
- For obscure errors, the agent searches sources such as GitHub issues, StackOverflow, and forums.
- These are Gemini CLI built-in tools; the Gemini Developer API (google-gemini-api) is a separate product.
- Source: https://geminicli.com/docs/cli/tutorials/web-tools (v0.72.1)

## Related

- [file-management.md](./file-management.md)
