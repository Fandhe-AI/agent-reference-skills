---
source: https://dev.meta.ai/docs/cookbook/loop-and-cron
---

# Loop and cron

Schedule recurring or one-time work in natural language with `/loop`, then list and cancel it from the same chat.

## Signature / Usage

Schedule a recurring job:

```text
/loop every morning at 8am, triage new bugs from bugs/BUGS.md and post a digest to docs/BUG_DIGEST.md
```

Run the stored task once now without creating another job:

```text
Run the scheduled bug-triage task once now. Do not create another scheduled job.
```

List scheduled work:

```text
List my scheduled jobs. Show only each ID, cadence, and task. Do not calculate or display timestamps.
```

Schedule one-time work:

```text
Schedule a one-time job for tomorrow at 2pm local time to check whether D114486376 has review comments and summarize them. Do not inspect the diff now. Only create the scheduled job and report its ID and schedule.
```

Cancel a job by its ID and confirm:

```text
Cancel scheduled job 3a3a0d42, then list scheduled jobs to confirm none remain.
```

## Notes

- `/loop` translates the cadence into a five-field cron expression (`0 8 * * *` in the recorded run) using the machine's local timezone. Recurring jobs use deterministic forward jitter capped at 30 minutes and expire seven days after creation.
- Source inconsistency: changelog 1.4.0 says a new `/loop` job "now runs until you delete it instead of stopping on its own after about a week", while this recipe still gives a 7-day expiry. Don't rely on expiry: delete a loop you no longer need.
- Jobs belong to the session that created them and fire only while Muse Code is running; resume the session to restore its scheduler. A missed recurring interval gets at most one catch-up run.
- To change a cadence or prompt, cancel the old job and create a replacement; use the ID from your own session. Work that must run with Muse Code closed needs an external scheduler.
- Source: https://dev.meta.ai/docs/cookbook/loop-and-cron (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [Goals and loops](../references/usage/goals-and-loops.md)
- [Goal tracking](./goal-tracking.md)
