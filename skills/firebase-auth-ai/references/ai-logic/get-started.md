---
source: https://firebase.google.com/docs/ai-logic/get-started
---

# Get started with Firebase AI Logic (Web)

Call the Gemini API directly from a web app with the Firebase AI Logic client SDK: set up the project, add the SDK, protect it with App Check, create a model instance, and send a request.

## Signature / Usage

Prerequisites: familiarity with JavaScript (the guide is framework-independent), a modern web browser, and optionally Node.js.

### Step 1: Set up a Firebase project and enable APIs

1. Sign in to the [Firebase console](https://console.firebase.google.com/) and select your project. If you don't have one, create a new Firebase project (this also creates the underlying Google Cloud project), or use **Add Firebase to Google Cloud project** for an existing Google Cloud project. Google Analytics is not needed for the Firebase AI Logic SDKs.
2. Go to **AI Services** > **AI Logic**.
3. Click **Get started** to launch the guided workflow that sets up the [required APIs](./faq-and-troubleshooting-1.md#required-apis-and-how-to-enable-them) and resources.
4. If prompted, register your app and add your Firebase configuration to it.
5. When asked for a "Gemini API provider", the **Gemini Developer API** is recommended: you can get started quickly at no cost. You can set up the Agent Platform Gemini API (formerly Vertex AI) at any later point; it requires billing.
6. Continue the workflow. This stage automatically enforces [Firebase App Check](./app-check.md) for AI Logic, a critical service to help protect the Gemini API when your app calls it directly. For local development you must then configure the App Check debug provider (Step 3).

> **Note:** to release your AI feature to end users, register your app with a production App Check attestation provider so that they can use it while App Check is enforced.

### Step 2: Add the SDK

The library is part of the Firebase JavaScript SDK for Web.

```console
npm install firebase
```

Adapted (not in the official docs): `DebugProvider` is removed from the `firebase/app-check` import. `initializeAppCheck` is used in Step 3.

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

### Step 3: Configure the App Check debug provider for local development

**Important:** make sure App Check is enforced for Firebase AI Logic. In the console, open **Security** > **App Check** > **APIs** tab and find the Firebase AI Logic row. If it says `Unenforced`, [enforce it yourself](./app-check.md).

**Warning:** do not try to enable `localhost` debugging by adding `localhost` to the allowed domains for reCAPTCHA. That would allow anyone to run your app from their local machines.

1. In your debug build, set `self.FIREBASE_APPCHECK_DEBUG_TOKEN` to `true` before you initialize App Check.

   ```javascript
   self.FIREBASE_APPCHECK_DEBUG_TOKEN = true;
   initializeAppCheck(app, { /* App Check options */ });
   ```

2. Visit your app locally and open the browser's developer tools. In the debug console, you see a debug token:

   ```text
   AppCheck debug token: "123a4567-b89c-12d3-e456-789012345678".
   You will need to safelist it in the Firebase console for it to work.
   ```

3. In the console, open **Security** > **App Check** > **Apps** tab, find your app, choose **Manage debug tokens** in its overflow menu, and register the token.

### Step 4: Initialize the service and create a model instance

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

### Step 5: Send a request

With the same initialization as Step 4, call `generateContent()` to generate text from a text prompt.

```javascript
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

## Notes

- Source: https://firebase.google.com/docs/ai-logic/get-started (retrieved 2026-12-23)
- Do not add the Gemini API key to your app's codebase. See [why](./faq-and-troubleshooting-2.md#do-not-add-a-gemini-api-key-to-a-mobile-or-web-codebase).
- Keep your debug token and debug build private: do not commit the token to a public repository, and do not ship either in production. See [Web debug provider](../app-check/web-debug-provider.md).
- Adapted: `@firebase/app-check` 0.14.0 exports no `DebugProvider`; debug mode is enabled with `self.FIREBASE_APPCHECK_DEBUG_TOKEN`.
- The debug snippet names the Firebase app `app`; in the code on this page it is `firebaseApp`, and `initializeAppCheck` is imported from `firebase/app-check`.
- Choose a model for your use case from the [supported models](https://firebase.google.com/docs/ai-logic/models), and check their [quotas](https://firebase.google.com/docs/ai-logic/quotas) and [pricing](https://firebase.google.com/docs/ai-logic/pricing).
- The official page shows Gemini Developer API code. In the SDK, the Agent Platform Gemini API is selected with `AgentPlatformBackend` (optional `location`, default `global`) instead of `GoogleAIBackend`.
- Sample app: the [Web quickstart](https://github.com/firebase/quickstart-js/tree/master/ai/ai-react-app). You can also try prompts and get generated code in [Google AI Studio](https://aistudio.google.com).

## Related

- [Protect AI Logic with App Check](./app-check.md)
- [Generate text](./generate-text.md)
- [Multi-turn chat](./chat.md)
- [Overview](./overview.md)
