---
source: https://firebase.google.com/docs/ai-logic/generate-structured-output
---

# AI Logic with App Check and JSON output

Initialize App Check before you call Gemini from a web app, then request JSON that follows a schema.

## Initialize App Check

Snippet taken from <https://firebase.google.com/docs/app-check/web/recaptcha-enterprise-provider>

```javascript
import { initializeApp } from "firebase/app";
import { initializeAppCheck, ReCaptchaEnterpriseProvider } from "firebase/app-check";

const app = initializeApp({
  // Your Firebase configuration object.
});

// Create a ReCaptchaEnterpriseProvider instance
// using your reCAPTCHA Enterprise key and pass it to `initializeAppCheck()`.
const appCheck = initializeAppCheck(app, {
  provider: new ReCaptchaEnterpriseProvider(RECAPTCHA_KEY),
  isTokenAutoRefreshEnabled: true // Set to true to allow auto-refresh.
});
```

## Request JSON output

This official example has its own initialization. In one app, call `initializeApp` once and use the same app for App Check and `getAI`.

Snippet taken from <https://firebase.google.com/docs/ai-logic/generate-structured-output>

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend, Schema } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Provide a JSON schema object using a standard format.
// Later, pass this schema object into `responseSchema` in the generation config.
const jsonSchema = Schema.object({
 properties: {
    characters: Schema.array({
      items: Schema.object({
        properties: {
          name: Schema.string(),
          accessory: Schema.string(),
          age: Schema.number(),
          species: Schema.string(),
        },
        optionalProperties: ["accessory"],
      }),
    }),
  }
});

// Create a `GenerativeModel` instance with a model that supports your use case
const model = getGenerativeModel(ai, {
  model: "GEMINI_MODEL_NAME",
  // In the generation config, set the `responseMimeType` to `application/json`
  // and pass the JSON schema object into `responseSchema`.
  generationConfig: {
    responseMimeType: "application/json",
    responseSchema: jsonSchema
  },
});

let prompt = "For use in a children's card game, generate 10 animal-based characters.";

let result = await model.generateContent(prompt)
console.log(result.response.text());
```

## Notes

- Source: https://firebase.google.com/docs/app-check/web/recaptcha-enterprise-provider (retrieved 2026-12-23; App Check)
- Source: https://firebase.google.com/docs/ai-logic/generate-structured-output (retrieved 2026-12-23; JSON output)
- App Check protects the API only after you enforce it for Firebase AI Logic in the console; see [Protect AI Logic with App Check](../references/ai-logic/app-check.md).
- Replace `GEMINI_MODEL_NAME` with a [supported model](../references/ai-logic/models.md).

## Related

- [App Check with reCAPTCHA Enterprise](../references/app-check/web-recaptcha-enterprise-provider.md)
- [Structured output](../references/ai-logic/generate-structured-output.md)
- [Security checklist](../references/ai-logic/security-checklist.md)
