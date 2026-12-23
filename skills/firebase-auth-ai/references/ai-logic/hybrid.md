---
source: https://firebase.google.com/docs/ai-logic/hybrid
---

# Hybrid and on-device inference

Hybrid inference in Firebase AI Logic (Apple, Android, and Web apps) runs on an on-device model when available and falls back to a cloud-hosted model, or the reverse.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/ai-logic/hybrid/web/get-started

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend, InferenceMode } from "firebase/ai";

// TODO(developer) Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance
// Set the mode (for example, use the on-device model if it's available)
const model = getGenerativeModel(ai, { mode: InferenceMode.PREFER_ON_DEVICE });
```

## Notes

- Source: https://firebase.google.com/docs/ai-logic/hybrid (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/hybrid/web/get-started (retrieved 2026-12-23)
- Benefits of an on-device model: enhanced privacy, local context, inference at no cost, offline functionality.
- Benefits of a hybrid approach: a similar app experience regardless of device, and better availability regardless of internet connectivity, quota limitations, or device capabilities.
- The snippet only creates the model. Before the first request, the Web guide also requires Chrome setup and `initializeDeviceModel()`; see [Web get started](./hybrid-web-get-started.md) for those steps, requirements, and unsupported features.
- The snippet uses the Gemini Developer API. For the Agent Platform Gemini API, the SDK provides `AgentPlatformBackend` in place of `GoogleAIBackend`.
- Configuration options (prefer on-device, prefer in-cloud, or restrict to one source): [Web](https://firebase.google.com/docs/ai-logic/hybrid/web/configuration-options).

## Related

- [Web get started](./hybrid-web-get-started.md)
- [Structured output with hybrid inference](./hybrid-web-generate-structured-output.md)
- [Overview](./overview.md)
