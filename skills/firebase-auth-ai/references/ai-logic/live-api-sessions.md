---
source: https://firebase.google.com/docs/ai-logic/live-api/sessions
---

# Live API session management

A Gemini Live API (**Preview**) *session* is a persistent connection with continuously streamed input and output. This page covers its limits, mid-session updates, context window compression, the *going away* notification, and resumption. To start a session, see [Gemini Live API](./live-api.md).

## Signature / Usage

### Add incremental content updates

Send text during a session, or establish or restore context. For longer contexts, a single summary message is recommended; for short contexts, send turn by turn.

```javascript
const turns = [{ type: "text", text: "Hello from the user!" }];

await session.send(
  turns,
  false // turnComplete: false
);

console.log("Sent history. Waiting for next input...");

// Define the new user query.
const newTurn = [{ type: "text", text: "And what is the capital of Germany?" }];

// Send the final query, CLOSING the turn (true) to trigger the model response.
await session.send(
    newTurn,
    true // turnComplete: true
);
console.log("Sent final query. Model response expected now.");
```

### Compress the context window

A sliding window discards or summarizes the oldest turns to keep the context within limits, which allows theoretically unlimited session duration. System instructions are never discarded.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

const liveModel = getLiveGenerativeModel(ai, {
  model: "GEMINI_LIVE_API_MODEL_NAME",
  // Enable context window compression.
  // (Optional) Configure the number of tokens in the context window that triggers the compression.
  generationConfig: {
    responseModalities: [ResponseModality.AUDIO],
    contextWindowCompression: {
      triggerTokens: 10000,
      slidingWindow: {
        targetTokens: 2000,
      },
    },
  },
});
```

With the Agent Platform Gemini API, the official example uses `new AgentPlatformBackend("us-central1")`.

### Detect that a session is about to end

A *going away* notification arrives about 60 seconds before the connection ends.

Adapted (not in the official docs): the bare `...` line, which is a syntax error, is turned into a comment.

```javascript
for await (const message of session.receive()) {
  switch (message.type) {

  // ...
  case "goingAwayNotice":
    console.log("Server going away. Time left:", message.timeLeft);
    break;
  }
}
```

### Resume a session

Resumption is disabled by default. Enable it by passing an empty resumption configuration to `connect`; the server then periodically sends updates with a handle.

```javascript
// Local variable to save the active session handle
let activeSessionHandle = null;

// Initialize the session. Passing an empty object requests the server to send SessionResumptionUpdate
let session = await liveModel.connect({});

// Start receiving responses
for await (const message of session.receive()) {
  // Process other received response types...

  // Check for new session handles inside your message handling loop
  if (message.type === 'sessionResumptionUpdate') {
    if (message.resumable && message.newHandle) {
      activeSessionHandle = message.newHandle;
      console.log(`SessionResumptionUpdate: handle ${activeSessionHandle}`);
    }
  }
}

// The following are alternative options to resume a session. Choose only one.

// Option 1: Create and connect a session to resume with the saved handle
if (activeSessionHandle) {
  session = await liveModel.connect({
    handle: activeSessionHandle
  });
}

// Option 2: Resume the session directly on an existing session object
if (activeSessionHandle) {
  await session.resumeSession({
    handle: activeSessionHandle
  });
}
```

## Options / Props

### Session limits

Exceeding any limit terminates the connection.

| Limit | Value |
| --- | --- |
| Session context window | About 130k tokens |
| Audio-only session (without compression) | 15 minutes |
| Video + audio input (without compression) | 2 minutes |
| Connection length | About 10 minutes |
| Stored data rate | 25 tokens per second for audio, 258 tokens per second for video |

Rate limits are in [limits and specifications](./live-api-limits-and-specs.md).

### `contextWindowCompression`

| Field | Default | Minimum | Maximum |
| --- | --- | --- | --- |
| `triggerTokens` (context length that triggers compression) | 80% of the model's context window limit | 5,000 | About 130,000 |
| `slidingWindow.targetTokens` (tokens to keep) | 50% of `triggerTokens` (of the default value if `triggerTokens` is not set); must be less than `triggerTokens` | 0 | About 130,000 |

A very low `targetTokens` frees room but forgets older turns quickly; a value close to `triggerTokens` keeps more memory but compresses far more often. Discarding context causes temporary latency, so avoid frequent compression.

### How long session state is kept

| Situation | Window to resume |
| --- | --- |
| Before the connection time limit | Open a new connection with the handle when the *going away* notification arrives |
| Connection dropped early (for example WiFi to 5G) | About 10 minutes |
| After the connection ended, Gemini Developer API | 2 hours |
| After the connection ended, Agent Platform Gemini API | 24 hours |

### Mid-session updates by provider

| Update | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| Incremental content updates | `gemini-4-live`, `gemini-3.8-live` | `gemini-3.8-live` only |
| Update system instructions | Not supported | `gemini-3.8-live` only |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/live-api/sessions (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and could change in backwards-incompatible ways. `contextWindowCompression` and the session methods are marked beta in `@firebase/ai` 3.2.0.
- Updating system instructions mid-session (by sending text content with the `system` role) is marked "Not yet supported for Web apps".
- In `@firebase/ai` 3.2.0, `timeLeft` is in seconds, `resumeSession` throws if the session was not connected with a resumption configuration, and `receive()` supports only one consumer at a time.
- The `@firebase/ai` 3.2.0 implementation defaults `send`'s `turnComplete` to `true`, although the doc comment in `ai-public.d.ts` says `false`. Pass it explicitly.
- In the resumption example, the `for await` loop ends when the connection closes (`receive()` in `@firebase/ai` 3.2.0), and the resumption code after it then runs. To resume earlier, leave the loop with `break` when you get a `goingAwayNotice`.
- `liveModel`, `session`, and `firebaseApp` come from your setup.

### Manual user activity signals

VAD is on by default. Turning it off to mark user turns yourself (for example push-to-talk) is not yet supported for Web apps; see [configuration](./live-api-configuration.md).

## Related

- [Gemini Live API](./live-api.md)
- [Live API configuration](./live-api-configuration.md)
- [Live API limits and specifications](./live-api-limits-and-specs.md)
