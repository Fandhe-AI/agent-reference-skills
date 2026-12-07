# media

| Name | Description | Path |
| --- | --- | --- |
| Image & video overview | Generate and edit images and videos: image editing with up to 5 reference images, video from text or stills, and video editing. | [imagine-overview.md](./imagine-overview.md) |
| Image understanding | Images as input (`input_image`) so the model considers image context when generating responses. | [image-understanding.md](./image-understanding.md) |
| Image generation | Generate images from text prompts with batch generation, aspect ratio, resolution and quality control. | [image-generation.md](./image-generation.md) |
| Image editing | Edit an existing image by providing a source image with your prompt. | [image-editing.md](./image-editing.md) |
| Multi-image editing | Use up to five source images in one edit; the output aspect ratio follows the first image unless `aspect_ratio` is set. | [multi-image-editing.md](./multi-image-editing.md) |
| Image prompting guide | Prompt writing for `grok-imagine-image-2.0` stills, distinguishing generation from editing; subject fidelity is the key criterion. | [image-prompting-guide.md](./image-prompting-guide.md) |
| Video overview | Grok video models that turn references, stills, clips or prompts into video with generated audio; requests are asynchronous and polled. | [video-overview.md](./video-overview.md) |
| Video generation | Generate videos from text prompts with configurable duration, aspect ratio and resolution; native 1080p on `grok-imagine-video-1.5`. | [video-generation.md](./video-generation.md) |
| Image-to-video | Animate a still image into a video with an optional prompt; native 1080p on `grok-imagine-video-1.5`. | [video-image-to-video.md](./video-image-to-video.md) |
| Reference-to-video | Guide generated video with reference images or a preset voice without locking the first frame; keyframes on `grok-imagine-video-1.5`. | [video-reference-to-video.md](./video-reference-to-video.md) |
| Video editing | Edit an existing video by providing a source video with your prompt. | [video-editing.md](./video-editing.md) |
| Video extension | Extend an existing video with a prompt, continuing seamlessly from the last frame of the input. | [video-extension.md](./video-extension.md) |
| Files API integration (image & video) | Image and video API integration with the Files API for inputs (`file_id`) and outputs (storage, public URLs). | [imagine-files.md](./imagine-files.md) |
| Referencing files as input | Use a `file_id` from Files API storage anywhere a public URL or base64 image or video is accepted. | [imagine-files-inputs.md](./imagine-files-inputs.md) |
| Persisting generated output | Use `storage_options` to save generated assets to Files storage, optionally with a permanent public URL. | [imagine-files-outputs.md](./imagine-files-outputs.md) |
| Voice overview | The Grok Voice APIs: Speech to Speech, Text to Speech, Speech to Text and Custom Voices, with sub-second latency. | [voice-overview.md](./voice-overview.md) |
| Speech to Speech | Real-time bidirectional voice over WebSocket (`wss://api.x.ai/v1/realtime`) for voice assistants and phone agents. | [speech-to-speech.md](./speech-to-speech.md) |
| Speech to Speech: tools | Tools for voice agents in `session.update`: collections search, web search, X search, remote MCP and function tools. | [speech-to-speech-tools.md](./speech-to-speech-tools.md) |
| Speech to Speech prompting guide | Structure of the system prompt (`instructions`) for Grok Realtime, which controls what the agent says. | [speech-to-speech-prompting-guide.md](./speech-to-speech-prompting-guide.md) |
| Speech to Speech: SIP phone calls | Route PSTN, contact-center or PBX calls into a Speech to Speech session via SIP, signed webhooks and WebSocket. | [speech-to-speech-sip.md](./speech-to-speech-sip.md) |
| Ephemeral tokens | Short-lived tokens for client-side apps connecting to Speech to Speech from browsers or mobile, without exposing the API key. | [ephemeral-tokens.md](./ephemeral-tokens.md) |
| Text to Speech | Convert text to spoken audio with `POST /v1/tts`, with speech tags and output formats from MP3 to mu-law. | [text-to-speech.md](./text-to-speech.md) |
| Streaming TTS (WebSocket) | Real-time TTS over `wss://api.x.ai/v1/tts`, streaming text deltas in and base64 audio chunks out. | [text-to-speech-streaming.md](./text-to-speech-streaming.md) |
| Speech to Text | Transcribe audio with `POST /v1/stt` or stream over WebSocket; 15 formats, word timestamps, multichannel and redaction. | [speech-to-text.md](./speech-to-text.md) |
| Custom voices | Clone a voice from a reference clip of up to 120 seconds for use in TTS and Speech to Speech. | [custom-voices.md](./custom-voices.md) |
