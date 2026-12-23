# Audio understanding

Send audio files or inline audio data as Responses API input; the model can analyze speech, music, and background sounds without a separate transcription step. Only GPT-6.3 Astra currently supports it.

## Signature / Usage

Upload a recording with `purpose` `user_data`:

```python
from pathlib import Path

from openai import OpenAI

client = OpenAI()
recording = client.files.create(file=Path("clip.mp3"), purpose="user_data")
print(recording.id)
```

Ask about the uploaded file:

```python
from openai import OpenAI

client = OpenAI()
audio_file_id = "file-abc123"

response = client.responses.create(
    model="gpt-6.3-astra",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_audio", "file_id": audio_file_id},
                {
                    "type": "input_text",
                    "text": "What interrupted the speaker? When did it happen, and what did they do next?",
                },
            ],
        }
    ],
)
print(response.output_text)
```

Or send it inline as a base64 data URL (replace the ellipsis with the complete base64 string):

```json
{ "type": "input_audio", "audio_url": "data:audio/mpeg;base64,..." }
```

## Options / Props

| File extension | Media type |
| --- | --- |
| `.wav` | `audio/wav` |
| `.mp3` | `audio/mpeg` |
| `.m4a` | `audio/mp4` |
| `.webm` | `audio/webm` |

## Notes

- Limits: each recording up to 20 minutes; 100 MiB per uploaded file or 50 MiB per inline data URL (including prefix and base64 encoding). Use the media type that matches the file format.
- Each request can include up to 64 MiB of decoded audio across all recordings, including audio from earlier turns and tool results (audio still in context via `previous_response_id` counts). A compressed file can fit the upload limit and still exceed this; `audio_too_large` means start a new conversation with fewer or shorter clips. Exceeding the audio limit causes the request to fail.
- Compaction can summarize audio with the rest of the conversation. A summary may omit detail such as tone or a quote, so keep or resend the relevant segment.
- Long calls: split into clips (start with four 15-minute clips for an hour), ask for timestamps relative to each clip, add the clip start time, and match speakers by known roles ("Speaker 1" can differ between clips). For a full transcript use file transcription.
- Prompt caching: keep the same instructions and recording first and the question last. The shared part needs at least 1,024 tokens. To cache through the recording, set `prompt_cache_options.mode` to `"explicit"` and add `"prompt_cache_breakpoint": { "mode": "explicit" }` to the audio item.
- Realtime, speech-to-text, and text-to-speech are covered by the `openai-realtime-audio` skill.
- Source: https://developers.openai.com/api/docs/guides/audio-understanding (Markdown twin, retrieved 2026-12-23; changelog entry Dec 11, 2026).

## Related

- [text](./text.md)
- [prompt-caching](./prompt-caching.md)
- [compaction](./compaction.md)
