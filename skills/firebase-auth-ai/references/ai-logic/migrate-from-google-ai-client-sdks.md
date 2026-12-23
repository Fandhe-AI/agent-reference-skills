---
source: https://firebase.google.com/docs/ai-logic/migrate-from-google-ai-client-sdks
---

# Migrate from the Google AI client SDKs

Move from the deprecated Google AI client SDKs (for web, `@google/generative-ai`) to the Firebase AI Logic SDKs, which give access to the Gemini Developer API with App Check protection, and keep the Gemini API key on the server.

## Signature / Usage

1. **Set up Firebase**: in the console, open **AI Services** > **AI Logic** > **Get started** and select the **Gemini Developer API**. **Do not add the new Gemini API key to your app's codebase.**
2. **Add the SDK**.

```bash
npm install firebase
```

Adapted (not in the official docs): do not import `DebugProvider` from `firebase/app-check`.

```javascript
import { initializeApp } from "firebase/app";
import { initializeAppCheck } from "firebase/app-check";

// TODO(developer) Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);
```

3. **Update imports and initialization**, and remove the old API key and any files or mechanisms that stored it.

```javascript
// BEFORE
import { GoogleGenerativeAI } from "@google/generative-ai";

// Fetch your API_KEY and access your API
const API_KEY = "...";
const genAI = new GoogleGenerativeAI(API_KEY);

...

const model = genAI.getGenerativeModel({ model: "MODEL_NAME"});

// AFTER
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
```

## Options / Props

| Feature | Change required |
| --- | --- |
| Function calling | Update how you define schemas; see [Function calling](./function-calling.md) |
| Structured output with `responseSchema` | Update schema definitions; see [structured output](https://firebase.google.com/docs/ai-logic/generate-structured-output) |
| Request timeout | Default changed to 180 seconds |
| Code execution | The official page says the SDKs do not support it |
| Enumerations (Web) | Values removed from `HarmCategory`, `BlockThreshold`, `HarmProbability`, `HarmSeverity`, `BlockReason`, `FinishReason` |
| `PromptFeedback.blockReason` (Web) | Now optional |
| Search Grounding (Web) | The official page says to remove all usages as not yet supported |
| Errors (Web) | Remove `GoogleGenerativeAIError`; optionally use `AIError` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/migrate-from-google-ai-client-sdks (retrieved 2026-12-23)
- Adapted: `@firebase/app-check` 0.14.0 exports no `DebugProvider`. For local development, set `self.FIREBASE_APPCHECK_DEBUG_TOKEN` as described in [Web debug provider](../app-check/web-debug-provider.md).
- The "Search Grounding" and "code execution" statements are reproduced from the migration page; other AI Logic pages (for example the [Live API limits](./live-api-limits-and-specs.md) and the [error codes](./error-codes.md)) mention Grounding with Google Search, so check the current [models and tools documentation](https://firebase.google.com/docs/ai-logic/grounding-google-search) before removing it.
- Integrate [App Check](./app-check.md) as soon as you start developing seriously.
- If you use a "Vertex AI in Firebase" SDK instead, see [migrating from the GA version](https://firebase.google.com/docs/ai-logic/migrate-to-latest-sdk) or [from the preview version](https://firebase.google.com/docs/ai-logic/migrate-from-preview).

## Related

- [Protect AI Logic with App Check](./app-check.md)
- [Function calling](./function-calling.md)
