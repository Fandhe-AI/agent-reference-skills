---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/transformation-details
---

# Transformation details table

When you de-identify data in storage, you can configure the inspection job to write details about each transformation to a BigQuery table that you specify (the transformation details table). This page lists its contents and gives example queries.

## Signature / Usage

### Select all failed transformations

```sql
SELECT *
    FROM `PROJECT_ID.DATASET_ID.TABLE_ID`
    WHERE status_details.result_status_type != "SUCCESS";
```

Replace `PROJECT_ID` (project that contains the table), `DATASET_ID` (BigQuery dataset) and `TABLE_ID` (the transformation details table).

### Count the number of files that have transformation failures

```sql
SELECT COUNT(DISTINCT(container_name))
    FROM `PROJECT_ID.DATASET_ID.TABLE_ID`
    WHERE status_details.result_status_type != "SUCCESS";
```

### Select all transformations that used character masking

Adapted (not in the official docs): `info_type.name` is changed to `tr.info_type.name`, because the infoType is a child of the repeated `transformation` record that is unnested as `tr`.

```sql
SELECT resource_name, container_name, tr.info_type.name
    FROM `PROJECT_ID.DATASET_ID.TABLE_ID`,
    UNNEST(transformation) AS tr
    WHERE tr.type LIKE "CHARACTER_MASK";
```

### Transformation location: infoType transformation

```json
{
    "finding_id": "2022-05-23T23:51:29.775337Z831678185946560283",
    "record_transformation": null,
    "container_type": "TRANSFORM_BODY"
}
```

### Transformation location: record transformation

Adapted (not in the official docs): removed a stray closing brace at the end of the block so the JSON is valid.

```json
{
    "finding_id": null,
    "record_transformation": {
      "field_id": {
        "name": " \"Name\""
      },
      "container_timestamp": {
        "timestamp": null,
        "seconds": "1654796423",
        "nanos": "763000000"
      },
      "container_version": "1654796423733485"
    },
    "container_type": "TRANSFORM_TABLE"
}
```

## Notes

- Columns of the transformation details table: `resource_name` (the name of the inspection job that completed the transformation); `container_name` (the file that contains the data that was transformed); `transformation` (details about the transformation: `type`, `description`, `condition`, and `infoType` with `name` and `version`; a repeated record that, per `GooglePrivacyDlpV2TransformationDetails` in the DLP v2 Discovery document, has more than one element only if multiple transformations matched and which one to apply was ambiguous, and is not set for `METADATA_UNRETRIEVABLE`); `status_details` (the status of the transformation; if it was unsuccessful, what caused the failure: `result_status_type` and `details` with `code`, `message` and `details`); `transformed_bytes` (the number of bytes transformed; `0` if the transformation was unsuccessful or there was no content to transform); `transformation_location` (details about the location of the transformation).
- `transformation.type` is the transformation method applied to the finding; some of the possible values: `TRANSFORMATION_TYPE_UNSPECIFIED`, `RECORD_SUPPRESSION`, `REPLACE_VALUE`, `REPLACE_DICTIONARY`, `REDACT`, `CHARACTER_MASK`, `CRYPTO_REPLACE_FFX_FPE`, `FIXED_SIZE_BUCKETING`, `BUCKETING`, `REPLACE_WITH_INFO_TYPE`, `TIME_PART`, `CRYPTO_HASH`, `DATE_SHIFT`, `CRYPTO_DETERMINISTIC_CONFIG`, `REDACT_IMAGE`.
- `transformation.description` is the output of a `toString()` call on the `PrimitiveTransformation` protocol buffer message for all types of transformations except a `RecordSuppression`, for which it is empty. `transformation.condition` is a string representation of the `RecordCondition`, set only if a record condition was used to determine whether to apply the transformation, for example `(age_field <= 18)`, `(zip_field exists)`, or `(zip_field == 01234) && (age_field <= 18) && (city_field exists)`.
- `status_details.result_status_type` values: `STATE_TYPE_UNSPECIFIED` (couldn't determine the status of the transformation), `INVALID_TRANSFORM` (couldn't transform the finding), `METADATA_UNRETRIEVABLE` (a finding is in the custom metadata of a file and the metadata couldn't be retrieved while writing the transformed file), `SUCCESS` (the transformation was successful). The DLP v2 Discovery document (`GooglePrivacyDlpV2TransformationResultStatus.resultStatusType`) also has `BIGQUERY_MAX_ROW_SIZE_EXCEEDED` ("This is set when a transformation is successful but cannot be stored in BigQuery because the transformed row exceeds BigQuery's max row size."), which the source does not list.
- `transformation_location`: Sensitive Data Protection populates either `finding_id` or `record_transformation`, depending on the type of transformation; the two fields are mutually exclusive. `finding_id` is set for an infoType transformation and correlates to an entry in the findings output table, which is created only if the inspection job saves findings to BigQuery. `record_transformation` is set for a record transformation on tabular data and contains `field_id` (the table column that contains the finding), `container_timestamp` (modification timestamp of the file) and `container_version` (generation number of the file). `container_type` is one of `TRANSFORM_UNKNOWN_CONTAINER`, `TRANSFORM_BODY` (finding in the body of a file), `TRANSFORM_METADATA` (finding in the metadata of a file) and `TRANSFORM_TABLE` (finding in a table).
- Corrected from the official docs: the record-transformation JSON example in the source ends with `"container_type": "TRANSFORM_TABLE"`, then a line `  }`, then `}`, which leaves one closing brace too many; the `  }` line was removed so the JSON is valid.
- Corrected from the official docs: the source query is `SELECT resource_name, container_name, info_type.name` over `` `PROJECT_ID.DATASET_ID.TABLE_ID`, UNNEST(transformation) AS tr ``. The infoType is not a top-level column: the source's table contents list it under `transformation` (with `type`, `description` and `condition`), and in the DLP v2 Discovery document `infoType` is a property of `GooglePrivacyDlpV2TransformationDescription`, the item type of the `transformation` array of `GooglePrivacyDlpV2TransformationDetails`. After `UNNEST(transformation) AS tr` it is referenced as `tr.info_type.name`. The column name `info_type` is kept from the source query (the contents list writes `infoType`).
- Distance: BigQuery querying is covered by `gcp-bigquery`; Cloud Storage by `gcp-storage`.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/transformation-details (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-bucketing.md](./concepts-bucketing.md)
- [concepts-date-shifting.md](./concepts-date-shifting.md)
