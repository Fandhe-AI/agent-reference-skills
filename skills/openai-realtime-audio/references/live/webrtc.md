# GPT-Live with WebRTC

Connect a browser to GPT-Live over WebRTC. Audio travels on negotiated media tracks; a data channel carries JSON events. The browser creates an SDP offer and your server exchanges it for an answer with `POST /v1/live/sessions`.

## Signature / Usage

Server (Node.js, `openai` SDK with Live support):

```javascript
const result = await client.live.create({
  session: {
    model: "gpt-live-1.2",
    instructions:
      "Be concise. Delegate requests needing current information to the backend, which can search the web.",
    delegation: {
      type: "responses",
      responses: {
        model: "gpt-6-luna",
        instructions:
          "Use web search when current facts are needed. Return concise, grounded results for a spoken conversation.",
        tools: [{ type: "web_search" }],
        tool_choice: "auto",
      },
    },
  },
  transport: { type: "webrtc", sdp: request.body.sdp },
});
response.status(201).json(result);
```

Browser (connection core):

```javascript
const stop = document.createElement("button");
stop.textContent = "End conversation";
stop.disabled = true;
const audio = new Audio();
audio.autoplay = true;
audio.controls = true;

let events;

let microphone;

let closeTimeout;
let ready = false;
const status = document.createElement("p");
// Abridged: the official cleanup() also stops microphone tracks and closes
// the data channel and peer connection.
function cleanup() { clearTimeout(closeTimeout); }
const connection = new RTCPeerConnection();
connection.addEventListener("track", (event) => {
  audio.srcObject = new MediaStream([event.track]);
});
microphone = await navigator.mediaDevices.getUserMedia({ audio: true });
for (const track of microphone.getAudioTracks()) {
  connection.addTrack(track, microphone);
}

// Create the event channel before creating the SDP offer.
events = connection.createDataChannel("oai-events");
events.addEventListener("message", ({ data }) => {
  const event = JSON.parse(data);
  if (event.type === "session.started") { ready = true; stop.disabled = false; }
  else if (event.type === "session.closed") {
    console.log("Final session usage", event.usage);
    status.textContent = "Conversation ended.";
    cleanup();
  }
});

const offer = await connection.createOffer();
await connection.setLocalDescription(offer);
// ...wait for ICE gathering to complete, then:
const response = await fetch("/api/session", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ sdp: connection.localDescription.sdp }),
});
const result = await response.json();
await connection.setRemoteDescription({ type: "answer", sdp: result.transport.sdp });
// The HTTP request started this session. Do not send session.start here.

stop.addEventListener("click", () => {
  if (!ready || !events || events.readyState !== "open") return;
  stop.disabled = true;
  // The session.closed handler is already registered. Keep media and events
  // alive while pending work drains; only clean up after the final event.
  events.send(JSON.stringify({ type: "session.close" }));
  closeTimeout = setTimeout(() => {
    status.textContent = "Incomplete finalization: no session.closed event.";
    cleanup();
  }, 15_000);
});
```

Response (HTTP 201):

```json
{
  "session": { "id": "live_123" },
  "transport": { "type": "webrtc", "sdp": "<SDP answer>" }
}
```

### Use Instant Connect

The application can prepare a WebRTC connection when the user might want to start a Live session. If they actually start the session, the browser applies the saved SDP answer without another HTTP request. Include `session` to start automatically when the client connects (by default the client receives instructions and input history in `session.started`; no webhook needed). Omit `session` to start from your server, which needs a project API key, a webhook subscription, and a sideband WebSocket (see [server-controls.md](./server-controls.md)).

1. Create the peer connection and data channel, but skip microphone access for now. Register message and disconnect handlers.
2. Call `addTransceiver("audio")` to include audio in the offer without a microphone track, and save the returned transceiver's `sender`.
3. Create the SDP offer, set the local description, wait for ICE candidate gathering, and send `localDescription.sdp` to your server. Keep the peer connection open.
4. On your server, replace `POST /v1/live/sessions` with `POST /v1/live/connections` at `https://api.openai.com`, using a key with Live API write access, `Content-Type: application/json`, one JSON object in the body, and no query parameters. For automatic startup, include `model` in the session configuration.

```json
{
  "transport": { "type": "webrtc", "sdp": "<browser SDP offer>" },
  "session": { "model": "gpt-live-1.1" }
}
```

If your key belongs only to an organization, you must include `session`. Use the optional `app` object for webhook metadata. For a pre-negotiated data channel, include its ID in `transport` on creation and refresh.

OpenAI returns `201 Created` with a connection ticket:

```json
{
  "id": "<connection ID>",
  "expires_at": 1800000000,
  "transport": { "type": "webrtc", "sdp": "<server SDP answer>" }
}
```

On your server, save `id` and `expires_at` (Unix seconds) for refreshes, return `transport.sdp` only to the client that made the offer, and set `Cache-Control: private, no-store`. In the application, keep `result.transport.sdp` in memory and skip the `result.session.id` lookup: the ticket has no session ID. If the user cancels, close the peer connection.

