# Chronos Managed-Cron Contract

Wire contract between a hosted Hermes agent and the Nous portal service (NAS) for the Chronos cron provider. It lets a hosted gateway scale to zero while idle: instead of a 60-second in-process ticker, NAS arms one external one-shot per job at its next fire time and calls the agent back.

## Signature / Usage

```text
agent  -> POST {portal}/api/agent-cron/provision   (agent's Nous access token)
NAS arms a one-shot for fire_at
scheduler -> POST {portal}/api/agent-cron/relay    (scheduler signature)
NAS   -> POST {agent_callback_url}/api/cron/fire   (short-lived NAS JWT, purpose=cron_fire)
agent verifies the JWT, claims the job, runs it, re-arms the next one-shot
```

```json
{
  "job_id": "ab12cd34",
  "fire_at": "2026-06-18T12:34:56+00:00",
  "agent_callback_url": "https://agent-xyz.fly.dev",
  "dedup_key": "ab12cd34:2026-06-18T12:34:56+00:00"
}
```

The JSON above is the `provision` request body; the response is `200 {"schedule_id": "<opaque>"}`. `cancel` takes `{"job_id": "..."}` and is idempotent.

## Options / Props

| Key | Meaning |
| --- | --- |
| `cron.provider` | `chronos` to activate (empty = built-in ticker) |
| `cron.chronos.portal_url` | NAS base URL, also the expected JWT `iss` |
| `cron.chronos.callback_url` | The agent's public base URL for fires |
| `cron.chronos.expected_audience` | JWT `aud` (`agent:{instance_id}`) |
| `cron.chronos.nas_jwks_url` | NAS JWKS used to verify the fire JWT |

The `cron.chronos.*` keys are read from the root Hermes home's `config.yaml` for every agent; a named agent's own copy is ignored. `cron.provider` is read from the active agent. No scheduler credentials are held by the agent.

### `/api/cron/fire` responses

| Case | Response |
| --- | --- |
| Invalid, expired, wrong audience or wrong purpose token | `401`, nothing runs |
| Missing `job_id` | `400` |
| Valid | `202 {"status": "accepted"}`, job runs in the background |
| Slot already in flight or completed | `200 {"status": "duplicate"}` |
| Gateway on the built-in ticker | `200 {"status": "gone"}` |
| Gateway unreachable or still starting after 7 s | `503` with retry (NAS retries) |

## Notes

- The token is verified for signature (JWKS), `aud`, `iss`, `exp`/`nbf` (30 s leeway) and `purpose == "cron_fire"`. A store-level compare-and-set claim makes each fire at-most-once, also across replicas sharing one `HERMES_HOME`.
- Reconcile arms missing or changed jobs and cancels orphans at start, after every job change and after each fire. There is no periodic wake of a sleeping agent.
- If `callback_url` or `portal_url` is blank, or there is no Nous login, the built-in ticker is used instead.
- A `403 invalid_client` on `provision` (the token is a plain `hermes-cli` user login, not the hosted bootstrap session or an `agent:*` client) logs one warning and falls back to the built-in ticker for the rest of the process. A `hermes auth` re-login replaces the bootstrap session and only NAS can re-mint one.
- Chronos serves single-profile hosts only; with more than one profile the built-in ticker runs and armed one-shots are cancelled.
- v1.1.1: the agent keeps no record of what NAS holds; it asks for the full armed list only from a cold provider before reconcile. `GET /api/cron/jobs` only marks external-scheduler jobs (`external_scheduler: true`, single-profile host where the built-in ticker has not run lately) and loads no provider or NAS call.
- Source: https://hermesagent.com/docs/developer-guide/chronos-managed-cron-contract (v1.0.8, retrieved 2026-12-24; condensed; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Cron internals](./cron-internals.md)
- [Relay connector contract](./relay-connector-contract.md)
