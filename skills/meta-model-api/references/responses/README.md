# responses

| Name | Description | Path |
| --- | --- | --- |
| Create and state | `client.responses.create()` (`POST /v1/responses`); the server can keep state through `previous_response_id`. | [create-and-state.md](./create-and-state.md) |
| Responses streaming | Stream a response with the SDK helper or with `stream=True`. | [streaming.md](./streaming.md) |
| Web search | The built-in `web_search` tool runs searches server-side and returns `url_citation` annotations. Responses API only. | [web-search.md](./web-search.md) |
| Function tools | Function tools on the Responses API, as used by the `metacua` computer-use backend. | [function-tools.md](./function-tools.md) |
| Reasoning replay | How reasoning carries across turns: stored by the server, or replayed by a client that uses `store: false`. | [reasoning-replay.md](./reasoning-replay.md) |
| Input tokens | `POST /v1/responses/input_tokens` counts the input tokens of a request without generating anything. | [input-tokens.md](./input-tokens.md) |
| Agent loop | A client-held conversation loop with one tool per turn, from the legal agent workshop. | [agent-loop.md](./agent-loop.md) |
