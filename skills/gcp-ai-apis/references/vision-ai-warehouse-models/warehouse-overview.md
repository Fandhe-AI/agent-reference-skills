---
source: https://docs.cloud.google.com/vision-ai/docs/warehouse-overview
---

# Vision Warehouse overview

Vision Warehouse is an API that enables developers to integrate storage and AI-based search of unstructured media content (streaming video, images, and batch videos) into existing tools and applications. It is a major component of Gemini Enterprise Agent Platform Vision (formerly Vertex AI Vision) and serves as the storage repository and search layer for multiple data types and use cases.

## Signature / Usage

### Create a corpus (the top-level storage resource)

```json
{
  "display_name": "DISPLAY_NAME",
  "description": "WAREHOUSE_DESCRIPTION",
  "type": "IMAGE",
  "search_capability_setting": {
    "search_capabilities": {
      "type": "EMBEDDING_SEARCH"
    }
  }
}
```

## Options / Props

### Media verticals

| Vertical | Import | Search |
|----------|--------|--------|
| Streaming video | Live video streams and live video analytics data, using the Agent Platform Vision platform application or Vision Warehouse API | Vision Warehouse API or Google Cloud console |
| Image | Image and metadata using Vision Warehouse API; images are analyzed using Vision Warehouse API | Vision Warehouse API or Google Cloud console |
| Batch video | Batch video and metadata using the Vision Warehouse API; batch video is analyzed using Vision Warehouse API | Vision Warehouse API or Google Cloud console |

### Storage API resources

| Resource | Description |
|----------|-------------|
| Corpus | A container that holds media assets of a particular type. You can create multiple corpora to organize different types of media assets. |
| Asset | A media object stored within a corpus. Assets can be images, batch videos, or video streams. A corpus typically contains many assets of the same type. You can specify annotations associated with assets. Assets can also be grouped into collections for management. |
| Collection | A resource within a corpus that serves as a container of references to assets. |
| Annotation | User-supplied metadata or data derived from Agent Platform Vision that is associated with an asset. An asset can have multiple annotations. Example: a text annotation named "video-title" for batch video assets, or object recognition labels in different video time frames. |
| Data schema | Defines how an annotation is interpreted within a corpus. A data schema defines one annotation type and its search strategy. Each annotation must be associated with a data schema. |

### Search API resources

| Resource | Availability | Description |
|----------|--------------|-------------|
| Index | Image and batch video verticals | A corpus-level resource that is a managed representation of analyzed assets and annotations: a dataset of embedding vectors and semantic restrictions. Indexes can be deployed into index endpoints for search. |
| Index endpoint | Image and batch video verticals | A managed environment that serves Vision Warehouse indexes; a single point of access for sending search requests. |
| Search Configuration | Facet property: streaming video. Search criteria property: streaming video and batch video | Stores properties that affect search behaviors and results. Facet property creates a configuration to enable facet-based histogram search results. Search criteria property maps a custom search criteria to one or more data schema keys. |
| Search Hypernym | — | A search config type that customizes recognition of hypernyms of words. For example, "animal" as a hypernym of "cat" and "dog". |

### Supported languages

| Vertical | Languages for semantic search |
|----------|-------------------------------|
| Batch Video Warehouse and Image Warehouse | English, Spanish, Portuguese, French, Japanese, Chinese |
| Streaming Warehouse | No language restrictions |

## Notes

- `Index` and `IndexEndpoint` are not available in Streaming Warehouse. Users must use the `projects.locations.corpora.searchAssets` method (https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.corpora/searchAssets) to search in Streaming Warehouse.
- Quotas and limits: https://docs.cloud.google.com/vision-ai/quotas#warehouse-quotas and https://docs.cloud.google.com/vision-ai/quotas#warehouse-limits. Pricing: https://docs.cloud.google.com/vision-ai/pricing.
- The source also links the per-vertical guides: https://docs.cloud.google.com/vision-ai/docs/image-warehouse-overview and https://docs.cloud.google.com/vision-ai/docs/batch-video-warehouse-overview.
- Snippet taken from https://docs.cloud.google.com/vision-ai/docs/image-warehouse-creation
- Source: https://docs.cloud.google.com/vision-ai/docs/warehouse-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [image-warehouse-creation.md](./image-warehouse-creation.md)
- [image-warehouse-search.md](./image-warehouse-search.md)
- [create-manage-streaming-warehouse.md](./create-manage-streaming-warehouse.md)
- [warehouse-searchconfig-and-hypernyms.md](./warehouse-searchconfig-and-hypernyms.md)
