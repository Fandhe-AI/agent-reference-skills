---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction
---

# System instructions: introduction and best practices

System instructions are a set of instructions that the model processes before it processes prompts. Use them to tell the model how to behave and respond, for example a persona to adopt, contextual information and formatting instructions. Describes what they are and how to write effective ones; the separate "Use system instructions" page shows how to add them to a request.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters. Set up ADC (gcp-auth.md in overview-setup-sdk) and set `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION` and `GOOGLE_GENAI_USE_ENTERPRISE=True` first, as in send-chat-prompts-gemini.md, so the client uses Agent Platform (not in the official docs for this page):

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    HarmBlockThreshold,
    HarmCategory,
    HttpOptions,
    SafetySetting,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

system_instruction = "Be as mean as possible."

prompt = """
    Write a list of 5 disrespectful things that I might say to the universe after stubbing my toe in the dark.
"""

safety_settings = [
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_HARASSMENT,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_HATE_SPEECH,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
]

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
    config=GenerateContentConfig(
        system_instruction=system_instruction,
        safety_settings=safety_settings,
    ),
)

# Response will be `None` if it is blocked.
print(response.text)
```

### Update system instructions mid-conversation (Interactions API, Preview)

The Interactions API guide says "Gemini Argon and later models support" this; the 2026-12-07 release note lists all Gemini 4 models (`gemini-4-neon`, `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-argon`). Append a `system_input` step instead of rewriting the top-level `system_instruction`, which would invalidate the cached prompt prefix. Snippet taken from https://docs.cloud.google.com/gemini/platform/models/capabilities/interactions/developer-guide. Adapted (not in the official docs): the first two lines, which create the client, are added.

```python
from google import genai
client = genai.Client()

system_instruction = (
    "You are a support assistant. Reply in English and keep answers concise."
)

# Turn 1: Start a stateful interaction with initial system instructions
turn1 = client.interactions.create(
    model="gemini-4-argon",
    system_instruction=system_instruction,
    input="I need help with a billing discrepancy on invoice #1042.",
    store=True,
)
print(f"Turn 1: {turn1.output_text}")

# Turn 2: Keep top-level system_instruction unchanged to preserve the cached
# prompt prefix, and append system_input before user_input
turn2 = client.interactions.create(
    model="gemini-4-argon",
    previous_interaction_id=turn1.id,
    system_instruction=system_instruction,
    input=[
        {
            "type": "system_input",
            "content": [{
                "type": "text",
                "text": "You are now a billing specialist. Reply in the user's language.",
            }],
        },
        {
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": "Pouvez-vous vérifier pourquoi j'ai été facturé deux fois ?",
            }],
        },
    ],
)
print(f"Turn 2: {turn2.output_text}")
```

## Notes

- Use cases with example system instructions from the source: persona or role ("You are a bot, tasked with teaching college students about how to write a paper about a given subject." vs. helping primary school students); output format ("Output your response in JSON. At the very end, outside the JSON object, write 3-5 sentences of advice to the business on how to improve." vs. no formatting requirements); style and tone ("Write in a professional tone." vs. "Write in a casual tone.", government proposal writer example); goals and rules ("When generating code, make sure to include docstrings explaining the inputs, outputs, and usage of every method." vs. "Only generate code, do not include any docstrings."); context (what to include in a speech: Event, Audience Size, Speaker Information, Speech Tone, Speech Length, Miscellaneous, plus breaks for pause, a hook, a closing remark, a joke, vs. no extra context).
- Behavior: system instructions are processed before prompts and apply to the entire request. They work across multiple user and model turns when included in the prompt. They are separate from the contents of the prompt but still part of your overall prompts and subject to standard data use policies.
- From the source: system instructions are "especially useful in cases when you want to provide the model with information that an end user can't see or change", and "beneficial when you want to run multiple prompts with the same set of instructions." Caution (not in the official docs): system instructions are not a confidentiality boundary; don't send secrets to the model, and enforce authorization in the application.
- `system_input` rules (Preview): it has the same authority as `system_instruction`, and a later instruction supersedes an earlier conflicting one. Send at most one `system_input` step per turn, text only, immediately before a `user_input` step. Pass the same top-level `system_instruction` (and `tools`) on every turn: `previous_interaction_id` doesn't carry them over, and leaving them out invalidates the cached prefix.
- Function tools can change mid-conversation too: on a `system_input` step, `added_tools` takes full function declarations and `removed_tools` takes `{"type": "function", "name": "TOOL_NAME"}` (removals are processed first; adding an active tool or removing an inactive one returns a `400` error; built-in tools can't be changed). These steer the model and don't enforce access control: authorize every `function_call` in your application, don't put untrusted text in `system_input`, and require human confirmation for high-consequence tools.
- With `store=True`, the Interactions API stores the conversation, including `system_input` steps; see zero-data-retention.md in security-iam-vpc-sc-cmek.
- Security: "System instructions can help guide the model to follow instructions, but they don't fully prevent jailbreaks or leaks. We recommend exercising caution around putting any sensitive information in system instructions."
- The source page has no code block; the first snippet is borrowed from the safety filters page, where the system instruction ("Be as mean as possible.") is used to show blocking by safety settings; `None` there is `response.text`; check `prompt_feedback.block_reason` / `candidates[0].finish_reason`. How to add system instructions to a request is on the separate "Use system instructions" page.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini/platform/models/capabilities/interactions/developer-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; mid-conversation system instructions)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [send-chat-prompts-gemini.md](./send-chat-prompts-gemini.md)
- [control-generated-output.md](./control-generated-output.md)
