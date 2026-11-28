---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types
---

# Online Serving Types

Feature Store offers Bigtable online serving and Optimized online serving (Deprecated, with a public endpoint or a Private Service Connect endpoint). The type is chosen when you create the online store.

## Signature / Usage

### Bigtable online serving steps

1. Create an online store for Bigtable online serving.
2. Create a feature view instance.
3. Fetch feature values using Bigtable online serving.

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

### Optimized online serving steps (public endpoint or Private Service Connect)

1. Create an online store for Optimized online serving (public endpoint, or with a Private Service Connect endpoint).
2. Create a feature view instance.
3. Fetch feature values from the public endpoint or the Private Service Connect endpoint.

### Serve null feature values

To serve the latest feature values including null values, use all of: a feature group with the `dense` parameter set to `true`; Bigtable online serving for the online store; the `cron` parameter (scheduled data sync) when you create feature views.

## Notes

- Bigtable online serving: suitable for large data volumes (in the order of terabytes of data) with high data durability; supports both scheduled and continuous data sync for its feature views; doesn't support embeddings management (for embeddings the source points to Vector Search).
- Optimized online serving (Deprecated): serves feature values from a public endpoint (the default) or a dedicated Private Service Connect endpoint; all its online stores support embeddings management; supports scheduled data sync but not continuous data sync (use Bigtable online serving for near-real-time continuous sync).
- You can't change the online serving type after you choose Bigtable or Optimized when creating the online store; the serving endpoint configuration of an Optimized store can be changed.
- Any other configuration than the null-value setup above serves only the latest non-null values: if the latest value of a feature is null, the most recent non-null historical value is served; if none exists, null is served.
- Deprecated: "Gemini Enterprise Agent Platform Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." The source recommends migrating to Bigtable online serving for latency and cost, and to Vector Search for embeddings (generative-AI side is in `gcp-agent-platform`).
- Source inconsistency: the deprecations table (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28) gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- The source says "create a feature view" under What's next but links to the update-feature page; see the feature view documentation for the intended page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore

## Related

- [create-onlinestore.md](./create-onlinestore.md)
- [create-featuregroup.md](./create-featuregroup.md)
- [overview.md](./overview.md)
- [sync-data.md](./sync-data.md)
