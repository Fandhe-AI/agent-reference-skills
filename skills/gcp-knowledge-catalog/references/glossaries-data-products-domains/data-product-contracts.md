---
source: https://docs.cloud.google.com/knowledge-catalog/docs/create-data-products
---

# Data product contracts

A contract is an agreement between a data product owner and consumers that sets terms such as the refresh schedule and quality standards. It is stored as the `data-contract` system aspect on the data product's catalog entry: overall and per-dimension data quality thresholds, refresh cadence and custom metadata (release note of December 18, 2026). Knowledge Catalog evaluates compliance by comparing the scores in a `data-quality-scorecard` aspect on the product's entry with the contract thresholds; that aspect is published by a [data quality rollup scan](../data-quality-profiling/data-product-quality-rollup.md) or attached directly.

## Signature / Usage

Attach a `data-contract` aspect with `entries.patch`:

```bash
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d \
'{
  "aspects": {
    "dataplex-types.global.data-contract": {
      "aspectType": "projects/dataplex-types/locations/global/aspectTypes/data-contract",
      "data": {
        "version": "CONTRACT_VERSION",
        "description": "CONTRACT_DESCRIPTION",
        "dataQuality": {
          "overallScoreThreshold": SCORE_THRESHOLD,
          "dimensions": [
            {
              "name": "DIMENSION",
              "threshold": DIMENSION_VALUE
            }
          ]
        },
        "refreshCadence": {
          "frequency": "REFRESH_FREQUENCY"
        },
        "customMetadata": {
          "owner_team": "data-platform-team",
          "data_tier": "tier-1"
        }
      }
    }
  }
}' \
"https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/entryGroups/@dataplex/entries/projects/DATA_PRODUCT_PROJECT_NUMBER/locations/LOCATION/dataProducts/DATA_PRODUCT_ID?updateMask=aspects"
```

`SCORE_THRESHOLD` and `DIMENSION_VALUE` are from `0` to `100`. `DIMENSION` is one of `ACCURACY`, `COMPLETENESS`, `CONSISTENCY`, `FRESHNESS`, `UNIQUENESS`, `VALIDITY` or `VOLUME`. `REFRESH_FREQUENCY` is case-sensitive: `Daily`, `Weekly`, `Monthly`, `Quarterly`, `Half Yearly` or `Yearly`. `DATA_PRODUCT_PROJECT_NUMBER` is the numeric project number of the same project as `PROJECT_ID`.

In the console, add a contract in the **Add contract details (Optional)** pane while creating a product, or open the product's **Contract** tab (**Add contract**, or **Edit** to update).

## Options / Props

### `data-contract` fields

| Field | Content |
|---|---|
| `version` | Required version of the contract (for example `1.0.0`) |
| `description` | Human-readable description |
| `dataQuality` | `overallScoreThreshold` and `dimensions` (`name`, `threshold`) |
| `refreshCadence` | `frequency`; optional `refreshTime`, `thresholdInMinutes`, `cronSchedule` |
| `customMetadata` | Map of string to string |

### Roles and permissions

| Item | Value |
|---|---|
| Edit the `data-contract` system aspect type | Dataplex Catalog Editor (`roles/dataplex.catalogEditor`) |
| Permission | `dataplex.entryGroups.useDataContractAspect` |

## Notes

- Refresh cadence is part of the `data-contract` aspect. To move an existing product off the legacy `refresh-cadence` aspect, use **Move to data contract** on the **Contract** tab, or attach a `data-contract` aspect and remove the legacy one with `entries.patch` (`updateMask=aspects&aspectKeys=dataplex-types.global.refresh-cadence&deleteMissingAspects=true` with `"aspects": {}`).
- The source also shows a Terraform `google_dataplex_entry` form (import the existing entry first, because Terraform doesn't discover existing aspects).
- The data-contract aspect incurs standard metadata storage charges.
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/create-data-products (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/manage-data-products (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/system-aspect-types (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/data-products-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (December 18, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [data-products-overview.md](./data-products-overview.md)
- [data-product-quality-rollup.md](../data-quality-profiling/data-product-quality-rollup.md)
