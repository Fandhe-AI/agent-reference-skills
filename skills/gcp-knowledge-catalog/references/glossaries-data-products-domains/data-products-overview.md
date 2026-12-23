---
source: https://docs.cloud.google.com/knowledge-catalog/docs/data-products-overview
---

# About data products

Data products in Knowledge Catalog (formerly Dataplex Universal Catalog) package related catalog assets into one curated unit that solves a specific business problem. Producers add context (description, documentation, aspects) and a contract; consumers discover the product, evaluate it and request self-service access.

## Signature / Usage

Snippet borrowed from the consumer page (the overview itself shows no code). Searches for data products with `searchEntries`:

Adapted (not in the official docs): `query` and `pageSize` are sent as query parameters (`-G` with `--data-urlencode`) because `searchEntries` has no request body; `-X POST` keeps the method `POST` (as defined for `searchEntries`) and `Content-Length: 0` marks the empty body.

```bash
curl -X POST -G \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Length: 0" \
--data-urlencode 'query=ADDITIONAL_KEYWORDS (type=(DATA_PRODUCT))' \
--data-urlencode 'pageSize=10' \
"https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/global:searchEntries"
```

### Owner journey

- Create: configure the unique name, project, region and description; add assets; configure access groups mapped to Google Groups or service accounts; optionally assign a default IAM role to an access group (applied to all supported assets); assign IAM roles to access groups for specific assets; add a contract (the `data-contract` system aspect; see [data-product-contracts.md](./data-product-contracts.md)) for the refresh cadence, data quality thresholds and custom metadata.
- Manage: update basic details, assets, permissions, supplementary aspects and rich text documentation; grant consumers access to discover and request access.

### Consumer journey

- Discover with Knowledge Catalog Search (natural language search) or the **Shared with me** page (see [use-data-products.md](./use-data-products.md)) and review overview, assets, contract and aspects.
- Request access from the data product owner.
- Use the assets (for example, query a BigQuery table in BigQuery studio). For applications outside Google Cloud, expose the product through an external metadata gateway (the Knowledge Catalog remote MCP server).

## Options / Props

### Key concepts

| Concept | Description |
|---------|-------------|
| Data product | Curated, logical grouping of data assets packaged to be discoverable, trusted and accessible |
| Asset | Pointer to a physical data resource such as a BigQuery dataset, table or view; a product has one or more assets |
| Access group | Maps user-friendly roles (such as `Reader`, `Analyst`) to Google Groups or service accounts; owners can set a default IAM role for all supported assets |
| Data product owner / producer | Individual or team that creates and manages the product (quality, access, documentation) |
| Data product consumer | Individual, team or AI agent that consumes data products |
| Contract | Agreement between owner and consumers, modeled as the `data-contract` system aspect: version and description, data quality thresholds, refresh cadence, custom metadata |

### Supported assets

| Source | Asset types |
|--------|-------------|
| BigQuery | Datasets, tables, views, routines, models, external tables, graphs |
| Gemini Enterprise Agent Platform | Datasets, models; Agent Platform feature groups, feature online stores, feature views |
| Cloud Storage | Buckets |
| Iceberg REST Catalog | Catalogs, namespaces, tables |
| Looker (Google Cloud core) | User-defined dashboards and dashboard elements, Looks, Explores, LookML projects, LookML models, LookML views |
| Bigtable | Instances, tables, materialized views, logical views, authorized views |
| Spanner | Databases |
| Gemini Data Analytics | Data agents |
| Knowledge Catalog | Catalog entries in custom entry groups (such as custom entries or connector entries, including Databricks) |

### Limitations

| Area | Limitation |
|------|------------|
| Location | Data products and their underlying assets must reside in the same Google Cloud location |
| BigQuery models and graphs | Access is managed through IAM conditions on the parent dataset's IAM policy and is subject to the limitations of IAM conditions |
| Looker: service accounts | Not supported; Google Group mirroring in Looker (Google Cloud core) supports only human user identities |
| Looker: default access group roles | Not applied to Looker assets and marked `unsupported`; configure access group permissions on each asset |
| Looker: permission sync | Role names on a Looker asset are informational; producers must configure folder access levels and Looker roles for the mirrored group manually |
| Looker: LookML dashboards | LookML dashboards and dashboard elements are not supported as assets even if listed in the console; copy them as user-defined dashboards |
| Cloud Storage | Zonal buckets are not supported |
| Catalog entries | Only entries in custom entry groups. Catalog entries don't support entry-level allow policies, so IAM roles configured on such an asset are granted on the parent entry group, which gives access to **all entries** in that group |
| System limits | 1,000 data products per project per region; 50 data assets per data product (console adds or removes up to 10 at a time); 3 access groups per data product |
| Quotas | API request rate quotas also apply; see the quotas page section "Quotas for data products API requests" |

## Notes

- Adapted from the official docs: the page sends `{"query": ..., "pageSize": 10}` as a JSON body of `searchEntries`; the method has no request body and `query`, `pageSize`, `scope`, `semanticSearch` are query parameters (rest/dataplex/dataplex-2.md, `projects.locations.searchEntries`).
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/data-products-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Pricing: stored catalog entries and aspects (including `data-contract`) incur metadata storage charges, automated documentation and insights use data insights (data insights pricing), and underlying resources such as BigQuery or Cloud Storage are charged as usual.
- Catalog entries as assets (release note of December 10, 2026), the system limits, the pricing section and the `data-contract` description are on the HTML page; its `.md.txt` twin didn't show them on 2026-12-24.
- Data quality for the whole product can be rolled up with [data-product-quality-rollup.md](../data-quality-profiling/data-product-quality-rollup.md).
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (December 10, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/knowledge-catalog/docs/use-data-products
- The BigQuery tables, views and models inside a data product are covered by the gcp-bigquery skill; Knowledge Catalog catalogs and packages them.
- Example in the source: an "Ecommerce Business Data" product with BigQuery tables `order_details` and `user_traffic`, view `user_demographics`, `Reader` and `Writer` access groups, a weekly 8:00 AM PST refresh contract and documentation with sample queries.

## Related

- [use-data-products.md](./use-data-products.md)
- [data-product-contracts.md](./data-product-contracts.md)
- [data-domains-overview.md](./data-domains-overview.md)
- [about-governance-workflows.md](./about-governance-workflows.md)
