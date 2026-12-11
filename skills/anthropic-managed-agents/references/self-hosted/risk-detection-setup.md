<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/setup / last verified: 2026-12-10 -->

# Turn on risk detection for your agents

Choose the agents that risk detection reviews, run your first check, see the results, and turn on automatic pause. Access to self-hosted Claude Managed Agents is requested through your Anthropic account team; a Claude Console organization that already has access can be selected after signing in at https://platform.claude.com.

## Signature / Usage

Turn it on in the console on your server. To get email alerts, [set up email](./email.md) first. Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/email:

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

1. In the console, select **Risk detection** and click **Turn on risk detection**.
2. Uncheck any agents you want to leave out.
3. Click **Turn on for all agents** to start the first check.

The first check starts immediately. It sends the content of recent sessions to your inference provider, and the calls are billed to you (see [pricing](./risk-detection-pricing.md)). To change which agents are reviewed, click **More actions** (⋯) then **Select agents**.

## Before you begin

- **A release that includes risk detection:** to move to one, [upgrade your server](./upgrade.md).
- **The `admin` role:** to set up sign-in, see [console](./console.md).
- **Claude Haiku 5.5 at your inference provider:** the server's inference credential must be able to call `claude-haiku-5-5`. See availability details in [settings, results, and limits](./risk-detection-settings-and-limits.md).

## Check the result

The **Risk detection** page shows **Check running** until the check ends, which can take several minutes. Then it has one row per risk and agent, high risk first. Select a risk and then a session to see the finding, the evidence, and a recommended fix ([Investigate a flagged agent](./risk-detection-investigate-a-flagged-agent.md)). If the page shows an error, see [troubleshooting](./risk-detection-troubleshooting.md).

## Turn on automatic pause

See "Pause agents automatically" in [Risk detection](./risk-detection.md) for which agents get paused. A pause stops all of the agent's running sessions, blocks new sessions, and ends the sandboxes of all its sessions. Resuming doesn't bring the sandboxes back.

On the **Risk detection** page, click **More actions**, turn on **Auto-pause**, and confirm. To resume an agent, an administrator clicks **Resume** on its page. The next check can pause it again.

## Turn off risk detection

- To stop the checks, click **More actions** then **Turn off risk detection**.
- To turn off the feature on the server too, first resume any paused agents that you want to run again (the console can't resume them afterward). Then set `serve: false` under `risk_detection` in the settings file (see [configuration reference](./configuration-reference.md)) and apply the change. On Docker Compose, a `CMA_RISK_DETECTION__SERVE` line in `.env` overrides the file; delete it and follow the Docker Compose restart step in [Email](./email.md).

## Notes

- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/setup.md (fetched 2026-12-10).

## Related

- [Risk detection](./risk-detection.md)
- [Settings, results, and limits](./risk-detection-settings-and-limits.md)
- [Email](./email.md)
- [Upgrade](./upgrade.md)
