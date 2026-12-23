---
source: https://opencode.ai/docs/console/api/responses-websocket/
---

# Responses WebSocket Turn

Send one Responses turn over a WebSocket with the `ws` package, then continue the conversation on the same connection.

```bash
npm install ws
```

```js
import WebSocket from "ws"

const apiKey = process.env.OPENCODE_API_KEY
if (!apiKey) throw new Error("Set OPENCODE_API_KEY before running this example.")

const socket = new WebSocket("wss://opencode.ai/inference/openai/v1/responses", {
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "x-opencode-session": "conversation-1",
  },
})

socket.on("open", () => {
  socket.send(
    JSON.stringify({
      type: "response.create",
      model: "gpt-6.1-sol",
      instructions: "Answer in one sentence.",
      input: "Say hi",
    }),
  )
})

socket.on("message", (data) => {
  const event = JSON.parse(data.toString())

  if (event.type === "keepalive") return
  if (event.type === "response.output_text.delta") process.stdout.write(event.delta)
  if (event.type === "response.completed") {
    console.log()
    console.log(event.response.id)
    socket.close()
  }
  if (event.type === "response.incomplete") {
    console.error(event.response.incomplete_details?.reason)
    socket.close()
  }
  if (event.type === "error" || event.type === "response.failed") {
    console.error(event)
    socket.close()
  }
})

socket.on("error", (error) => console.error(error))
```

To continue, remove `socket.close()` from the `response.completed` handler and send a delta there:

```js
const responseID = event.response.id

socket.send(
  JSON.stringify({
    type: "response.create",
    previous_response_id: responseID,
    input: "And in one word?",
  }),
)
```

## Notes

- Go uses `wss://opencode.ai/inference/go/openai/v1/responses` with a Go model.
- Both `Authorization` and `x-opencode-session` are required at the handshake, so a browser `WebSocket` cannot connect.
- Wait for `response.completed`, `response.failed`, or `response.incomplete` before the next turn. A new connection starts without context: send a full frame with the earlier input.
