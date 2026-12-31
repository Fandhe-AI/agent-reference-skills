# samples

| Name | Description | Path |
| --- | --- | --- |
| Call the Web API and handle errors | Post a message over raw HTTP, JavaScript or Python, and handle the `ok` / `error` result. | [web-api-call-and-errors.md](./web-api-call-and-errors.md) |
| Fetch every item with cursor pagination | Collect a whole list by following `response_metadata.next_cursor` until it is empty. | [cursor-pagination.md](./cursor-pagination.md) |
| Retry after HTTP 429 | Wait for the number of seconds in `Retry-After`, then repeat the rate-limited call. | [rate-limit-retry.md](./rate-limit-retry.md) |
| Upload a file with the external upload flow | Get an upload URL, POST the bytes to it, then complete the upload to share the file in a channel. | [file-upload.md](./file-upload.md) |
| Receive Events API requests over HTTP | The pieces of an HTTP Request URL: the verification request, the challenge response, the signature check and an event payload. | [events-url-verification.md](./events-url-verification.md) |
| Connect with Socket Mode | Receive events over a WebSocket with an app-level token, acknowledging each envelope. | [socket-mode-connection.md](./socket-mode-connection.md) |
| Stream a reply with chat.startStream | Send an LLM response incrementally with `chat.startStream`, `chat.appendStream` and `chat.stopStream`. | [chat-streaming.md](./chat-streaming.md) |
