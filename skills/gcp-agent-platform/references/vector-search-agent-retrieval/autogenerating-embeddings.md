---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/embeddings/autogenerating-embeddings
---

# Autogenerating Embeddings

Agent Retrieval (formerly Vector Search 2.0) can autogenerate embeddings for your Collections, so you can build new embeddings and deploy them instantly. You specify the embedding model in the `model_id` field of `vertex_embedding_config` when creating the Collection; it is used whenever a Data Object is created without a value for that embedding field.

## Signature / Usage

### Create a Collection with an embedding model

Requires ADC (gcp-auth.md in overview-setup-sdk).

Adapted (not in the official docs): `genre_embedding` has `"dimensions": 768` instead of `4`, the max output dimensions of `text-embedding-004` in the table below. The import, the client (as in [collections.md](./collections.md)) and the three values to replace are added, and `vectorsearch.` is written as `vectorsearch_v1.` (Notes).

```python
from google.cloud import vectorsearch_v1

vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
collection_id = "COLLECTION_ID"

request = vectorsearch_v1.CreateCollectionRequest(
   parent=f"projects/{PROJECT_ID}/locations/{LOCATION}",
   collection_id=collection_id,
   collection={
       "data_schema": {
           "type": "object",
           "properties": {
               "year": {"type": "number"},
               "genre": {"type": "string"},
               "director": {"type": "string"},
               "title": {"type": "string"},
           },
       },
       "vector_schema": {
           "plot_embedding": {"dense_vector": {"dimensions": 3} },
           "soundtrack_embedding": {"dense_vector": {"dimensions": 5} },
           "genre_embedding": {
               "dense_vector": {
                   "dimensions": 768,
                   "vertex_embedding_config": {
                       # If a data object is created without a supplied value for genre_embedding, it will be
                       # auto-generated based on this config.
                       "model_id": "text-embedding-004",
                       "text_template": ("Movie: {title} Genre: {genre} Year: {year}"),
                       "task_type": "RETRIEVAL_DOCUMENT",
                   },
               }
           },
           "sparse_embedding": {"sparse_vector": { } },
       },
   },
)
operation = vector_search_service_client.create_collection(request=request)
operation.result()
```

## Options / Props

### Supported embedding models

| Model | Description | Max output dimensions | Max sequence length (tokens) | Supported modalities and text languages | Additional limits |
|-------|-------------|-----------------------|------------------------------|------------------------------------------|-------------------|
| `gemini-embedding-001` | State-of-the-art performance across English, multilingual and code tasks. It unifies the previously specialized models like `text-embedding-005` and `text-multilingual-embedding-002` and achieves better performance in their respective domains. | 3072 | 2048 | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) | [Embedding limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#text-embedding-limits) |
| `gemini-embedding-2-preview` | This is a next-generation multimodal embedding model from Google. Built on on the latest Gemini model architecture, this "omni embedding model" maps text, image, video, and PDF data into a single, unified embedding space. | 3072 | 8192 | Interleaved text, image, video, and PDF | [API limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#api-limits) |
| `gemini-embedding-2` | This is a next-generation multimodal embedding model from Google. Built on on the latest Gemini model architecture, this "omni embedding model" maps text, image, video, and PDF data into a single, unified embedding space. | 3072 | 8192 | Interleaved text, image, video, and PDF | [API limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#api-limits) |
| `text-embedding-004` | Specialized in English and code tasks. | 768 | 2048 | English | [API limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings#api_limits) |
| `text-embedding-005` | Specialized in English and code tasks. | 768 | 2048 | English | [API limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings#api_limits) |
| `text-multilingual-embedding-002` | Specialized in multilingual tasks. | 768 | 2048 | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) | [API limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings#api_limits) |

### Quotas that constrain autogenerated embeddings

| Quota |
|-------|
| Embed content input tokens per minute per region per base_model. |
| Online prediction requests per base model per minute per region per base_model. |

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/embeddings/autogenerating-embeddings (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Support for embedding models is subject to Gemini Enterprise versioning and lifecycle guidelines; Model versions and lifecycle (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21) lists these retirement dates: `text-embedding-004`, `text-embedding-005` and `text-multilingual-embedding-002` April 1, 2027, `gemini-embedding-001` no sooner than May 20, 2028, and none for `gemini-embedding-2`.
- Support for multimodal embedding (`multimodalembedding@001`) is "coming soon". The source describes the model families as Gemini (text, English-only and multilingual) and Text (English-only, multilingual and source code); the table above is the supported list.
- Autogenerated embeddings rely on customer quotas for the underlying embedding models. Make sure you have enough quota before creating Data Objects or running an import job; request larger quotas with the Console quota page (https://docs.cloud.google.com/docs/quotas/view-manage#viewing_your_quota_console).
- During Preview, when you use auto-embeddings, you are charged for calls to the Gemini Enterprise Agent Platform embedding service (stated on the Collections page).
- Adapted from the official docs: the source's snippet does not define `vector_search_service_client`, `vectorsearch`, `PROJECT_ID`, `LOCATION` and `collection_id` and does not say which module `vectorsearch` refers to; the example uses the Collections page's `vectorsearch_v1` import and client. In the example, `model_id` is `text-embedding-004`, `text_template` is `"Movie: {title} Genre: {genre} Year: {year}"` and `task_type` is `RETRIEVAL_DOCUMENT`; the model is used whenever a Data Object is created without `genre_embedding` data. The `vertex_embedding_config` field can later be removed from `vector_schema` elements with an update.
- Vertex AI Embeddings are now called Gemini Enterprise Agent Platform embeddings; model IDs are copied as written by the source.
- Corrected from the official docs: the example declared `genre_embedding` with `"dimensions": 4` but generates it with `text-embedding-004`, whose max output dimensions are 768 in the table above, and `VertexEmbeddingConfig` (Discovery `vectorsearch` v1 / v1beta) has no output-dimension field; the example uses `768`. With another model, check its output dimensions and set `dimensions` to match.

## Related

- [collections.md](./collections.md)
- [vector-search-2-overview.md](./vector-search-2-overview.md)
