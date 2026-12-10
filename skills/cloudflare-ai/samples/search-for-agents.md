---
source: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

# Make your website searchable by AI agents (Search for Agents)

Turn on Search for Agents for a Cloudflare zone to create a website-backed AI Search instance and expose a discoverable `/.well-known/search` endpoint that returns Markdown (Beta, all plans).

## Signature / Usage

Search with a GET request (replace `example.com` with your domain):

```sh
curl --get "https://example.com/.well-known/search" \
  --data-urlencode "q=How do I verify webhook signatures?"
```

The endpoint also supports the HTTP `QUERY` method with a plain-text body:

```sh
curl -X QUERY "https://example.com/.well-known/search" \
  --header "Content-Type: text/plain" \
  --data "How do I verify webhook signatures?"
```

or a JSON body with a `q` field:

```sh
curl -X QUERY "https://example.com/.well-known/search" \
  --header "Content-Type: application/json" \
  --data '{"q":"How do I verify webhook signatures?"}'
```

Cloudflare advertises the endpoint in the `<head>` of HTML responses so agents can discover it:

```html
<meta
	name="agent:instructions"
	content="Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."
/>
<meta
	name="agent:endpoint"
	content="https://example.com/.well-known/search?q={query}"
/>
<meta name="agent:method" content="GET" />
<meta
	name="agent:documentation"
	content="https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
/>
```

## Options / Props

Defaults of the instance that Search for Agents creates (`search-for-agents-<ZONE_ID>` in the `default` namespace, website data source `https://<YOUR_DOMAIN>`):

| Setting | Default |
|---------|---------|
| Parse type | `discover` (sitemaps and links) |
| Crawl page limit / depth | 100,000 pages (subject to instance limits) / five link hops |
| Crawl cache age | 24 hours |
| Include subdomains | Off |
| Sync interval | 24 hours |
| Search mode | Hybrid (vector and keyword); fusion method RRF |
| Embedding model | `@cf/qwen/qwen3-embedding-0.6b` |
| Chunk size / overlap | 1,024 tokens / 10% |
| Maximum results / match threshold | 10 chunks / `0.4` |
| Query rewriting / reranking | Off / Off |
| Similarity cache | On, threshold `close_enough`, 48 hours |

## Notes

- Source: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/ (cloudflare-docs production e254aca, retrieved 2026-12-10).
- Turn it on in the dashboard: select the domain, **Overview**, **Quick Actions**, **Search for Agents**, review the defaults and pricing notice, then confirm and wait for indexing. The domain must be onboarded to the account. Only index content you intend to make publicly searchable; requests remain subject to AI Crawl Control and WAF rules.
- The endpoint returns retrieved content in Markdown (with source references and relevance scores), not a generated answer, so generation model settings do not apply. Embedding model and data source are fixed at creation; other settings can be changed in the instance **Settings** tab.
- With Markdown for Agents turned on, requests with `Accept: text/markdown` receive the same discovery information as YAML front matter (`agent:` with `instructions`, `endpoint`, `method`, `documentation`).
- The instance is a standard AI Search instance: usable through a Workers binding or public REST / MCP endpoints, which are separate from `/.well-known/search`. Usage is billed under AI Search pricing and plan limits (see limits-pricing.md in references/ai-search).
- Distinct from NLWeb and from AI Search's public endpoint (see references/ai-search/public-endpoint-settings.md); Cloudflare's Markdown for Agents is a separate zone feature.

## Related

- [Website data source](../references/ai-search/data-source-website.md)
- [Public endpoint settings](../references/ai-search/public-endpoint-settings.md)
- [How-to guides index](../references/ai-search/how-to-guides.md)
- [Limits and pricing](../references/ai-search/limits-pricing.md)
