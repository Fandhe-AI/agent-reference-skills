---
source: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

# Make your website searchable by AI agents (Search for Agents)

Turn on Search for Agents for a Cloudflare zone (dashboard or API) to create a website-backed AI Search instance and expose a discoverable `/.well-known/search` endpoint that returns Markdown (Beta, all plans).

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

### Turn on with the API

The API token needs the **AI Search Write** and **Zone Settings Write** permissions, and the zone must be in the same account as the instance.

1. Turn on the `search_for_agents` zone setting (send a `GET` to the same URL to check the value, `on` or `off`):

```bash
curl "https://api.cloudflare.com/client/v4/zones/$ZONE_ID/settings/search_for_agents" \
	--request PATCH \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
	--json '{
		"value": "on"
	}'
```

2. Link an AI Search instance to the hostname. In the request bodies, replace the example zone ID, including in the instance name, with your zone ID.

> **Caution**: When the zone setting is on, linking an instance makes all of its indexed content searchable through `/.well-known/search`. Only link an instance whose indexed content you intend to make publicly searchable.

Create an instance with the same configuration the dashboard uses:

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/ai-search/namespaces/default/instances" \
	--request POST \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
	--json '{
		"id": "search-for-agents-023e105f4ecef8ad9ca31a8372d0c353",
		"type": "web-crawler",
		"source": "https://example.com",
		"source_params": {
				"web_crawler": {
						"parse_type": "discover"
				}
		},
		"sync_interval": 86400,
		"search_for_agents": {
				"zone_id": "023e105f4ecef8ad9ca31a8372d0c353",
				"zone_name": "example.com",
				"hostname": "example.com"
		}
	}'
```

Or link an existing instance (any instance type, including upload-only):

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/ai-search/namespaces/default/instances/$INSTANCE_NAME" \
	--request PUT \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
	--json '{
		"search_for_agents": {
				"zone_id": "023e105f4ecef8ad9ca31a8372d0c353",
				"zone_name": "example.com",
				"hostname": "example.com"
		}
	}'
```

Remove the link with `null`:

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/ai-search/namespaces/default/instances/$INSTANCE_NAME" \
	--request PUT \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
	--json '{
		"search_for_agents": null
	}'
```

Find the instance linked to a hostname (exact, case-insensitive match; searches one namespace):

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/ai-search/namespaces/default/instances?hostname=example.com" \
	--request GET \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

## Options / Props

### `search_for_agents` field

| Field | Description |
| --- | --- |
| `zone_id` | The 32-character zone ID shown on your zone's **Overview** page. |
| `zone_name` | The zone's domain, such as `example.com`. |
| `hostname` | The hostname to serve. Must be `zone_name` or a subdomain of it, such as `docs.example.com`. Use a lowercase hostname without a scheme, port, path, or trailing dot. |

Responses for create, update, get, and list include a `search_for_agents` field; it is `null` when the instance is not linked. On update: omit the field to keep the link, send the same value for no change, send a different value to link a new hostname, or send `null` to remove it. To turn off the endpoint for the whole zone, `PATCH` the zone setting with `{"value": "off"}`; you do not need to remove the link first.

### API errors

| Status | Code | Cause | What to do |
| --- | --- | --- | --- |
| `400` | `7001` | Invalid `search_for_agents` value, for example `hostname must be a canonical DNS hostname`. | Fix the value and retry. |
| `409` | `7106` | `search_for_agents_hostname_used_by_another_namespace`: the hostname is linked to an instance in another namespace. | Remove the link from the other instance first. |
| `409` | `7124` | The hostname is still held by an instance that is being deleted. | Retry later. |
| `409` | `7131` | `search_for_agents_hostname_claim_conflict`: another request is claiming the hostname at the same time. | Retry the request. |
| `409` | `7133` | `instance_metadata_modified_concurrently_please_retry` | Retry after the `Retry-After` header. |
| `409` | `7110` | `search_for_agents_metadata_requires_separate_public_endpoint_update` | Send `search_for_agents` changes separately from custom domain changes or public endpoint changes that restrict access. |
| `400` | `7134` | `search_for_agents_requires_separate_status_or_tokenizer_update` | Do not combine `search_for_agents` changes with `paused` or a tokenizer change that resets the keyword index. |

### Dashboard defaults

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

- Source: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/ (cloudflare-docs production 41582ade, retrieved 2026-12-23); changelog https://developers.cloudflare.com/changelog/post/2026-12-11-search-for-agents-api/.
- The endpoint answers once the instance has indexed content; until then it returns `503` with a `Retry-After` header.
- Search for Agents works with instances in any namespace; a hostname can be linked in only one namespace per account.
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
