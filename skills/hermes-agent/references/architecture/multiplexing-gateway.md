# Multiplexing Gateway Internals

Design of the one-gateway-for-all-agents mode: one gateway process serves the default agent plus every served named agent with isolated adapters, secrets, sessions and cron ticks.

## Signature / Usage

Scope composition for every inbound event:

```text
platform event
   |
   v
profile_routes match --> served-set check --> SessionSource.profile stamped
   |                                           (gateway/profile_routing.py)
   v
_profile_runtime_scope(profile_home)           (gateway/run.py)
   |-- set_hermes_home_override(home)          config / state.db / skills /
   |                                           memory / sessions resolve here
   '-- set_secret_scope(profile .env + secret sources)
   |                                           provider keys, platform tokens
   v
agent turn (worker thread via copy_context())
   |
   v
scope unwound in finally
```

Both scopes are `contextvars` (propagated to executor threads via `copy_context()`); nothing is written to `os.environ`.

## Options / Props

| Setting | Description |
|---------|-------------|
| `gateway.multiplex_profiles` | Mode flag (also accepted at top level); default `true`. Precedence: env > config > unset. An unset flag is resolved at boot by `resolve_multiplex_mode` |
| `GATEWAY_MULTIPLEX_PROFILES` | Env override; accepts explicit truthy/falsy tokens only, blank/unrecognized means no override |
| `gateway.profile_routes` | Maps `(platform, user_id, guild_id, chat_id, thread_id)` to an agent; conjunctive, most-specific-first, parent-chain matching for threads |

Intake vs delivery adapters:

| Topology | Runtime | Intake | Delivery |
| --- | --- | --- | --- |
| Per-credential bot, no route | The bot's own agent | Owner adapter | Owner adapter |
| Shared credential -> satellite via `profile_routes` | Routed agent | Receiving (shared) adapter | Receiving adapter |
| Shared bot -> an agent that owns its own bot | Routed agent | Receiving adapter | Receiving adapter |
| Secondary-owned bot -> `default` (`bot_profile: <secondary>`) | `default` | Receiving (secondary) adapter | Receiving adapter |
| Restored / synthetic source, no live provenance | Stored `source.profile` | None (fail closed) | Unique owner of `(platform, runtime)`, else the Relay in that agent's map when it fronts the platform, else `None` |

The relay-delivery marker is never persisted, so a restored lane that arrived over the relay finds no native adapter; delivery then falls back to the Relay registered in that agent's map when its transport advertises the platform. Only the primary serves the Relay, so a secondary's lane still fails closed.

Control-plane RPC methods (`tui_gateway/methods_profiles.py`): `profiles.list`, `profiles.create`, `profiles.describe`, `profiles.configure`, `profiles.set_asset`, `profiles.get_asset`.

## Notes

- Source: https://hermesagent.com/docs/developer-guide/multiplexing-gateway (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
- One scope value: the scope, home override, secret scope and terminal policy are one immutable `hermes_scope.ScopeState` in a single contextvar; `hermes_scope.Scope(tenant, agent, actor, owner=, can_administer=)` with `actor` a `Principal(id)` or `System(reason)`, `owner` a `Principal` (personal agent) or `Group` (shared), and `can_administer` gating changes to the agent itself (keys, settings, plugins, cron, deletion). A `TurnScope` adds `session`, `turn` and `Fence(epoch, generation)`. `agent/runtime_scope.py` is the only module that turns a scope into agent state: `bind_profile_scope(home)`, `bind_state(scope, ...)`, `bind_turn(session_id, turn_id, fence)`. Inside a hosted scope a bind must keep tenant, agent, actor, owner and administration right, else `ScopeSwitchRefused`. The legacy setters (`set_hermes_home_override`, `set_secret_scope`, `set_terminal_scope`, `install_profile_terminal_scope`) still work; inside a bound scope, naming another agent moves the whole scope locally and raises `ScopeSwitchRefused` when hosted, and clearing one piece refuses. Code-health rule HX016 blocks new direct calls.
- Secret scope (`agent/secret_scope.py`): `build_profile_secret_scope(home)` returns the agent's secret mapping, built by `hermes_cli/secret_snapshot.py` in `PROFILE_SECRET_PRECEDENCE`, lowest first: the `config.yaml` allow-all grant (the process's own agent only), the agent's `.env`, its configured secret sources, the administrator-managed `.env`. Sources and the managed layer add no process-global names of their own; the launch agent's `launch_secret_scope` adds its launch env under all of them. `set_secret_scope(mapping)` installs it for the current task; `get_secret(name)` resolves global allowlist -> active scope -> fallback. Fallback with multiplexing off reads `os.environ`; with multiplexing on and no scope it raises `UnscopedSecretError`. Allowlist (`HERMES_HOME`, `HERMES_PROFILE`, proxy settings, `API_SERVER_*` listener settings except `API_SERVER_KEY`) stays global.
- `GatewayRunner.__init__` calls `agent.secret_scope.set_multiplex_active(...)` once; `_MULTIPLEX_ACTIVE` is a module global.
- The HERMES_HOME override is context-local in `hermes_constants.py`; `get_process_hermes_home()` is for machine-level assets; `hermes_home_key()` gives per-home registry keys.
- Served set: `profiles_to_serve(multiplex, profile_allowlist)` in `hermes_cli/profiles.py`; a malformed allowlist fails safe to default-only.
- Session keys are namespaced by agent (`agent:main` default, `agent:<name>` named). Each inbound event carries one frozen `RoutingIdentity` (`gateway/session_identity.py`) with `transport_profile` and `runtime_profile`. Copy a source with `session_identity.replace_source`, not `dataclasses.replace`.
- `SessionStore` binds no DB handle at construction; handles resolve at call time per `profiles/<name>/state.db`.
- Failure modes: fatal at startup for multiplex config errors (`MultiplexConfigError`, for example a secondary agent opening `dm_policy` / `group_policy` to everyone without the matching allow-all flag); since v1.0.8 a secondary agent's port-binding platform is not fatal: it never binds its own port and the default agent's shared listener forwards `/p/<agent>/<path>` to it (status `multiplex_no_shared_listener` if the default agent runs neither `api_server` nor `webhook`); a misconfigured secondary adapter is skipped; unserved route targets are dropped; an external `cron.provider` falls back to the built-in ticker.
- Known process-global state: MCP discovery/tool registration, terminal env (`TERMINAL_*`), built-in tool registry, provider/capability registries, HTTP listener / relay ingress / process lock.
- Non-goal: multiplexing isolates agents, it does not authenticate or authorize end users.

## Related

- [Gateway Internals](./gateway-internals.md)
- [Gateway Session Lifecycle](./gateway-session-lifecycle.md)
