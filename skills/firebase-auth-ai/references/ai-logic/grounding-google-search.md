---
source: https://firebase.google.com/docs/ai-logic/grounding-google-search
---

# Grounding with Google Search

Grounding with Google Search connects a Gemini model to real-time, publicly available web content, so answers can be more accurate and up to date and can cite sources beyond the knowledge cutoff. **A grounded result carries required usage and display rules.**

## Signature / Usage

**Important:** if a response contains "Google Search suggestions" (`groundingMetadata.searchEntryPoint`), it is a "grounded result" and you are required to comply with the "Grounding with Google Search" usage requirements, which include how you display the result.

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(
ai,
{
model: "GEMINI_MODEL_NAME",
// Provide Google Search as a tool that the model can use to generate its response
tools: [{ googleSearch: {} }]
}
);

const result = await model.generateContent("Who won the euro 2024?");

console.log(result.response.text());

// Make sure to comply with the "Grounding with Google Search" usage requirements,
// which includes how you use and display the grounded result
```

Reading the suggestions and sources to display (general pattern; your implementation must meet the compliance requirements):

```javascript
// ...

// Get the model's text response
const text = result.response.text();

// Get the grounding metadata
const groundingMetadata = result.response.candidates?.[0]?.groundingMetadata;

// REQUIRED - display Google Search suggestions
// (renderedContent contains HTML and CSS for the search widget)
const renderedContent = groundingMetadata?.searchEntryPoint?.renderedContent;
if (renderedContent) {
  // TODO(developer): render this HTML and CSS in the UI
}

// REQUIRED - display sources
const groundingChunks = groundingMetadata?.groundingChunks;
if (groundingChunks) {
  for (const chunk of groundingChunks) {
    const title = chunk.web?.title;  // for example, "uefa.com"
    const uri = chunk.web?.uri;  // for example, "https://vertexaisearch.cloud.google.com..."
    // TODO(developer): show sources in the UI
  }
}
```

The guide leaves rendering as a TODO. The `SearchEntrypoint` documentation in the SDK recommends a shadow DOM to ensure proper rendering and prevent CSS conflicts. The snippet below goes where the TODO is, inside `if (renderedContent)`.

Snippet taken from the `SearchEntrypoint` JSDoc in the `@firebase/ai` 3.2.0 type definitions (`ai-public.d.ts`).

```javascript
const container = document.createElement('div');
document.body.appendChild(container);
container.attachShadow({ mode: 'open' }).innerHTML = renderedContent;
```

## Options / Props

| Field (`candidates[].groundingMetadata`) | Description |
| --- | --- |
| `webSearchQueries` | Search queries sent to Google Search; useful for debugging |
| `searchEntryPoint.renderedContent` | Compliant HTML and CSS for the required Search suggestions |
| `groundingChunks[].web` | Web sources (`uri`, `title`; `domain` only with the Agent Platform Gemini API, `undefined` with the Gemini Developer API) |
| `groundingSupports[]` | Connects response text to sources: `segment` (`startIndex`, `endIndex`, `text`) and `groundingChunkIndices` |
| `tools: [{ googleSearch: {} }]` (model parameter, not a metadata field) | Enables the tool; the configuration object is currently empty |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/grounding-google-search (retrieved 2026-12-23)
- Per the SDK types, `segment.startIndex` and `segment.endIndex` are offsets in UTF-8 bytes (start inclusive, end exclusive) within the part given by `segment.partIndex`.
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and `gemini-3.1-flash-lite`), `gemini-nano-banana-3`, `gemini-nano-banana-2.1`, `gemini-3.1-flash-image` (Nano Banana 2), `gemini-3-pro-image` (Nano Banana Pro). Older general-use Gemini 3.x Flash models support it but are no longer recommended because of upcoming shutdown dates and/or automatic routing to newer models.
- [Live API models](https://firebase.google.com/docs/ai-logic/models#audio-generating-models-live-api) also support it; the samples here are for general-use models.
- Supported languages: see [supported languages](https://firebase.google.com/docs/ai-logic/models#languages).
- Note for web publishers: pages that have disallowed Google-Extended are not used for grounding. It is managed [with a `robots.txt` file](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#google-extended).
- The examples use the Gemini Developer API. For the Agent Platform Gemini API, initialize the service with `AgentPlatformBackend` instead of `GoogleAIBackend`; its usage terms and pricing pages also differ (below).
- To manage latency and cost, set a [thinking level](./thinking.md).

### Required display and usage

- **Display Google Search suggestions** (required): use `searchEntryPoint.renderedContent`. Its HTML and CSS adapt to light or dark mode via `@media(prefers-color-scheme)`.
- **Display sources** (required): use `groundingSupports` and `groundingChunks` to link the model's statements to their sources, inline and in aggregate.
- Review the [display and behavior requirements for Search suggestions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search#requirements). They are in the Agent Platform documentation but also apply to the Gemini Developer API.
- Review and comply with the usage and display requirements of your provider: [Gemini Developer API terms](https://ai.google.dev/gemini-api/terms#grounding-with-google-search), or for the Agent Platform Gemini API the [Service Terms](https://cloud.google.com/terms/service-terms) section within the Service Specific Terms.

### How it works

1. Your app sends a prompt with the `googleSearch` tool enabled.
2. The model decides whether Google Search can improve the response.
3. If needed, it generates and runs one or more search queries.
4. It processes the results and formulates the response.
5. It returns a grounded result: the text plus `groundingMetadata`.

Providing the tool does not force the model to search. If it does not, there is no `groundingMetadata` and the response is not a grounded result.

### Example response

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "Spain won Euro 2024, defeating England 2-1 in the final. This victory marks Spain's record fourth European Championship title."
          }
        ],
        "role": "model"
      },
      "groundingMetadata": {
        "webSearchQueries": [
          "UEFA Euro 2024 winner",
          "who won euro 2024"
        ],
        "searchEntryPoint": {
          "renderedContent": "<!-- HTML and CSS for the search widget -->"
        },
        "groundingChunks": [
          {"web": {"uri": "https://vertexaisearch.cloud.google.com.....", "title": "aljazeera.com"}},
          {"web": {"uri": "https://vertexaisearch.cloud.google.com.....", "title": "uefa.com"}}
        ],
        "groundingSupports": [
          {
            "segment": {"startIndex": 0, "endIndex": 85, "text": "Spain won Euro 2024, defeatin..."},
            "groundingChunkIndices": [0]
          },
          {
            "segment": {"startIndex": 86, "endIndex": 210, "text": "This victory marks Spain's..."},
            "groundingChunkIndices": [0, 1]
          }
        ]
      }
    }
  ]
}
```

### AI monitoring and data retention

If [AI monitoring in the Firebase console](https://firebase.google.com/docs/ai-logic/monitoring#ai-monitoring-in-console) is enabled, responses are stored in Cloud Logging, by default for 30 days. You are responsible for making sure this or any custom retention period fits your use case and your provider's compliance requirements (terms above); you may need to [adjust the retention period in Cloud Logging](https://docs.cloud.google.com/logging/docs/buckets).

### Pricing and limits

Review pricing, model availability, and limits for Grounding with Google Search for your provider: [Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing) or [Agent Platform pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing).

## Related

- [URL context tool](./url-context.md)
- [Function calling](./function-calling.md)
