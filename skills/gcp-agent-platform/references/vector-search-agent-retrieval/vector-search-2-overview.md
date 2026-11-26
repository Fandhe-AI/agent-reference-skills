---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview
---

# Agent Retrieval (Vector Search 2.0) Overview

Agent Retrieval (formerly Vector Search 2.0) is a self-tuning, fully managed, AI-native search engine. Instead of managing indexes as the primary resource, you work with Collections of Data Objects. It is a replicated, scalable storage engine, so it can be a single data source for AI applications without auxiliary data storage.

## Signature / Usage

The overview page has no code of its own. The following block is taken from the Collections page and shows the main resource of this product being created:

```bash
gcloud vector-search collections create COLLECTION_ID \
  --data-schema=DATA_SCHEMA_FILE \
  --vector-schema=VECTOR_SCHEMA_FILE \
  --labels=fookey=barvalue \
  --location=LOCATION \
  --project=PROJECT_ID
```

## Options / Props

### Concepts

| Concept | Description |
|---------|-------------|
| Collection | A container for a set of related JSON objects. This is similar to a table in a relational database. You can create many Collections within a single database. |
| Data Object | An individual JSON object stored within a Collection. |
| Collection: schema | Defines the structure and constraints of the Data Objects within a Collection. Validation is strict: `additionalProperties` is always treated as `false`, so undeclared fields are rejected (Notes). |
| Collection Index | Enables efficient approximate nearest neighbor (ANN) search across Data Objects within a Collection. A Collection can have multiple Indexes, such as one for each vector field in your Data Objects. |

### Supported regions

| Region |
|--------|
| `asia-east1` |
| `asia-northeast1` |
| `asia-southeast1` |
| `europe-north1` |
| `europe-west2` |
| `europe-west4` |
| `us-central1` |
| `us-east4` |
| `us-west1` |

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections
- Agent Retrieval supports VPC Service Controls.
- Key benefits listed by the source: client libraries with minimal code and auto-tuned performance (no VMs or replicas to configure); storing, retrieving and filtering documents by vector similarity and payload data in one place; automatically populated embedding fields using built-in models, bring your own embeddings (BYOE) and quickly created indexes; adaptable pricing with two models, usage-based for smaller workloads and resource-based for tuned performance.
- Pricing estimate: "Agent Retrieval pricing includes the cost of virtual machines used to host deployed indexes, as well as expenses for building and updating indexes. Even a minimal setup (under $100 per month) can accommodate high throughput for moderate-sized use cases." Use the Agent Retrieval pricing calculator and describe the Collection, choose the search method (KNN or ANN), the deployment (only available for the ANN search method), monthly traffic and data ingestion. Pricing page: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?e=48754805#agent-retrieval
- The gcloud group keeps the old product name (`gcloud vector-search`). Vector Search 1.0 (index and index endpoint based) is a different product, described in `vector-search-overview.md`.
- Corrected from the official docs: the source's schema row says "It can be configured for both strict and relaxed schema validations." and does not say what relaxed changes; the Collections page says "the `additionalProperties` keyword is always treated as `false` regardless of how it is defined in your schema." ([collections.md](./collections.md)), so the row follows that page.
- The source also offers a Vector Search 2.0 Quickstart notebook (Colab, Colab Enterprise, Workbench, GitHub), which is omitted here.

## Related

- [collections.md](./collections.md)
- [query.md](./query.md)
- [autogenerating-embeddings.md](./autogenerating-embeddings.md)
- [migration-from-vs-1-0.md](./migration-from-vs-1-0.md)
- [vector-search-overview.md](./vector-search-overview.md)
