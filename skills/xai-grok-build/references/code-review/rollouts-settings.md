---
source: https://docs.grok.com/build/agents-window/rollouts
---

# Rollouts settings

Rollouts settings: code access, deployment events, data sources, notifications, and which changes to monitor.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/rollouts (Send deployment events, Append the finished event). Deployment events are the code-level part of these settings.

Adapted (not in the official docs): `curl -sf` makes HTTP errors fail the call, and `|| echo ... >&2` turns a failed report into a warning so it cannot stop a deploy job that exits on errors.

```bash
curl -sf -X POST https://api.cursor.com/factory.v1.DeploymentsService/AppendDeploymentEvent -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "Connect-Protocol-Version: 1" \
  -d '{"name":"'"$DEPLOYMENT"'","event":{"completed":{"succeeded":{}},"actor":"'"$CI_JOB_URL"'"}}' \
  || echo "warning: Rollouts AppendDeploymentEvent failed; continuing the deploy" >&2
```

## Options / Props

| Section | Description |
| :------ | :---------- |
| **Code access** | The repositories Rollouts watches, up to 200, and which changes to monitor. |
| **Deployment events** | How your pipeline reports what gets deployed and where. |
| **Data sources** | The MCP connections Rollouts queries to verify deployed changes and detect regressions. |
| **Notifications** | How you hear about deployments and regressions on your changes. |

## Notes

- The switch at the top of Settings turns Rollouts on or off for your team; its label reads **Enabled** or **Disabled**. Only team admins can turn Rollouts on or off or set up deployment events. Other members see those controls but can't change them.
- **Which changes to monitor**: describe in plain English the pull requests Rollouts should skip. By default, Rollouts skips changes that can't affect what runs in a deployed environment: documentation-only changes, formatting, lint, or typo fixes with no behavior change, and test-only changes. Clear the text to monitor every change in the watched repositories. A pull request is skipped only when it clearly matches. When Rollouts skips a pull request, it says why in a comment; to monitor it anyway, mention the handle the comment names.
- Notifications: turn on **Personal Slack Notifications** to hear about your changes in Slack. It starts with **Issues found** messages only. To also hear when a deployment succeeds or fails, or when a check finds no issues, turn on **Deployment succeeded**, **Deployment failed**, or **Check clear**. Under **Deliver to**, choose **Direct message** or **Channel**. For a channel, enter a public channel name or its ID, invite each app named under the field, then save. Slack Connect channels aren't supported.
- A team admin must add Rollouts to Slack first. Only team admins can change the team's notification defaults. Turning on the team default sends members a Slack message when a check finds issues with their pull request, until they change their own settings. Enabling Rollouts switches **Slack notifications for the team** on for **Issues found** messages, unless the team already has notification defaults. Slack notifications aren't available in Privacy Mode.
- Adapted from the official docs: the source says "A failed report must never fail the deploy", but its command uses `curl -s` with no failure handling, so in a CI shell that stops on errors a network or HTTP error from the report would stop the deploy job; the example uses `curl -sf` and `|| echo "warning: ..." >&2` so the deploy continues.
- Source: https://docs.grok.com/build/agents-window/rollouts (retrieved 2026-12-07)

## Related

- [rollouts-overview.md](./rollouts-overview.md)
- [rollouts-setup.md](./rollouts-setup.md)
