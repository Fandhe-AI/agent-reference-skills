---
source: https://geminicli.com/docs/tools/web-search
---

# Web search tool (`google_web_search`)

The `google_web_search` tool allows the Gemini agent to retrieve up-to-date information, news, and facts from the internet via Google Search.

## Signature / Usage

The tool takes a single `query` argument; the agent uses it when a request requires knowledge of current events or specific online documentation not available in its internal training data. Snippet taken from https://geminicli.com/docs/cli/tutorials/web-tools (the "Find documentation" and "How to troubleshoot errors" prompts; the tool page points to this guide for usage examples):

```text
Search for the 'Bun 1.0' release notes and summarize the key changes.
```

```text
I'm getting 'Error: hydration mismatch' in Next.js. Search for recent solutions.
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `query` | string, required | The search query to be executed. |

## Notes

- Since v0.74.0 one search is limited to 60 seconds, retries included (`WEB_SEARCH_TIMEOUT_MS` in `packages/core/src/tools/web-search.ts`), and retries stop on abort. Source: https://github.com/google-gemini/gemini-cli/blob/v0.74.1/packages/core/src/tools/web-search.ts and the v0.74.0 release notes (fix(core): add a time limit to web search and stop retries on abort).
- **Grounding:** Returns a generated summary based on search results.
- **Citations:** Includes source URIs and titles for factual grounding.
- **Processing:** The Gemini API processes the search results before returning a synthesized response to the agent.
- Use cases: researching the latest version of a software library or API; finding solutions to recent software bugs or security vulnerabilities; retrieving news or documentation updated after the model's knowledge cutoff.
- Distinct from the web search tools of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage); the Gemini API's own grounding is covered by the google-gemini-api skill.
- Source: https://geminicli.com/docs/tools/web-search (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/cli/tutorials/web-tools (v0.72.1, retrieved 2026-12-07)

## Related

- [web-fetch.md](./web-fetch.md)
- [tools-reference.md](./tools-reference.md)
