---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking-overview
---

# Retrieval and Ranking in Agent Search

How retrieval and ranking work together to deliver relevant search results in Agent Search apps. Retrieval finds relevant documents; ranking orders the retrieved documents. The two run sequentially because ranking every available document can be computationally expensive.

## Signature / Usage

### Request-time relevance filter (retrieval narrowing)

A search request can carry a relevance filter that narrows the retrieved list. Example of the `relevanceFilterSpec` field:

```json
{
  "relevanceFilterSpec": {
    "keywordSearchThreshold":  {
      "relevanceThreshold": "LOW"
    },
    "semanticSearchThreshold":  {
      "semanticRelevanceThreshold": 0.871
    }
  }
}
```

## Options / Props

### Retrieval signals

| Signal | Description |
|--------|-------------|
| Topicality | Includes keyword matching, knowledge graphs, and web signals. |
| Embeddings | Includes embeddings to find conceptually similar content. |
| Cross-attention | Allows a model to consider the relationship between a query and a document to assign a relevance score to the document. |
| Freshness | Involves ascertaining the age of the documents in the data store. |
| User events | Includes conversion signals used for personalization. |

### Ranking methods

| Method | Description |
|--------|-------------|
| Boost | Promotes and demotes certain results according to custom attributes or freshness. This impacts the first 1,000 retrieved documents and ranks the top 400. |
| Custom ranking | Controls, tunes, and overrides the default ranking logic with a formula-based ranking algorithm. The relevance score that custom ranking assigns takes precedence when serving the results. |
| Ordering | Applies ordering instructions, for example, by date. |
| Search tuning | Impacts how the model perceives the semantic relevance of your documents and changes the embedding relevance scores. |
| Event-based reranking | Updates the results at the time of serving using a user-events-based personalization model. |

## Notes

- Pipeline: first, the search model understands the query and rewrites it. Then, depending on the data sources available and the number of indexed documents in the data store, the model retrieves documents in the order of thousands and assigns a relevance score to the retrieved documents. The ranking model then orders the retrieved documents and serves the top 400 ranked results.
- In a search request you can also supply relevance filters and metadata filters (for website data and for structured or unstructured data) to narrow down the list of relevant documents.
- Boost: https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results; search tuning: https://docs.cloud.google.com/generative-ai-app-builder/docs/tune-search.
- Agent Search was formerly named Vertex AI Search.
- Snippet taken from https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-by-relevance
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking-overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-ranking.md](./custom-ranking.md)
- [filter-by-relevance.md](./filter-by-relevance.md)
- [configure-serving-controls.md](./configure-serving-controls.md)
- [ranking.md](./ranking.md)
