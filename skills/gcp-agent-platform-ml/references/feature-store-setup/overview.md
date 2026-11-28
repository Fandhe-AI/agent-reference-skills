---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview
---

# Feature Store Overview

Feature Store on Gemini Enterprise Agent Platform is a managed feature store that keeps feature data in a BigQuery table or view and serves the latest feature values online from that BigQuery data source. It acts as a metadata layer: no separate offline store is provisioned in Agent Platform, and the BigQuery tables or views together form the offline store.

## Signature / Usage

### Setup workflow

1. Prepare your data source in BigQuery.
2. Optional: Register your data sources by creating feature groups and features.
3. Set up online store and feature view resources to connect the feature data sources with online serving clusters.
4. Serve the latest feature values online from a feature view.

### Example: create an online store (Python)

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store


def create_bigtable_feature_online_store_sample(
    project: str,
    location: str,
    feature_online_store_id: str,
):
    aiplatform.init(project=project, location=location)
    fos = feature_store.FeatureOnlineStore.create_bigtable_store(
        feature_online_store_id
    )
    return fos
```

## Options / Props

### Resources

| Resource | REST type | Purpose |
|----------|-----------|---------|
| Feature group | `FeatureGroup` (v1) | Associated with one BigQuery source table or view; logical grouping of feature columns; holds entity ID column(s) and, for time series, a timestamp column |
| Feature | `Feature` (v1) | One column of the feature group's BigQuery source |
| Feature monitor | `FeatureMonitor` (v1beta1) | Monitoring schedule for a feature group and one or more of its features |
| Feature monitor job | `FeatureMonitorJob` (v1beta1) | Statistics and anomalies (for example feature drift) from one monitoring run |
| Online store | `FeatureOnlineStore` (v1) | An online serving cluster instance with the serving configuration (for example the number of nodes); does not specify the data source |
| Feature view | `FeatureView` (v1) | Logical collection of features in an online store; sources are feature groups / features from the Feature Registry, or a BigQuery table or view |

## Notes

- Online serving types: Bigtable online serving suits large data volumes (terabytes of data) and doesn't support embeddings; Optimized online serving (Deprecated) serves features at ultra-low latencies, supports embeddings management, and uses a public endpoint or a dedicated Private Service Connect endpoint.
- Location: all Feature Store resources must be in the same region or the same multi-regional location as the BigQuery data source. For example, a source in `us-central1` allows a `FeatureOnlineStore` only in `us-central1` or the `US` multi-region location.
- Caution (source): using source data from dual-region buckets isn't supported.
- Feature version: only the version `0` is supported for features.
- Data retention: the online store keeps the latest value per unique ID by data-source timestamp, with no data retention limit; the offline store is provisioned by BigQuery, so BigQuery retention limits or quotas might apply, including to historical feature values.
- Registering features is optional. Register them when: the data has multiple rows per entity ID (time series with a timestamp column; only the latest values are served), you want specific feature columns from a data source, you want to aggregate columns from multiple data sources into a feature view, or you want feature monitoring.
- Caution (source): if you choose not to register your features, every row must contain a unique value in the `ID` column.
- Offline serving for batch predictions or model training uses BigQuery directly: query feature data (including historical data at a point in time), then preprocess and export it with BigQuery.
- Embedding management (Optimized online serving only): store embeddings in BigQuery as regular `double` arrays, include the `embedding` column in the data source (optionally filtering and crowding columns), create an online store for Optimized online serving, and specify the `embedding` column when creating the feature view. Vector similarity searches then retrieve entities that are approximate nearest neighbors for a specified entity or embedding value. For embeddings the source recommends the purpose-built Vector Search, covered by `gcp-agent-platform`.
- Deprecated: "Gemini Enterprise Agent Platform Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." The source recommends migrating to Bigtable online serving "to improve latency and cost optimizations", and using Vector Search to store and serve embeddings (Vector Search is covered by `gcp-agent-platform`).
- Source inconsistency: the deprecations table (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28) gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- Names: the source also uses the older name Vertex AI Feature Store; the SDK module stays `vertexai`.
- The source also shows notebook tutorials (Colab / Colab Enterprise links) for Bigtable online serving, vector retrieval, feature view service agents, LLM grounding, RAG, and IAM policy; they are not copied here.
- Quotas and limits: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#feature_store. Pricing: see the Agent Platform Feature Store pricing page (prices not copied).
- Intro page (feature management terms, feature store services): the Agent Platform Feature Store keeps offline data in BigQuery, shares features through the feature registry, serves features at low latency with Bigtable online serving, and tracks feature metadata in Knowledge Catalog.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore

## Related

- [online-serving-types.md](./online-serving-types.md)
- [prepare-data-source.md](./prepare-data-source.md)
- [create-featuregroup.md](./create-featuregroup.md)
- [create-feature.md](./create-feature.md)
- [create-onlinestore.md](./create-onlinestore.md)
- [sync-data.md](./sync-data.md)
- [serve-historical-features.md](./serve-historical-features.md)
