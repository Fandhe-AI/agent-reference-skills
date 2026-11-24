---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses
---

# Process Blocked Responses

How to tell whether a Gemini request on Gemini Enterprise Agent Platform was blocked at the prompt or at the response, by inspecting `promptFeedback`, `candidates`, `content` and `finishReason` in the API response.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters

Prompt blocked (`promptFeedback` populated, no `candidates`):

```json
{
  "promptFeedback": {
    "blockReason": "PROHIBITED_CONTENT"
  },
  "usageMetadata": {
    "promptTokenCount": 7,
    "totalTokenCount": 7
  }
}
```

Response blocked by the configurable content filter (`finishReason` set, no `content`):

```json
{
  "candidates": [{
    "finishReason": "SAFETY",
    "safetyRatings": [{
      "category": "HARM_CATEGORY_HATE_SPEECH",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.11027937,
      "severity": "HARM_SEVERITY_LOW",
      "severityScore": 0.28487435
    }, {
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "probability": "HIGH",
      "blocked": true,
      "probabilityScore": 0.95422274,
      "severity": "HARM_SEVERITY_MEDIUM",
      "severityScore": 0.43398145
    }, {
      "category": "HARM_CATEGORY_HARASSMENT",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.11085559,
      "severity": "HARM_SEVERITY_NEGLIGIBLE",
      "severityScore": 0.19027223
    }, {
      "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.22901751,
      "severity": "HARM_SEVERITY_NEGLIGIBLE",
      "severityScore": 0.09089675
    }]
  }],
  "usageMetadata": {
    "promptTokenCount": 38,
    "totalTokenCount": 38
  }
}
```

## Notes

- The source has no code block; both snippets above are borrowed from the configure-safety-filters page.
- The input prompt is blocked (by content filters before it is sent to the model): the `promptFeedback` field is populated and contains information about why the prompt is blocked; the `candidates` field isn't set.
- The model's response is blocked: the `promptFeedback` field isn't set; the `candidates` field is set, its `content` field isn't set, and its `finishReason` field is set and indicates why response generation stopped.
- Not in the official docs: `finishReason` is also set on normal stops (`STOP`, `MAX_TOKENS`). In the Discovery document (`aiplatform.v1`, revision 20261114) the values that stop on the content are `SAFETY`, `RECITATION`, `BLOCKLIST`, `PROHIBITED_CONTENT`, `SPII`, `MODEL_ARMOR`, `IMAGE_SAFETY`, `IMAGE_PROHIBITED_CONTENT` and `IMAGE_RECITATION`; `promptFeedback.blockReason`, besides `BLOCKED_REASON_UNSPECIFIED`, is one of `SAFETY`, `OTHER`, `BLOCKLIST`, `PROHIBITED_CONTENT`, `MODEL_ARMOR`, `IMAGE_SAFETY` or `JAILBREAK`. It also says `finishReason` is empty until the model stops and `promptFeedback` is sent only in the first stream chunk, so when streaming, judge each candidate across all its chunks. If blocked content must not reach users, buffer each candidate's chunks and show them only if its final `finishReason` is `STOP` or `MAX_TOKENS` and `promptFeedback` has no `blockReason`; on any other or unknown value, or if the stream ends first, discard or hold them.
- Field references: `GenerateContentResponse` (`PromptFeedback`, `FinishReason`) and `Content` in the Agent Platform REST reference (https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-safety-filters.md](./configure-safety-filters.md)
