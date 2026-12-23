---
source: https://firebase.google.com/docs/ai-logic/migrate-to-latest-sdk
---

# Migrate from "Vertex AI in Firebase" to Firebase AI Logic

Move from the GA "Vertex AI in Firebase" SDKs to the Firebase AI Logic client SDKs, which also let you use the Gemini Developer API (with a no-cost tier) instead of the Agent Platform Gemini API (formerly Vertex AI).

## Signature / Usage

### Step 1: Choose a provider

Review the [differences between the providers](./faq-and-troubleshooting-1.md#differences-between-the-gemini-developer-api-and-the-agent-platform-gemini-api), especially features, pricing, and rate limits. For example, the Gemini Developer API does not support files by Cloud Storage URL, but has a no-cost tier with reasonable quota. To keep using the Agent Platform Gemini API, skip Step 2.

**Important:** to use the free tier of the Gemini Developer API, downgrade the project to the no-cost Spark plan (unlink the Cloud Billing account). First make sure you don't depend on other services or quotas that require Blaze. A project that stays on Blaze uses a paid tier.

### Step 2: Set up the Gemini Developer API (only if switching)

1. In the console, go to **AI Services** > **AI Logic**.
2. On the **Settings** tab, select **Gemini Developer API** and enable it. The console enables the required APIs and provisions a Google-managed service account (P4SA) that authorizes the Gemini API (see Notes).
3. You do not need a Gemini API key. Do **not** add one to your app's codebase ([why](./faq-and-troubleshooting-2.md#do-not-add-a-gemini-api-key-to-a-mobile-or-web-codebase)).

Having both providers enabled at the same time is fine.

### Step 3: Update the library

```bash
npm i firebase@latest
```

or

```bash
yarn add firebase@latest
```

Change imports to `firebase/ai`. It may be easier to migrate the rest of the code before deleting the old imports.

```javascript
// BEFORE
import { initializeApp } from "firebase/app";
import { getVertexAI, getGenerativeModel } from "firebase/vertexai";

// AFTER
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel } from "firebase/ai";
```

### Step 4: Update initialization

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

### Step 5: Update code for the features you use

- If you used Cloud Storage URLs and switched to the Gemini Developer API, change multimodal requests to send files as inline data (or use YouTube URLs for videos). See [Generate text](./generate-text.md).
- Apply the changes below if you are switching to the Gemini Developer API.

## Options / Props

| Only when switching to the Gemini Developer API | Change |
| --- | --- |
| Safety settings | Remove usages of the unsupported `SafetySetting.method` |
| Inline data | Remove usages of the unsupported `InlineDataPart.videoMetadata` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/migrate-to-latest-sdk (retrieved 2026-12-23)
- Corrected: the migration page still says that the console generates a Gemini API key. The official [FAQ](./faq-and-troubleshooting-2.md#how-to-migrate-a-gemini-api-key-to-an-auth-key) says that Firebase stopped creating these standard keys after late July 2026 and now provisions only the service account. A project set up earlier can still contain the auto-created key.
- This guide covers GA "Vertex AI in Firebase" SDKs. For a Preview version ("beta" or "preview" in the version or package name), use the [preview migration guide](https://firebase.google.com/docs/ai-logic/migrate-from-preview).
- The services were renamed and repackaged as Firebase AI Logic. The old SDKs could only use the Agent Platform Gemini API.
- The Step 4 code is for the Gemini Developer API. To stay on the Agent Platform Gemini API, the SDK provides `AgentPlatformBackend` (optional `location`, default `global`) in place of `GoogleAIBackend`.

## Related

- [Get started](./get-started.md)
- [Safety settings](./safety-settings.md)
- [Input file requirements](./input-file-requirements.md)
