---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/sayt
---

# Search-as-you-enter (SAYE) design patterns

AI Commerce Search provides separate APIs for query autocompletion (`CompleteQuery`) and product search (`Search`) and leaves the SAYE user experience open. This page compares two ways of wiring them together in a wrapper API or frontend, and how to measure the widget with distinct `experimentIds`.

## Signature / Usage

### Filtered suggestion as a SearchRequest

If the user clicks an enriched suggestion such as *shoe* in **Nike**, put the text in `query` and the attribute in `filter`.

```json
{
  "placement": "projects/YOUR_PROJECT_ID/locations/global/catalogs/default_catalog/placements/default_search",
  "query": "shoe",
  "filter": "brands: ANY(\"Nike\")",
  "visitorId": "user_session_123"
}
```

### Pattern 2 flow (recommended)

1. The user enters a partial query such as *lip*; send it to `CompleteQuery`.
2. Take the first suggestion (for example *lipstick*) and make one `Search` call with that term.
3. Display the suggestions and the product results.
4. As the user continues (*lips*, *lipst*, ...), call `Search` again only if the first suggestion changes.

## Notes

- Core APIs: `CompleteQuery` returns suggested query completions, associated popular brands and relevant categories for an input string such as *lipst*; it is included in the AI Commerce Search package pricing and is a high-throughput, low-latency API that uses spell correction and suggestions trained on the store's daily search events. `Search` returns a ranked list of relevant products for a query; it is a paid API and each call should ideally be paired with a search event for model training and analytics.
- Pattern 1 (direct but costlier): parallel `CompleteQuery` and `Search` calls on every keystroke. Advantage: fast implementation. Disadvantages: high `Search` API volume (a query like *lipstick* triggers eight separate search requests), increased cost, event management complexity, and potentially lower quality results for one or two characters.
- Pattern 2 (optimized and recommended): advantages are significant cost reduction, controlled API and event volume, higher relevance and better ROI. Edge cases: if `CompleteQuery` returns no suggestions, fall back to calling `Search` with the user's raw input; a user who wants results for a partial term (*eye* rather than *eye shadow*) gets the most likely intent instead.
- Experiment IDs: assign a specific ID, such as `"experimentIds": ["saye-widget"]`, to all search events from the SAYE widget, and a different ID (or no ID) to searches started when a user presses **Enter** or clicks **Search**.
- Segment SAYE events with their own experiment ID so click-through and conversion of the widget can be compared with the main results page in the console analytics dashboards (the source refers to the Vertex AI console).
- The `Search` API is a paid service; check the pricing page rather than relying on figures here.
- Distance line: the Agent Search (Discovery Engine) autocomplete is covered by the `gcp-agent-search` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/sayt (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's prose names the field `experimentIds`, while its example writes `"experimentId": "saye-widget"`. The Discovery document `retail.v2.json` has no `experimentId` field on `UserEvent`; it names the field `experimentIds`, an array of strings, so the example above is written `"experimentIds": ["saye-widget"]`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/search-basic (this page's source has no code block)

## Related

- [search-basic.md](./search-basic.md)
- [search-vs-recommendations.md](./search-vs-recommendations.md)
