---
source: https://firebase.google.com/docs/ai-logic/faq-and-troubleshooting
---

# FAQ and troubleshooting: changes and security

Model shutdowns and replacements, billing and SDK changes, App Check enforcement, Gemini API keys, and how to send feedback. Status and general questions are in [part 1](./faq-and-troubleshooting-1.md).

## Signature / Usage

For the rebranding to "Agent Platform", change `VertexAIBackend` to `AgentPlatformBackend`. `AgentPlatformBackend` is available from Firebase JS SDK v12.17.0; `VertexAIBackend` was removed in v13.0.0.

Before (legacy syntax, only in older SDK versions):

```javascript
import { getAI, getGenerativeModel, VertexAIBackend } from "firebase/ai";

// ...

// Initialize FirebaseApp

// Initialize the Agent Platform Gemini API backend service (formerly branded Vertex AI).
// For the legacy `VertexAIBackend` syntax, the default location is `us-central1`, so
// specifying a location is usually required since most models are *not* supported in `us-central1`.
const ai = getAI(firebaseApp, { backend: new VertexAIBackend('LOCATION') });

// ...
```

After:

```javascript
import { getAI, getGenerativeModel, AgentPlatformBackend } from "firebase/ai";

// ...

// Initialize FirebaseApp

// Initialize the Agent Platform Gemini API backend service (formerly branded Vertex AI).
// For the `AgentPlatformBackend` syntax, the default location is `global`, so
// specifying a location is usually optional since most models are supported in `global`.
const ai = getAI(firebaseApp, { backend: new AgentPlatformBackend('LOCATION') });

// ...
```

## Notes

- Source: https://firebase.google.com/docs/ai-logic/faq-and-troubleshooting (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/feedback (retrieved 2026-12-23)

### $300 Free Trial credits and the Agent Platform Gemini API

Changed as of **November 16, 2026**:

| Free Trial account | Credits usable for the Agent Platform Gemini API |
| --- | --- |
| Created on or after November 16, 2026 | No |
| Created before, staying a Free Trial account | Yes, as long as it stays a Free Trial account |
| Created before and upgraded to Paid before November 16, 2026 | Yes |
| Created before and upgraded to Paid on or after November 16, 2026 | No |

