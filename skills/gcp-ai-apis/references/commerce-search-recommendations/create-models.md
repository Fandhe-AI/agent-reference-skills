---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/create-models
---

# Create a recommendation model

How to create a new recommendation model with the console or the `models.Create` method, the limits that apply, and the minimum user event data each model type needs. You do not need to create models manually for search. To get predictions from an existing model of the right type at another place on your site, create a new serving config instead of a new model.

## Signature / Usage

### Create with the Models.create REST method

Send a `Model` in the request body to `models.create`. Replace the upper-case placeholders. In the Discovery document, `contextProductsType` "Can only be set for the `frequently-bought-together` type".

Adapted (not in the official docs): the source body had `"modelTypeConfig" {` (missing colon, and the Discovery document has no such field); the context setting is `modelFeaturesConfig.frequentlyBoughtTogetherConfig.contextProductsType`. The URL keeps `v2beta` as the source writes it.

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    --data '{
            "name": "FULL_MODEL_NAME",
            "displayName": "DISPLAY_NAME",
            "trainingState": "TRAINING_STATE",
            "type": "MODEL_TYPE",
            "optimizationObjective": "OPTIMIZATION_OBJECTIVE",
            "periodicTuningState": "TUNING_STATE",
            "filteringOption": "FILTERING_STATE",
            "modelFeaturesConfig": {
              "frequentlyBoughtTogetherConfig": {
                "contextProductsType": "CONTEXT_PRODUCTS_TYPE"
              }
            }
          }' \
  "https://retail.googleapis.com/v2beta/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/models"
