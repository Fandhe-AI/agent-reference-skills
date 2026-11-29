---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/predict
---

# Get recommendations (predict)

Request product recommendations for a specific user and user event with the `predict` method of a serving config. AI Commerce Search returns a ranked list of product identifiers; you render images and text yourself. It can take up to 48 hours for new products and user events to be reflected in the recommendation model.

## Signature / Usage

### Predict request

Make a `POST` request to the `predict` REST method. The service account needs the role "Retail Viewer" (`roles/retail.viewer`) or above. Replace `SERVING_CONFIG_ID` with the serving config where you use the predictions. The `userEvent` is not recorded; it only gives context, so also record the user event as you record other events.

Adapted (not in the official docs): `experimentIds` is a list of strings in the Discovery document (`UserEvent.experimentIds`), so the value is written as an array; the source had a bare string.

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    --data '{
              "filter": "FILTER_STRING",
              "validateOnly": false,
              "userEvent": {
                  "eventType": "detail-page-view",
                  "visitorId": "VISITOR_ID",
                  "userInfo": {
                      "userId": "USER_ID",
                      "ipAddress": "IP_ADDRESS",
                      "userAgent": "USER_AGENT"
                  },
                  "experimentIds": ["EXPERIMENT_GROUP"],
                  "productDetails": [{
                      "product": {
                        "id": "PRODUCT_ID"
                     }
                  }]
              }
            }' \
https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/servingConfigs/SERVING_CONFIG_ID:predict
```

Expected result shape:

```json
{
  "results": [{"id": "sample-id-1"}, {"id": "sample-id-2"}],
  "attribution_token": "sample-atr-token"
}
```

### Page-Level Optimization prediction calls

1. Make a first prediction call with a serving config containing the Page-Level Optimization model; the response is a sorted list of serving config IDs, one per panel.
2. Make one prediction call per panel with the serving config ID returned for it; the response contains the model name (such as Recommended for You) and the recommended items for that panel.

## Notes

- Request fields: `filter` (optional, narrows the potential products returned; see https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/filter-recs); `validateOnly` set to `true` returns a placeholder result and does not incur charges (use it if the recommendation is not yet active or to test the call); the `userEvent` is the user action that initiated the request; if you imported Google Analytics 360 user events using BigQuery, set `visitorId` to the Google Analytics client ID; if you run an A/B experiment, set `experimentIds` to the ID for the experiment group.
- Result size limits: for search and browse (`search` method) the maximum `pageSize` is 120 results per request (values above 120 are coerced to 120); for `predict` the default `pageSize` is 20 and the documented maximum is 100 results per request (trained recommendation models infer up to 100 items by default).
- Workarounds for more results: (A) set the predict request's `pageSize` larger than the default 20 (up to 100); (B) mark attributes (like category or price) as filterable using the `CatalogService` API and enable `recommendationsFilteringOption` for the attribute, make a `PredictRequest` using filterable attributes, then make parallel requests with a different category value in the filter and stitch the results.
- Price reranking orders recommended products with a similar recommendation probability by price, highest-priced first; relevance is still used, so it is not the same as sorting by price. Recommendation diversification affects whether results of a single request are from different categories. Both can be set on the serving config level or per request with `PredictRequest.params`, which overrides the configuration-level setting. Price reranking, recommendation diversity and recommendation filters are not available for serving configs using the Page-Level Optimization model.
- Never cache personalized results for an end user and never return them to a different end user.
- Before requesting predictions you need a trained and tuned recommendation model and one or more active serving configs. Preview results first on the Evaluate page (Recommendations tab) or the serving config's Evaluate tab.
- `PredictRequest` does not support standard pagination (`offset` or `pageToken`). To emulate category pages, slice the catalog with filters (category, price range, brand), make simultaneous calls and merge the results. Set `strictFiltering` to `True` in the parameters so the model does not backfill with generic popular items when it runs out of matching results.
- Browse listing guidance: use unique, descriptive page category names; structure categories from broad to specific; avoid overly niche categories. Reach at least Tier 2, preferably Tier 3, on the Data quality dashboard before A/B testing or production; run performance comparisons only after Tier 3. Keep personalization enabled when evaluating and before live traffic or A/B tests.
- Corrected from the official docs: the source `curl` body had `"experimentIds": "EXPERIMENT_GROUP"` (a bare string); the Discovery document types `experimentIds` as an array of strings.
- The source Java sample (`predictWithNextPageToken`) is omitted. It calls `setPageToken`, while the source says `PredictRequest` does not support standard pagination and the v2 Discovery document describes `pageToken` as "This field is not used; leave it unset."
- Prediction cost: see the pricing page; prices are not copied.
- Distance line: Agent Search (Discovery Engine) recommendations are covered by the `gcp-agent-search` skill; Recommendations AI (`recommendationengine`) is a separate, older API.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/predict (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [models.md](./models.md)
- [create-models.md](./create-models.md)
- [serving-control-rules.md](./serving-control-rules.md)
- [search-vs-recommendations.md](./search-vs-recommendations.md)
