# Recurring Loops

`/loop` re-runs a prompt (or a slash command) on a recurring cadence inside the current session. Each wakeup is a real agent turn that reads current state fresh. Hermes' take on Claude Code's `/loop`.

## Signature / Usage

```text
/loop 5m check the deploy status and tell me if it's live yet
/loop 10m /recap
/loop 2m poll CI --times 30
/loop 5m watch the queue --until queue depth reaches zero
/loop keep an eye on the migration and summarize progress
/loop 5m check the deploy --later
/loop 30m check the inbox and flag anything urgent --forever
```

| Command | What it does |
|---------|--------------|
| `/loop [interval] <prompt> [--times N] [--forever] [--later] [--until <cond>]` | Start (or replace) the loop for this session. The first wakeup fires immediately (with `--later`, after one interval); later ones follow the cadence. |
| `/loop` or `/loop status` | Show cadence, ticks fired, time to next wakeup. |
| `/loop pause` | Stop firing without losing the loop. |
| `/loop resume` | Pick it back up. |
| `/loop stop` (or `/loop off`) | End the loop. |

## Cadence modes

- **Fixed interval**: `30s`, `5m`, `2h`, `1h30m`, or the single-unit spellings `90sec`, `10min`, `1.5h`, `2hours`, `1d` (an optional `every` in front reads the same).
- **Self-paced**: omit the interval. Starts at the floor (1 minute by default); while replies stop changing it backs off exponentially (2m, 4m, 8m ... up to 15 minutes by default); a changed reply snaps it back to the floor. Change detection is a local digest comparison (timestamps ignored).

## Stop conditions

| Condition | How |
|-----------|-----|
| Agent decides it's done | Ends its reply with `LOOP_COMPLETE` on its own line. |
| Run cap | `--times N`. |
| Evidence-based | `--until <condition>`; the same auxiliary judge as `/goal` checks each reply. If ruled unachievable the loop pauses with the reason (fail-open on judge errors). |
| You | `/loop stop` or `/loop pause`. |
| Backstop budget | `loops.max_ticks` (default 100) pauses the loop; `0` = unlimited; `--forever` lifts it for one loop (`--times N` still caps a `--forever` loop if you give both). |

## Configuration

```yaml
# ~/.hermes/config.yaml
loops:
  min_interval_seconds: 30       # floor for fixed intervals
  max_ticks: 100                 # backstop budget (0 = unlimited)
  self_paced_floor_seconds: 60   # self-paced starting cadence
  self_paced_ceiling_seconds: 900  # self-paced max backoff
```

## Notes

- Source: https://hermes-agent.nousresearch.com/docs/user-guide/features/loops (pinned to v1.0.0, retrieved 2026-12-09)
- Live countdown (new in v0.23): while a loop stands, every surface shows the time to the next wakeup. Classic CLI: a row in the live-work dock above the prompt (`↻ loop · every 5m · 2 runs · next in 4m · <prompt>`; `running now` during a wakeup; the pause reason when paused; collapsed with Ctrl+R it shrinks to `↻ loop next in 4m`). TUI: the same row under the goal bar. Desktop: the loop card above the composer (`Loop active · 2 runs · next 00:04:12`, counting every second).
- Works on the CLI, TUI (`hermes --tui`), web dashboard chat, desktop app and every gateway platform. On messaging platforms the gateway fires wakeups between your messages.
- Desktop/dashboard: a session with an active `/loop` (or a saved heartbeat) is exempt from the disconnected-session reaper; the backend process itself must keep running.
- An active `/goal` owns the session: loop wakeups defer while a goal is driving, and resume when the goal finishes, pauses, or parks on a wait barrier. A real user message always wins: a wakeup never interrupts a running reply.
- When a wakeup comes due mid-reply: a fixed-interval loop waits its turn behind that reply (in the messaging gateway it is queued in the chat's durable admission queue, in order with anything else waiting there, and runs as soon as the reply finishes instead of waiting for the chat to go fully idle); a self-paced loop keeps the idle-only behaviour and fires at the next idle poll. The first wakeup fires on the next idle poll (gateway: the next 5s watcher scan).
- A loop set from the classic CLI is fired by that CLI while it stays open. If the CLI goes away without ending the session (a reboot, a killed terminal) and the conversation stays open elsewhere, such as in the desktop app, the gateway picks the loop up and keeps firing it there; quitting the CLI normally ends the session and its loop stays stopped.
- `/heartbeat` (alias `/hb`) and `/proactive` retired into `/loop` in v1.0.0: typing one runs nothing and answers with the new form. `/heartbeat every 10m <prompt>` is `/loop 10m <prompt> --later --forever` (the first run waits one interval, there is no run limit, and each run is delivered as quietly as a heartbeat was: no typing indicator, tool progress or status notices, only the reply; other loops keep showing progress); `/heartbeat status` / `pause` / `resume` are `/loop status` / `pause` / `resume`; `/heartbeat clear` is `/loop stop` (or `/loop off`); `/proactive …` is `/loop …`. Heartbeats saved before the change keep firing, uncapped, on their old schedule; `/loop status` lists one as `↻ Loop (active, every 10m, no limit, next in …): <prompt>`. A new `/loop` does not replace a saved heartbeat: both run and `/loop status` lists both; while both exist the controls act on the `/loop`, and once it is stopped `/loop stop` ends the heartbeat.
- A wakeup is a normal user-role turn (no system-prompt mutation); in the gateway its output is posted without quoting the message that set the loop.
- State persists per session, survives `/resume` and compression. One loop per session; a new `/loop` replaces the old one.
- Ctrl+C on a wakeup turn pauses the loop (`/loop resume` to continue).
- Token cost scales with cadence: every tick is a full agent turn.
- `--until` judge routes through the `goal_judge` auxiliary task (`auxiliary.goal_judge.*`).

| | `/loop` | `/goal` | cron |
|---|---|---|---|
| Trigger | Timer (or self-paced) | Judge verdict after each turn | Schedule, outside any session |
| Lives in | Current session | Current session | Own session per run |
| Best for | Polling, monitoring, periodic re-runs | One objective, iterate until done | Unattended long-horizon schedules |

## Related

- [Persistent Goals](./goals.md)
- [Cron Jobs](./cron.md)
- [Session Heartbeats](./heartbeat.md)
