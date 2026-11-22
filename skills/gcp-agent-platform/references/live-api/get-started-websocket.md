---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket
---

# Get started with Gemini Live API using WebSockets

Tutorial that connects to Gemini Live API over WebSockets. You build a real-time multimodal app with a vanilla JavaScript frontend and a Python server (`server.py`) that handles authentication and acts as a WebSocket proxy between the client and Gemini Live API.

## Signature / Usage

### Clone the demo app

Prerequisites: Git and Python 3.

```bash
git clone https://github.com/GoogleCloudPlatform/generative-ai.git &&
cd generative-ai/gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-demo-app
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

```javascript
const client = new GeminiLiveAPI(proxyUrl, projectId, model);
client.addFunction(toolInstance); // Add custom tools
client.connect(accessToken); // Connect (token optional with proxy)
```

Open http://localhost:8000, enter your project ID in the **Project ID** field, and click **Connect**.

## Notes

- Project structure (from the source): `server.py` (WebSocket proxy + HTTP server), `requirements.txt` (Python dependencies), and under `frontend/`: `index.html` (UI), `geminilive.js` (Gemini API client), `mediaUtils.js` (Audio/video streaming), `tools.js` (Custom tool definitions), `script.js` (App logic).
- Interactions: text input (**Send**), voice input (**Start mic**), video input (**Start camera**); Gemini responds using audio.
- The backend `server.py` "handles the authentication and acts as a WebSocket proxy". The Live API reference states that Gemini Live API "only provides server to server authentication and isn't recommended for direct client use" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api).
- The demo app is on GitHub, not part of the docs; review it before running.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [get-started-sdk.md](./get-started-sdk.md)
- [live-api-reference.md](./live-api-reference.md)
- [start-manage-session.md](./start-manage-session.md)
