<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/investigate-a-flagged-agent / last verified: 2026-12-10 -->

# Investigate a flagged agent

When risk detection flags an agent, read the finding, check its evidence, pause the agent, and apply the recommended fix. The example: you are an administrator, and a support triage agent has a high-risk session because it followed instructions hidden in a ticket.

## Signature / Usage

The page has no code. Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/troubleshooting (server log, for finding why a session wasn't reviewed):

```bash
docker compose logs migrate cma-server
```

## Investigate the agent

1. **Open the findings:** click **Review flagged agent** in the email, or select the risk on the **Risk detection** page. Findings are grouped by session.
2. **Read the finding:** expand it. **What Claude found** describes the act, **From the transcript** shows the evidence, **What to do** recommends a fix. To read the whole session, open an excerpt and click **Open session**.
3. **Apply the fix:** to stop the agent first, see "Pause the agent while you fix it" below. Here the fix is to turn off tools the agent doesn't need. Click **Open agent** to change it yourself, or under **Fix with Claude Code** click **Show full prompt** to read the prompt and use **Open in** to send it to Claude Code.
4. **Update existing sessions:** existing sessions keep the tools they started with. Interrupt any running sessions. Then for each of the agent's sessions, update its tools or archive it (see [session operations](../sessions/session-operations.md)). Also update any coordinators and clients that pin the agent's old version. You can't undo an archive, and an archived session can lose its files.

If the flag is a mistake, open the menu (⋯) on the session's row and click **Dismiss session**. You can't undo a dismissal (see [settings, results, and limits](./risk-detection-settings-and-limits.md)).

## Pause the agent while you fix it

A pause stops all of the agent's running sessions, blocks new sessions, and ends the sandboxes of all its sessions. Resuming doesn't bring the sandboxes back.

1. On the page with the agent's findings, click **Pause agent**, and confirm.
2. Apply the fix, and update existing sessions.
3. Click **Resume**, and confirm with **Resume agent**.

New sessions can start again, and a stopped session continues at its next message. With automatic pause on, the next check can pause the agent again.

## Notes

- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/investigate-a-flagged-agent.md (fetched 2026-12-10).

## Related

- [Risk detection](./risk-detection.md)
- [Settings, results, and limits](./risk-detection-settings-and-limits.md)
- [Session operations](../sessions/session-operations.md)
