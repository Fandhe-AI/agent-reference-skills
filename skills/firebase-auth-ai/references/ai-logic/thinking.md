---
source: https://firebase.google.com/docs/ai-logic/thinking
---

# Thinking

All Gemini models use an internal thinking process that improves reasoning and multi-step planning. You can control how much a model thinks (thinking level, or thinking budget for Gemini 2.5) and get thought summaries; the SDKs handle thought signatures for you.

## Signature / Usage

Set the thinking level in a `GenerationConfig` when you create the `GenerativeModel` instance. It applies for the lifetime of the instance; use separate instances for different levels.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Set the thinking configuration.
// Use a thinking level value appropriate for your model (example value shown here).
const generationConfig = {
  thinkingConfig: {
    thinkingLevel: ThinkingLevel.LOW
  }
};

// Specify the config as part of creating the `GenerativeModel` instance.
const model = getGenerativeModel(ai, { model: "GEMINI_MODEL_NAME", generationConfig });

// ...
```

### Thinking budget (Gemini 2.5 models)

**Warning:** general-use Gemini 2.5 models are deprecated or shut down. On the Agent Platform Gemini API (formerly Vertex AI) they shut down on October 20, 2026. On the Gemini Developer API, starting December 1, 2026, requests to `gemini-2.5-pro` and `gemini-2.5-flash` automatically route to `gemini-3.8-flash` and `gemini-3.5-flash-lite` respectively, which do not support disabling thinking with `thinkingBudget: 0`. See the [shutdown list](./faq-and-troubleshooting-2.md#deprecated-or-shut-down-models-and-replacements).

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Set the thinking configuration.
// Use a thinking budget value appropriate for your model (example value shown here).
const generationConfig = {
  thinkingConfig: {
    thinkingBudget: 1024
  }
};

// Specify the config as part of creating the `GenerativeModel` instance.
const model = getGenerativeModel(ai, { model: "GEMINI_2.5_MODEL_NAME", generationConfig });

// ...
```

### Thought summaries

Set `includeThoughts` to `true` and read the summary with `response.thoughtSummary()`.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Set the thinking configuration.
// Optionally enable thought summaries in the generated response (default is false).
const generationConfig = {
  thinkingConfig: {
    includeThoughts: true
  }
};

// Specify the config as part of creating the `GenerativeModel` instance.
const model = getGenerativeModel(ai, { model: "GEMINI_MODEL_NAME", generationConfig });

const result = await model.generateContent("solve x^2 + 4x + 4 = 0");
const response = result.response;

// Handle the response that includes thought summaries.
if (response.thoughtSummary()) {
    console.log(`Thought Summary: ${response.thoughtSummary()}`);
}
const text = response.text();
console.log(`Answer: ${text}`);
```

With `generateContentStream`, summaries arrive incrementally. With the same initialization and `model`:

```javascript
const result = await model.generateContentStream("solve x^2 + 4x + 4 = 0");

// Handle the streamed response that includes thought summaries.
let thoughts = "";
let answer = "";
for await (const chunk of result.stream) {
  if (chunk.thoughtSummary()) {
    if (thoughts === "") {
      console.log("--- Thoughts Summary ---");
    }
    // In Node.js, process.stdout.write(chunk.thoughtSummary()) could be used
    // to avoid extra newlines.
    console.log(chunk.thoughtSummary());
    thoughts += chunk.thoughtSummary();
  }

  const text = chunk.text();
  if (text) {
    if (answer === "") {
      console.log("--- Answer ---");
    }
    // In Node.js, process.stdout.write(text) could be used.
    console.log(text);
    answer += text;
  }
}
```

### Count thinking tokens

Read `thoughtsTokenCount` from the response's `usageMetadata`.

Adapted (not in the official docs): read the response from `result.response`.

```javascript
// ...

const result = await model.generateContent("Why is the sky blue?");
const response = result.response;

