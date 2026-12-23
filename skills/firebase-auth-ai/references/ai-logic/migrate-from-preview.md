---
source: https://firebase.google.com/docs/ai-logic/migrate-from-preview
---

# Migrate from the Preview "Vertex AI in Firebase" SDKs

Migration from the Preview (or beta) "Vertex AI in Firebase" SDKs to the Firebase AI Logic client SDKs. The product was renamed and repackaged, and you can now choose either the Gemini Developer API or the Agent Platform Gemini API (formerly Vertex AI). If you use a GA version of a "Vertex AI in Firebase" SDK, follow [Migrate to the latest SDK](./migrate-to-latest-sdk.md) instead.

## Signature / Usage

Get the latest Firebase JS SDK:

```bash
npm i firebase@latest
```

or

```bash
yarn add firebase@latest
```

Update the imports to `firebase/ai` (it may be easier to migrate the rest of the code before deleting the old imports):

```javascript
// BEFORE
import { initializeApp } from "firebase/app";
import { getVertexAI, getGenerativeModel } from "firebase/vertexai-preview";

// AFTER
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel } from "firebase/ai";
```

Initialize the Gemini Developer API and create a `GenerativeModel` instance:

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
```

For the Agent Platform Gemini API, the configuration and `initializeApp` are the same; import `AgentPlatformBackend` and initialize as follows:

```javascript
import { getAI, getGenerativeModel, AgentPlatformBackend } from "firebase/ai";
```

```javascript
// Initialize the Agent Platform Gemini API backend service (formerly Vertex AI).
const ai = getAI(firebaseApp, { backend: new AgentPlatformBackend() });

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(ai, { model: "gemini-4-hydrogen" });
```

## Options / Props

| Step | Action |
| --- | --- |
| 1 | Choose the "Gemini API" provider for your app and use cases |
| 2 | Enable the required APIs |
| 3 | Update the library used in your app |
| 4 | Update the initialization in your app |
| 5 | Update your code for the features you use |

| Provider | Billing | Console setup (Step 2) |
| --- | --- | --- |
| Gemini Developer API | [Optional](./pricing.md) (available on the no-cost Spark plan) | Enables the required APIs; authorization uses a Google-managed service account (see Notes) |
| Agent Platform Gemini API | [Required](./pricing.md) (Blaze plan) | Enables the required APIs |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/migrate-from-preview (retrieved 2026-12-23)
- The client SDKs are available for Apple platforms, Android, Web, Flutter, and Unity.
- Corrected: the migration page still says that the console creates a Gemini API key. The official [FAQ](./faq-and-troubleshooting-2.md#how-to-migrate-a-gemini-api-key-to-an-auth-key) says that Firebase stopped creating these standard keys after late July 2026 and now provisions only a Google-managed service account. A project set up earlier can still contain the auto-created key.

### Step 1: choose a provider

- The old SDKs could only use the Agent Platform Gemini API.
- Compare [the two providers](./faq-and-troubleshooting-1.md), especially supported features, pricing, and rate limits. For example, the Gemini Developer API does not support providing files using Cloud Storage URLs, but offers a no-cost tier with reasonable quota.
- **Important:** to use the Developer API "free tier", you must [downgrade](https://console.firebase.google.com/project/_/overview?purchaseBillingPlan=free) your project to the Spark plan (unlink the Cloud Billing account). Before downgrading, make sure you do not depend on other services or quotas that require Blaze. A project that stays on Blaze is on a ["paid tier"](https://ai.google.dev/gemini-api/docs/pricing).

### Step 2: enable the APIs

1. Sign in to the [Firebase console](https://console.firebase.google.com/) and select your project.
2. Go to **AI Services** > [**AI Logic**](https://console.firebase.google.com/project/_/ailogic/?useAutoProject=true).
3. Click **Get started** to launch the guided workflow that sets up the required APIs and resources.
4. Select the provider. You can set up the other one later; both can be enabled at the same time.

- **Do not** add a Gemini API key into your app's codebase. With the Firebase AI Logic SDKs you do not need one ([FAQ](./faq-and-troubleshooting-2.md)).

### Step 4: model instances

Depending on the capability, you might not create a `GenerativeModel` instance. To [stream input and output with the Gemini Live API](./live-api.md), create a `LiveModel` instance (the official wording; the Web SDK creates it with `getLiveGenerativeModel`).

### Step 5: code changes

- If you use Cloud Storage URLs **and** switched to the Gemini Developer API, [include files as inline data](./input-file-requirements.md) in multimodal requests (or use YouTube URLs for videos).
- The changes introduced for the GA "Vertex AI in Firebase" SDKs also apply:
  - All platforms: if you implemented [function calling](./function-calling.md) before GA, update how you define your schema. If you generate structured output with `responseSchema` from before GA, update the schema as in the [structured output guide](./generate-structured-output.md).
  - All platforms: the default request timeout changed to 180 seconds.
  - Web: values were removed from the enumerations `HarmCategory`, `BlockThreshold`, `HarmProbability`, `HarmSeverity`, `BlockReason`, and `FinishReason`.
  - Web: `blockReason` in `PromptFeedback` became optional.
- Only if you start using the Gemini Developer API (instead of Agent Platform): remove usages of the unsupported `SafetySetting.method` and `InlineDataPart.videoMetadata`.

### 403 error: requests to `firebasevertexai.googleapis.com` are blocked

- `Requests to this API firebasevertexai.googleapis.com ... are blocked.` usually means the Firebase API key in your configuration does not have a required API in its allowlist.
- Make sure the key has all [required APIs in its "API restrictions" allowlist](https://firebase.google.com/docs/projects/api-keys#faq-required-apis-for-restricted-firebase-api-key). For Firebase AI Logic it needs at least the Firebase AI Logic API, which should have been added automatically when you enabled the APIs in the console.
- View your keys under [APIs & Services > Credentials](https://console.cloud.google.com/apis/credentials?project=_).
- Firebase-related APIs use API keys only to *identify* the project or app, not to authorize calls; authorization is handled by IAM, Firebase Security Rules, or App Check. See [Firebase API keys](https://firebase.google.com/docs/projects/api-keys).

## Related

- [Migrate to the latest SDK](./migrate-to-latest-sdk.md)
- [Get started](./get-started.md)
- [Pricing](./pricing.md)
