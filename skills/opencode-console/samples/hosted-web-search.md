---
source: https://opencode.ai/docs/console/websearch/
---

# Hosted Web Search

Use hosted web search from OpenCode, or call its HTTP API from your own code.

```text
/connect
```

```text
Find the latest Bun release and summarize the changes with source links.
```

Check that web search is on, without running a search or paying for one:

```bash
curl --fail-with-body "https://opencode.ai/console/api/websearch/provider" \
  --header "Authorization: Bearer oc_sk_..."
```

Run one search over HTTP:

```bash
curl --fail-with-body "https://opencode.ai/console/api/websearch" \
  --header "Authorization: Bearer oc_sk_..." \
  --header "Content-Type: application/json" \
  --data '{"query": "latest Bun release notes"}'
```

Expose it to a model as a function tool:

```json
{
  "name": "web_search",
  "description": "Search the public web. Returns up to 8 results, each with a URL, title, and matching passages.",
  "parameters": {
    "type": "object",
    "properties": { "query": { "type": "string", "minLength": 1, "maxLength": 500 } },
    "required": ["query"]
  }
}
```

```ts
async function webSearch(query: string) {
  const response = await fetch("https://opencode.ai/console/api/websearch", {
    method: "POST",
    headers: { Authorization: `Bearer ${process.env.OPENCODE_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({ query: query.trim() }),
  })
  if (!response.ok) return { error: `Web search failed with status ${response.status}` }
  return (await response.json()).results
}
```

## Notes

- OpenCode Web Search is on by default, but off in a workspace that has or once had a Go subscription. Owners and admins switch it under **Settings › Workspace** › **General**. OpenCode members connect with `/connect`.
- The workspace selects **OpenCode Web Search** as the default provider; a member who sets their own `websearch.provider` keeps that choice.
- The key needs **Models › Request**. A **Read only** key can check availability but not search.
- `query` is 1 to 500 characters. Queries go to a public web search, so leave out secrets and private code.
- Each successful search costs $0.01 and returns up to eight results; failed and rate-limited searches are not charged. Every retry that returns `200` is billed as a new search. The limit is 5 searches per second per workspace.
- Hosted web search has zero data retention.
