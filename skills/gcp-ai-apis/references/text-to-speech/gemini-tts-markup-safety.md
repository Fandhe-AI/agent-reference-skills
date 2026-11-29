---
source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts
---

# Gemini-TTS markup tags and safety settings

Prompting controls and safety check settings for Gemini-TTS. Three levers control speech: the style prompt (the primary driver of the overall emotional tone and delivery), the text content, and bracketed markup tags (Preview) such as `[sigh]` for a specific, localized action or style modification. Safety filters for the Cloud Text-to-Speech API are set under `AdvancedVoiceOptions`.

## Signature / Usage

### Safety settings (Cloud Text-to-Speech API)

Some safety checks cannot be disabled; the thresholds of the 4 harm categories can be adjusted, and one or more categories can be set to block harmful content.

Adapted (not in the official docs): the official request repeats the `settings` key four times and has trailing commas; the `texttospeech` `v1` Discovery document defines `SafetySettings.settings` as an array of `SafetySetting`, so the four settings are one `settings` array.

```bash
PROJECT_ID=YOUR_PROJECT_ID
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "x-goog-user-project: $PROJECT_ID" \
  -H "Content-Type: application/json" \
-d '{
  "input": {
    "prompt": "Say the following in a curious way.",
    "text": "I am saying something that would otherwise be blocked by Gemini TTS."
  },
  "voice": {
    "languageCode": "en-us",
    "name": "Kore",
    "modelName": "gemini-3.1-flash-tts-preview"
  },
  "audioConfig": {
    "audioEncoding": "LINEAR16"
  },
  "advancedVoiceOptions": {
    "safetySettings": {
      "settings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "threshold": "BLOCK_LOW_AND_ABOVE"
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "threshold": "BLOCK_LOW_AND_ABOVE"
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "threshold": "BLOCK_LOW_AND_ABOVE"
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "threshold": "BLOCK_LOW_AND_ABOVE"
        }
      ]
    }
  }
}' \
  "https://texttospeech.googleapis.com/v1/text:synthesize" \
  | jq -r '.audioContent' | base64 -d | ffplay - -autoexit
```

## Options / Props

### Markup tags, Mode 1: Non-speech sounds (Preview)

| Tag | Behavior | Reliability | Guidance |
|---|---|---|---|
| `[sigh]` | Inserts a sigh sound. | High | The emotional quality of the sigh is influenced by the prompt. |
| `[laughing]` | Inserts a laugh. | High | For best results, use a specific prompt. e.g., a generic prompt may yield a laugh of shock, while "react with an amused laugh" creates a laugh of amusement. |
| `[uhm]` | Inserts a hesitation sound. | High | Useful for creating a more natural, conversational feel. |

### Markup tags, Mode 2: Style modifiers (Preview)

| Tag | Behavior | Reliability | Guidance |
|---|---|---|---|
| `[sarcasm]` | Imparts a sarcastic tone on the subsequent phrase. | High | This tag is a powerful modifier. It demonstrates that abstract concepts can successfully steer the model's delivery. |
| `[robotic]` | Makes the subsequent speech sound robotic. | High | The effect can extend across an entire phrase. A supportive style prompt (e.g., "Say this in a robotic way") is still recommended for best results. |
| `[shouting]` | Increases the volume of the subsequent speech. | High | Most effective when paired with a matching style prompt (e.g., "Shout this next part") and text that implies yelling. |
| `[whispering]` | Decreases the volume of the subsequent speech. | High | Best results are achieved when the style prompt is also explicit (e.g., "now whisper this part as quietly as you can"). |
| `[extremely fast]` | Increases the speed of the subsequent speech. | High | Ideal for disclaimers or fast-paced dialogue. Minimal prompt support needed. |

### Markup tags, Mode 3: Vocalized markup (adjectives) (Preview)

| Tag | Behavior | Reliability | Guidance |
|---|---|---|---|
| `[scared]` | The word "scared" is spoken, and the sentence adopts a scared tone. | High | Performance is highly dependent on text content. The phrase "I just heard a window break" produces a genuinely scared result. A neutral phrase produces a "spooky" but less authentic result. |
| `[curious]` | The word "curious" is spoken, and the sentence adopts a curious tone. | High | Use an inquisitive phrase to support the tag's intent. |
| `[bored]` | The word "bored" is spoken, and the sentence adopts a bored, monotone delivery. | High | Use with text that is mundane or repetitive for best effect. |

### Markup tags, Mode 4: Pacing and pauses (Preview)

| Tag | Behavior | Reliability | Guidance |
|---|---|---|---|
| `[short pause]` | Inserts a brief pause, similar to a comma (\~250ms). | High | Use to separate clauses or list items for better clarity. |
| `[medium pause]` | Inserts a standard pause, similar to a sentence break (\~500ms). | High | Effective for separating distinct sentences or thoughts. |
| `[long pause]` | Inserts a significant pause for dramatic effect (\~1000ms+). | High | Use for dramatic timing. For example: "The answer is... `[long pause]` ...no." Avoid overuse, as it can sound unnatural. |

### Safety support codes

| Support code | Safety category | Description |
|--------------|-----------------|-------------|
| `54702341` | Unspecified | Unspecified category. |
| `62263041` | Dangerous content | Potentially dangerous content. |
| `57734940` | Harassment | Harassment-related content. |
| `90789179` | Sexually explicit | Sexual or suggestive content. |
| `78610348` | Hate speech | Content containing hate speech. |

## Notes

- Markup tags are Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA products and features are available "as is" and might have limited support.
- Mode 1 tags are replaced by an audible non-speech vocalization and are not spoken; Mode 2 tags are not spoken but modify the delivery of the subsequent speech (scope and duration vary); Mode 3 tags are spoken as a word while also influencing the tone of the sentence. Warning from the source: "Because the tag itself is spoken, this mode is likely an undesired side effect for most use cases. Prefer using the Style Prompt to set these emotional tones instead." Mode 4 tags insert silence; standard punctuation also creates natural pauses.
- Key strategies from the source: keep the style prompt, text content and markup tags semantically consistent; use emotionally rich text; write specific, detailed prompts; always test a new tag or prompt combination before deploying to production, because a tag you assume is a style modifier might be vocalized.
- A blocked request returns a message such as "Cloud Text-to-Speech could not generate audio because the input text or prompt violates Vertex AI's usage guidelines. If you think this was an error, send feedback. Support codes: **62263041**"; the code maps to a safety category in the table above.
- Deprecated: "The legacy `relax_safety_filters` field is deprecated."
- Corrected from the official docs: the safety request repeats `"settings": {` four times inside `"safetySettings"`, each with a trailing comma after `"threshold": "BLOCK_LOW_AND_ABOVE",`; the `texttospeech` `v1` Discovery document defines `SafetySettings.settings` as an array of `SafetySetting`.
- Omitted: the source's Python safety sample, because it uses `texttospeech`, `client`, `synthesis_input`, `voice` and `audio_config` without defining them (the source's minimum version for safety settings is `google-cloud-texttospeech` 2.32.0). For safety settings in the Vertex AI API, the source points to https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/configure-safety-filters#api-examples.
- Source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [gemini-tts.md](./gemini-tts.md)
- [gemini-tts-multi-speaker.md](./gemini-tts-multi-speaker.md)
- [gemini-tts-vertex-ai.md](./gemini-tts-vertex-ai.md)
