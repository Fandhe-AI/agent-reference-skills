---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket
---

# Get started with Gemini Live API using WebSockets

Tutorial that connects to Gemini Live API over WebSockets. You build a real-time multimodal app with a vanilla JavaScript frontend and a Python server (`server.py`) that handles authentication and acts as a WebSocket proxy between the client and Gemini Live API.

## Signature / Usage

### Clone the demo app

Prerequisites: Git and Python 3.

Adapted (not in the official docs): checks out the commit the page was checked against (Notes).

```bash
git clone https://github.com/GoogleCloudPlatform/generative-ai.git &&
cd generative-ai &&
git -c advice.detachedHead=false checkout dd197f1e2f2df59514a76854d19e832541533c19 &&
cd gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-demo-app
```

### Run the backend server

```bash
pip3 install -r requirements.txt
```

```bash
gcloud auth application-default login
```

```bash
python3 server.py
```

### Connect from the frontend

`geminilive.js` handles the WebSocket connection to the backend:

Adapted (not in the official docs): `client.connect(accessToken)` became `client.connect()` (Notes).

```javascript
const client = new GeminiLiveAPI(proxyUrl, projectId, model);
client.addFunction(toolInstance); // Add custom tools
client.connect();
```

Open http://localhost:8000, enter your project ID in the **Project ID** field, and click **Connect**.

## Notes

- Project structure (from the source): `server.py` (WebSocket proxy + HTTP server), `requirements.txt` (Python dependencies), and under `frontend/`: `index.html` (UI), `geminilive.js` (Gemini API client), `mediaUtils.js` (Audio/video streaming), `tools.js` (Custom tool definitions), `script.js` (App logic).
- Interactions: text input (**Send**), voice input (**Start mic**), video input (**Start camera**); Gemini responds using audio.
- The backend `server.py` "handles the authentication and acts as a WebSocket proxy". The Live API reference states that Gemini Live API "only provides server to server authentication and isn't recommended for direct client use" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api).
- The demo app is on GitHub, not part of the docs; review it before running.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source calls `client.connect(accessToken)` without defining `accessToken`; the demo's `geminilive.js` (GoogleCloudPlatform/generative-ai commit `dd197f1`) defines `connect()` with no parameter, and `server.py` holds the Google Cloud credentials (Application Default Credentials), so the browser gets no token.
- Adapted from the official docs: the source clones the default branch; the example checks out `dd197f1e2f2df59514a76854d19e832541533c19` (https://github.com/GoogleCloudPlatform/generative-ai/commit/dd197f1e2f2df59514a76854d19e832541533c19, the commit the `geminilive.js` / `server.py` notes above were checked against), so later changes upstream do not change what runs.

## Related

- [get-started-sdk.md](./get-started-sdk.md)
- [live-api-reference.md](./live-api-reference.md)
- [start-manage-session.md](./start-manage-session.md)
