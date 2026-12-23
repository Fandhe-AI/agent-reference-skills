---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/README.md
---

# Realtime voice commands

Run the browser relay, the LiveKit agent, and the Pipecat bot of the cookbook.

Do the [setup](./setup.md) first, and start from the cookbook checkout.

## Run the browser relay

```bash
cd 10_muse_realtime_voice/01_voice_relay_with_vision
pip install -r requirements.txt
export MODEL_API_KEY="<your Model API key>"
python relay.py
```

Then open `http://localhost:8080`. In a second terminal, check both modes against the live API:

```bash
python check.py
```

## Make a test recording

From `10_muse_realtime_voice/`:

```bash
python 01_voice_relay_with_vision/make_test_audio.py "What's on my desk?" my_question.wav
```

## LiveKit: install and run

In `10_muse_realtime_voice/04_livekit_and_pipecat/`:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/livekit/agents.git livekit-agents-src
python3 -m venv .venv-livekit
source .venv-livekit/bin/activate
python -m pip install -r requirements-livekit.txt
export MODEL_API_KEY="<your Model API key>"
```

Talk through this computer's microphone and speakers:

```bash
python livekit_agent.py console
```

Use client-side delegation:

```bash
CLIENT_DELEGATION=1 python livekit_agent.py console
```

Serve a LiveKit project:

```bash
export LIVEKIT_URL="wss://<your-project>.livekit.cloud"
export LIVEKIT_API_KEY="<key>"
export LIVEKIT_API_SECRET="<secret>"
python livekit_agent.py dev
```

## Pipecat: install and run

In the same folder, in a separate virtual environment:

```bash
git clone --depth 1 https://github.com/pipecat-ai/pipecat.git pipecat-src
python3.11 -m venv .venv-pipecat
source .venv-pipecat/bin/activate
python -m pip install -r requirements-pipecat.txt
export MODEL_API_KEY="<your Model API key>"
```

```bash
python pipecat_bot.py -t webrtc
```

Then open `http://localhost:7860/client`. For client-side delegation, stop the bot and run:

```bash
CLIENT_DELEGATION=1 python pipecat_bot.py -t webrtc
```

## Notes

- Replace the quoted placeholders with your own values, and keep them out of files that you commit.
- The relay listens on `127.0.0.1` and lets everyone in as one user. Add your own sign-in before you pass another `--host`; see [Server-side relay](../references/realtime-voice/server-side-relay.md).
- The clone commands take the current default branch, so a later run can get different code. The source names no release. Record the commit that works for you.
- On Linux, the LiveKit `console` mode needs the PortAudio library.
- LiveKit needs Python 3.10 or later, Pipecat 3.11 or later.
- Voice sessions are billed for connected time, silence included. Stop the process when you are done.
- The commands of `02_voice_coding_agent/` and `03_macos_voice_computer_use/` are left out: they run the Muse Code CLI and a native macOS app.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)
