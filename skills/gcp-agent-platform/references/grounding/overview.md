---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview
---

# Grounding overview

Grounding connects model output to verifiable sources of information. Giving a model access to specific data sources tethers its output to that data and reduces invented content, which matters where accuracy and reliability are significant. Gemini models on Gemini Enterprise Agent Platform ("Agent Platform") can be grounded with Google Search, Google Maps, Agent Search, RAG Engine, Elasticsearch, your own search API, Web Grounding for Enterprise, or Parallel web search.

## Signature / Usage

Grounding is enabled by adding a tool to a `generateContent` request. Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search (Grounding with Google Search through the Google Gen AI SDK for Python). Set `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION` and `GOOGLE_GENAI_USE_ENTERPRISE=True` first, as that page does, so the client uses Agent Platform (not in the official docs for this page):

This snippet shows the request only. An app that displays the response to users must also show the Search Suggestions from `response.candidates[0].grounding_metadata.search_entry_point.rendered_content` and the links to sources, and follow the display requirements in [grounding-with-google-search.md](./grounding-with-google-search.md). The "Inline citations" section of that source page has a rendering example.

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    GoogleSearch,
    HttpOptions,
    Tool,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="When is the next total solar eclipse in the United States?",
    config=GenerateContentConfig(
        tools=[
            # Use Google Search Tool
            Tool(
                google_search=GoogleSearch(
                    # Optional: Domains to exclude from results
                    exclude_domains=["domain.com", "domain2.com"]
                )
            )
        ],
    ),
)

print(response.text)
```

## Options / Props

### Grounding types

| **Grounding type** | **Description** |
|---|---|
| [Grounding with Google Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search) | Connect your model to world knowledge and a wide possible range of topics using results from Google's search engine. |
| [Grounding with Google Maps](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps) | Use Google Maps data with your model to provide more accurate and context-aware responses to your prompts, including geospatial context. |
| [Grounding with Agent Search on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search) | Use retrieval-augmented generation (RAG) to connect your model to your website data or your sets of documents stored in Agent Search. |
| [Grounding with RAG Engine on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) | Ground using your data through RAG Engine on Gemini Enterprise Agent Platform, which is a configurable managed RAG service. |
| [Grounding with Elasticsearch](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-elasticsearch) | Use retrieval-augmented generation with your existing Elasticsearch indexes and Gemini. |
| [Grounding with your search API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-your-search-api) | Connect Gemini to your external data sources by grounding with any search API. |
| [Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise) | Use a web index suitable for highly-regulated industries to generate grounded responses with compliance controls. |
| [Grounding with Parallel web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel) | Connect Gemini to an LLM-optimized web index to use the most recent information from the web. |

## Notes

- Benefits stated in the source: reduces model hallucinations (content that isn't factual); anchors responses to your data sources; provides auditability through grounding support, which are links to sources.
- For language support see "Supported languages for prompts": https://docs.cloud.google.com/gemini/docs/codeassist/supported-languages#supported_languages_for_prompts
- The source page has no code block; the snippet is borrowed from the Google Search grounding page.
- The source links an "Intro to grounding" notebook and a video; they are not reproduced.
- Responsible AI best practices and safety filters: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [grounding-with-google-search.md](./grounding-with-google-search.md)
- [grounding-with-vertex-ai-search.md](./grounding-with-vertex-ai-search.md)
- [ground-responses-using-rag.md](./ground-responses-using-rag.md)
- [grounding-with-your-search-api.md](./grounding-with-your-search-api.md)
- [web-grounding-enterprise.md](./web-grounding-enterprise.md)
