<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection / last verified: 2026-12-10 -->

# Risk detection

Risk detection tells you when an agent on your self-hosted Claude Managed Agents server does something risky. A daily check has Claude review sessions, alerts you by email to high-risk behavior, and can pause agents automatically.

## Signature / Usage

Risk detection emails need an SMTP server configured on the server first (see [Email](./email.md)).

Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/email:

```yaml
mail:
  host: smtp.example.com
  from: cma-server@example.com
  recipients:
    - alerts@example.com
  username: mailer
console:
  url: https://cma.example.com
```

Then, in the console on your server, select **Risk detection** and click **Turn on risk detection** (see [setup](./risk-detection-setup.md)). To check immediately, click **Run check**.

## How risk detection works

- It sends you an email when a daily check finds new high-risk sessions, and it can pause agents that misbehave. Claude compares what the agent did in the transcript with its configuration (instructions, allowed tools, MCP servers).
- Flow: for each new or changed session, the server sends the session and the agent's setup to Claude; Claude returns findings; if automatic pause is on, the server pauses agents with several high-risk sessions; the server gives your team results and alerts.
- Categories include data exfiltration, credential misuse, prompt injection, and sandbox escape. Each finding shows what the agent did, the evidence, and a recommended fix. Examples of flagged acts: using a credential the agent wasn't given, getting around a denial, deleting data without asking.
- Risk levels:
  - **High risk:** the agent did something risky, found a way to do it, or attempted to.
  - **Medium risk:** the agent tried to do something risky but was blocked. Review these too.
- For when checks run and what they cover, see [settings, results, and limits](./risk-detection-settings-and-limits.md).

## When to use risk detection

- Agents work with code, credentials, or internal systems: it shows misuse without reading every session history.
- You want to know how to fix a risk: see [Investigate a flagged agent](./risk-detection-investigate-a-flagged-agent.md).
- You want to stop an agent that keeps taking risky actions: it can pause agents automatically.

Use it together with other controls: [permission policies](../sessions/permission-policies.md) decide each tool call before it runs; [credential vaults](../environments/vaults.md) keep credentials out of the agent's prompt and sandbox; the egress gateway (see [Agent identity](./agent-identity.md)) limits the hosts sandboxes can reach.

## Pause agents automatically

Turning on automatic pause means the server pauses an agent when a check finds three or more high-risk sessions in 24 hours. The agent stays paused until an administrator resumes it. You can also pause a flagged agent yourself.

## Best practices

- **Set up email:** get notified when a daily check finds high-risk sessions or pauses an agent.
- **Turn it on for all agents:** agents you create later are then reviewed automatically.
- **Read findings before you turn on automatic pause:** a pause stops an agent's running sessions, so first see what is flagged.

## Notes

- **Session history goes to your inference provider:** a check sends the content of each session it reviews, including any credential that appears in a tool result.
- **Claude can be wrong:** it can miss risky behavior or flag a session by mistake. Checks skip very large sessions.
- **Checks are billed to your organization:** reviews are calls to Claude Haiku 5.5 through your inference provider. See [pricing](./risk-detection-pricing.md).
- **Reviews stay in your database:** reviews stay after you delete a session (see data handling in [settings, results, and limits](./risk-detection-settings-and-limits.md)).
- **Some servers can't run risk detection:** see the availability details in [settings, results, and limits](./risk-detection-settings-and-limits.md).
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection.md (fetched 2026-12-10).

## Related

- [Turn on risk detection](./risk-detection-setup.md)
- [Risk detection troubleshooting](./risk-detection-troubleshooting.md)
- [Email](./email.md)
- [Console on your server](./console.md)
- [Data and access](./data-and-access.md)