See [pricing](https://firebase.google.com/docs/ai-logic/pricing) and the [Free Trial FAQ](https://firebase.google.com/support/faq#pricing-free-trial).

### Deprecated or shut down models and replacements

- Stable models are intended to stay available for at least 12 months before shutdown.
- On the Agent Platform Gemini API some stable models have only [short-term availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#short-term-availability) and may be shut down as early as 45 days after a replacement is released.
- The Gemini Developer API sometimes routes requests to a newer model instead of shutting down; they are billed at the newer model's rates.
- Several weeks before shutdown, projects with no prior usage of a model are blocked from starting to use it.
- When a stable version is released, its experimental and preview versions are usually shut down within days or weeks (not all are listed).

**Important:** change your app before the shutdown date, or requests to a shut down model fail with a 404 error.

In the tables, `---` is as on the official page, and (S) marks a "short-term availability model" on the Agent Platform Gemini API.

General-use models:

| Model (released, stage) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-3.7-flash` (S) (Aug 13, 2026, Stable) | Routed to `gemini-3.8-flash`; replacement `gemini-3.8-flash` | Shutdown January 28, 2027; replacement `gemini-3.8-flash` |
| `gemini-3.6-flash` (S) (Jul 21, 2026, Stable) | Shutdown ---; replacement `gemini-3.8-flash` | Shutdown November 19, 2026; replacement `gemini-3.8-flash` |
| `gemini-3.5-flash` (May 19, 2026, Stable) | Routed to `gemini-3.6-flash`; replacement `gemini-3.8-flash` | Shutdown ---; replacement `gemini-3.8-flash` |
| `gemini-3.1-pro-preview` (Feb 19, 2026, Preview) | Shutdown ---; replacement `gemini-4-hydrogen` | Shutdown ---; replacement `gemini-4-hydrogen` |
| `gemini-2.5-pro` (Jun 17, 2025, Stable) | Routed to `gemini-3.8-flash` (starting December 1, 2026); replacement `gemini-3.8-flash` | Shutdown October 20, 2026; replacement `gemini-3.8-flash` |
| `gemini-2.5-flash` (Jun 17, 2025, Stable) | Routed to `gemini-3.5-flash-lite` (starting December 1, 2026); replacement `gemini-3.5-flash-lite` | Shutdown October 20, 2026; replacement `gemini-3.5-flash-lite` |
| `gemini-2.5-flash-lite` (Jul 22, 2025, Stable) | Shutdown ---; replacement `gemini-3.5-flash-lite` | Shutdown October 20, 2026; replacement `gemini-3.5-flash-lite` |
| `gemini-2.0-flash-001` (Feb 5, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Same as Developer API |
| `gemini-2.0-flash` (Feb 10, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Same as Developer API |
| `gemini-2.0-flash-lite-001` (Feb 25, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Same as Developer API |
| `gemini-2.0-flash-lite` (Feb 25, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Same as Developer API |

Also shut down: `gemini-1.0-pro`, `gemini-1.0-pro-001`, `gemini-1.0-pro-002`, `gemini-1.0-pro-vision`, `gemini-1.0-pro-vision-001`, `gemini-1.5-flash-001`, `gemini-1.5-flash`, `gemini-1.5-flash-002`, `gemini-1.5-pro-001`, `gemini-1.5-pro`, `gemini-1.5-pro-002`.

Image-generating (Nano Banana and Imagen) models, all in the Shutdown stage:

| Model (released) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-2.5-flash-image` (Oct 2, 2025) | Shutdown October 2, 2026; replacement `gemini-nano-banana-3` | Same as Developer API |
| `imagen-4.0-generate-001` (Aug 14, 2025) | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` | Same as Developer API |
| `imagen-4.0-fast-generate-001` (Aug 14, 2025) | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` | Same as Developer API |
| `imagen-4.0-ultra-generate-001` (Aug 14, 2025) | Shutdown June 30, 2026; replacement `gemini-3-pro-image` | Same as Developer API |
| `imagen-3.0-capability-001` (Dec 10, 2024) | Not supported | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |
| `imagen-3.0-generate-002` (Jan 23, 2025) | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` | Same as Developer API |
| `imagen-3.0-generate-001` (Jul 31, 2024) | Not supported | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |
| `imagen-3.0-fast-generate-001` (Jul 31, 2024) | Not supported | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |

Text-to-speech (TTS) models:

| Model (released, stage) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-3.1-flash-tts-preview` (Jun 17, 2026, Preview) | Shutdown November 17, 2026; replacement `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` | Same as Developer API |

Live API models:

| Model (released, stage) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-3.1-flash-live-preview` (Mar 26, 2026, Preview) | Shutdown ---; replacement `gemini-3.8-live` | Not supported |
| `gemini-live-2.5-flash-native-audio` (Dec 12, 2025, Stable) | Not supported | Shutdown December 13, 2026; replacement `gemini-3.8-live` |
| `gemini-2.5-flash-native-audio-preview-12-2025` (Dec 12, 2025, Preview) | Shutdown March 31, 2027; replacement `gemini-3.8-live` | Not supported |
| `gemini-2.5-flash-native-audio-preview-09-2025` (Sep 18, 2025, Preview) | Shutdown March 31, 2027; replacement `gemini-3.8-live` | Not supported |
| `gemini-live-2.5-flash-preview-native-audio-09-2025` (Sep 18, 2025, Shutdown) | Not supported | Shutdown August 26, 2026; replacement `gemini-3.8-live` |
| `gemini-live-2.5-flash-preview` (Jun 17, 2025, Shutdown) | Shutdown December 9, 2025; replacement `gemini-3.8-live` | Same as Developer API |
| `gemini-2.0-flash-live-001` (Apr 9, 2025, Shutdown) | Shutdown December 9, 2025; replacement `gemini-3.8-live` | Same as Developer API |
| `gemini-2.0-flash-live-preview-04-09` (Apr 9, 2025, Shutdown) | Not supported | Shutdown December 9, 2025; replacement `gemini-3.8-live` |

### Changes required when models are deprecated or shut down

The official page answers this with the two questions below.

### Where to find a model's shutdown date

Google emails appropriate project members, and posts announcements and reminders in [release notes](https://firebase.google.com/support/releases#gemini-older-flash-models-deprecated), page banners, the [supported models page](https://firebase.google.com/docs/ai-logic/models#available-model-names), and the table above.

### What to do if your model is about to be shut down

Before the shutdown date (requests fail with 404 afterwards):

1. Find a [supported model](https://firebase.google.com/docs/ai-logic/models) and its model name; replacements are in the tables above.
2. Update the model name in your app, where you [create the model instance](./get-started.md) (`GenerativeModel`, `LiveModel`, or `ImagenModel`).
3. Check whether code changes are needed (usually not for the calls themselves):
    - Gemini 4.x, Gemini 3.x, Gemini TTS, and Nano Banana models [do not support](./model-parameters.md) temperature, top-K, top-P, frequency penalty, presence penalty, and candidate count.
    - For the latest Nano Banana models `maxOutputTokens` is unsupported and can make requests fail with 400; use `thinkingLevel` and `imageSize`.
    - From Gemini 3.x use `thinkingLevel` instead of `thinkingBudget` (still supported for backwards compatibility); from Gemini 4.x `thinkingBudget` is not supported.
    - When moving to a new generation (for example 2.5 to 3.8) and keeping the same performance and latency, try a lower [thinking level](./thinking.md).
4. Test that responses are still as expected.

**Caution:** because requests to shut down models fail, do not hard-code model names. Use [Firebase Remote Config](./change-model-name-remotely.md) or [server prompt templates](./server-prompt-templates-get-started.md), so released app versions configured to use them switch to the new model immediately, without a new release.

### Rebranding of "Vertex AI" to "Agent Platform"

- In mid-2026 Google Cloud renamed Vertex AI to Gemini Enterprise Agent Platform ("Agent Platform"), with new console and documentation URLs. "Vertex AI API" is now displayed as "Agent Platform API" (service name still `aiplatform.googleapis.com`), and "Vertex AI Studio" is "Agent Studio". Capabilities and supported models did not change.
- The SDKs changed the initialization syntax (above) and the default location, which is `global` with the new syntax, because almost all Gemini models are supported there and Google Cloud no longer supports `us-central1` for new releases of most Gemini models.

**Warning:** as of mid-October 2026 the legacy "Vertex AI" initialization syntax is removed in the latest breaking-change releases of the SDKs. In older versions it reaches the same provider and defaults to `us-central1`. Migrate as soon as possible. App versions using the legacy syntax with an older SDK keep running.

### Name change from "Vertex AI in Firebase" to "Firebase AI Logic"

The product (launched in 2024) expanded beyond its original scope, including Gemini Developer API support as of May 2025 with App Check protection, so it was renamed. See the [migration guide](./migrate-to-latest-sdk.md).

### App Check enforcement

**Warning:** on November 2, 2026 Firebase automatically enforced App Check for Firebase AI Logic in all projects. Requests without a valid App Check token are blocked, including from released app versions without a production attestation provider. You can temporarily unenforce it, but **on January 21, 2027 Firebase re-enforces it and it cannot be unenforced**. Migrate end users to app versions with App Check as soon as possible. See [App Check](./app-check.md).

### Required enforcement for all versions of an app

App Check must be enforced for all app versions that use Firebase AI Logic, as early as possible, especially before committing to a public source repository, sharing, or publishing the app. Requests without a valid token are unverified and blocked.

### Implement and enforce App Check for a released app

1. Temporarily unenforce App Check (only until January 21, 2027; steps below).
2. Implement a production attestation provider as soon as possible. For Web: [reCAPTCHA Enterprise](https://firebase.google.com/docs/app-check/web/recaptcha-enterprise-provider). Consider limited-use tokens so that you can later enable [replay protection](./app-check.md) (a token usable only once).
3. [Monitor requests](https://firebase.google.com/docs/app-check/monitor-metrics) to decide when enforcing is safe (for example, when almost all recent requests are from verified clients).
4. [Enforce App Check](./app-check.md), optionally with replay protection.
5. For local development, use the [debug provider](./app-check.md) while keeping enforcement on.

**Warning:** if you have not enforced App Check by January 21, 2027, Firebase re-enforces it automatically.

### Continue to delay auto-enforcement

Only for projects that had explicitly delayed auto-enforcement before November 2, 2026; possible until January 21, 2027. In the Firebase console go to **Security** > **App Check** > [**APIs** tab](https://console.firebase.google.com/project/_/appcheck/apps/products/?useAutoProject=true), find the **Firebase AI Logic** row, edit the **Enforces:** date picker, choose a date (January 21, 2027 at the latest), and click **Save**. When the date is reached App Check is enforced and the picker disappears; you can then only unenforce temporarily.

**Warning:** while you delay and do not enforce, access to the Gemini API is vulnerable to abuse.

### Temporarily unenforce App Check (strongly not recommended)

To try out Firebase AI Logic, set up the [debug provider](./app-check.md) instead.

**Warning:** unenforced, the Gemini API is vulnerable to abuse. If you unenforce, enforce again, especially before committing to a public repository, sharing, or publishing the app. Firebase re-enforces on January 21, 2027.

Steps (only until January 21, 2027):

1. In the Firebase console go to **Security** > **App Check** > [**APIs** tab](https://console.firebase.google.com/project/_/appcheck/apps/products/?useAutoProject=true).
2. Click the Firebase AI Logic row, then **Set up** below the metrics graphs.
3. For **Baseline protection** select **Unenforced (monitoring only)**, then **Continue**.
4. For **Replay protection** select **Disabled** or **Monitoring only**, then **Continue**.
5. Review the confirmation and click **Continue**.

### Security upgrades for the Gemini Developer API (mid-2026)

- **Important:** since mid-2026 Firebase AI Logic authorizes requests for both providers with a Google-managed service account (P4SA) provisioned in your project, *Firebase AI Logic Service Agent* (`service-PROJECT_ID@gcp-sa-firebasevertexai.iam.gserviceaccount.com`). It no longer uses standard Gemini API keys for the Gemini Developer API.
- The Gemini Developer API is moving from standard API keys to [authorization (auth) keys](https://ai.google.dev/gemini-api/docs/api-key). If you access it through Firebase AI Logic, no action is needed.
- **Important:** to protect against abuse, enforce App Check as early as possible, especially before committing to a public repository, sharing, or publishing the app.

### How to migrate a Gemini API key to an auth key

No action is needed when using Firebase AI Logic. You can review and delete the key named `Gemini Developer API key (auto created by Firebase)` in the [Google Cloud console](https://console.cloud.google.com/apis/credentials). Before deleting it:

- It was created only for Firebase AI Logic, so deleting it should be safe, but check that you have not used it with other tools (GenAI server SDKs, Genkit): on the [Gemini Developer API page](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com?project=_) click **Manage**, and on **Metrics** select the key in the **Credentials** dropdown.
- No usage since early July 2026 (when Firebase AI Logic stopped using these keys) means it is safe to delete. If there is usage, another tool uses it: [rename the key](https://docs.cloud.google.com/docs/authentication/api-keys) to make that clear.
- **Do not delete any other API key whose name contains `(auto created by Firebase)`.**

Until late July 2026 Firebase still created a restricted standard key for backwards compatibility; afterwards it provisions only the service account.

### Do not add a Gemini API key to a mobile or web codebase

With the Firebase AI Logic SDKs you do not need a Gemini API key, and you should not add one to your app. (The warning above about deleting the auto-created key is repeated here.)

### Do not use a Firebase API key as a Gemini API key

**Warning:** never use your Firebase API key as a Gemini API key. It is strongly recommended not to add the Gemini Developer API ("Generative Language API" in the console) to your Firebase API key's API allowlist; doing so exposes it to abuse. It is fine to include the Firebase API key in code when it is used only with Firebase-related APIs such as Firebase AI Logic. See [Firebase API keys](https://firebase.google.com/docs/projects/api-keys). Keys are listed under [APIs & Services > Credentials](https://console.cloud.google.com/apis/credentials?project=_).

### How to keep a Gemini API key secure

The official answer consists of the warning about the mid-2026 upgrades: Firebase AI Logic no longer uses standard Gemini API keys, and you can review and delete the auto-created key after the usage checks above.

### Feedback and feature requests

- File issues or feature requests for the Web SDK in the [firebase-js-sdk repository](https://github.com/firebase/firebase-js-sdk/issues).
- For the console UI or the product in general, click **Give feedback** at the top right of the [Firebase AI Logic page](https://console.firebase.google.com/project/_/ailogic/?useAutoProject=true).
- For documentation, use **Send feedback** on a docs page and choose documentation feedback.
- Add or upvote ideas on [Firebase UserVoice](https://firebase.uservoice.com/forums/948424-general?category_id=501080), or join the [community channels](https://firebase.google.com/community#join-the-discussion).

## Related

- [FAQ: status and general](./faq-and-troubleshooting-1.md)
- [App Check](./app-check.md)
- [Change the model name remotely](./change-model-name-remotely.md)
