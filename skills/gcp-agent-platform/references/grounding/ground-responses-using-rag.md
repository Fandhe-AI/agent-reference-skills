---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag
---

# Ground responses using RAG Engine

Grounding connects model responses to verifiable sources; the recommended best practice is retrieval-augmented generation (RAG), where retrieval is usually done with a search engine over an index embedded with the semantic meaning of the source text. RAG Engine on Gemini Enterprise Agent Platform is selected as the grounding source in Agent Studio by choosing a corpus, or passed as a `retrieval` tool in a `generateContent` request.

## Signature / Usage

### Agent Studio (Google Cloud console)

1. Go to the **Agent Studio** page.
2. In the side panel, under **Model settings**, go to the **Grounding** section and turn on the **Your data** toggle.
3. In the configuration pane, select **RAG Engine** as the grounding source.
4. From the **Corpus** list, select your corpus name.
5. In the **Top-K Similarity** field, select **20**, which is the default.
6. Click **Save**.

### REST

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking: the body of a `generateContent` (or `streamGenerateContent`) call that retrieves from a RAG corpus through the `retrieval.vertex_rag_store` tool, with reranking. The complete command is in that guide.

Adapted (not in the official docs): `contents`, `parts`, `tools` and `rag_resources` are arrays, `disable_attribution` is removed, and `SIMILARITY_TOP_K` is `20`, the default in the console steps above (Notes).

```json
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "INPUT_PROMPT"
    }]
  }],
  "tools": [{
    "retrieval": {
      "vertex_rag_store": {
        "rag_resources": [{
          "rag_corpus": "RAG_CORPUS_RESOURCE"
        }],
        "rag_retrieval_config": {
          "top_k": 20,
          "ranking": {
            "rank_service": {
              "model_name": "RANKER_MODEL_NAME"
            }
          }
        }
      }
    }
  }]
}
```

## Notes

- Mix-and-match building: services and component APIs that implement the RAG lifecycle, such as the Agent Search on Gemini Enterprise Agent Platform Builder API, let you implement a RAG solution with the Grounding generation API (implement grounding, or link to a retrieval provider for the complete RAG lifecycle), the Document layout parser (Document AI and Gemini for document understanding, https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration), Gemini Enterprise Agent Platform Vector Search (a highly performant search service with a high-quality vector database), and the Check grounding API (compares RAG output with the retrieved facts; the source says it "helps to ensure that all statements are grounded before returning the response to the user", but the API only returns an assessment such as `supportScore` (Discovery `discoveryengine.v1`, `CheckGroundingResponse`), so your application decides whether to return the response).
- Replacements (from the retrieval and ranking page): `INPUT_PROMPT`; `RAG_CORPUS_RESOURCE` (format `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`); `top_k` (`SIMILARITY_TOP_K` in the source; optional, the number of top contexts to retrieve); `RANKER_MODEL_NAME` (the reranking model, for example `semantic-ranker-default@latest`).
- Location: the retrieval and ranking page defines the request's location as a region, and the RAG Engine supported regions table (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions) does not list `global`, so create the corpus in a listed region. The locations page lists among what the global endpoint doesn't support: "Retrieval-augmented generation (RAG) corpus (RAG requests are supported)" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24).
- Adapted from the official docs: the official example passes a single object for `contents`, `parts`, `tools` and `vertex_rag_store.rag_resources`; the Discovery document (`aiplatform.v1`) defines `GenerateContentRequest.contents`, `Content.parts`, `GenerateContentRequest.tools` and `VertexRagStore.ragResources` as arrays, so the example wraps each in an array.
- The snippet uses snake_case field names, as its source does.
- Corrected from the official docs: the source sends `disable_attribution: false`; Discovery says of `Retrieval.disableAttribution` "Optional. Deprecated. This option is no longer supported.", so it is removed.
- Search tools such as `googleSearch` can't be combined with non-search tools such as the RAG Engine `retrieval` tool in one `generateContent` request (see grounding-with-google-search.md).
- RAG Engine itself (corpora, import, retrieval) is documented at https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.
- Responsible AI and safety filters: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai
- The source page has no code block; the snippet is borrowed from the RAG Engine retrieval and ranking page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [grounding-with-vertex-ai-search.md](./grounding-with-vertex-ai-search.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
