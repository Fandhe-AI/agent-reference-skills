# Session Heartbeats

`/heartbeat` (alias `/hb`) retired into `/loop`: typing it runs nothing and answers that it is now `/loop … --later --forever`.

## Signature / Usage

```text
`/heartbeat` is now `/loop … --later --forever`.
```

A heartbeat is a loop whose first run waits one interval and that has no run limit:

| Old | New |
|---|---|
| `/heartbeat every 10m Check the deployment` | `/loop 10m Check the deployment --later --forever` |
| `/heartbeat` or `/heartbeat status` | `/loop status` |
| `/heartbeat pause` / `/heartbeat resume` | `/loop pause` / `/loop resume` |
| `/heartbeat clear` | `/loop stop` (or `/loop off`) |

The interval spellings `/heartbeat` accepted (`90s`, `10min`, `1.5h`, `2hours`, `1d`) work in `/loop` too. A fixed-interval `/loop` tick that comes due while a reply is running waits its turn behind that reply, as a heartbeat did.

A heartbeat saved before the change keeps firing, uncapped, on its old schedule. `/loop status` shows it as a loop:

```text
↻ Loop (active, every 10m, no limit, next in 4m): Check the deployment
```

`/loop pause`, `/loop resume` and `/loop stop` act on it while the session has no `/loop` of its own.

## Heartbeat vs cron

| | `/loop … --later --forever` (old `/heartbeat`) | `hermes cron` |
|---|---|---|
| Runs in | This conversation (full context) | A fresh isolated session per tick |
| Survives restart | State survives (SessionDB); gateway watches resume automatically | Yes, fully durable scheduler |
| How many | One per session | Unlimited |
| Best for | Watching something in this thread while you work | Standing jobs, reports, watchdogs, deliveries |

## Notes

- Source: https://hermes-agent.nousresearch.com/docs/user-guide/features/heartbeat (pinned to v1.0.0, retrieved 2026-12-09)
- v1.0.0 change (v0.23.1 documented `/heartbeat every <interval> <prompt>`, `pause`, `resume`, `clear` and `status` as a first-class command): the command is retired into `/loop`. The comparison table above is carried over from the v0.23.1 page and is not part of the v1.0.0 page, which only points at `hermes cron` for durable schedules that run outside a conversation. Semantics of the retired heartbeat (idle-only firing, missed ticks coalescing into one turn, ordinary user-role injection, SessionDB state, gateway quiet mode) are documented on the Recurring Loops page.
- The v1.0.0 page no longer documents the `/hb` alias or the `/hermes heartbeat ...` Slack form; treat both as retired with `/heartbeat`.

## Related

- [Cron Jobs](./cron.md)
- [Recurring Loops](./loops.md)
- [Persistent Goals](./goals.md)
