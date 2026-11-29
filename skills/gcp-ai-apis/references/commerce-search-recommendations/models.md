---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/models
---

# Recommendation model types and optimization objectives

The recommendation models of AI Commerce Search, their default serving configs and optimization objectives, available customizations and supported event / page types. Creating and configuring models is available only for recommendations; search needs no model setup. A serving config passed as `placement` decides which model answers a prediction request.

## Signature / Usage

Recommendation models are requested through a serving config. A prediction response returns ranked product identifiers, for example:

```json
{
  "results": [{"id": "sample-id-1"}, {"id": "sample-id-2"}],
  "attribution_token": "sample-atr-token"
}
```

## Notes

- Others You May Like: predicts the next product a user is most likely to engage or convert with, based on the user's shopping and viewing history and the candidate product's relevance to a current specified product. Default objective click-through rate; customizations: objective conversion rate or revenue per session, price reranking, result diversification (supported but not recommended). Supported pages: detail page (`detail-page-view`), add-to-cart page (`add-to-cart`).
- Frequently Bought Together (shopping cart expansion): predicts items frequently bought together for a product within the same shopping session (for a product list, items frequently bought with that list); recommends complements rather than substitutes. Default objective revenue per session; customizations: result diversification (supported but not recommended), context product type. Boost controls and diversity (rule-based or data-driven) are not compatible with each other; only specify one at a time. Supported pages: detail, add-to-cart, shopping cart (`shopping-cart-page-view`) and purchase-complete (`purchase-complete`).
- Recommended for You: predicts the next product a user is most likely to engage with or purchase, from the user's history and request context such as timestamps; typically used on the home page. On category pages, add filter tags to catalog items, send the prediction request with a `category-page-view` user event and the category's tag in `filter`, and disable diversity (it can conflict with category-based filter tags). Default objective click-through rate; customizations: objective conversion rate or revenue per session, price reranking, result diversification. Supported pages: all.
- Buy it Again: predicts products bought at least twice and typically bought regularly; uses purchase-complete user events; cannot be tuned; only supports `visitor_id`, and without personalized results it suggests globally popular items (this fallback can't be controlled or disabled). Create only one per project. Objective, serving config and customizations N/A; supported pages: all.
- On-sale: personalized promotions-based model that can recommend on-sale products. Default objective click-through rate; customization: objective conversion rate. Supported pages: detail, home (`home-page-view`), add-to-cart, shopping cart, purchase-complete and category (`category-page-view`).
- Recently Viewed: not actually a recommendation; returns the IDs of products the user or visitor recently interacted with, most recent first. Default serving config `recently_viewed_default`; supported pages: all.
- Page-Level Optimization: selects the contents for each panel and determines the panel order on a page. Requires existing recommendation serving configs with trained models; you specify the page type, restrictions on serving similar serving configs, the business objective (CTR or CVR), the number of panels and the serving configs to consider for each. The first prediction response is a sorted list of serving config IDs; then make a prediction call for each panel with the returned serving config ID. Supported pages: all.
- Similar Items: predicts products that share similar attributes with a context product (typically on product detail pages or as a fallback when a product is out of stock); requires only the product catalog, no user events; can neither be tuned nor personalized; can be used to enable category matching in the serving config. Default objective Relevance. Create only one per project.
- Optimization objectives: click-through rate (CTR) emphasizes engagement and is the default for Others You May Like and Recommended for You; revenue per session is available for Others You May Like, Recommended for You and Frequently Bought Together (for the first two it combines clicks, conversions and item prices; for Frequently Bought Together it favors items with a higher probability of being added to carts, expanding cart sizes); conversion rate (CVR) maximizes the likelihood that the user adds the recommended item to their cart.
- Context products for Frequently Bought Together: **Multiple context products (default)** uses one or multiple products as context (typically shopping cart pages); **Single context product** uses only one context product (typically add-to-cart and product detail pages). Passing more than one product in a `predict` request to a single-context model does not fail but is not recommended because it might not result in optimal recommendations.
- Tuning preference: tune automatically every three months, or only manually; the model automatically tunes one time after creation. For tuning cost details, see https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/pricing.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/predict (this page's source has no code block).
- After a model is trained, its optimization objective cannot be changed; train a new model. Different objectives other than the default are requested through your support representative.
- "When you enable this feature" conditions in the source: product descriptions should be explanatory and contain unique information separate from the title; the feature works best with at least 10 description words on average; the percentage of events containing unknown `item_id` values should be under 10 percent.
- Creating multiple Buy it Again or Similar Items models from the same user events does not produce different recommendations and can incur unnecessary costs.
- Distance line: Recommendations AI (`recommendationengine`) is a separate, older API; Agent Search (Discovery Engine) is covered by the `gcp-agent-search` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/models (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-models.md](./create-models.md)
- [predict.md](./predict.md)
- [search-vs-recommendations.md](./search-vs-recommendations.md)
