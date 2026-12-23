---
source: https://firebase.google.com/docs/ai-logic/grounding-google-maps
---

# Grounding with Google Maps

Connects a Gemini model to Google Maps geospatial data for location-aware answers with sources. **If a response contains `groundingMetadata`, it is a *Google Maps Grounded Result* and you must comply with the [service usage requirements](#service-usage-requirements), including how you display it.**

## Signature / Usage

Provide `googleMaps` in `tools`. The optional `toolConfig` passes the user's coordinates and language.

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

// (Optional) Define a toolConfig to configure the Grounding with Google Maps tool.
// You can optionally provide a location's coordinates and/or a language code
// for more relevant and personalized Google Maps results.
const toolConfig = {
  retrievalConfig: {
    // Example: Coordinates for New York City
    latLng: {
      latitude: 40.7128,
      longitude: -74.0060
    },
    // Example: Language code for English (US)
    languageCode: 'en-US'
  }
};

// Create a `GenerativeModel` instance with a model that supports your use case
const model = getGenerativeModel(
  ai,
  {
    model: "GEMINI_MODEL_NAME",
    // Provide Google Maps as a tool that the model can use to generate its response.
    tools: [ { googleMaps: {} } ],
    // Add the configuration for the Grounding with Google Maps tool
    // (if this optional config was defined above).
    toolConfig
  }
);

const result = await model.generateContent("restaurants near me?");

console.log(result.response.text());

// Make sure to comply with the "Grounding with Google Maps" usage requirements,
// which includes how you meet service usage requirements
```

With the Agent Platform Gemini API, import `AgentPlatformBackend` and use `getAI(firebaseApp, { backend: new AgentPlatformBackend() })`; you can optionally choose a [location](./locations.md).

### Read the sources

```javascript
// ...

// Get the model's text response
const text = result.response.text();

// Get the grounding metadata
const groundingMetadata = result.response.candidates?.[0]?.groundingMetadata;

// Get sources
const groundingChunks = groundingMetadata?.groundingChunks;
if (groundingChunks) {
  for (const chunk of groundingChunks) {
    const title = chunk.maps?.title;  // for example, "Heaven on 7th Marketplace"
    const uri = chunk.maps?.uri;  // for example, "https://maps.google.com/?cid=13100894621228039586"
    const placeId = chunk.maps?.placeId;  // for example, "places/ChIJ0-zA1vBZwokRon0fGj-6z7U"
    // TODO(developer): show sources in the UI
  }
}
```

### Example grounded response

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "CanteenM is an American restaurant with..."
          }
        ],
        "role": "model"
      },
      "groundingMetadata": {
        "groundingChunks": [
          {
            "maps": {
              "uri": "https://maps.google.com/?cid=13100894621228039586",
              "title": "Heaven on 7th Marketplace",
              "placeId": "places/ChIJ0-zA1vBZwokRon0fGj-6z7U"
            }
          }
        ],
        "groundingSupports": [
          {
            "segment": {
              "startIndex": 0,
              "endIndex": 79,
              "text": "CanteenM is an American restaurant with a 4.6-star rating and is open 24 hours."
            },
            "groundingChunkIndices": [0]
          }
        ]
      }
    }
  ]
}
```

### Attribution CSS

For the text `Google Maps` on a white or light background:

```css
@import url('https://fonts.googleapis.com/css2?family=Roboto&display=swap');

.GMP-attribution {
  font-family: Roboto, Sans-Serif;
  font-style: normal;
  font-weight: 400;
  font-size: 1rem;
  letter-spacing: normal;
  white-space: nowrap;
  color: #5e5e5e;
}
```

## Options / Props

### Tool and configuration

| Field | Description |
| --- | --- |
| `tools: [{ googleMaps: {} }]` | Enables the tool |
| `toolConfig.retrievalConfig.latLng` | `latitude` and `longitude` of the user |
| `toolConfig.retrievalConfig.languageCode` | Language code, for example `en-US` |

### `groundingMetadata`

| Field | Description |
| --- | --- |
| `groundingChunks` | Sources; each `maps` entry has `uri`, `placeId`, `title` |
| `groundingSupports` | Links a text `segment` (`startIndex`, `endIndex`) to `groundingChunkIndices`; use it for inline source links |

### Attribution text style

| Property | Style |
| --- | --- |
| Font family | Roboto (loading it is optional) |
| Fallback | A sans serif body font your product already uses, or "Sans-Serif" |
| Font style and weight | Normal, 400 |
| Color | White, black (#1F1F1F), or gray (#5E5E5E), with accessible (4.5:1) contrast |
| Size | 12sp minimum, 16sp maximum (see the [Material Design type scale](https://m3.material.io/styles/typography/type-scale-tokens#3f4488e7-3b74-45b0-a143-9d6afa4d62dc)) |
| Spacing | Normal |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/grounding-google-maps (retrieved 2026-12-23)
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and the older `gemini-3.1-flash-lite`). Older general-use 3.x Flash models work but are no longer recommended because of shutdown dates and/or automatic routing to newer models. Languages: see [models](./models.md).
- **Not yet supported**: Routing, Search Along Route, and Place Answer Sources (such as getting reviews). For web apps, the contextual widget features are no longer supported (as of Firebase JS SDK v13.0.0) because Google Maps shut them down.
- The model decides whether to use the tool. A response without `groundingMetadata` is not a Grounded Result.
- `GEMINI_MODEL_NAME` is a placeholder. To manage latency and cost, set a [thinking level](./thinking.md).

### Service usage requirements

Terms depend on the provider: [Gemini Developer API terms](https://ai.google.dev/gemini-api/terms#grounding-with-google-maps), or for the Agent Platform Gemini API the Service Specific Terms in the [Service Terms](https://cloud.google.com/terms/service-terms).

**Inform users of sources.** When presenting results, show the associated Google Maps sources:

- The sources must **immediately follow** the generated content they support.
- The sources must be **viewable within one user interaction** (you can collapse them).

**Build a link preview for each source** in `groundingChunks`:

- Attribute it to Google Maps following the text attribution guidelines.
- Display the source title from the response.
- Link to it with the response's `uri`.
- Optional extras: a [Google Maps favicon](https://www.google.com/images/branding/product/ico/web_maps_icon_32dp.ico) before the attribution text, or a photo from the source URL (`og:image`).

**Text attribution.** Do not modify the text `Google Maps`: keep its capitalization, do not wrap it onto multiple lines, do not localize it, and stop browsers from translating it with `translate="no"`. Style it as in the table above.

Data providers and license terms: [Google Maps and Google Earth legal notices](https://www.google.com/help/legalnotices_maps/).

**Caching.** A Grounded Result might include a place ID. The response data you can cache, store, and export is `placeId`; the caching restrictions of the Grounding with Google Maps terms do not apply to it.

**Prohibited activity and territories** (in addition to the restrictions in the terms):

- Do not use Grounding with Google Maps for high risk activities, including emergency response services.
- Do not distribute or market an app that offers it in a [Prohibited Territory](https://cloud.google.com/maps-platform/terms/maps-prohibited-territories). The list may change.

**AI monitoring.** With [AI monitoring](./monitoring.md) enabled, responses are stored in Cloud Logging, by default for 30 days. You are responsible for making sure that the retention period fits your use case and the compliance requirements of your provider; you may need to [adjust it](https://cloud.google.com/logging/docs/buckets).

### Tips

- Provide the tool only when the use case has a clear geographical context.
- Pass the user's location in `latLng` when known. It affects local queries ("near me"); specific or non-local queries are unlikely to be influenced. The location can also be written in the prompt.
- Tell users that Google Maps data is used to answer their queries.
- Prompts can ask about place properties such as address, opening hours, payment options, wheelchair access, Wi-Fi, curbside pickup, or vegetarian food; *place answers* are derived from user reviews.
- Grounded information might differ from actual road conditions.

### Pricing and rate limits

Pricing is based on queries. A request counts toward the Google Maps quota only when it returns at least one Grounded Result (at least one Google Maps source); several Maps queries from one request count as one toward the rate limit. Check [Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing) or [Agent Platform pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing).

## Related

- [Grounding with Google Search](./grounding-google-search.md)
- [Function calling](./function-calling.md)
- [Monitoring](./monitoring.md)
