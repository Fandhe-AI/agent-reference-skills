---
source: https://docs.slack.dev/tools/slack-github-action/sending-data-webhook-slack-workflow
---

# Start a Workflow Builder workflow with a webhook

Send variables to a workflow's webhook trigger. Requires a paid Slack plan.

## Signature / Usage

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Send custom event details to a Slack workflow
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    webhook: ${{ secrets.SLACK_WEBHOOK_URL }}
    webhook-type: webhook-trigger
    payload: |
      status: "${{ job.status }}"
      option: "false"
```

Flatten and stringify the default GitHub payload:

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Flatten the default GitHub payload
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    payload-delimiter: "_"
    webhook: ${{ secrets.SLACK_WEBHOOK_URL }}
    webhook-type: webhook-trigger
```

Webhook trigger definition that maps the flattened names:

```json
{
  "type": "webhook",
  "name": "Status sharing",
  "description": "Update a channel with commit details",
  "workflow": "#/workflows/follow_recent_commits",
  "inputs": {
    "commit_message": {
      "value": "{{data.payload_head_commit_message}}"
    },
    "commit_repository": {
      "value": "{{data.payload_repository_full_name}}"
    }
  }
}
```

## Options / Props

| Input | Purpose |
| --- | --- |
| `webhook` | Workflow webhook URL (keep it in a secret) |
| `webhook-type` | `webhook-trigger` |
| `payload` | Variables inline |
| `payload-file-path` | JSON or YAML file of variables |
| `payload-delimiter` | Flatten nested keys with this string and stringify values |

| Output | Type | Meaning |
| --- | --- | --- |
| `ok` | boolean | Request succeeded |
| `response` | string | Response as stringified JSON |
| `time` | number | Unix time the step ended |

## Notes

- Setup: create a workflow that starts from a webhook, store its URL as `SLACK_WEBHOOK_URL`, then use the payload variables in the workflow steps.
- Workflow Builder needs flat variables with string values. With no payload the event context and payload are sent.
- With the default `errors: false`, a failed request only logs a warning and the job goes on. Set `errors: true`, or test the step's `ok` output, before later steps rely on the delivery.
- For escaping free text in an inline payload the source uses `${{ toJSON(github.event.release.body) }}`.

## Related

- [configuration](./configuration.md)
