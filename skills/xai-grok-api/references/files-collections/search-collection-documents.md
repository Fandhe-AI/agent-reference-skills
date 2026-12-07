---
source: https://docs.grok.com/developers/files/collections/api
---

# Search collection documents

Search documents in one or more collections with keyword, semantic, or hybrid retrieval.

## Signature / Usage

```bash
curl https://api.x.ai/v1/documents/search \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "query": "What were the key revenue drivers based on the SEC filings?",
    "source": {
      "collection_ids": ["collection_dbc087b1-6c99-493d-86c6-b401fee34a9d"]
    }
  }'
```

```python
# ... Create client
response = client.collections.search(
    query="What were the key revenue drivers based on the SEC filings?",
    collection_ids=["collection_dbc087b1-6c99-493d-86c6-b401fee34a9d"],
)
print(response)
```

### Setting hybrid mode

```bash
curl https://api.x.ai/v1/documents/search \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
      "query": "What were the key revenue drivers based on the SEC filings?",
      "source": {
          "collection_ids": [
              "collection_dbc087b1-6c99-493d-86c6-b401fee34a9d"
          ]
      },
      "retrieval_mode": {"type": "hybrid"}
}'
```

## Options / Props

| Mode | Description | Best for | Drawbacks |
|------|-------------|----------|-----------|
| Keyword | Searches for exact matches of specified words, phrases, or numbers | Precise terms (e.g., account numbers, dates, specific financial figures) | May miss contextually relevant content |
| Semantic | Understands meaning and context to find conceptually related content | Discovering general ideas, topics, or intent even when exact words differ | Less precise for specific terms |
| Hybrid | Combines keyword and semantic search for broader and more accurate results | Most real-world use cases | Slightly higher latency |

## Notes

- By default the system uses hybrid search, which generally delivers the best and most comprehensive results; it balances precision and recall and is the recommended default.
- Set `"retrieval_mode": {"type": "keyword"}` for keyword search and `"retrieval_mode": {"type": "semantic"}` for semantic search.
- Documents can also be searched through the Responses API with the `file_search` tool; see the Collections Search Tool guide at https://docs.grok.com/developers/tools/collections-search.
- Source: https://docs.grok.com/developers/files/collections/api (retrieved 2026-12-07)

## Related

- [metadata-filters.md](./metadata-filters.md)
- [collection-documents.md](./collection-documents.md)
- [collections-overview.md](./collections-overview.md)
