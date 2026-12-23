---
source: https://firebase.google.com/docs/ai-logic/locations
---

# Locations for accessing models

The Gemini Developer API provides only global access to models. With the Agent Platform Gemini API (formerly Vertex AI), each request can optionally specify the location where the model is accessed, to meet compliance, latency, availability, and durability requirements.

## Signature / Usage

Specify the location when you initialize the Agent Platform Gemini API backend service. Replace `LOCATION` with a location code (for example, `global` or `us-central1`). The `AgentPlatformBackend` syntax is available starting with v12.17.0+ of the SDK.

```javascript
// ...

// Initialize FirebaseApp

// Initialize the Agent Platform Gemini API backend service (formerly branded Vertex AI).
// For the `AgentPlatformBackend` syntax, the default location is `global`, so
// specifying a location is usually optional since most models are supported in `global`.
const ai = getAI(firebaseApp, { backend: new AgentPlatformBackend('LOCATION') });

// ...
```

Legacy syntax, only for SDK versions before v13.0.0, where the `VertexAIBackend` syntax was removed:

```javascript
// ...

// Initialize FirebaseApp

// Initialize the Agent Platform Gemini API backend service (formerly branded Vertex AI).
// For the legacy `VertexAIBackend` syntax, the default location is `us-central1`, so
// specifying a location is usually required since most models are *not* supported in `us-central1`.
const ai = getAI(firebaseApp, { backend: new VertexAIBackend('LOCATION') });

// ...
```

## Options / Props

| Initialization syntax | Default location |
| --- | --- |
| "Agent Platform" (`AgentPlatformBackend`) | `global` |
| Legacy "Vertex AI" (`VertexAIBackend`) | `us-central1` |

| Model type (Agent Platform) | Where available |
| --- | --- |
| Gemini preview and experimental | `global` only |
| Gemini stable | `global`, usually the `us` and `eu` multi-regions, and many specific regions |
| Gemini Live API | **Not available** in `global` |

| Area | Available locations |
| --- | --- |
| Global | `global` |
| United States | `us` (multi-region), `us-east5` (Columbus), `us-south1` (Dallas), `us-central1` (Iowa), `us-west4` (Las Vegas), `us-east1` (Moncks Corner), `us-east4` (Northern Virginia), `us-west1` (Oregon) |
| Canada | `northamerica-northeast1` (Montréal) |
| South America | `southamerica-east1` (Sao Paulo) |
| Europe | `eu` (multi-region), `europe-west1` (Belgium), `europe-north1` (Finland), `europe-west3` (Frankfurt), `europe-west2` (London), `europe-southwest1` (Madrid), `europe-west8` (Milan), `europe-west4` (Netherlands), `europe-west9` (Paris), `europe-central2` (Warsaw), `europe-west6` (Zürich) |
| Asia Pacific | `asia-east1` (Changhua County, Taiwan), `asia-east2` (Hong Kong), `asia-south1` (Mumbai), `asia-northeast3` (Seoul), `asia-southeast1` (Singapore), `australia-southeast1` (Sydney), `asia-northeast1` (Tokyo) |
| Middle East | `me-central2` (Dammam), `me-central1` (Doha), `me-west1` (Tel Aviv) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/locations (retrieved 2026-12-23)
- Gemini Developer API: requests are handled by an available model anywhere in the global pool. If explicitly setting the model location matters (for example, data residency), consider the Agent Platform Gemini API.
- This page is about the location of the **model** in your requests, not whether you or your end users in a region can access the API. For the Developer API see [available regions](https://ai.google.dev/gemini-api/docs/available-regions) and [use restrictions](https://ai.google.dev/gemini-api/terms#use-restrictions).
- **Important:** if you used the legacy "Vertex AI" syntax, migrate to the "Agent Platform" syntax as soon as possible. See [required changes](./faq-and-troubleshooting-2.md).
- If a model is not available in the location you access, you get a 404 error saying the model `was not found or your project does not have access to it`. Depending on the model, setting a location may be required.
- Google Cloud only stores customer data in the region you specify for all generally-available features of Generative AI on Agent Platform.
- **Important:** policies or notifications in the [Google Cloud documentation about locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations) supersede the Firebase documentation.
- Some models or versions are not available in all locations; see [per-model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#google-models).
- There is no API for programmatically listing available locations.

### The `global` location

- Almost all Gemini models offer `global`; the request is handled by an available model anywhere in the global pool.
- Using it can help you avoid capacity limits and reduce "service overloaded" (503) errors. For some models (for example, a preview model) it is the only location.

### Best practices

- Capacity limits are per-model, per-region, per-minute.
- To avoid hitting them unexpectedly, consider `global` if the model is available there.
- Consider controlling the location with [Firebase Remote Config](./solutions-remote-config.md), so you can change it without releasing a new app version.
- If `global` does not fit your use case, consider distributing where you access the model, for example by the end user's location using Remote Config.

## Related

- [Supported models](./models.md)
- [Quotas](./quotas.md)
- [Remote Config solution](./solutions-remote-config.md)
