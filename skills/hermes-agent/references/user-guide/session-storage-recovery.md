# Session Storage Recovery

What to do when Hermes reports that another process still holds an old copy of the session database's write-ahead log, and what the files beside `state.db` are. Hermes keeps each profile's conversations in one SQLite file, `state.db`, with sidecars `state.db-wal` and `state.db-shm`. The refusal exists so nothing is lost.

## Signature / Usage

```bash
hermes gateway stop          # add -p <profile> for a named profile
hermes doctor                # add -p <profile> for a named profile
hermes sessions recover --source ~/.hermes/state.db --inspect-only
```

Fix in three steps: (1) quit every Hermes process on that profile (Desktop app, gateway, dashboard via `hermes dashboard --stop`, cron, custom services); (2) run `hermes doctor` until no `PID N (command)` holder is listed; (3) start Hermes again (one process first) and resend your message.

## Options / Props

| File or directory | What it is | What to do |
|---|---|---|
| `state.db-wal`, `state.db-shm` | SQLite's live write-ahead log and shared-memory index | Leave alone; they shrink at the next checkpoint |
| `state.db.retired-wal-<timestamp>-<pid>/` | Capture of the log copy a refusing process held, plus `manifest.json` | Keep; attach to a bug report if recent conversations are missing |
| `state.db.pre-update-emergency-<timestamp>.bak` | Snapshot taken by the Desktop updater | Keep for a while; restore only with every process stopped, `hermes sessions recover --source <file> --inspect-only` first |
| `state.db.corrupt.<timestamp>.bak`, `*.malformed-backup` | Copies of a damaged file | Do not restore over `state.db`; safe to delete once normal |
| `state-snapshots/` | Quick snapshots from `hermes update` and `hermes backup` | Restore with every process stopped |

## Notes

- Do not run `hermes doctor --fix` while processes are running; do not delete `state.db-wal` or `state.db-shm` (the log holds committed conversations not yet in `state.db`); do not copy `state.db` alone (use `hermes backup` or `hermes sessions recover`); do not ask the agent to fix it (same store, same refusal).
- `hermes sessions optimize`, `optimize-storage`, and `prune` rewrite the store and refuse while another process holds the database. `--dry-run` is never blocked; `--force` runs anyway and should be used only when the listed processes are idle.
- `optimize-storage` keeps watching while it runs: whenever another process holds the database (under `--force`, or one that opens it mid-run) it pauses between chunks so that process's writes get through, which makes it much slower. The same check runs for `sessions optimize` typed in the Desktop console.
- `hermes sessions prune` is the exception while the gateway is running: the gateway owns `state.db`, so prune shows its preview from a read-only view and the gateway itself deletes the selected sessions (skipping any with a turn still running). It refuses as above only when no gateway is running and some other process holds the database.
- If every process is stopped, doctor lists no holder, and Hermes still refuses, the file may be damaged: `--inspect-only` never modifies the file; follow the command it prints or restore the newest snapshot from `state-snapshots/`.
- An old log handle is not evidence of corruption: try the three steps first. For a damaged database, stop writers, keep the original with its sidecars and work offline on a preserved copy: `hermes sessions recover --source saved/state.db --inspect-only`, then `hermes sessions recover --source saved/state.db --output recovered.db`; if that fails add `--allow-partial` with a new output path and check `<output>.recovery.json` for skipped ranges (a verified output can still be missing data). Recovery does not replace the active database; `--allow-partial` cannot be combined with `--inspect-only`.
- v1.1.1: when table schemas are unreadable, `--allow-partial` falls back to page-level salvage through the `sqlite3` shell, which needs 3.55.0 or newer built with `sqlite_dbpage` on `PATH`.
- Source: https://hermesagent.com/docs/user-guide/session-storage-recovery (v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [sessions.md](./sessions.md)
- [docker.md](./docker.md)
