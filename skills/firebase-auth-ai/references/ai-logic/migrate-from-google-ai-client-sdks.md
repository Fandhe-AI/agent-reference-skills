---
source: https://firebase.google.com/docs/ai-logic/migrate-from-google-ai-client-sdks
---

# Migrate from the Google AI client SDKs

Move from the deprecated Google AI client SDKs (for web, `@google/generative-ai`) to the Firebase AI Logic SDKs, which give access to the Gemini Developer API with App Check protection, and need no Gemini API key in your app.

## Signature / Usage

1. **Set up Firebase**: in the console, open **AI Services** > **AI Logic** > **Get started** and select the **Gemini Developer API**. You do not need a Gemini API key; **do not add one to your app's codebase** (see Notes).
2. **Add the SDK**.

```bash
npm install firebase
```

Adapted (not in the official docs): the `firebase/app-check` import is left out (see Notes).

```javascript
import { initializeApp } from "firebase/app";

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
| Structured output with `responseSchema` | Update schema definitions; see [structured output](./generate-structured-output.md) |
| Request timeout | Default changed to 180 seconds |
| Code execution | Supported: pass `tools: [{ codeExecution: {} }]` to `getGenerativeModel`; see [code execution](./code-execution.md) |
| Enumerations (Web) | Values removed from `HarmCategory`, `BlockThreshold`, `HarmProbability`, `HarmSeverity`, `BlockReason`, `FinishReason` |
| `PromptFeedback.blockReason` (Web) | Now optional |
| Search Grounding (Web) | Supported as Grounding with Google Search: pass `tools: [{ googleSearch: {} }]` and follow its display requirements; see [Grounding with Google Search](./grounding-google-search.md) |
| Errors (Web) | Remove `GoogleGenerativeAIError`; optionally use `AIError` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/migrate-from-google-ai-client-sdks (retrieved 2026-12-23)
- Adapted: the official snippet also imports `initializeAppCheck` and `DebugProvider` from `firebase/app-check` but uses neither, and `@firebase/app-check` 0.14.0 exports no `DebugProvider`. Set up App Check as described in [Protect AI Logic with App Check](./app-check.md). For local development, set `self.FIREBASE_APPCHECK_DEBUG_TOKEN` in a debug build as described in [Web debug provider](../app-check/web-debug-provider.md). Do not commit the debug token to a public repository, and do not ship the debug token or the debug build in production.
- Corrected: the migration page still describes a Gemini API key that is created in your project and kept on the server. The official [FAQ](./faq-and-troubleshooting-2.md#how-to-migrate-a-gemini-api-key-to-an-auth-key) says that Firebase stopped creating these standard keys after late July 2026 and authorizes requests with a Google-managed service account. A project set up earlier can still contain the auto-created key.
- Corrected: the migration page says that the SDKs do not support code execution and that Search Grounding is not yet supported on the web. Both statements are outdated: the official [code execution](https://firebase.google.com/docs/ai-logic/code-execution) and [Grounding with Google Search](https://firebase.google.com/docs/ai-logic/grounding-google-search) pages have web examples, and `@firebase/ai` 3.2.0 (`firebase` 13.5.1) exports `CodeExecutionTool` and `GoogleSearchTool` as members of `Tool`.
- Integrate [App Check](./app-check.md) as soon as you start developing seriously.
- If you use a "Vertex AI in Firebase" SDK instead, see [migrating from the GA version](./migrate-to-latest-sdk.md) or [from the preview version](https://firebase.google.com/docs/ai-logic/migrate-from-preview).

## Related

- [Protect AI Logic with App Check](./app-check.md)
- [Function calling](./function-calling.md)
