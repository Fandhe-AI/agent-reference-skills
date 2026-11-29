---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/serving-control-rules
---

# Serving controls and rules

Serving controls are condition-action rules applied to serving configs to customize how AI Commerce Search treats queries and returns results. A condition says when the control runs (query terms, an active time range, or both); the action says what it does. Create controls with the `Control.create` API method or the console.

## Signature / Usage

Controls are attached to serving configs. A `SearchRequest` names the serving config in `placement`, and the search-basic page says the serving config "determines which settings and associated controls affect the search results". The source has no control code; this request from that page shows a `placement` and a `filter` expression based on `Product` fields:

```json
{
  "placement": "projects/YOUR_PROJECT_ID/locations/global/catalogs/default_catalog/placements/default_search",
  "query": "shoe",
  "filter": "brands: ANY(\"Nike\")",
  "visitorId": "user_session_123"
}
```

### Pinning a product

For the query `shoes`, set `[Condition.query_terms][]` to `"shoes"` and a `pin_map` with `{1, pid1}`; the product with `pid1` is pinned to the top position of the final results. The source gives this only in prose.

## Notes

- Available serving controls: **Boost/bury** (affects result ranking and order; for search and recommendations, recommendations boost/bury is in Public Preview), **Filter** (removes results that don't pass the filter; search only), **Redirect** (redirects users to a specific page depending on the query; search only), **Pinning** (exact position in the results for a product; search or browse, not recommendations) and **Linguistic** (search only: synonym, one-way synonym, ignore, do not associate, replacement).
- Conditions: query terms (triggered when the term appears in the query; a full match requires the entire query to match; any one of several terms triggers) and active time ranges (triggered when the query date is in the range, inclusive; any one of several ranges triggers). Multiple condition fields combine with AND, multiple sub-fields with OR; with no condition fields the control always applies, although some controls require a field.
- Boost/bury: specify a filter (search syntax in Filter and order results, recommendations syntax in Filter recommendations) and a `boost` value between -1.0 and 1.0; positive boosts, negative buries. A high boost does not mean the item is the top result at all times, and -1.0 still may show deeply relevant results. Search controls take query terms and time ranges as conditions; recommendations controls take no conditions and always apply.
- Filter: specify a filter to apply at query time (for example the query *blue shoes* filters on the color blue); conditions are query terms and time ranges. Redirect: specify a redirect URI (for example *FAQ* redirects to the FAQ page); conditions are query terms and time ranges.
- Pinning: the action field is `pin_action`, with a `pin` value between [1,120]. The rule condition must specify non-empty `[Condition.query_terms][]` (search only) or `[Condition.page_categories][]` (browse only), but not both. `[pin_position, product_id]` pairs are mapped; the maximum size is the maximum request page size and 10 pairs are allowed in the pin map; the `product_id` must be an existing product. Example from the source: for the query *shoes*, `[Condition.query_terms][]` is `"shoes"` and the `pin_map` has `{1`, `pid1}`; the product with `pid1` is pinned to the top position.
- Pin behavior: a pin set to a position higher than the request `page_size` is ignored (no pins to the second page or later); filters and sorting, or a non-default sort order, prevent pins from appearing; a pinned product ignores boosts and buries from the request or other controls; if a product is pinned to multiple positions, the most recently updated control takes precedence; two products cannot be pinned to the same position in one pin map. The pinning rule accepts any product ID (primary, variant or collection) but the effect is muted for non-primary IDs: pin the primary ID, then add a boost rule on the variant IDs (such as `id:ANY(123, 234)`) or a filter rule.
- Linguistic controls: synonyms are hints (the original query is still executed; results for query A are set A plus some of set B, possibly less than the combination); one-way synonyms expand unidirectionally (*rose* to *pink*, not *pink* to *rose*); ignore marks terms as not important but does not exclude them (use a replacement control to remove a term completely); do-not-associate suppresses associations but does not guarantee removal (use a filter control); replacement maps one or more terms to a single term (not vice versa).
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/search-basic (this page's source has no code block).
- A query with an active pin experiences 100ms of added latency. Caution from the source: adding pinning controls to many common queries can adversely affect total latency; use sparingly and only when necessary.
- Best practice: start with minimum to zero serving controls. Boost and bury interfere with the revenue and relevance ranking; add controls only for a strong business need. The backend model trains on a 30-90 day window of events and already handles many synonym use cases.
- Attributes extend the product structure and are not an information store; set the searchable / indexable flags and at least one configuration flag to true. Exact match (for example `model_name`, `part_number`) should not be used with commonly used words or brands, because it restricts recall and harms CTR / CVR.
- AI Commerce Search is a ranking service only and not a replacement for the catalog database. Important: do not connect the search response directly to UI components; build an enrichment layer that adds data not returned in the response, using the product GET and LIST APIs if needed.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/serving-control-rules (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [search-basic.md](./search-basic.md)
- [predict.md](./predict.md)
- [models.md](./models.md)
