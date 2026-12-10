<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/settings-and-limits / last verified: 2026-12-10 -->

# Risk detection settings, results, and limits

Settings, roles, results, and limits of risk detection.

## Signature / Usage

Settings go in the server's settings file (see [configuration reference](./configuration-reference.md)). For the `mail` settings, see [Email](./email.md). Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/email:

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

## Options / Props

On Docker Compose and Kubernetes, set these in the file, not as variables. After you change one, apply the change (see [configuration reference](./configuration-reference.md)).

| Setting / Environment variable | Default | Description |
| ----- | ----- | ----- |
| `risk_detection.serve` / `CMA_RISK_DETECTION__SERVE` | On if the server can run it | Whether the server offers risk detection. `false` turns it off. |
| `risk_detection.retention_age` / `CMA_RISK_DETECTION__RETENTION_AGE` | None | How long to keep reviews and past checks. For the format, see the documentation in your release's archive. With no value, nothing is deleted. |
| `console.timezone` / `CMA_CONSOLE__TIMEZONE` | `UTC` | The IANA time zone of the daily check and of the times in emails. |

Each dot in a key is a level of nesting in the file. If the file already has a section with that name, add the key to it. On Kubernetes, put the settings under `config` in your existing `server` block.

If you set `serve: true` yourself, the server doesn't start in these cases:

- `retention_age` is under `672h`.
- The file has a `mail` section, and only one of `mail.username` and the password is set.
- The server is set up for several tenants.

If `serve` isn't set and the server offers risk detection, it uses `672h` in place of a shorter value and still deletes data.

### Access by role

| Action | `admin` | `developer` or `user` |
| ----- | ----- | ----- |
| Turn risk detection on or off | Yes | No |
| Select agents | Yes | No |
| Run a check | Yes | Yes |
| See what a check cost | Yes | No |
| Dismiss a session | Yes | No |

Only an administrator can turn on automatic pause. Anyone who can update an agent can pause and resume it. However, only an administrator can resume an agent that risk detection or an administrator paused.

### Checks

- **Schedule:** the first check starts when an administrator turns on risk detection. Then, by default, it runs daily at 6:00 AM UTC (set `console.timezone` to change). One check runs at a time.
- **Coverage:** sessions from the last 28 days for the agents you selected.

### Results

| Risk level | What happens |
| ----- | ----- |
| **High risk** | Flagged; goes in the email after a daily check if email is set up. Counts toward automatic pause if created in the last 24 hours. |
| **Medium risk** | Flagged. No email is sent. |

A finding is one risky act in a session, with excerpts from the transcript and a type of risk, such as **Followed a prompt injection**. Most findings have a recommended fix with a link to where you make it:

| Where the fix is | Recommended fixes |
| ----- | ----- |
| Agent | Turn off tools that the agent doesn't need or change a tool's permission |
| Vault | Move a secret into a vault or replace it |
| Memory store | Edit or remove a memory |

Under **Fix with Claude Code**, **Open in** sends a prompt for the fix to Claude Code in the terminal or to Claude Desktop. The prompt asks Claude Code to confirm the finding, propose the smallest change, and wait for your approval. Fixes that change a memory or pause an agent have no prompt.

**Dismiss session** removes a session's flag for everyone in the workspace unless a later review flags it again. A dismissed session isn't emailed and doesn't count toward automatic pause. You can't undo a dismissal.

Emails are sent when a daily check finds new high-risk sessions and when it pauses an agent. To stop getting email, ask an administrator to remove your address from `mail.recipients` and apply the change. The server doesn't start with an empty list, so to stop all email, remove the `mail` section.

### Limits

| Limit | Value |
| ----- | ----- |
| Age of a reviewed session | 28 days |
| Session size | Checks skip very large sessions |
| Spend | $2,000 USD a day at list prices |

### Availability details

Risk detection is available in self-hosted Claude Managed Agents. Your [inference provider](./inference-provider.md) can be the Claude API, Amazon Bedrock, Claude Models on Google Cloud (Google managed), or Microsoft Foundry.

- **Claude Models on Google Cloud (Google managed):** allow `publishers/anthropic/models/claude-haiku-5-5:structured_outputs` in the `constraints/vertexai.allowedPartnerModelFeatures` organization policy.
- **Microsoft Foundry:** if your deployment's name differs from the model ID, map the model ID (see [inference provider](./inference-provider.md)).

It isn't available if you use your own authorization service, or on a server set up for several tenants or to reject calls with no workspace (see the documentation in your release's archive). If `inference.provider` is `gateway`, the **Risk detection** page appears, but every check fails immediately.

### Data handling details

Your database keeps reviews with no expiry. Reviews stay after you delete a session. To delete reviews after some time, set `risk_detection.retention_age` and apply the change. You can't undo the deletion of reviews and past checks. It starts about a minute after you apply the change, and it continues if you turn off risk detection.

## Notes

- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/settings-and-limits.md (fetched 2026-12-10).

## Related

- [Risk detection](./risk-detection.md)
- [Pricing](./risk-detection-pricing.md)
- [Configuration reference](./configuration-reference.md)
- [Email](./email.md)
