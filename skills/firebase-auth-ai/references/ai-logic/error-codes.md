---
source: https://firebase.google.com/docs/ai-logic/error-codes
---

# Firebase AI Logic error codes

Troubleshooting for common errors of the Gemini API and the Firebase AI Logic SDKs.

## Signature / Usage

### Service agents are being provisioned (400)

A multimodal request with a Cloud Storage for Firebase URL can fail with `Service agents are being provisioned ... Service agents are needed to read the Cloud Storage file provided.` The required service agents were not auto-provisioned when the Agent Platform API was enabled. You must be an Owner of the project. Run the following once per project with the gcloud CLI (for example from Cloud Shell), with your project ID in place of `PROJECT_ID`, then wait a few minutes and retry.

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"  https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/endpoints -d ''
```

## Options / Props

| Status and message | Cause and fix |
| --- | --- |
| 400 `API key not valid. Please pass a valid API key.` | The API key in the Firebase config does not exist or is not set up for the app or project. Compare it with the keys under **APIs & Services** > **Credentials**, then get a fresh config object and replace the one in the app |
| 403 `PERMISSION_DENIED: To access this model, you must enforce Firebase App Check.` | See below |
| 403 `PERMISSION_DENIED: Firebase AI Logic has been deactivated in this project.` | See below |
| 403 `PERMISSION_DENIED: The caller does not have permission.` | The API key in the config belongs to a different Firebase project. Get a fresh config object |
| 403 `Requests to this API firebasevertexai.googleapis.com ... are blocked.` | API key restrictions block the API. In **Credentials**, edit the key and add the *Firebase AI Logic API* (`firebasevertexai.googleapis.com`) to the selected APIs; it can take up to five minutes |
| 404 `Firebase AI Logic genai config not found` | The project is not set up for a Gemini API provider (**AI Services** > **AI Logic** > **Get started**), or the setup has not propagated yet (wait a few minutes) |
| 404 model `was not found or your project does not have access to it` | Invalid model name, shut down model, or (Agent Platform Gemini API only) a location where the model is not available |
| 429 `You exceeded your current quota...` / `Resource exhausted...` | Over quota or an overloaded model ([quotas](https://firebase.google.com/docs/ai-logic/quotas)), or a model or feature that needs billing while on the Spark plan |
| Timeouts or slow responses | Often a higher thinking level than the task needs; set a lower one that the model supports |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/error-codes (retrieved 2026-12-23)
- Firebase API keys identify the project or app; they do not authorize calls. Keep API restrictions on them.
- `$(gcloud auth print-access-token)` expands to a live access token. Do not paste the expanded command into logs or issues.
- For service incidents, see the [status dashboards](https://firebase.google.com/docs/ai-logic/faq-and-troubleshooting#status-dashboards).

### 403: App Check is required

Both messages mean that requests lack a valid App Check token. The first is returned for models that are commonly abused. The second is returned for inactive projects (Firebase AI Logic enabled, no recent usage). Firebase enforced App Check for Firebase AI Logic in all projects on November 2, 2026, so this error means it was unenforced or the app does not implement it properly.

1. [Set up App Check](./app-check.md), with the debug provider for local development.
2. Resend the request.
3. If the error remains, check that the request carries a valid App Check token: the app is registered, the attestation or debug provider works, and App Check is initialized before Firebase AI Logic is used.
4. Then check whether replay protection is **Enforced**. If it is, session tokens and reused tokens are rejected, so enable limited-use tokens in the app ([setup](./app-check.md)). Turn replay protection off in the console only if you decided not to use it; keep baseline protection **Enforced**.
5. Before releasing, set up a production attestation provider.

Corrected: the official error page says that step 4 also applies to replay protection in **Monitoring only** mode. That contradicts [Enable App Check enforcement](https://firebase.google.com/docs/app-check/enable-enforcement), which calls this mode "Unenforced (monitoring only)" and says that session tokens are blocked when replay protection is enforced. In monitoring mode, look for a missing or invalid token first; do not turn protection off to clear the error. The behavior was not tested against a live project.

### 404: model and location

- Model names and their segment order must match the [supported models](https://firebase.google.com/docs/ai-logic/models) list, for example `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.5-flash-lite`, `gemini-nano-banana-3`.
- Shut down models include general-use Gemini 2.5 models on the Agent Platform Gemini API, Gemini 2.0 models, and Imagen models.
- Agent Platform Gemini API: without a location, the "Agent Platform" initialization uses `global` and the legacy "Vertex AI" initialization uses `us-central1`. Gemini preview and experimental models are only in `global`; Gemini 3.x and 4.x stable models are in `global` and often `us` and `eu`; Live API models are only in selected locations and not in `global`.

### 429: billing

With the Gemini Developer API free tier, some models require the paid tier (the Blaze plan), including most preview and experimental models and media-generating models such as Nano Banana. Some models offer basic features for free but need billing for advanced ones, for example Grounding with Google Search or Google Maps on most Gemini 3.x models.

## Related

- [Protect AI Logic with App Check](./app-check.md)
- [Input file requirements](./input-file-requirements.md)
