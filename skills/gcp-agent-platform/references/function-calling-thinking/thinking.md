---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking
---

# Gemini Thinking

Thinking models generate an internal "thinking" process before returning a response, which helps with multi-step planning, mathematical problems and code generation. Covers configuring thinking levels (Gemini 3 and later) and token budgets (Gemini 2.5 and earlier), viewing thought summaries, and preserving reasoning state with thought signatures.

## Signature / Usage

Thinking is enabled by default in supported Gemini models. Because model behavior is non-deterministic, the model might respond without thinking and return no thought parts even when you set a thinking level, a thinking budget or `include_thoughts`; your application must handle responses without thought parts.

### Gemini 3 and later: `thinking_level`

The source uses the placeholder `THINKING_LEVEL_VALUE`; replace it with a value from the comment (see the tables below).

Before you run this example (not in the official docs for this page): `genai.Client()` connects to Agent Platform only when the environment selects it. Set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`, as the official SDK setup does (sdks-overview.md in overview-setup-sdk), and set up Application Default Credentials (locally `gcloud auth application-default login`; gcp-auth.md in overview-setup-sdk). google-genai 3.6.1 also reads the older `GOOGLE_GENAI_USE_VERTEXAI`.

Adapted (not in the official docs): the comment drops `XHIGH`, which the per-model table doesn't give for Gemini 3.5 Flash (Notes).

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="How does AI work?",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            # Options: MINIMAL, LOW, MEDIUM, HIGH
            thinking_level=types.ThinkingLevel.THINKING_LEVEL_VALUE
        )
    ),
)

print(response.text)
```

### Gemini 2.5 and earlier: `thinking_budget`

Do not use `thinking_level` with Gemini 2.5 and earlier models; the request returns an error. Environment variables for the Google Gen AI SDK with Agent Platform:

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): `model="gemini-3.8-flash"` is written `model="gemini-2.5-flash"`, the model of the source's Java sample (Notes).

```python
from google import genai
from google.genai.types import GenerateContentConfig, ThinkingConfig

client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="solve x^2 + 4x + 4 = 0",
    config=GenerateContentConfig(
        thinking_config=ThinkingConfig(
            thinking_budget=1024,  # Use `0` to turn off thinking
        )
    ),
)

print(response.text)
```

Install the SDK with `pip install --upgrade google-genai` (Python) or `npm install @google/genai` (Node.js). Thinking token usage is reported in `response.usage_metadata.thoughts_token_count` (Python) / `response.usageMetadata.thoughtsTokenCount` (Node.js), the total in `total_token_count`.

### View thought summaries

Thought summaries are supported in Gemini 2.5 and later models. Set `include_thoughts=True`, then read parts with `part.thought`.

Adapted (not in the official docs): the loop over `response.candidates[0].content.parts` runs only if the response has a candidate with `content` and `parts`, so a response without them (for example a blocked prompt) does not raise an exception (Notes).

```python
from google import genai
from google.genai.types import GenerateContentConfig, ThinkingConfig

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.1-pro-preview",
    contents="solve x^2 + 4x + 4 = 0",
    config=GenerateContentConfig(
        thinking_config=ThinkingConfig(include_thoughts=True)
    ),
)

print(response.text)
# Example Response:
#     Okay, let's solve the quadratic equation x² + 4x + 4 = 0.
#     ...
#     **Answer:**
#     The solution to the equation x² + 4x + 4 = 0 is x = -2. This is a repeated root (or a root with multiplicity 2).

if response.candidates and response.candidates[0].content and response.candidates[0].content.parts:
    for part in response.candidates[0].content.parts:
        if part and part.thought:  # show thoughts
            print(part.text)
```

A response might return a thought signature without thought summary text for low-complexity requests, when summaries were not requested or were turned off, or for non-text modalities (such as image analysis). Handle empty or missing thought summary fields while preserving any accompanying thought signatures.

### Thought signatures

Thought signatures are encrypted representations of the model's internal reasoning state that maintain context across multi-turn conversations, especially with function calling. Pass the signatures returned in earlier responses back in subsequent requests, regardless of the thinking level. The official Google Gen AI SDK (Python, Node.js, Go, Java) manages them automatically in standard chat sessions or when you append complete response objects to your message history. The source states: "`MINIMAL` requires thought signatures in multi-turn conversations; if omitted, the model returns a `400: INVALID_ARGUMENT` error." Keep each returned signature in its original `Part`; the `400` is only for a missing required one (Gemini 3: only the first `functionCall` part of each step in the current turn; not Gemini 3 Pro Image; Notes). For Gemini 4 function-calling rules, see get-started-with-gemini-4.md in overview-setup-sdk.

## Options / Props

### Supported thinking levels by model

| Model | Supported `thinking_level` values | Default |
|---|---|---|
| [Gemini Robotics ER 2 Streaming](https://docs.cloud.google.com/gemini/platform/models/gemini/robotics-er-2-streaming) preview | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2) preview | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini/platform/models/gemini/4-neon#cyber) | `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini/platform/models/gemini/4-neon) | `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini Nano Banana 3](https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3) | `MINIMAL`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1) | `MINIMAL`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen) | `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini Helium for cyber](https://docs.cloud.google.com/gemini/platform/models/gemini/helium#cyber) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini Helium](https://docs.cloud.google.com/gemini/platform/models/gemini/helium) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon#cyber) | `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon#cyber) | `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MINIMAL` |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro) preview | `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image) | `MINIMAL`, `HIGH` | `MINIMAL` |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MINIMAL` |
| [Gemini 3.1 Flash Image (Nano Banana 2)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image) | `MINIMAL`, `HIGH` | `MINIMAL` |
| [Gemini 3 Pro Image (Nano Banana Pro)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image) | `HIGH` | `HIGH` |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash) preview | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `HIGH` |

