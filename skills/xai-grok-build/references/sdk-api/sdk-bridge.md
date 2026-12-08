---
source: https://docs.grok.com/build/agents-window/sdk/bridge
---

# Grok Build SDK Bridge

The SDK Bridge is a small local server that embeds the TypeScript SDK and exposes the same agent surface over a stable Connect/protobuf protocol, for languages without a first-party SDK.

## Signature / Usage

```text
Your adapter  --(sdk.v1 Connect RPCs)-->  cursor-sdk-bridge  --(HTTPS)-->  Grok Build API
Your adapter  <--(tool and store callbacks)--  cursor-sdk-bridge
```

```bash
export CURSOR_API_KEY="your-key"
```

```bash
cursor-sdk-bridge --help
```

Prompt to point a Grok Build agent at the adapter build guide:

```text
Read https://github.com/cursor/sdk-bridge and follow the Agent: start here guide in the README. Build a thin Cursor SDK adapter in this repository's primary language. Cover codegen from proto/sdk/v1, bridge process lifecycle, streaming, errors, and callback servers.
```

## Options / Props

### When to use it

| Path | Use when |
| :--- | :--- |
| [TypeScript SDK](https://docs.grok.com/build/agents-window/sdk/typescript) | You're writing TypeScript or JavaScript. |
| [Python SDK](https://docs.grok.com/build/agents-window/sdk/python) | You're writing Python. |
| [SDK Bridge](https://github.com/cursor/sdk-bridge) | You need Go, Rust, Java, C#, or another language. |
| [Cloud Agents API](https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints) | You only need cloud agents over HTTP, with no local agent runtime. |

### Adapter shape

| Piece | Role |
| :--- | :--- |
| **Bridge manager** | Find or spawn the binary, complete the ready-line handshake, and shut it down. Allow attaching to an existing endpoint. |
| **Transport** | Connect over HTTP/1.1: unary POSTs and streamed responses, with bearer auth on every call. |
| **Client** | Low-level typed RPCs for agents, runs, models, and repositories. |
| **Agent and Run handles** | The public API: create, send, stream events, wait, and cancel. |
| **Errors** | Map Connect codes and `sdk.v1` error details onto exceptions or result types in your language. |
| **Callback servers** | Optional loopback servers so users can define custom tools and stores in your language. |

### Protocol (protobuf package `sdk.v1`)

| Proto | Role |
| :--- | :--- |
| `sdk_agent_service.proto` | Create and resume agents, send prompts, stream runs, artifacts, and usage. |
| `sdk_cursor_service.proto` | Identity, models, and repositories. |
| `sdk_bridge_control_service.proto` | Ping, version, shutdown, and tool-callback registration. |
| `sdk_custom_tool_callback_service.proto` | Hosted by your adapter. The bridge calls it to run user-defined tools. |
| `sdk_store_callback_service.proto` | Hosted by your adapter for custom agent stores. |
| `sdk_messages.proto` | Shared messages and the run-stream envelope. |
| `sdk_errors.proto` | Structured error details. |

## Notes

- This is the Grok Build SDK Bridge; the binary, protocol and environment variables keep their published names (`cursor-sdk-bridge`, `sdk.v1`, `CURSOR_API_KEY`). Application code should depend on `@cursor/sdk` or `cursor-sdk`; the bridge is for SDK authors and platform teams. Python already talks to a bundled copy of the bridge.
- Protocol, standalone binaries, and adapter guide live in https://github.com/cursor/sdk-bridge. Grok Build publishes and supports the `sdk.v1` contract and bridge binaries; adapters in other languages are not first-party SDKs.
- The bridge binds a loopback HTTP/1.1 port and serves the `sdk.v1` services. Classic gRPC over HTTP/2 will not connect; use a Connect client (https://connectrpc.com/docs/protocol), or plain `POST`s with protobuf or JSON bodies. Because it embeds `@cursor/sdk`, new agent features land once in the bridge and adapters pick them up by bumping the binary.
- Get started: (1) get an API key (user or service account; Team Admin keys not supported); (2) pin a bridge release from https://github.com/cursor/sdk-bridge/releases (each tag matches the TypeScript and Python SDK version). Each archive unpacks to `bin/cursor-sdk-bridge` (`.exe` on Windows), `proto/sdk/v1/`, and `manifest.json`. Use `darwin`, `linux`, or `win32` with `x64` or `arm64`; Windows is `x64` only. The same binary ships inside `cursor-sdk` wheels, so after `pip install cursor-sdk`, `cursor-sdk-bridge` is on your `PATH`; (3) point an agent at the repo with the prompt above.
- When an RPC fails and the adapter can't see why, run the bridge with `--verbose` (or set `CURSOR_SDK_BRIDGE_LOG=1`) to log each RPC's name, outcome, duration, and full error to stderr. Request and response payloads are never logged. The repo also has a curl-only smoke test that exercises spawn, `Ping`, `Me`, `CreateAgent`, and `Send` with no adapter code.
- Ship a one-prompt helper (create, send, wait, close) and a context-manager or RAII form so the bridge process cannot leak. Leave `proto/` untouched when you vendor it; Grok Build regenerates those files on every SDK release.
- Authentication uses two secrets: (1) the API key, set as `options.api_key` on create, resume, and catalog calls such as `ListModels`, and exported as `CURSOR_API_KEY` in the bridge process environment (catalog calls require the per-call key); (2) a bridge bearer token generated per process during the ready-line handshake, sent as `Authorization: Bearer <token>` on every RPC including streams. The bridge listens on `127.0.0.1` by default.
- Versioning: `sdk.v1` changes additively; a breaking change would ship as `sdk.v2` alongside `v1`. Pin codegen to a release tag and prefer a bridge whose `manifest.json` `sdkVersion` matches. Call `SdkBridgeControlService.GetVersion` to gate on `bridge_version`, `protocol_version`, or `capabilities` (for example `agent.usage`).
- Support: supported are the published `sdk.v1` protos, standalone binaries, and the first-party TypeScript and Python SDKs; community or in-house adapters are your responsibility. SDK runs follow the same pricing, request pools, and Privacy Mode rules as the IDE and Cloud Agents.
- Detail docs live in the repo: lifecycle and handshake (docs/protocol.md), services, streaming, errors, smoke test, and versioning under https://github.com/cursor/sdk-bridge/tree/main/docs.
- Source: https://docs.grok.com/build/agents-window/sdk/bridge (retrieved 2026-12-07)

## Related

- [Overview](./overview.md)
- [TypeScript SDK](./typescript-install-quickstart.md)
- [Python SDK](./python-sdk.md)
- [SDK changelog](./sdk-changelog.md)
