---
source: https://geminicli.com/docs/tools/web-fetch
---

# Web fetch tool (`web_fetch`)

The `web_fetch` tool allows the Gemini agent to retrieve and process content from specific URLs provided in your prompt.

## Signature / Usage

Include URLs (starting with `http://` or `https://`) in the prompt together with instructions. Snippet taken from https://geminicli.com/docs/cli/tutorials/web-tools (the "Reading a blog post" and "Comparing sources" prompts; the tool page points to this guide for usage examples):

```text
Read https://example.com/fixing-memory-leaks and explain how to apply it to my code.
```

```text
Compare the pagination patterns in https://api.example.com/v1/docs and https://api.example.com/v2/docs.
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `prompt` | string, required | A request containing up to 20 valid URLs (starting with `http://` or `https://`) and instructions on how to process them. |

## Notes

- **Network access:** Destination URLs and resolved IP addresses are validated to restrict access to private, reserved, loopback, and internal networks (e.g., RFC 1918 addresses and internal domains). Transport connections are pinned to the resolved destination IP address.
- **Confirmation:** Triggers a confirmation dialog showing the converted URLs.
- **Plan Mode:** In Plan Mode, `web_fetch` is available but always requires explicit user confirmation (`ask_user`).
- **Processing:** Uses the Gemini API's `urlContext` for retrieval.
- **Fallback:** If API access fails, the tool attempts to fetch raw content directly from your local machine (with destination IP validation and connection pinning applied).
- **Formatting:** Returns a synthesized response with source attribution.
- Use cases: summarizing technical articles or blog posts; comparing data between two or more web pages; extracting specific information from a documentation site.
- Uses the Gemini API; for the Gemini API itself, see the google-gemini-api skill. Distinct from the fetch tools of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/web-fetch (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/cli/tutorials/web-tools (v0.72.1, retrieved 2026-12-07)

## Related

- [web-search.md](./web-search.md)
- [tools-reference.md](./tools-reference.md)
