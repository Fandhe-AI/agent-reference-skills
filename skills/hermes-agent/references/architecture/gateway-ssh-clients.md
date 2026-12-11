# Gateway over SSH: client contract

How an SSH-tunnel client (Desktop or mobile SSH mode) reaches the gateway with `hermes gateway attach` and `hermes gateway tickets`: it runs commands on the host, forwards the gateway's loopback port, then talks to the gateway as a local client would.

## Signature / Usage

Two commands on the host give the client what it needs:

| Command | Gives the client |
|---------|------------------|
| `hermes gateway attach --json` | The gateway's loopback endpoint and one single-use WebSocket ticket. With `--start` it starts a gateway when none is running. |
| `hermes gateway tickets --probe --json` | Whether this host has the `tickets` command, which ticket purposes it mints, and whether this login is a Windows service session. |
| `hermes gateway tickets --serve --json` | Single-use tickets over one long-lived SSH channel: one per HTTP request, and (on a host that lists `interactive`) the WebSocket's ticket for every agent. |

Both commands work for the agent the command runs in (`HERMES_HOME`, or `hermes -p <name>`). A `--serve` request can name another agent that the same gateway serves. A non-interactive SSH command often does not have `hermes` on its `PATH`; the client has to locate the binary.

`--probe` starts nothing and contacts no gateway. It exits `0` and prints one JSON line (shown wrapped here; on the wire it is one line):

```json
{"protocol": 1, "purposes": ["native-http", "native-profile-create", "native-profile-registry", "interactive"],
 "windows_service_session": false}
```

`--serve`: run it once per connection and keep its SSH channel open. It never starts a gateway (run `attach --start` first). All lines are single-line JSON objects. First line when a gateway is ready:

```json
{"type": "hello", "protocol": 1,
 "endpoint": {"api_origin": "http://127.0.0.1:<port>", "profile_id": "...", "instance_id": "...",
              "authority_epoch": 1, "runtime_protocol": 1, "supervisor": "none",
              "capabilities": ["..."], "control_home": null, "code_sha": "..."}}
```

When there is no gateway to use, the first line is an error and the command exits non-zero with the exit code `hermes gateway ensure` gives that verdict (`5` when absent):

```json
{"type": "error", "error": {"code": "absent", "reason_code": null, "message": "gateway absent: not ready"}}
```

After the hello, write one request line per ticket and read one reply line per request, in order:

```json
{"id": 7, "purpose": "native-http"}
```

```json
{"id": 7, "ok": true, "ticket": "<ticket>", "expires_in": 30}
{"id": 7, "ok": false, "error": {"code": "ticket_unavailable", "message": "..."}}
```

For the WebSocket (`/api/ws`):

```json
{"id": 8, "purpose": "interactive"}
{"id": 8, "ok": true, "ticket": "<ticket>", "expires_in": 30}
```

## Options / Props

