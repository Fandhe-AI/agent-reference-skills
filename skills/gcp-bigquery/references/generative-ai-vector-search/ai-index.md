---
source: https://docs.cloud.google.com/bigquery/docs/ai-index-overview
---

# AI indexes

AI indexes (Preview) let you run natural language searches across table columns with `AI.SEARCH` without generating embeddings or managing models. BigQuery handles column selection, index optimization, and maintenance. If you need a specific embedding model or custom vector index options, generate embeddings and create a vector index instead.

## Signature / Usage

Index automatically selected columns:

```sql
CREATE AI INDEX products_ai_index
ON mydataset.products(AUTO COLUMNS);
```

Index specific columns (put the most informative column first):

```sql
CREATE AI INDEX products_ai_index
ON mydataset.products(name, description);
```

Search every indexed column; only `base_table` (or `base_table_query`) and `query_value` are required:

```sql
SELECT
  base.id,
  base.name,
  base.description,
  distance
FROM
  AI.SEARCH(
    TABLE mydataset.products,
    'shoes that keep your feet dry in the rain',
    top_k => 5)
ORDER BY distance;
```

Delete the index and keep the table:

```sql
DROP AI INDEX IF EXISTS INDEX_NAME ON DATASET_NAME.TABLE_NAME;
```

## Options / Props

### Creation limits

| Item | Limit |
| --- | --- |
| Column types | Top-level, non-repeated `STRING` only (no `ARRAY<STRING>`, `STRUCT`, `JSON`, `ObjectRef`, nested fields, pseudocolumns) |
| Columns per index | Up to 50 |
| Table type | Standard BigQuery tables only (no views, materialized views, external tables, BigLake tables, Apache Iceberg tables, table snapshots) |
| Datasets | Not in datasets that have cross-region replicas |
| Base table rows at `CREATE AI INDEX` | At most 1,000,000 for on-demand projects; up to 100,000,000 with a `BACKGROUND` reservation assignment on the table's project |
| Indexes per table | One; a table with an AI index can't also have a vector index or an automatically generated embedding column |

### Background processing

By default the on-demand slots and the shared slot pool build, refresh, and optimize the index. For predictable performance, or for a table with more than 1,000,000 rows, create a reservation in the table's region and assign the project with `job_type` set to `BACKGROUND`.

### Cost categories

| Category | Billing |
| --- | --- |
| `CREATE AI INDEX` / `DROP AI INDEX` | No additional charge |
| Background index data processing (`gc_` jobs) | On-demand DML billing on the table's project, or the slot time of the `BACKGROUND` reservation |
| Embedding generation (index and `AI.SEARCH` query) | Published rate of the model that the index uses; Google might change the default model |
| Index training and optimization | No additional charge with the default shared slot pool while the indexed table data is below the organizational limit |
| Storage | Charged while the index exists (`total_logical_bytes` in `INFORMATION_SCHEMA.AI_INDEXES`) |
| Queries | Standard BigQuery compute pricing |

### Required roles

| Task | Roles on the project |
| --- | --- |
| Create or drop an AI index | `roles/bigquery.dataEditor`, `roles/bigquery.jobUser` |
| Query a table | `roles/bigquery.dataViewer`, `roles/bigquery.jobUser` |
| View AI index metadata | `roles/bigquery.metadataViewer`, `roles/bigquery.jobUser` |

Reranking (`rerank => TRUE`) also needs the Discovery Engine API enabled in the querying project and the `discoveryengine.rankingConfigs.rank` permission (included in `roles/discoveryengine.viewer`).

### Monitoring

| View | Content |
| --- | --- |
| `INFORMATION_SCHEMA.AI_INDEXES` | Index metadata, including `coverage_percentage`, `unindexed_row_count`, `total_logical_bytes` |
| `INFORMATION_SCHEMA.AI_INDEX_COLUMNS` | Columns covered by each index, including those picked by `AUTO COLUMNS` |
| `INFORMATION_SCHEMA.JOBS` | Background jobs; their `job_id` starts with `gc_` |

## Notes

- Preview: subject to the Pre-GA Offerings Terms.
- `AI.SEARCH` searches only rows that the index has already processed. Results are incomplete until indexing finishes; check `coverage_percentage`.
- `CREATE OR REPLACE AI INDEX` and `ALTER AI INDEX` aren't supported, and a source column of the index can't be dropped, renamed, or retyped. Drop the index and create it again.
- `AUTO COLUMNS` selects columns when the statement runs; columns added later aren't indexed. By default it includes all top-level `STRING` columns, including opaque ID columns, so list columns explicitly to exclude IDs or sensitive data.
- With an AI index on the table, these operations aren't supported until you drop it: `CREATE TABLE ... LIKE`, table copy (`bq cp`, `CREATE TABLE ... COPY`, cross-region copies, copying into an indexed table), `CREATE TABLE ... CLONE`, `CREATE SNAPSHOT TABLE`, `ALTER TABLE ... RENAME TO`, and restoring from a snapshot.
- Very long combined text is only partly used for search. Exact matching on identifiers and numeric or structured filtering aren't served by the search text; filter with `WHERE` in a pre-filter subquery.
- The DDL syntax is in the official [data definition language reference](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#create_ai_index); the local copy of that reference doesn't include the statement yet.
- Source: https://docs.cloud.google.com/bigquery/docs/ai-index-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/bigquery/docs/ai-index (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [vector-search-intro.md](./vector-search-intro.md)
- [ai-search.md](../bigqueryml-sql/ai-search.md)
