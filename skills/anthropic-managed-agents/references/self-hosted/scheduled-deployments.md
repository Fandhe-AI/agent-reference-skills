<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/scheduled-deployments , https://platform.claude.com/docs/en/managed-agents/scheduled-deployments / last verified: 2026-12-23 -->

# Scheduled deployments on your server

A scheduled deployment runs an agent at set times; your server starts a new session for each run. Create it as on the hosted service after pointing your client at your server. Your server accepts only user messages as initial events and only memory stores as resources, so a scheduled deployment can't use a repository or an uploaded file.

## Signature / Usage

Snippet taken from https://platform.claude.com/docs/en/managed-agents/scheduled-deployments (hosted example).

```python
deployment = client.beta.deployments.create(
    name="Weekly compliance scan",
    agent=agent.id,
    environment_id=environment.id,
    initial_events=[
        {
            "type": "user.message",
            "content": [{"type": "text", "text": "Run the weekly compliance scan."}],
        },
    ],
    schedule={
        "type": "cron",
        "expression": "0 20 * * 5",
        "timezone": "America/New_York",
    },
)
```

## Options / Props

| Credential used to create | What runs can access |
| --- | --- |
| A person's sign-in | Runs act as that person with the default access of the `user` role, even for an administrator. If they need another person's subagent, skill, or memory store, the deployment is saved but every run is refused |
| Server API key | Administrator access; runs continue after you replace the key |

Only the creator can update, unpause, or manually run it. An administrator can read, pause, or archive anyone's.

| Situation | What happens to a run |
| --- | --- |
| Every server is busy | Waits up to 30 minutes so people's messages go first; several missed fire times run once |
| Temporary error (such as a rate limit) | Retried every 2 minutes for up to an hour (no retries for schedules more often than hourly) |
| Every server is down | After the outage only the latest missed run starts, and only if it is less than an hour late |

## Notes

- **Finished runs are not archived.** On Kubernetes each keeps a 10 GiB volume (unless you change `sandbox.workspace.size`); an hourly schedule adds 240 GiB a day until you free the volumes.
- If your own authorization service replaces the built-in roles, scheduled deployments aren't available, and existing ones stop running without an alert; use a scheduler such as cron.
- When something a schedule uses is archived or missing, the server refuses the run and pauses the schedule. A run counts as a success once its session starts, even if a model call then fails; read the session history. Alert with the `CMAScheduledRunsMissed` rule from `monitoring/prometheus-alerts.yaml`.
- Schedules of a person who leaves keep running in their name. As an administrator, look up their subject (the `sub` claim unless `subject_claim` is set), list deployments with the percent-encoded `created_by_ids[]` parameter, sending **both** `managed-agents-2026-04-01` and `self-hosted-2026-12-01` betas (otherwise everyone's are listed), check each creator, and archive them. Review those created with the server API key (subject `server`) if the person had it.
- A run can stop to wait for approval and hold a worker for an hour: give the agent tools that need no approval and say in the first message that nobody can answer.
- A database restore undoes later pauses and archives, so pause restored schedules before you start a server.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/scheduled-deployments.md (fetched 2026-12-23).

## Related

- [Scheduled deployments (hosted)](../orchestration/scheduled-deployments.md)
- [Restore a backup](./restore-a-backup.md)
- [Differences](./differences.md)