### Supported `thinking_budget` values (Gemini 2.5)

| Model | Minimum tokens | Maximum tokens | Default |
|---|---|---|---|
| Gemini 2.5 Flash | 1 | 24,576 | Auto (up to 8,192 tokens) |
| Gemini 2.5 Pro | 128 | 32,768 | Auto (up to 8,192 tokens) |
| Gemini 2.5 Flash-Lite | 512 | 24,576 | Auto (up to 8,192 tokens) |

### `thinking_level` values (Gemini 3 and later)

| Value | Description |
|---|---|
| `MINIMAL` | Uses the fewest possible thinking tokens, for straightforward tasks. Requires thought signatures in multi-turn conversations; if omitted, the model returns `400: INVALID_ARGUMENT`. Not supported on Gemini 4 Argon, Gemini 4 Carbon, Gemini 4 Hydrogen, or Gemini 4 Neon; Gemini Helium and Gemini Helium for cyber support it. |
| `LOW` | Uses fewer thinking tokens for faster responses (high-throughput, low task complexity). |
| `MEDIUM` | Balances reasoning quality and latency (moderate complexity). |
| `HIGH` | Uses a high thinking budget for deep reasoning, multi-step problem solving, formal code verification, or multi-turn tool execution. |
| `XHIGH` | Allocates the maximum thinking capacity for the hardest math, science, formal verification, and long-horizon software engineering tasks; supported on Gemini Helium, Gemini Helium for cyber, Gemini 4 Neon, Gemini 4 Neon for cyber, and Gemini 4 Hydrogen. |

## Notes

- Models that support thinking (list retrieved 2026-12-24): Gemini Robotics ER 2 Streaming (preview), Gemini Robotics ER 2 (preview), Gemini Omni Flash (preview), Gemini Omni 1.2 Flash, Gemini Omni 1.1 Flash (preview), Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini Nano Banana 3, Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image (Nano Banana 2), Gemini 3 Pro Image (Nano Banana Pro), Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash.
- Deprecated: "The `thinking_budget` parameter is deprecated for Gemini 3 and later models. Setting `thinking_budget` on Gemini Argon and later models returns a `400: INVALID_ARGUMENT` error, and using it with Gemini 3 models can cause intermittent `400: INVALID_ARGUMENT` errors." Specifying both `thinking_level` and `thinking_budget` in one request returns an error.
- Without a budget on Gemini 2.5 models, the model sets the token budget dynamically up to 8,192 tokens; set `thinking_budget` to `-1` to enable dynamic budgeting explicitly. The budget is a soft limit; the actual thinking tokens may vary slightly. For lower latency, set a lower budget or `0`. Source inconsistency: `0` is only for 2.5 Flash and Flash-Lite; 2.5 Pro's minimum is 128 (table above).
- Turning thinking off: set `thinking_budget` to `0` for Gemini 2.5 Flash and Gemini 2.5 Flash-Lite (generated text might still show reasoning-style output). You can't turn off thinking for Gemini 2.5 Pro.
- Billing: you are billed for tokens generated during thinking; for models where thinking is on by default (such as Gemini 3 Pro and Gemini 2.5 Pro) those tokens are included in billable usage.
- Corrected from the official docs: the source's `thinking_budget` Python example uses model `gemini-3.8-flash`, although the source deprecates it for Gemini 3 and later (above); the example uses `gemini-2.5-flash`, the model in the source's Java sample and a Gemini 2.5 Flash entry of the Supported `thinking_budget` values table.
- Image models: Gemini 3 Pro Image always thinks at `HIGH`. Gemini Nano Banana 3 sets `include_thoughts` to `false` by default (set it to `true` for text thought summaries) and ignores `thinking_level` when `task` is `UPSCALE`; Gemini 3 Pro Image, Gemini 3.1 Flash Image, Gemini 3.1 Flash-Lite Image and Gemini Nano Banana 2.1 include thoughts by default.
- Agent Studio (console) has thinking level, thinking budget and the Thoughts panel; thought summaries are enabled by default.
- The Gen AI SDK examples use the Agent Platform endpoint with ADC (`GOOGLE_GENAI_USE_ENTERPRISE=True`); the Gemini Developer API with API keys is covered by the `google-gemini-api` skill.
- The thought-summary example is one contiguous source block, cut after the `print(part.text)` loop; its `# Example Response:` comment lines (including the source's own `#     ...` line) are part of the source code.
- Source inconsistency: the thought signatures page gives the `400` for "a required thought signature" not returned on Gemini 3 (function-calling.md Notes).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking (retrieved 2026-11-21; supported models and thinking levels rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `thinking_level` example comment reads `# Options: MINIMAL, LOW, MEDIUM, HIGH, XHIGH` for `model="gemini-3.5-flash"`; the per-model table lists `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` for Gemini 3.5 Flash and no `XHIGH`, so the comment drops `XHIGH`.
- Adapted from the official docs: the source's thought summary loop reads `response.candidates[0].content.parts` directly; in google-genai 3.6.1 `GenerateContentResponse.candidates`, `Candidate.content` and `Content.parts` are all `Optional`, so the example checks them before the loop.
- Source inconsistency: the code prints the answer first, and `response.text` excludes thought parts (google-genai 3.6.1 `types.py` skips parts whose `thought` is true), yet the sample after `print(response.text)` opens like a thought summary; the summaries come from the loop after it.

## Related

- [function-calling.md](./function-calling.md)
