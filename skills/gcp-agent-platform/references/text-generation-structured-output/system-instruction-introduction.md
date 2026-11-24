---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction
---

# System instructions: introduction and best practices

System instructions are a set of instructions that the model processes before it processes prompts. Use them to tell the model how to behave and respond, for example a persona to adopt, contextual information and formatting instructions. This page describes what they are and how to write effective ones; the separate "Use system instructions" page shows how to add them to a request.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters (a request that sets `system_instruction` in `GenerateContentConfig` with the Google Gen AI SDK for Python). Set `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION` and `GOOGLE_GENAI_USE_ENTERPRISE=True` first, as in [send-chat-prompts-gemini.md](./send-chat-prompts-gemini.md), so the client uses Agent Platform (not in the official docs for this page):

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

## Notes

- Use cases with example system instructions from the source: persona or role ("You are a bot, tasked with teaching college students about how to write a paper about a given subject." vs. helping primary school students); output format ("Output your response in JSON. At the very end, outside the JSON object, write 3-5 sentences of advice to the business on how to improve." vs. no formatting requirements); style and tone ("Write in a professional tone." vs. "Write in a casual tone.", government proposal writer example); goals and rules ("When generating code, make sure to include docstrings explaining the inputs, outputs, and usage of every method." vs. "Only generate code, do not include any docstrings."); context (what to include in a speech: Event, Audience Size, Speaker Information, Speech Tone, Speech Length, Miscellaneous, plus breaks for pause, a hook, a closing remark, a joke, vs. no extra context).
- Behavior: system instructions are processed before prompts and apply to the entire request. They work across multiple user and model turns when included in the prompt. They are separate from the contents of the prompt but still part of your overall prompts and subject to standard data use policies.
- From the source: system instructions are "especially useful in cases when you want to provide the model with information that an end user can't see or change", and "beneficial when you want to run multiple prompts with the same set of instructions." Caution (not in the official docs): system instructions are not a confidentiality boundary; don't send secrets to the model, and enforce authorization in the application.
- Security: "System instructions can help guide the model to follow instructions, but they don't fully prevent jailbreaks or leaks. We recommend exercising caution around putting any sensitive information in system instructions."
- This page has no code block; the snippet is borrowed from the safety filters page, where the system instruction ("Be as mean as possible.") is used to show blocking by safety settings; `None` there is `response.text`; the block reason is in `prompt_feedback` / `candidates`. How to add system instructions to a request is on the separate "Use system instructions" page.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [send-chat-prompts-gemini.md](./send-chat-prompts-gemini.md)
- [control-generated-output.md](./control-generated-output.md)
