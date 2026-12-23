---
source: https://firebase.google.com/docs/ai-logic/pre-and-post-request-scripts
---

# Pre- and post-request scripts (Firebase AI Logic triggers)

Run your own server-side code before and after `generateContent` requests made through Firebase AI Logic (Preview), without changing client code: moderate prompts, cap token usage, log generations, or redact responses. The scripts are Cloud Functions for Firebase.

## Signature / Usage

| Event type | When it runs | What it can do |
| --- | --- | --- |
| `beforeGenerateContent` | Before the request reaches the Gemini API | Inspect or modify the request, or block it by throwing |
| `afterGenerateContent` | After the response, before it returns to the client | Inspect, modify, block or only observe the response |

### Set up

1. The project must be on the pay-as-you-go **Blaze** plan (required for Cloud Functions). You also need the [IAM permissions to deploy functions](https://firebase.google.com/docs/projects/iam/permissions#functions), a configured [Firebase AI Logic](./get-started.md) app, the [gcloud CLI](https://docs.cloud.google.com/sdk/docs/install-sdk) and the [Firebase CLI](https://firebase.google.com/docs/cli).
2. Grant the default compute service account the Cloud Build Service Account role.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
  --role="roles/cloudbuild.builds.builder"
```

3. Initialize Cloud Functions, choose **TypeScript**, and make sure `firebase-functions` in `functions/package.json` is version 6.3.0 or later.

```bash
firebase init functions
```

```bash
npm --prefix functions list firebase-functions
```

### Pre-request function

This example guards only Agent Platform requests, rejects blocked topics, and caps output tokens for models other than Nano Banana image models.

Adapted (not in the official docs): the image model check also matches `nano-banana` names.

```ts
import { logger } from "firebase-functions";
import {
  beforeGenerateContent,
  HttpsError,
  vertexV1Beta1,
  type VertexV1Beta1GenerateContentRequest,
} from "firebase-functions/v2/ai";

const BLOCKED_TOPICS = ["weapon", "explosive", "self-harm"];
const MAX_OUTPUT_TOKENS = 4000;

export const guardPrompts = beforeGenerateContent((event) => {
  // 1. Optional: If you want the function to only run for a specific Gemini API provider, specify it here.
  if (event.data.api !== vertexV1Beta1) return;
  const request = event.data.request as VertexV1Beta1GenerateContentRequest;

  // 2. Read the prompt: contents[] -> parts[] -> text
  const prompt = (request.contents ?? [])
    .flatMap((c) => c.parts ?? [])
    .map((p) => ("text" in p ? p.text : "") ?? "")
    .join(" ")
    .toLowerCase();

  // 3. Throwing rejects the request. The request is never sent to the Gemini API.
  const blocked = BLOCKED_TOPICS.find((t) => prompt.includes(t));
  if (blocked) {
    logger.warn("Blocked a prompt", { topic: blocked });
    throw new HttpsError("invalid-argument", `We don't return content about ${blocked}.`);
  }

  logger.info("Allowing generation", {
    model: event.data.model,
    authType: event.authType,
    authId: event.authId,
    appId: event.appId,
  });

  // 4. The next step truncates the response, but that will break images.
  if (/image|nano-banana/.test(event.data.model)) return;

  // 5. Return the WHOLE request, edited. Returning nothing leaves it untouched.
  return {
    ...request,
    generationConfig: {
      ...request.generationConfig,
      maxOutputTokens: Math.min(
        request.generationConfig?.maxOutputTokens ?? MAX_OUTPUT_TOKENS,
        MAX_OUTPUT_TOKENS,
      ),
    },
  };
});
```

### Post-request function

Logs token usage and the finish reason.

```ts
import { logger } from "firebase-functions";
import {
  afterGenerateContent,
  vertexV1Beta1,
  type VertexV1Beta1GenerateContentResponse,
} from "firebase-functions/v2/ai";

export const recordGenerationUsage = afterGenerateContent((event) => {
  // Optional: If you want the function to only run for a specific Gemini API provider, specify it here.
  if (event.data.api !== vertexV1Beta1) return;
  const response = event.data.response as VertexV1Beta1GenerateContentResponse;

  logger.info("Generation finished", {
    model: event.data.model,
    promptTokens: response.usageMetadata?.promptTokenCount,
    totalTokens: response.usageMetadata?.totalTokenCount,
    finishReason: response.candidates?.[0]?.finishReason,
  });

  // To leave the response untouched, return nothing.
  // To modify the response, return a modified response object here.
});
```

### Deploy

Deploying grants the Firebase AI Logic service agent permission to invoke the functions and registers each as a trigger. Redeploy after changes.

```bash
firebase deploy --only functions
```

```bash
firebase functions:list
```

### Stop a function

Delete it from the servers **and** unregister the trigger with the Firebase CLI: either remove it from your code and run `firebase deploy --only functions`, or remove it from your code and delete it explicitly.

```bash
firebase functions:delete FUNCTION_NAME
```

## Options / Props

| `AIBlockingEvent` property | Description |
| --- | --- |
| `event.authType` | `"app_user"`, `"unauthenticated"` or `"unknown"` |
| `event.authId` | Caller's Firebase Authentication UID, if signed in |
| `event.authClaims` | Caller's custom auth claims, if any |
| `event.appId` | Firebase App ID that made the request |
| `event.androidPackageName` / `event.iosBundleId` | Package name or bundle ID (Android or Apple callers) |
| `event.data` | `BeforeGenerateContentData` or `AfterGenerateContentData` |

| `event.data` field | Description |
| --- | --- |
| `api` | `geminiV1Beta` (Gemini Developer API) or `vertexV1Beta1` (Agent Platform Gemini API, formerly Vertex AI) |
| `model` | Full resource path, e.g. `projects/{PROJECT_ID}/locations/global/publishers/google/models/gemini-4-hydrogen` |
| `template` | Server prompt template metadata (`PromptTemplateInfo`), if applicable |
| `request` | `GeminiV1BetaGenerateContentRequest` or `VertexV1Beta1GenerateContentRequest` |
| `response` | Post-request only: `GeminiV1BetaGenerateContentResponse` or `VertexV1Beta1GenerateContentResponse` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/pre-and-post-request-scripts (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and may change in backwards-incompatible ways.
- **Caution:** set up [budget alerts](https://firebase.google.com/docs/projects/billing/avoid-surprise-bills#set-up-budgets) and [spend caps on Cloud Run functions](https://firebase.google.com/docs/projects/billing/avoid-surprise-bills#set-up-spend-cap).
- **Warning:** skipping the IAM role step is the most common reason a first deploy fails. The error might mention organization policies, but the root cause is usually the [missing role](https://docs.cloud.google.com/functions/docs/troubleshooting#build-service-account).
- **Important:** remove a stopped function from your code, or the next `firebase deploy` redeploys and re-registers it.
- **Warning:** do **not** delete the function in the Google Cloud console. That does not unregister the trigger, so Firebase AI Logic keeps invoking a missing function and each `generateContent` request fails.

### Behavior and limits

- Triggers run for every `generateContent` request to the Gemini API through Firebase AI Logic in the project, including requests with [server prompt templates](./server-prompt-templates-get-started.md). Requests made to the Gemini API outside Firebase AI Logic do not trigger them.
- `generateContentStream` and Gemini Live API requests do **not** trigger them; the functions are bypassed **silently**. Client code must use `generateContent` for the functions to run, so do not treat a pre-request check as the only protection.
- At most one `beforeGenerateContent` and one `afterGenerateContent` function per project.
- Functions deploy to `us-central1` by default ([locations](https://firebase.google.com/docs/functions/locations)); the trigger is registered in `global` regardless of where you deploy.
- Depending on what a function does, it can add latency; test for it.

### Writing the functions

- Request and response objects differ between the two Gemini API providers: check `event.data.api` before casting.
- Both examples return early unless the provider is Agent Platform, so Gemini Developer API requests pass without the blocked-topic check, the token cap or usage logging. Handle `geminiV1Beta` too if your app uses it.
- Adapted: the official example skips the token cap only when the model name contains `image`, which misses `gemini-nano-banana-3` and `gemini-nano-banana-2.1` ([models](./models.md)). The latest Nano Banana models do not support `maxOutputTokens`, and it can cause a 400 error ([model parameters](./model-parameters.md)). Update the check when you add image models.
- The pre-request example checks only text parts of `contents`, by substring.
- Return the complete modified request. Returning nothing (or `undefined`) leaves it unchanged. Throwing `HttpsError` rejects the request.
- API reference: [AIBlockingEvent](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.ai.aiblockingevent).

## Related

- [Get started with server prompt templates](./server-prompt-templates-get-started.md)
- [Security checklist](./security-checklist.md)
- [Monitoring](./monitoring.md)
