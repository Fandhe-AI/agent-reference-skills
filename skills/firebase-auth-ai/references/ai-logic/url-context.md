---
source: https://firebase.google.com/docs/ai-logic/url-context
---

# URL context tool

The URL context tool lets the model access the content of URLs you put in the prompt, to extract data, compare sources, synthesize content, or analyze code and technical documentation. It can be used alone or combined with Grounding with Google Search.

## Signature / Usage

Provide `urlContext` as a tool and put the URLs directly into the prompt.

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
    // Enable the URL context tool.
    tools: [{ urlContext: {} }]
  }
);

// Specify one or more URLs for the tool to access.
const url1 = "FIRST_RECIPE_URL"
const url2 = "SECOND_RECIPE_URL"

// Provide the URLs in the prompt sent in the request.
const prompt = `Compare the ingredients and cooking times from the recipes at ${url1} and ${url2}`

// Get and handle the model's response.
const result = await model.generateContent(prompt);
console.log(result.response.text());
```

To combine it with Google Search, use the same initialization and enable both tools. With Search enabled you can write prompts with or without URLs: the model may search first and then read the results with URL context.

```javascript
// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(
  ai,
  {
    model: "GEMINI_MODEL_NAME",
    // Enable both the URL context tool and Google Search tool.
    tools: [{ urlContext: {} }, { googleSearch: {} }],
  }
);

// Specify one or more URLs for the tool to access.
const url = "YOUR_URL"

// Provide the URLs in the prompt sent in the request.
// If the model can't generate a response using its own knowledge or the content in the specified URL,
// then the model will use the grounding with Google Search tool.
const prompt = `Give me a three day event schedule based on ${url}. Also what do I need to pack according to the weather?`

// Get and handle the model's response.
const result = await model.generateContent(prompt);
console.log(result.response.text());

// Make sure to comply with the "Grounding with Google Search" usage requirements,
// which includes how you use and display the grounded result
```

**Important:** if you use Grounding with Google Search, you must comply with its usage requirements, which include how you display the result. See [Grounding with Google Search](./grounding-google-search.md).

## Options / Props

| Name | Description |
| --- | --- |
| `tools: [{ urlContext: {} }]` | Enables URL context |
| `candidates[].urlContextMetadata.urlMetadata[].retrievedUrl` | The retrieved URL |
| `candidates[].urlContextMetadata.urlMetadata[].urlRetrievalStatus` | `URL_RETRIEVAL_STATUS_UNSPECIFIED`, `_SUCCESS`, `_ERROR`, `_PAYWALL` or `_UNSAFE` (names share the `URL_RETRIEVAL_STATUS` prefix) |
| `usageMetadata.toolUsePromptTokenCount` / `toolUsePromptTokensDetails` | Tokens used by tools |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/url-context (retrieved 2026-12-23)
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and `gemini-3.1-flash-lite`). Older general-use Gemini 3.x Flash models support it but are no longer recommended because of upcoming shutdown dates and/or automatic routing to newer models.
- Supported languages: see [supported languages](https://firebase.google.com/docs/ai-logic/models#languages).
- The examples use the Gemini Developer API. For the Agent Platform Gemini API, initialize the service with `AgentPlatformBackend` instead of `GoogleAIBackend`.
- To manage latency and cost, set a [thinking level](./thinking.md).

### How retrieval works

1. The tool first tries to fetch a provided URL from an internal index cache.
2. If the URL is not in the index (for example, a very new page), it falls back to a live fetch.

When Grounding with Google Search is also enabled, URLs passed to URL context are always fetched live. The limitations section of the same page also says the tool does not fetch live versions of web pages, so information may be out of date; the official page contains both statements.

### Response metadata

If the model retrieved content from URLs, the response includes URL context metadata. The official example is in REST (snake_case) form, with parts omitted; in the Web SDK use the camelCase names in the table above.

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "... \n"
          }
        ],
        "role": "model"
      },
      ...
      "url_context_metadata":
      {
          "url_metadata":
          [
            {
              "retrieved_url": "https://www.example.com",
              "url_retrieval_status": "URL_RETRIEVAL_STATUS_SUCCESS"
            },
            {
              "retrieved_url": "https://www.example.org",
              "url_retrieval_status": "URL_RETRIEVAL_STATUS_SUCCESS"
            },
          ]
        }
    }
  ]
}
```

A content moderation check is run on each URL; a URL that fails it gets the status `URL_RETRIEVAL_STATUS_UNSAFE`.

### Best practices

- Provide direct URLs to the content. The model retrieves only the URLs you provide, not nested links.
- Check that the URLs do not require a login and are not behind a paywall.
- Use the complete URL including the protocol (`https://www.example.com`, not `example.com`).

### Limitations

- Cannot be used in a request that also uses [function calling](./function-calling.md).
- At most 20 URLs per request.
- At most 34 MB of retrieved content per URL.
- URLs must be publicly accessible. Not supported: paywalled content, content that requires sign-in, private networks, localhost addresses (`localhost`, `127.0.0.1`), and tunneling services (such as ngrok or pinggy).

### Content types

- Supported: text (`text/html`, `application/json`, `text/plain`, `text/xml`, `text/css`, `text/javascript`, `text/csv`, `text/rtf`), images (`image/png`, `image/jpeg`, `image/bmp`, `image/webp`), and PDF (`application/pdf`).
- Not supported: YouTube videos (see [Analyze video](./analyze-video.md)), video and audio files (see also [Analyze audio](./analyze-audio.md)), Google Workspace files such as Docs or Sheets, and content that is not publicly accessible.
- Cloud Storage URLs are also unsupported: the official page lists them for the Agent Platform Gemini API and adds that the Gemini Developer API does not support them however you access it.

### Pricing and tool tokens

- Content retrieved from URLs counts as input tokens. Tool use is reported in the response usage metadata.
- Rate limits and pricing depend on the model: see [Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing) or [Agent Platform pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing).
- Tool-use tokens are not yet displayed in the [AI monitoring](https://firebase.google.com/docs/ai-logic/monitoring) dashboards in the Firebase console.

## Related

- [Grounding with Google Search](./grounding-google-search.md)
- [Function calling](./function-calling.md)
