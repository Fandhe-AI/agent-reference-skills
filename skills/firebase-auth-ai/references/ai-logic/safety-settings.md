---
source: https://firebase.google.com/docs/ai-logic/safety-settings
---

# Safety settings

Gemini models prioritize safety but can still generate harmful responses, especially when explicitly prompted. Built-in core protections (against severe harms such as child exploitation, cyberattacks, and dangerous weapons) are always active and cannot be changed; configurable safety filters are set with safety settings in your app.

## Signature / Usage

Configure `SafetySetting` when you create the `GenerativeModel` instance. The configuration applies for the lifetime of the instance.

```javascript
import { HarmBlockThreshold, HarmCategory, getAI, getGenerativeModel, GoogleAIBackend } from "firebase/ai";

// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

const safetySettings = [
  {
    category: HarmCategory.HARM_CATEGORY_HARASSMENT,
    threshold: HarmBlockThreshold.BLOCK_ONLY_HIGH,
  },
  {
    category: HarmCategory.HARM_CATEGORY_HATE_SPEECH,
    threshold: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
  },
];

// Specify the safety settings as part of creating the `GenerativeModel` instance.
const model = getGenerativeModel(ai, {
  model: "GEMINI_MODEL_NAME",
  safetySettings,
});

// ...
```

### Handle blocked content

Inspect `promptFeedback` and `candidate.finishReason`.

Adapted (not in the official docs): read the response from `result.response` and call `text()`.

```javascript
try {
  const result = await model.generateContent("Your prompt here");
  const response = result.response;

  // Check if the prompt was blocked
  if (response.promptFeedback?.blockReason) {
    console.warn(`Prompt blocked: ${response.promptFeedback.blockReason}`);
    return;
  }

  const candidate = response.candidates?.[0];
  if (candidate?.finishReason === "SAFETY") {
    const blockedRating = candidate.safetyRatings?.find((r) => r.blocked);
    console.warn(`Response blocked by category: ${blockedRating?.category}`);
  } else {
    console.log(response.text());
  }
} catch (error) {
  console.error("Error generating content:", error);
}
```

## Options / Props

### Harm categories

| Category | Covers |
| --- | --- |
| `HARM_CATEGORY_HARASSMENT` | Negative, threatening, intimidating, bullying, or abusive comments targeting an individual or identity |
| `HARM_CATEGORY_HATE_SPEECH` | Content that attacks, demeans, promotes hatred, or incites violence based on protected attributes (race, ethnic origin, religion, disability, age, nationality, veteran status, sexual orientation, gender identity) |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | References to sexual acts, pornography, or other lewd and erotic content |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | Promotes, facilitates, encourages, or instructs harmful acts, illegal goods and services, weapons, self-harm, or dangerous activities |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | Content that might mislead voters or undermine civic and electoral processes (supported in select models and regions; not declared in the Web SDK 3.2.0 `HarmCategory`) |

### Block thresholds

| `HarmBlockThreshold` | Blocks | Allows |
| --- | --- | --- |
| `BLOCK_LOW_AND_ABOVE` | `LOW`, `MEDIUM`, `HIGH` (most restrictive) | Only `NEGLIGIBLE` |
| `BLOCK_MEDIUM_AND_ABOVE` | `MEDIUM`, `HIGH` | `NEGLIGIBLE`, `LOW` |
| `BLOCK_ONLY_HIGH` | `HIGH` (least restrictive active filter) | `NEGLIGIBLE`, `LOW`, `MEDIUM` |
| `BLOCK_NONE` | No automated blocking; safety ratings are still calculated and returned | All content |
| `OFF` | Filter turned off; no blocking and no safety rating metadata | All content |

### `SafetyRating` properties

| Property | Backend | Description |
| --- | --- | --- |
| `category` | Both | Evaluated `HarmCategory` |
| `probability` | Both | `NEGLIGIBLE`, `LOW`, `MEDIUM`, or `HIGH` |
| `blocked` | Both | `true` if this rating caused the block |
| `probabilityScore` | Agent Platform only | Confidence score, `0.0` to `1.0` |
| `severity` | Agent Platform only | Severity level; the Web SDK values are `HARM_SEVERITY_NEGLIGIBLE`, `HARM_SEVERITY_LOW`, `HARM_SEVERITY_MEDIUM`, `HARM_SEVERITY_HIGH` |
| `severityScore` | Agent Platform only | Severity score, `0.0` to `1.0` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/safety-settings (retrieved 2026-12-23)
- **Important:** the default behavior and built-in protections cover most safety use cases. Configure explicit safety settings only if your app serves sensitive audiences (such as children) or has strict compliance requirements.
- By default, configurable filters for categories you do not specify are `OFF`; built-in core protections stay active.
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and the older `gemini-3.1-flash-lite`), `gemini-nano-banana-3`, `gemini-nano-banana-2.1`, `gemini-3.1-flash-image`, `gemini-3.1-flash-lite-image`, `gemini-3-pro-image`. Older general-use Gemini 3.x Flash models also support it but are no longer recommended (upcoming shutdowns or automatic routing).
- Adapted: in `@firebase/ai` 3.2.0 `generateContent` resolves to `{ response }` and `text` is a function, but the official snippet reads `promptFeedback` and `candidates` from the result and logs `response.text`.
- The blocked-content snippet is a fragment: its `return` is valid only inside a function.
- On the Gemini Developer API (`GoogleAIBackend`), `@firebase/ai` 3.2.0 documents that `severity` falls back to an unsupported value and both scores default to 0. `SafetySetting` also has an optional `method` (`HarmBlockMethod`) that only the Agent Platform backend (`AgentPlatformBackend`) supports; with `GoogleAIBackend` an `AIError` is thrown if it is set.

### How filters evaluate content

- Safety filters are server-side classifiers that evaluate prompts and responses. Two dimensions are rated: probability (the model's confidence that content is in a category) and severity (the degree of potential harm), each `NEGLIGIBLE`, `LOW`, `MEDIUM`, or `HIGH`. Content meeting or exceeding the threshold is blocked.
- A block happens at the prompt (`promptFeedback`; no candidates are returned) or at a candidate (`finishReason` `SAFETY`; the candidate text is cleared or redacted). Client SDKs surface blocks as an exception or error code.

### Non-configurable filters

- Prohibited content, including child sexual abuse material (CSAM), is immediately blocked (`PROHIBITED_CONTENT`).
- Responses that risk exposing sensitive personally identifiable information, such as financial account numbers or national IDs, are blocked (`SPII`).

### Best practices

- Safety filters are a guardrail, not an instruction: combine them with [system instructions](./system-instructions.md) and [prompt design](./control-content-gen.md).
- Never crash or show a blank screen on a block; show a friendly message that the request could not be fulfilled under your content guidelines.
- If you have your own moderation pipeline, use `BLOCK_NONE` to get `safetyRatings` without automated blocking.
- With less restrictive settings (`BLOCK_ONLY_HIGH` or `BLOCK_NONE`), make sure your app still complies with Google's [Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy).

## Related

- [System instructions](./system-instructions.md)
- [Model parameters](./model-parameters.md)
- [Control content generation](./control-content-gen.md)
