---
source: https://docs.cloud.google.com/knowledge-catalog/docs/roll-up-data-quality-for-data-products
---

# Data quality rollup scans for data products

A data quality rollup scan aggregates the data quality scores of a data product's active member assets, evaluates them against thresholds and can publish the `data-quality-scorecard` aspect to the data product's catalog entry (release note of December 18, 2026).

## Signature / Usage

Before creating one: enable the Dataplex API, run a data profile scan on the member tables, run a data quality scan on them with **Publish results to Knowledge Catalog** selected (required for the rollup), wait until both finish, and add the tables to a data product.

Create the scan (`dataScans.create`):

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "displayName": "DISPLAY_NAME",
      "description": "DESCRIPTION",
      "data": {
        "resource": "//dataplex.googleapis.com/projects/PROJECT_ID/locations/DATA_PRODUCT_LOCATION/dataProducts/DATA_PRODUCT_ID"
      },
      "executionSpec": {
        "trigger": {
          "onDemand": {}
        }
      },
      "dataQualityRollupSpec": {
        "overallScoreThreshold": 85.0,
        "dimensionThresholds": [
          {
            "name": "COMPLETENESS",
            "threshold": 90.0
          },
          {
            "name": "VALIDITY",
            "threshold": 95.0
          }
        ],
        "catalogPublishingEnabled": true
      }
    }' \
    "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataScans?dataScanId=DATASCAN_ID"
```

`PROJECT_ID` must match the data product's project. `LOCATION` must match `DATA_PRODUCT_LOCATION` or be a supported single region inside `us` or `eu` for a multi-region product.

Run it on demand (`dataScans.run`):

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataScans/DATASCAN_ID:run"
```

Get the latest specification and result, or one job:

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataScans/DATASCAN_ID?view=FULL"
```

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataScans/DATASCAN_ID/jobs/JOB_ID?view=FULL"
```

Example output:

```json
{
  "dataQualityRollupResult": {
    "passed": true,
    "score": 92.5,
    "dimensionResults": [
      {
        "dimension": {
          "name": "COMPLETENESS",
          "threshold": 90.0
        },
        "passed": true,
        "score": 94.0,
        "evaluatedAssetCount": 3
      },
      {
        "dimension": {
          "name": "VALIDITY",
          "threshold": 95.0
        },
        "passed": false,
        "score": 91.0,
        "evaluatedAssetCount": 2
      }
    ],
    "catalogPublishingStatus": {
      "state": "SUCCEEDED"
    }
  }
}
```

Update thresholds, or delete:

```bash
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "dataQualityRollupSpec": {
        "overallScoreThreshold": 90.0,
        "dimensionThresholds": [
          {
            "name": "COMPLETENESS",
            "threshold": 95.0
          }
        ],
        "catalogPublishingEnabled": true
      }
    }' \
    "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataScans/DATASCAN_ID?updateMask=data_quality_rollup_spec"
```

```bash
curl -X DELETE \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataScans/DATASCAN_ID"
```

In the console, open the data product's **Aspects** tab and click **Run quality scan**; results are on the **Contract** tab (compliance and aggregated scores) and the **Aspects** tab (scorecard).

## Options / Props

### `dataQualityRollupSpec` (all optional)

| Field | Meaning |
|---|---|
| `overallScoreThreshold` | Minimum passing overall score, `[0.0, 100.0]` |
| `dimensionThresholds` | Per-dimension `name` (unique; `ACCURACY`, `COMPLETENESS`, `CONSISTENCY`, `FRESHNESS`, `UNIQUENESS`, `VALIDITY`, `VOLUME`) and `threshold` |
| `catalogPublishingEnabled` | Publish the latest job result as a `data-quality-scorecard` aspect |

Omitting `executionSpec.trigger` means `onDemand`; a `schedule` (cron) or `oneTime` trigger also works. `dataScanId` is optional (generated with the prefix `data-scan-`).

### Result fields

| Field | Meaning |
|---|---|
| `passed` | `true` only if at least one member asset was evaluated and all thresholds passed |
| `score` | Average of evaluated member asset scores, rounded to two decimals |
| `dimensionResults` | Per dimension; `score` is omitted when `evaluatedAssetCount` is `0` |
| `catalogPublishingStatus.state` | `SUCCEEDED`, `FAILED` or `SKIPPED` (no member had evaluated scorecards) |

### Required roles

| Task | Role or permission |
|---|---|
| Publish results to Knowledge Catalog (either) | `roles/dataplex.catalogEditor` on the `@dataplex` entry group in the product's location, or `roles/dataplex.dataProductsEditor` on the scanned data product together with `dataplex.entryGroups.useDataQualityScorecardAspect` on the `@dataplex` entry group |
| `DataScan` tasks (on the project) | `roles/dataplex.dataScanAdmin` (full), `roles/dataplex.dataScanCreator` (create), `roles/dataplex.dataScanEditor` (write), `roles/dataplex.dataScanViewer` (metadata), `roles/dataplex.dataScanDataViewer` (rules and results) |

## Notes

- When you run a scan through REST, thresholds in `dataQualityRollupSpec` are merged with and override those of the `data-contract` aspect. Running it from the console instead updates the spec to match the aspect, overriding thresholds set on the scan.
- A scan with a `oneTime` trigger can't be updated, and the scan type and `data.resource` can't change after creation. Deletion is destructive; try it on a test scan.
- For pricing, the source points to the Knowledge Catalog pricing page (https://cloud.google.com/dataplex/pricing) and to tracking data quality scan DCU usage and costs with Cloud Billing export (see [monitoring.md](../security-monitoring-data-catalog/monitoring.md)).
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/roll-up-data-quality-for-data-products (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (December 18, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [auto-data-quality-overview.md](./auto-data-quality-overview.md)
- [data-product-contracts.md](../glossaries-data-products-domains/data-product-contracts.md)
