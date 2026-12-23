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

To continue, replace the `response.completed` branch so that it sends one delta, then closes after the second response:

Adapted (not in the official docs): a guard sends the follow-up only once.

```js
// Outside the message handler
let continued = false

// Inside the message handler, in place of the official `response.completed` branch
if (event.type === "response.completed") {
  if (continued) {
    socket.close()
  } else {
    continued = true
    const responseID = event.response.id

    socket.send(
      JSON.stringify({
        type: "response.create",
        previous_response_id: responseID,
        input: "And in one word?",
      }),
    )
  }
}
```

## Notes

- Adapted from the official docs: the docs send the next turn from the `response.completed` handler without a condition. The follow-up also ends with `response.completed`, so that code would keep sending billed requests. Send each further turn only on new user input or under a condition that ends.
- Go uses `wss://opencode.ai/inference/go/openai/v1/responses` with a Go model.
- Both `Authorization` and `x-opencode-session` are required at the handshake, so a browser `WebSocket` cannot connect.
- Wait for `response.completed`, `response.failed`, or `response.incomplete` before the next turn. A new connection starts without context: send a full frame with the earlier input.
