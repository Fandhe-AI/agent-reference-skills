# Hosted Rooms Across Local Agent Owners

How hosted (group) room execution seats agents served by different local gateways, using the canonical session authority and private control sockets.

## Signature / Usage

An agent that another local gateway owns joins a room only as an explicit destination in the source agent's configuration:

```yaml
hosted_rooms:
  profiles:
    helper: /absolute/path/to/profiles/helper
```

## Notes

- Each agent runs its own ordinary gateway process and owns only its own state database. The source room driver contacts destination owners through their private OS-authenticated control sockets; it never launches a legacy session worker or opens a destination database.
- A room may seat the gateway's own agent and, under `gateway.multiplex_profiles`, every agent the multiplexer serves (each with its own authority and database). For a host-scoped connection (Desktop's shared socket, the dashboard; Desktop's New Group Chat) no configuration is needed. A connection bound to one agent seats that agent plus the agents its `hosted_rooms.profiles` entries name; an entry naming a served agent must point at its served home.
- The entry name must match the destination agent name, and the destination needs a live owner: its own gateway (a `gateway.standalone` agent) or another local multiplexer that serves it. One home answers to one name. An entry naming a home already seated under another name, or malformed, is ignored with one log line (only a new member naming it is refused; existing rooms keep running).
- Directory existence alone does not authorize execution: an agent installed but not served here is refused at room creation, naming the member. A served agent whose `profiles/<name>` directory is a link is refused too. Configuration entries are exposed as roster metadata without reading the destination config or sessions.
- Execution between two agents on the same multiplexer is covered by in-process tests against the real private control socket; it is not yet certified on a live multi-agent install. Members whose agent directory is a link cannot run turns.
- The destination reverse-checks room ownership, membership, durable task identity, hosted generation and frozen prompt with the source at submit and again before dequeue, and keeps a source-namespaced binding in its own database. An unavailable source or destination fails closed; retained work is not silently rerouted. The producer interface is private (not available to public WebSocket clients); local same-OS-user trust applies to the control sockets.
- Recovery: startup publishes adapters before hosted recovery and canonical supervision replaces the legacy room driver. Completed retries recover the same receipt without new inference. Started work after an owner crash is unknown and pauses followers; Retry cannot replay it. The owner must use Discard with the exact room, member, task and hosted generation (repeating it recovers a lost acknowledgement).
- Desktop discovers canonical groups and sends controls to the captured connection, agent and room; unknown work offers confirmed Discard, never Retry. Renderer-only groups need explicit new canonical-room creation (history is not replayed). The canonical workspace handles text and execution controls; attachment publication is a separate room capability.
- Source: https://hermesagent.com/docs/developer-guide/hosted-profile-owners (pinned to v1.0.2, retrieved 2026-12-12)

## Related

- [Multiplexing Gateway](../architecture/multiplexing-gateway.md)
- [Gateway Session Lifecycle](../architecture/gateway-session-lifecycle.md)
- [Gateway Local Sessions](../architecture/gateway-local-sessions.md)