When the user starts the conversation, call `setRemoteDescription` on the original peer connection with `type` `"answer"` and the saved answer; ICE connectivity checks activate the ticket. At the same time request microphone access with `getUserMedia` and call `sender.replaceTrack(track)`; if the attempt already ended or `replaceTrack` fails, call `track.stop()`. For automatic startup with the default event settings, wait for `session.started` on the data channel before sending commands, read `session.id` from it, and don't send `session.start`.

If the ticket is about to expire, refresh it with `POST /v1/live/connections/{id}` and a key from the same project (for a ticket owned directly by an organization, a key scoped to that organization). Resend an SDP offer and all settings you want to keep: omitting `app` clears its metadata, and omitting `session` on a project ticket switches to server startup.

| Response | What to do |
|----------|------------|
| `200 OK` | Keep the original peer connection, ticket ID, and answer. Save the new `expires_at`. OpenAI ignores the new offer. |
| `201 Created` | Save the replacement ticket. Use its answer with the peer connection that made the refresh offer. |

## Options / Props

| Item | Description |
|------|-------------|
| `POST /v1/live/sessions` body | `session` (config) and `transport: { type: "webrtc", sdp }` |
| `POST /v1/live/connections` body | Instant Connect: `transport: { type: "webrtc", sdp }`, optional `session` and `app`; returns `201 Created` with a connection ticket |
| `POST /v1/live/connections/{id}` | Refresh a ticket (`200 OK` or `201 Created`) |
| Data channel label | `oai-events` |
| Video (`gpt-live-1.2`) | Send H.264 video with microphone audio in `transport.sdp`; call `connection.addTransceiver("video", { direction: "sendonly" })` before `createOffer()` |
| Prerequisites | Project API key with GPT-Live access; Node.js 22.6+ for the Node example; browser with microphone permission on HTTPS or localhost |

## Notes

- Updated 2026-12-23: the example uses `gpt-live-1.2` with the `gpt-6-luna` backend, following the current official guides.
- Connection sequence: request microphone from a user action and add tracks; create the data channel and register listeners before the SDP offer; set local description and wait for ICE gathering; server posts `session` + `transport` to OpenAI; apply the SDP answer and wait for `session.started` before sending commands. This is the `POST /v1/live/sessions` flow; for Instant Connect see the section above.
- Browser snippet is an abridged excerpt of the official browser example (voice-webrtc guide); the original also handles cleanup, the 10 s ICE-gathering timeout, status text, and a 15 s fallback when session.closed does not arrive.
- Do not send `session.start` on the data channel; the HTTP request starts the session. With Instant Connect the ticket request does not start the session: ICE activation does, and if `session` was omitted the server sends `session.start` over the sideband.
- Creating a WebRTC session bills 15 seconds of voice duration during initialization, credited against duration charges once the session runs (not an extra 15 seconds).
- WebRTC negotiates the audio format via SDP, so omit `audio.format` from session configuration. Do not send `session.input_audio.append` or expect `session.output_audio.delta` on the data channel.
- Data channel carries transcript deltas, session commands, and nested `response.event` messages.
- End with `session.close` and keep receiving until `session.closed` before closing the peer connection and microphone tracks; if the connection fails or times out first, final usage is unconfirmed.
- Treat the session ID as opaque and preserve it unchanged, including its prefix.
- Keep the API key and session configuration on the trusted server. The example server is local-only; protect `/api/session` with authentication, authorization, request limits, and HTTPS before exposing it.
- To reduce startup latency, the docs point to a "WebRTC with WARP" guide.
- This page is the GPT-Live variant; the Realtime API WebRTC flow (`/v1/realtime/calls`) is a different API.
- Share video (`gpt-live-1.2`): negotiate the video transceiver before the offer (the camera stays closed); after `session.started`, request camera access from a user action and call `sender.replaceTrack(videoTrack)`; to stop, `sender.replaceTrack(null)` and stop only the camera track. If the original offer had only audio and data, start a new session with video in the offer. Screen (`getDisplayMedia`) and canvas (`captureStream`) sources use the same sender.
- GPT-Live samples and resizes frames: brief movements or small text can be missed. Stopping does not remove earlier images, and recent buffered frames can still reach a delegation; tell the model with `session.instructions.append` (`delegation_id: null`) when sharing stops or resumes.
- Video troubleshooting: the offer includes `m=video` with H.264, the answer accepts incoming video, `sender.track` is live, and outbound video bytes increase. If camera access is denied, continue by voice.
- The official Instant Connect request example uses `gpt-live-1.1` and is kept verbatim.
- Instant Connect tickets incur no voice duration charges until startup (see [costs.md](./costs.md)). With Instant Connect a successful ticket request only prepares the connection; startup can still fail when the application connects. If OpenAI rejects startup, it tries to send a JSON message with `type` `"error"` on the data channel (`error.code`, `error.message`; for `invalid_model`, correct the model before retrying).
- Source: https://developers.openai.com/api/docs/guides/voice-webrtc (share video section fetched 2026-12-23; Instant Connect section fetched 2026-12-26)

## Related

- [Overview](./overview.md)
- [WebSockets](./websocket.md)
- [Sessions](./sessions.md)
- [Server-side controls](./server-controls.md)
