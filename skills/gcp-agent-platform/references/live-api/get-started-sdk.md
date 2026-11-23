---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-sdk
---

# Get started with Gemini Live API using the Gen AI SDK

Tutorial that connects to Gemini Live API with the Google Gen AI SDK for Python. You run a demo app with a FastAPI backend (WebSocket endpoint) that wraps `genai.Client` and a plain JavaScript frontend capturing audio and video.

## Signature / Usage

### Clone the demo app

Prerequisites: Git and Python 3.

Adapted (not in the official docs): checks out the commit the page was checked against (Notes).

```bash
git clone https://github.com/GoogleCloudPlatform/generative-ai.git &&
cd generative-ai &&
git -c advice.detachedHead=false checkout dd197f1e2f2df59514a76854d19e832541533c19 &&
cd gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-python-sdk-demo-app
```

### Configure environment variables

The only variable needed is the project ID. The start command under **Run the backend server** sets it, so this page has no `.env` step (Notes).

### Backend connection

The `GeminiLive` class in `gemini_live.py` wraps `genai.Client`:

Adapted (not in the official docs): the guide's block calls a `receive_responses()` that `gemini_live.py` does not define, so this is `gemini_live.py` lines 143-146 at the pinned commit, dedented. It cannot run alone: it belongs inside `start_session`'s `async with self.client.aio.live.connect(model=self.model, config=config) as session:` block (line 47), which defines these four functions (Notes).

```python
send_audio_task = asyncio.create_task(send_audio())
send_video_task = asyncio.create_task(send_video())
send_text_task = asyncio.create_task(send_text())
receive_task = asyncio.create_task(receive_loop())
```

### Run the backend server

```bash
pip3 install -r requirements.txt
```

```bash
gcloud auth application-default login
```

Adapted (not in the official docs): sets the project on the command instead of writing `.env`. Replace only the value after `=` with your Google Cloud project ID (Notes).

```bash
PROJECT_ID=PROJECT_ID python3 main.py
```

Then open http://localhost:8000 and click **Connect**.

## Notes

- Project structure (from the source): `main.py` (FastAPI server and WebSocket endpoint), `gemini_live.py` (Gemini Live API wrapper using Gen AI SDK), `requirements.txt` (Python dependencies), and under `frontend/`: `index.html` (User Interface), `main.js` (Application logic), `gemini-client.js` (WebSocket client for backend communication), `media-handler.js` (Audio/Video capture and playback), `pcm-processor.js` (AudioWorklet for PCM processing).
- The frontend sends base64-encoded media chunks to the backend and plays back audio responses. Interactions: text input (**Send**), voice input (**Start mic**), video input (**Start camera**); Gemini responds using audio.
- Authentication uses Application Default Credentials (`gcloud auth application-default login`) on the backend.
- The demo app is on GitHub, not part of the docs; review it before running.
- This uses the Agent Platform endpoint with ADC; Gemini Developer API keys belong to the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-sdk (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `echo "PROJECT_ID=PROJECT_ID" > .env` overwrites an existing `.env`, so this page omits the step that creates or overwrites it and sets `PROJECT_ID` for the one process. At startup, `main.py` at the pinned commit still calls `load_dotenv()` with no `override` (python-dotenv defaults to `override=False`), so an existing `.env` is loaded for variables not already set (such as `LOCATION`, `MODEL` and `PORT`). It then reads `os.getenv("PROJECT_ID", "your-gcp-project-id")`, so the value on the command wins over an exported `PROJECT_ID` and over `.env`.
- Adapted from the official docs: the source clones the default branch; the example checks out `dd197f1e2f2df59514a76854d19e832541533c19` (https://github.com/GoogleCloudPlatform/generative-ai/commit/dd197f1e2f2df59514a76854d19e832541533c19, the commit checked). At that commit the directory has `main.py`, `gemini_live.py`, `requirements.txt` and `frontend/` as listed above, `main.py` reads `PROJECT_ID` from the environment and serves on port 8000, and `gemini_live.py` (lines 143-146) starts `send_audio`, `send_video`, `send_text` and `receive_loop` with `asyncio.create_task`. Source inconsistency: the guide's block runs `asyncio.gather(send_audio(), send_video(), receive_responses())`, but the file has no `receive_responses` and no `gather`, so the example shows the file's four `create_task` lines instead.

## Related

- [get-started-websocket.md](./get-started-websocket.md)
- [configure-language-voice.md](./configure-language-voice.md)
- [configure-gemini-capabilities.md](./configure-gemini-capabilities.md)
