---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api
---

# Gemini Live API overview

Gemini Live API enables low-latency, real-time voice and video interactions with Gemini. It processes continuous streams of audio, video, or text to deliver immediate, human-like spoken responses. Live avatars add the option to interact with a human-like icon that synchronizes with the speech responses.

## Signature / Usage

### Get started

Select the guide that matches your development environment.

Adapted (not in the official docs): the SDK demo's `gemini_live.py` lines 143-146, dedented, at the commit pinned in [get-started-sdk.md](./get-started-sdk.md). It cannot run alone: it belongs inside that file's `start_session`, which defines these four functions (Notes).

```python
send_audio_task = asyncio.create_task(send_audio())
send_video_task = asyncio.create_task(send_video())
send_text_task = asyncio.create_task(send_text())
receive_task = asyncio.create_task(receive_loop())
```

- Gen AI SDK tutorial (recommended for ease of use): see [get-started-sdk.md](./get-started-sdk.md).
- WebSocket tutorial (raw protocol control): see [get-started-websocket.md](./get-started-websocket.md).
- ADK tutorial (Agent Development Kit Streaming for voice and video): https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-adk

## Options / Props

### Technical specifications

| Category | Details |
|---|---|
| Input modalities | Audio (raw 16-bit PCM audio, 16kHz, little-endian), images/video (JPEG 1FPS), text |
| Output modalities | Conversational models: audio (raw 16-bit PCM audio, 24 kHz, little-endian), with optional text transcripts when audio transcription is enabled. `gemini-transcribe-live-1`, `gemini-3.5-transcribe-live` and `gemini-robotics-er-2-streaming-preview`: text only |
| Video (live avatars) | Video (mp4) |
| Protocol | Stateful WebSocket connection (WSS) |

### Supported models

| Model ID | Availability | Use case | Key features |
|---|---|---|---|
| [`gemini-3.8-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live) | Generally available | **Recommended**. Low-latency voice agents. Supports seamless multilingual switching. | - Native audio - Audio transcriptions - Voice activity detection - Affective dialog - Proactive audio - Tool use - Live avatar |
| [`gemini-live-2.5-flash-native-audio`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api) | Generally available | **Recommended**. Low-latency voice agents. Supports seamless multilingual switching and emotional tone. | - Native audio - Audio transcriptions - Voice activity detection - Affective dialog - Proactive audio - Tool use |
| [`gemini-transcribe-live-1`](https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1) | Generally available | **Recommended**. Speech-to-text only. Real-time captioning, dictation, and call transcription with improved 8 kHz telephony and alphanumeric accuracy. Returns text, not audio, so it doesn't hold a conversation. | - Interim and final transcripts - Automatic language detection with code-switching and returned BCP-47 language codes - Utterance-level timestamps - Custom vocabulary biasing - Continuous streaming with session resumption |
| [`gemini-3.5-transcribe-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe) | Generally available | Speech-to-text only. Real-time captioning, dictation, and call transcription. Returns text, not audio, so it does not hold a conversation. | - Interim and final transcripts - Automatic language detection with code-switching - Utterance-level timestamps - Custom vocabulary biasing |
| [`gemini-robotics-er-2-streaming-preview`](https://docs.cloud.google.com/gemini/platform/models/gemini/robotics-er-2-streaming) | Preview | Robotics. Embodied reasoning over streamed camera frames and audio. Returns text, not audio. | - Text output - Function calling - Grounding with Google Search - Thinking controls |

## Notes

- Key features listed by the source: high audio quality (natural, realistic-sounding speech across multiple languages); prebuilt and custom voices (30 prebuilt HD voices or replicate a custom voice per session); multilingual support (converse in 24 supported languages); barge-in (users can interrupt the model at any time); affective dialog (adapts response style and tone to match the user's input expression); tool use (function calling and Google Search); audio transcriptions (text transcripts of both user input and model output); proactive audio (control when the model responds and in what contexts).
- Adapted from the official docs: the overview page has no code block. Snippet taken from https://github.com/GoogleCloudPlatform/generative-ai/blob/dd197f1e2f2df59514a76854d19e832541533c19/gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-python-sdk-demo-app/gemini_live.py. Source inconsistency: the Gen AI SDK tutorial's block (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-sdk) runs `asyncio.gather(send_audio(), send_video(), receive_responses())`, but that file has no `receive_responses` and no `gather`.
- AI coding assistants: the Gemini Live API agent skill `gemini-live-api` is installed from the `google/skills` GitHub repository with `npx skills add google/skills --skill gemini-live-api`.
- Example use cases listed in the source: branded corporate ambassadors, e-commerce and retail, gaming, next-gen interfaces (robotics, smart glasses, vehicles), healthcare navigation, financial services triage, education.
- For transcription as the end goal rather than as a side channel of a conversation, the source points to Gemini Transcribe 1 and Gemini 3.5 Transcribe.
- Text output differs by model (see Output modalities). The source's Output modalities row names only the two transcription models as text only; `gemini-robotics-er-2-streaming-preview` is added from its Supported models row ("Returns text, not audio"). The `start-manage-session.md` Notes cover `response_modalities`.
- Partner integrations over WebRTC: Daily, LiveKit, Twilio, Voximplant. A LiveKit and ADK reference architecture (Orchestrator agent routing to sub-agents with `transferAgent`) is on GitHub: `GoogleCloudPlatform/generative-ai`, `gemini/multimodal-live-api/livekit-adk`.
- This is Google's Gemini Live API on Agent Platform (formerly Vertex AI); the Gemini Developer API Live API is covered by the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api (retrieved 2026-11-21; Output modalities and Supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [live-api-reference.md](./live-api-reference.md)
- [start-manage-session.md](./start-manage-session.md)
- [send-audio-video-streams.md](./send-audio-video-streams.md)
- [configure-language-voice.md](./configure-language-voice.md)
- [configure-gemini-capabilities.md](./configure-gemini-capabilities.md)