```

### Steps for a first model of a type

1. Import your catalog and keep it up to date.
2. Start recording user events following the best practices.
3. Identify the recommendation type and optimization objective.
4. Determine the user event data requirement for that type and objective.
5. Import historical user events to meet the minimum, or wait until collection meets it.
6. Create the model and its serving configs; training and tuning start.
7. Confirm the model with prediction preview.
8. Create your A/B experiment.

## Options / Props

### Model type minimum data requirements

| Model type | Optimization objective | Supported user event types | Minimum data requirement | Data collection window |
|---|---|---|---|---|
| Recommended for You | Click-through rate | `detail-page-view` `home-page-view` | 7 days of `detail-page-view` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `detail-page-view` events OR 60 days of `detail-page-view` events in the last 90 days 100 unique catalog items for the `detail-page-view` event in the last 90 days 10,000 `detail-page-view` events in the last 90 days AND 7 days of `home-page-view` events in the last 90 days 10,000 `home-page-view` events in the last 90 days | 3 months |
| Recommended for You | Conversion rate | `add-to-cart` `detail-page-view` `home-page-view` | 7 days of ` add-to-cart` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `add-to-cart` events OR 60 days of ` add-to-cart` events in the last 90 days 100 unique catalog items for the `add-to-cart` event in the last 90 days 10,000 `add-to-cart` events in the last 90 days AND 7 days of `detail-page-view ` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `detail-page-view ` events OR 60 days of `detail-page-view ` events in the last 90 days 100 unique catalog items for the `detail-page-view ` event in the last 90 days 10,000 `detail-page-view ` events in the last 90 days AND 7 days of `home-page-view` events in the last 90 days 10,000 `home-page-view` events in the last 90 days | 3 months |
| Recommended for You | Revenue per session | `add-to-cart` `detail-page-view` `home-page-view` | 7 days of ` add-to-cart` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of ` add-to-cart` events OR 60 days of ` add-to-cart` events in the last 90 days 100 unique catalog items for the ` add-to-cart` event in the last 90 days 10,000 ` add-to-cart` events in the last 90 days AND 7 days of `home-page-view` events in the last 90 days 10,000 ` home-page-view ` events in the last 90 days | 3 months |
| Others You May Like | Click-through rate | `detail-page-view` | 7 days of `detail-page-view` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `detail-page-view` events OR 60 days of `detail-page-view`events in the last 90 days 100 unique catalog items for the `detail-page-view` event in the last 90 days 10,000 `detail-page-view` events in the last 90 days | 3 months |
| Others You May Like | Conversion rate | `add-to-cart` `detail-page-view` | 7 days of `add-to-cart` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `add-to-cart`events OR 60 days of `add-to-cart` events in the last 90 days 100 unique catalog items for the `add-to-cart` event in the last 90 days 10,000 `add-to-cart` events in the last 90 days AND 7 days of `detail-page-view` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `detail-page-view` events OR 60 days of `detail-page-view` events in the last 90 days 100 unique catalog items for the `detail-page-view` event in the last 90 days 10,000 `detail-page-view` events in the last 90 days | 3 months |
| Others You May Like | Revenue per session | `add-to-cart` `detail-page-view` | 7 days of `add-to-cart` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `add-to-cart`events OR 60 days of `add-to-cart` events in the last 90 days 100 unique catalog items for the `add-to-cart` event in the last 90 days 10,000 `add-to-cart` events in the last 90 days AND 7 days of `detail-page-view` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `detail-page-view` events OR 60 days of `detail-page-view` events in the last 90 days 100 unique catalog items for the `detail-page-view` event in the last 90 days 10,000 `detail-page-view` events in the last 90 days | 3 months |
| Frequently Bought Together | Revenue per session | `purchase-complete` | 10 occurrences per catalog item on average (with a 1 year window of `purchase-complete` events) OR 90 days of `purchase-complete` events in the last 1 year 100 unique catalog items for the `purchase-complete` event in the last 1 year 1,000 `purchase-complete` events in the last 1 year | 3 months We recommend uploading events at least daily to maintain good data quality. During historical event imports, make sure that data distribution skews toward the most recent timestamp. The number of events on the last timestamp day should be equal to or more than the average daily event count. |
| On-sale | Click-through rate | `detail-page-view` `home-page-view` | 7 days of `detail-page-view` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `detail-page-view` events OR 60 days of `detail-page-view` events in the last 90 days 100 unique catalog items for the `detail-page-view` event in the last 90 days 10,000 `detail-page-view` events in the last 90 days AND 7 days of `home-page-view` events in the last 90 days 10,000 `home-page-view` events in the last 90 days | 3 months |
| On-sale | Conversion rate | `add-to-cart` `detail-page-view` `home-page-view` | 7 days of `add-to-cart` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `add-to-cart` events OR 60 days of `add-to-cart` events in the last 90 days 100 unique catalog items for the `add-to-cart` event in the last 90 days 10,000 `add-to-cart` events in the last 90 days AND 7 days of `detail-page-view` events in the last 90 days AND 10 occurrences per catalog item on average (with a 90 days window) of `detail-page-view` events OR 60 days of `detail-page-view` events in the last 90 days 100 unique catalog items for the `detail-page-view` event in the last 90 days 10,000 `detail-page-view` events in the last 90 days AND 7 days of `home-page-view` events in the last 90 days 10,000 `home-page-view` events in the last 90 days | 3 months |
| Similar Items | N/A | None required. | 100 product SKUs must be in some branch | N/A |
| Page-Level Optimization | Any | `detail-page-view` `add-to-cart` `purchase-complete` `home-page-view` | Page-Level Optimization optimizes recommendation panels by choosing between several possible models. Refer to the data requirements for the models you select as options for Page-Level Optimization. | N/A |
| Buy it Again | N/A | `purchase-complete` | 10 occurrences per catalog item on average (with a 90 days window of `purchase-complete` events) OR 60 days of `purchase-complete` events in the last 90 days 100 unique catalog items for the `purchase-complete` event in the last 90 days 1,000 `purchase-complete` events in the last 90 days 100 product SKUs must be in some branch | N/A We recommend uploading events at least daily to maintain good data quality. During historical event imports, make sure that data distribution skews toward the most recent timestamp. The number of events on the last timestamp day should be equal to or more than the average daily event count. |

## Notes

- Corrected from the official docs: the source request body contained `"modelTypeConfig" {` followed by `"contextProductsType": "CONTEXT_PRODUCTS_TYPE"` (no colon, and none of the `v2`, `v2beta` and `v2alpha` Discovery documents has a `modelTypeConfig` field). In all three, `contextProductsType` occurs only in the `ModelFrequentlyBoughtTogetherFeaturesConfig` schema, reached from `Model` as `modelFeaturesConfig.frequentlyBoughtTogetherConfig`; the body uses that path. The other body fields (`name`, `displayName`, `trainingState`, `type`, `optimizationObjective`, `periodicTuningState`, `filteringOption`) are `Model` properties.
- Source inconsistency: the text says "Make a `Models.create` request to the v2 API" but the example URL uses `v2beta`; the URL is kept as written. Field and enum values are in the REST reference https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/reference/rest/v2/projects.locations.catalogs.models/create.
- A successful create starts training once enough user event data of the required type exists. You can create serving configs before training completes, but they serve only "dry run" predictions until initial training and tuning completes and the model becomes active.
- Page-Level Optimization prerequisites: existing recommendation serving configs with trained models; `detail-page-view` events plus events matching the deployment page type (for example `home-page-view`); `purchase` and `add-to-cart` events recommended; `add-to-cart` required for the conversion rate objective; keep querying the model after creation so impressions train it. Console fields also include a default serving config used if a Google server outage occurs.
- The data collection window represents the period for user events; importing more historical data has no effect on model quality. Use real user events and real catalog data; good quality models can't be built on synthetic data.
- Limits: up to 20 models per project, and up to 10 of them can be active (not paused) at any time; up to five model operations per minute (creation, deletion, pause and resume). In the console the model name must be 1024 characters or less and can contain only alphanumeric characters, underscores, hyphens and spaces. Initial model training and tuning takes 2-5 days to complete, but can take longer for large datasets.
- Page-Level Optimization (console) restricts the serving of similar serving configs across panels: **Unique model type** (no multiple serving configs with the same model type on different panels), **Unique model** (no multiple serving configs with the same model on different panels), **Unique serving config** (the same serving config is not shown on multiple panels) or **No restriction** (any serving configs on any number of panels).
- Frequently Bought Together (console) **Context products type**: **Multiple context products** (one or multiple items as context) or **Single context product** (one item as context). Discovery enum values: `CONTEXT_PRODUCTS_TYPE_UNSPECIFIED`, `SINGLE_CONTEXT_PRODUCT`, `MULTIPLE_CONTEXT_PRODUCTS`.
- Tuning frequency (console): **Every three months** or **Manual tune only**. For tuning and training cost details, see https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/pricing.
- Console option (Public Preview): **Auto generate tags** lets you filter recommendations results from the model and can increase training time; with **Do not generate tags** you cannot get filtered recommendations from the model.
- Try creating, pausing or deleting models in a disposable project first.
- The Console click-path steps are summarized only; the console flow is omitted from the code.
- Distance line: custom ML models on Agent Platform are covered by `gcp-agent-platform-ml`; Discovery Engine recommendations by `gcp-agent-search`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/create-models (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [models.md](./models.md)
- [predict.md](./predict.md)