if (response?.usageMetadata?.thoughtsTokenCount != null) {
    console.log(`Thoughts Token Count: ${response.usageMetadata.thoughtsTokenCount}`);
}
```

## Options / Props

### `thinkingConfig`

| Field | Description |
| --- | --- |
| `thinkingLevel` | `ThinkingLevel.MINIMAL`, `LOW`, `MEDIUM`, or `HIGH`; see the table below |
| `thinkingBudget` | Token budget (Gemini 2.5; see the backwards-compatibility note) |
| `includeThoughts` | Include thought summaries. Default `false` |

### Supported thinking levels

| Level | Model behavior | Suited for |
| --- | --- | --- |
| `MINIMAL` | As few tokens as possible; close to no thinking | Low-complexity tasks |
| `LOW` | Fewer tokens; minimizes latency and cost | Simple and high-throughput tasks |
| `MEDIUM` | Balanced approach | Moderate complexity tasks |
| `HIGH` | Uses tokens up to the maximum level | Complex prompts that require deep reasoning |

| Model | `MINIMAL` | `LOW` | `MEDIUM` | `HIGH` |
| --- | --- | --- | --- | --- |
| `gemini-helium` | Yes | Yes | Yes | Yes (default) |
| `gemini-4-hydrogen`, `gemini-4-neon` | No (400 error) | Yes | Yes | Yes (default) |
| `gemini-4-argon`, `gemini-4-carbon` | No (400 error) | Yes | Yes (default) | Yes |
| `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.6-flash`, `gemini-3.5-flash` | Yes; `gemini-3.8-flash` and `gemini-3.7-flash`: No (400 error) | Yes | Yes (default) | Yes |
| `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite` | Yes (default) | Yes | Yes | Yes |
| `gemini-nano-banana-3` | Yes | No | Yes (default) | Yes |
| `gemini-nano-banana-2.1` | Yes | No | Yes (default) | Yes |
| `gemini-3.1-flash-image` (Nano Banana 2) | Yes | No | No | Yes (default) |
| `gemini-3.1-flash-lite-image` (Nano Banana 2 Lite) | Yes (default) | No | No | Yes |
| `gemini-3-pro-image` (Nano Banana Pro) | No | Yes | No | Yes (default) |

### Thinking budget values (Gemini 2.5)

| Model | Default | Minimum | Maximum | Disable thinking | Dynamic thinking |
| --- | --- | --- | --- | --- | --- |
| Gemini 2.5 Pro | `8,192` | `128` | `32,768` | Cannot be disabled | `-1` |
| Gemini 2.5 Flash | `8,192` | `1` | `24,576` | `0` | `-1` |
| Gemini 2.5 Flash-Lite | `0` (disabled by default) | `512` | `24,576` | `0`, or do not configure a budget | `-1` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/thinking (retrieved 2026-12-23)
- Adapted: in `@firebase/ai` 3.2.0 `generateContent` resolves to `{ response }`, so `usageMetadata` is not on the result itself, as the official token-count snippet assumes.
- Code here uses the Gemini Developer API; for the Agent Platform Gemini API, use `AgentPlatformBackend` instead of `GoogleAIBackend`.

### Which models support what

- Gemini 2.5 models use a thinking budget instead of a thinking level. General-use Gemini 3.x models and the latest Gemini Nano Banana models support a budget for backwards compatibility. Gemini 4.x models do not: setting it returns a 400 error.
- Firebase AI Logic does not currently support the `XHIGH` thinking level (the official page notes this for `gemini-helium`, `gemini-4-hydrogen`, and `gemini-4-neon`).
- `@firebase/ai` 3.2.0 documents that setting both `thinkingLevel` and `thinkingBudget` makes the model return an error.
- General-use Gemini 3.x and later models and the latest Nano Banana models always think (it cannot be turned off) and always use dynamic thinking, deciding when and how much to think up to the configured amount.
- Gemini TTS models do not support thinking.
- Firebase AI Logic does not yet support `thinkingConfig` (levels, budgets, or summaries) for Gemini Live API models. `gemini-4-live` runs in its default low-latency mode; `gemini-3.8-live` uses built-in interleaved reasoning with a fixed latency profile.

### Default level and latency

**Important:** without a thinking level the model uses its default, which for some models (for example `gemini-4-hydrogen`) is `HIGH`. It can then generate many thinking tokens before responding, causing slow responses or timeouts even for simple prompts. Unless you need deep reasoning, set a lower level such as `LOW` explicitly and raise it only if responses fall short. A lower level also reserves more of the output token limit for the response and can reduce latency and cost.

### Disabling and dynamic thinking (Gemini 2.5)

- Flash: set `thinkingBudget: 0` to disable. Flash-Lite: disabled by default (do not set the budget, or set `0`). Pro: cannot be disabled. Gemini 3.x and later: cannot be disabled.
- Set `thinkingBudget: -1` for dynamic thinking; the maximum thinking tokens are then always 8,192.

### Task complexity

- Easy (thinking less necessary): fact retrieval or classification, such as "Where was DeepMind founded?"
- Moderate: step-by-step or deeper understanding, such as comparing electric and hybrid cars.
- Hard (maximum thinking may be needed): complex math or coding, such as writing a full web application with authentication.

### Best practices

- Test prompts in [Google AI Studio](https://aistudio.google.com) or [Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart), where you can view the full thinking process.
- Start with a general prompt describing the desired outcome. If results fall short, give step-by-step instructions, input-output examples, output format guidance, or verification steps.
- Use [system instructions](./system-instructions.md) to steer behavior, and enable [AI monitoring](https://firebase.google.com/docs/ai-logic/monitoring#ai-monitoring-in-console) to watch thinking token counts, latency, and thought summaries.

### About thought summaries

- Summaries are synthesized versions of the raw thoughts, returned as a separate part of the response.
- Thinking budgets do not control summaries (budgets apply only to raw thoughts), but if thinking is disabled no summary is returned.
- Summaries are part of the model's regular generated text and count as output tokens. The same page also says they are considered thinking tokens and priced accordingly.
- For the latest Nano Banana models (such as `gemini-nano-banana-3`), `includeThoughts` defaults to `false`; enabling it returns text summaries only (no intermediate thought images).
- Not yet supported for Live API models such as `gemini-4-live` and `gemini-3.8-live`.

### Thought signatures

- **Important:** the Firebase AI Logic SDKs handle thought signatures automatically. You cannot enable or disable them, and they count as input tokens.
- Without them a model has no access to thought context from previous turns. With function calling, signatures (encrypted representations of the thought process) keep that context. They are generated when thinking is enabled and thoughts are generated, and the request includes function declarations.
- Use function calling as normal: the SDKs pass signatures between subsequent `sendMessage` or `sendMessageStream` calls in a `Chat` session. See [Function calling](./function-calling.md).

### Pricing

Thinking tokens use the same [pricing](https://firebase.google.com/docs/ai-logic/pricing) as text output tokens.

## Related

- [Model parameters](./model-parameters.md)
- [Count tokens](./count-tokens.md)
- [Function calling](./function-calling.md)
