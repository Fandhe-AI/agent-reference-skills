---
source: https://firebase.google.com/docs/ai-logic
---

# Firebase AI Logic overview

Firebase AI Logic gives mobile and web apps access to Google's Gemini models through client SDKs, a proxy service, and integrations with other Firebase services. Use it when you need to call the Gemini API directly from the app rather than server-side.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/ai-logic/get-started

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
const model = getGenerativeModel(ai, { model: "gemini-4-hydrogen" });

// Wrap in an async function so you can use await
async function run() {
// Provide a prompt that contains text
const prompt = "Write a story about a magic backpack."
// To generate text output, call generateContent with the text input
const result = await model.generateContent(prompt);
const response = result.response;
const text = response.text();
console.log(text);
}
run();
```

## Options / Props

| Key capability | Description |
| --- | --- |
| Multimodal and natural language input | Prompts can include text, images, PDFs, video, and audio; some models also generate multimodal output |
| Features | [Chat](./chat.md), [image generation](./generate-images-gemini.md), [speech (TTS)](https://firebase.google.com/docs/ai-logic/generate-speech), [function calling](./function-calling.md), Grounding with [Google Search](./grounding-google-search.md) or [Google Maps](https://firebase.google.com/docs/ai-logic/grounding-google-maps), [bidirectional streaming with the Live API](./live-api.md) |
| Security and abuse prevention | [App Check](./app-check.md) against unauthorized clients; per-user [rate limits](./faq-and-troubleshooting-1.md#how-to-set-a-per-user-rate-limit) by default, fully configurable |
| Infrastructure | Files through [Cloud Storage for Firebase](https://firebase.google.com/docs/ai-logic/solutions/cloud-storage); run-time configuration with [Remote Config](./solutions-remote-config.md) or [server prompt templates](./server-prompt-templates-get-started.md) |

| Implementation path | What to do |
| --- | --- |
| Set up the project | Use the guided workflow on the console's **Firebase AI Logic** page (enable APIs, register the app, add the Firebase configuration) |
| Install and initialize | Install the platform SDK, initialize the service, create a model instance |
| Send prompts | Text-only or multimodal, for text and code, [structured output](./generate-structured-output.md), images, speech |
| Prepare for production | App Check, and Remote Config or server prompt templates to change settings such as the model name without releasing a new app version |

## Notes

- Source: https://firebase.google.com/docs/ai-logic (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/ref-docs (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/data-governance (retrieved 2026-12-23)
- Client SDKs: Swift (Apple platforms), Kotlin and Java (Android), JavaScript (web), Dart (Flutter), and Unity.
- Two "Gemini API" providers are supported: the Gemini Developer API (has a free tier) and the Agent Platform Gemini API (formerly Vertex AI). See the [differences](./faq-and-troubleshooting-1.md#differences-between-the-gemini-developer-api-and-the-agent-platform-gemini-api). If both are set up in the project, you switch by enabling the other API and changing a few lines of initialization code.
- The proxy service sits between the client and the provider. With App Check, it helps protect your provider and backend resources from unauthorized clients. This is particularly critical with the Gemini Developer API. Requests are authorized on the server side with a Google-managed service account, so your app's codebase holds no Gemini API key.
- Corrected: the official overview still says that the proxy keeps the Gemini API key on the server. The official [FAQ](./faq-and-troubleshooting-2.md#how-to-migrate-a-gemini-api-key-to-an-auth-key) says that since mid-2026 Firebase AI Logic no longer uses standard Gemini API keys and authorizes requests with the service account.
- The snippet uses the Gemini Developer API. For the Agent Platform Gemini API, the SDK provides `AgentPlatformBackend` in place of `GoogleAIBackend`.
- Several client SDKs also offer [hybrid and on-device inference](./hybrid.md).
- Firebase AI Logic and its SDKs were formerly called "Vertex AI in Firebase"; they were renamed in May 2025. See [migration](./migrate-to-latest-sdk.md).
- Reference docs: [JavaScript SDK](https://firebase.google.com/docs/reference/js/ai), [Gemini Developer API REST](https://ai.google.dev/api/generate-content), [Agent Platform REST](https://cloud.google.com/vertex-ai/docs/reference/rest#rest-resource:-v1beta1.projects.locations.endpoints).
- For models, see [supported models](https://firebase.google.com/docs/ai-logic/models), [quotas](https://firebase.google.com/docs/ai-logic/quotas), and [pricing](https://firebase.google.com/docs/ai-logic/pricing).

### Data governance

- Your use of Firebase AI Logic is governed by the [Google Cloud Platform Terms of Service](https://cloud.google.com/terms/). It is a Generative AI service, so the Generative AI Services terms in the [service specific terms](https://cloud.google.com/terms/service-terms) apply.
- You choose the provider and models; usage of those APIs is governed by their applicable terms of service.
- Gemini Developer API usage: see the [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms) and [Additional usage policies](https://ai.google.dev/gemini-api/docs/usage-policies).
- **Note:** if your project is not linked to a Cloud Billing account (no-cost Spark plan), review the [Unpaid Services terms](https://ai.google.dev/gemini-api/terms#unpaid-services).
- The provider-specific text retrieved covers the Gemini Developer API only; check the official page with the Agent Platform option selected for that provider.

## Related

- [Get started](./get-started.md)
- [Protect AI Logic with App Check](./app-check.md)
- [Generate text](./generate-text.md)
