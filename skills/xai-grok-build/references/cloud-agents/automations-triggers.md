---
source: https://docs.grok.com/build/agents-window/cloud-agent/automations
---

# Automation triggers

Triggers decide when an automation runs. An automation can have more than one trigger and runs when any trigger fires.

## Signature / Usage

Webhook trigger: POST to the automation's private endpoint (save the automation to get its URL, then **Generate auth header** to create its webhook API key):

```bash
curl --request POST \
  --url https://api2.cursor.sh/automations/webhook/YOUR_AUTOMATION_ID \
  --header 'Authorization: Bearer YOUR_WEBHOOK_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{ "context": "Summarize incident INC-4821 for the on-call channel." }'
```

## Options / Props

Core source control triggers (GitHub, GitLab, Bitbucket Cloud):

| Trigger | When |
| :-- | :-- |
| **Draft opened** | When a draft pull request is created. |
| **Pull request opened** | When a non-draft PR is created or a draft is marked ready for review. |
| **Pull request pushed** | When new commits are pushed to an existing PR. |
| **Pull request merged** | When a PR is merged. |
| **Push to branch** | When commits are pushed to a specific branch outside a pull request. |
| **Comment added** | When someone leaves a top-level comment on a pull request. |

Provider-specific triggers:

| Provider | Extra triggers |
| :-- | :-- |
| GitHub | **Pull request label changed**, **Issue label changed**, **CI completed**, **Issue comment**, **PR review comment**, **PR review submitted**, **Review thread updated**, **Workflow run completed** |
| GitLab | **Pull request label changed** (merge request), **Pull request approved** |
| Bitbucket Cloud | **Pull request approved** (no label or inline review-comment triggers) |
| Slack | **New message in channel**, **Emoji reaction**, **Channel created** |
| Linear | **Issue created**, **Status changed**, **End of cycle** |
| Sentry | **Issue created**, **Issue updated**, **Any issue event** |
| PagerDuty | **Incident triggered**, **Incident acknowledged**, **Incident resolved**, **Any incident event** |

Webhook responses:

| Status | Meaning |
| :-- | :-- |
| `200` | Cloud agent started; the ID is returned as `backgroundComposerId`. |
| `400` | The request was malformed, the key can't start this automation, or no cloud agent started. The `error` field says why. |
| `401` | The key is missing, unknown, or lacks the scope for this automation. |
| `403` with `team_ip_allowlist_violation` | The caller's IP address isn't on the team's IP allow list. |
| `503` with `team_ip_allowlist_unavailable` | The IP allow list couldn't be checked. Retry the request. |
| `422` | For an automation a Project set up, the `Idempotency-Key` header was already used with a different body. A retry with the same key and body reuses the first run. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/automations#webhook-triggers (retrieved 2026-12-07)
- For Slack or cron schedules Grok Build defaults to no repository; for source control triggers, specifying a repo or repos is required.
- **Scheduled triggers**: preset options or a cron expression; they may run with a delay but will not start before the indicated time.
- **Workflow run completed** (GitHub): when a GitHub Actions workflow run started by a `push` event finishes. Runs started by `pull_request`, `workflow_dispatch`, or `schedule` don't match; use **CI completed** for pull request checks. The **Workflow** filter matches the workflow file name, such as `deploy.yml`.
- Bitbucket support covers Bitbucket Cloud (`bitbucket.org`) only; Bitbucket Server and Data Center are not supported.
- Pull request triggers don't run on PRs opened from forks ("Fork pull requests not supported" error), except **Pull request merged**, which starts from the merge commit.
- Slack triggers: only public Slack channels are visible. Without a message filter, **New message in channel** fires only on top-level channel messages; add a keyword or regex filter to include threaded replies.
- Webhook auth: send the key in an `Authorization: Bearer` header; **Copy auth header** copies the whole header line. The body can be any JSON; if it's an object with a string `context` field, the agent gets that text with the automation's prompt and the other fields as the webhook payload. For a service-account automation you can instead send a team API key with **Trigger automations** (`agent:*`) or **Admin** (`admin:*`); **Run Cloud Agents** alone doesn't reach the webhook.
- An automation can continue in later runs on the same agent, for example when its [Terraform workflow](https://registry.terraform.io/providers/cursor/cursor/latest/docs) sets `effort_level = "hard"`, so a `FINISHED` run or an `IDLE` agent doesn't mean it's done (retrieved 2026-12-26). `effort_level` here is the setting the official page names for a Terraform workflow; it is separate from the `effort` parameter of `model_selection` (`low` to `max`, see [automations.md](./automations.md)).
- Following a webhook run: use `backgroundComposerId` as the agent ID in the Cloud Agents API; poll Get An Agent for `latestRunId` and Get A Run for status and `result`. To stream or list runs use a service account API key from the automation's team with **Run Cloud Agents**; for **Me** automations use the creator's user API key. Nothing in the API marks the last run; as a heuristic keep polling for 10 minutes after the latest run ends. See [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md).
- Sentry triggers run when error and issue events occur in your Sentry project. Only team admins can connect or disconnect a team's PagerDuty integration. **Status changed** (Linear) accepts one or more statuses after **to**, or **Any status**.

## Related

- [automations.md](./automations.md)
- [api-webhooks.md](./api-webhooks.md)