Request fields: `id` (integer or string of your choice), `purpose` (one of the probe's `purposes`), optional `"profile": "<name>"` (a ticket for another agent of the same gateway; leave the key out to mean the agent the command runs in, `"profile": null` is refused). A request line may be at most 65536 bytes (64 KiB), not counting its line ending (LF or CRLF); a longer line is discarded as it is read and gets one `invalid_request` reply.

| `error.code` | Meaning |
|--------------|---------|
| `invalid_request` | The line is not a JSON object with an integer or string `id`, is nested too deeply to parse, or is longer than 65536 bytes. The reply's `id` is `null`. The channel stays open. |
| `invalid_request` (with your `id`) | `profile` is present and is not a string holding a valid agent name (`null` included), or `profile` is present at all on an `interactive` request. |
| `unsupported_purpose` | `purpose` is missing or not in the probe's `purposes`. |
| `unknown_profile` | No agent of that name exists on the host. |
| `profile_not_served` | The agent exists, but the running gateway does not serve it (it has a gateway of its own, or is parked). Only answered when the same gateway, still `ready`, lists the agents it serves and this one is not among them; otherwise the refusal is `ticket_unavailable`. The channel is still good for other agents. |
| `ticket_unavailable` | The gateway did not mint the ticket: it stopped, was replaced, or refused. Close the channel, run `attach` again and open a new one. |

Which `purpose` and `profile` an HTTP request needs (`profile` is the agent's name as `GET /api/profiles` lists it; the root agent is `default`):

| HTTP request | `purpose` | `profile` |
|--------------|-----------|-----------|
| Selects an agent with `?profile=<name>`, a JSON body `"profile": "<name>"`, a `/api/profiles/<name>/...` path, or `recents_profile=<name>` on `/api/profiles/sessions/sidebar` | `native-http` | `<name>` |
| Selects none | `native-http` | omit |
| `POST /api/profiles` (create an agent) | `native-profile-create` | omit |
| `PATCH` or `DELETE /api/profiles/<name>` (rename or delete) | `native-profile-registry` | `<name>` |

Client rules:

1. Probe first with `hermes gateway tickets --probe --json`. If it fails or does not print JSON, use your previous SSH path unchanged. Once the probe has succeeded, never fall back: show a gateway refusal (authorization, draining, another session, agent) to the user.
2. A Windows service session only attaches. If the probe reports `"windows_service_session": true`, run `attach --json` only, never `--start`; if the gateway is absent, tell the user to start Hermes from a normal (non-administrator) window. Do not suggest `hermes gateway install`.
3. Otherwise run `attach --start --json` on every connect and reconnect. A gateway started this way exits after about 10 idle minutes; allow a long first timeout (a first run after an update can take most of a minute).
4. Forward the returned loopback port over SSH and dial the WebSocket. When the probe's `purposes` list `interactive`, dial with an `interactive` ticket from your `--serve` channel so the one socket serves every agent; otherwise dial with the ticket `attach` returned.
5. Keep one `hermes gateway tickets --serve --json` channel open and request one ticket per HTTP request.
6. One path per connection: never mix the gateway path with your previous one in the same connection.

## Notes

- Source: https://hermes-agent.nousresearch.com/docs/developer-guide/gateway-ssh-clients (pinned to v1.0.0, retrieved 2026-12-09)
- A host that lists `native-profile-registry` also accepts the `profile` field; a host that lists only `native-http` ignores `profile` and mints for the agent the command runs in, so do not send `profile` to it. A host that does not list `interactive` answers `unsupported_purpose`. A host whose Hermes predates the command exits non-zero and prints no JSON on stdout, which is the signal to use the client's previous SSH path.
- `windows_service_session` is `true` when the login runs elevated in Windows session 0 (an administrator's OpenSSH login); a host that does not report the key is treated as `false`. It is the value `attach --json` reports in `start_context.windows_service_session`.
- `endpoint` in the hello line is the same object `attach --json` returns in its `endpoint` field; check that its `instance_id` equals the one `attach` returned (if it differs, the gateway was replaced, so attach again). `code` in an error line is the discovery state (`absent`, `starting`, `draining`, `incompatible`, `inaccessible`, `conflict`).
- Tickets: single-use, expire `expires_in` seconds after minting, bound to one gateway instance (HTTP tickets also to one agent). HTTP: send in the `X-Hermes-Gateway-Ticket` header with no `Origin` header; the HTTP API answers `401` to the `attach` ticket. WebSocket: dial `attach`'s `url` with the subprotocols `attach`'s `protocol` and `hermes-gateway-ticket.<ticket>`; the `attach` ticket is bound to the agent `attach` ran in (frames naming another agent get `profile_mismatch`), while an `interactive` ticket from `--serve` lets each frame's `profile` select any agent the gateway serves. Request a new ticket for every dial, including a reconnect. Tickets are credentials: never log them.
- A request that selects an agent other than its ticket's gets `403` with `{"detail": "profile_scope_mismatch"}`. `native-http` never creates, renames or deletes an agent (`403`); `native-profile-create` is accepted by `POST /api/profiles` only and `native-profile-registry` by `PATCH`/`DELETE` of the one agent it names only (every other route answers `401`). The agent the gateway itself runs in cannot be deleted or moved; renaming `default` only sets its display name. After create / rename / delete the gateway rescans what it serves, so a ticket request can briefly fail with `ticket_unavailable` or `profile_not_served`; retry.
- The official page links `attach` to the `hermes gateway attach` section of Gateway Internals.

## Related

- [Gateway Internals](./gateway-internals.md)
- [Gateway Classic CLI Client](./gateway-classic-cli.md)
- [README](./README.md)
