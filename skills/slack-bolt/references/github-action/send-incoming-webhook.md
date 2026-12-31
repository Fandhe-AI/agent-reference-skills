---
source: https://docs.slack.dev/tools/slack-github-action/sending-data-slack-incoming-webhook
---

# Send a message with an incoming webhook

Post to a channel or DM through an app's [incoming webhook](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks) URL.

## Signature / Usage

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Post a message in a channel
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    webhook: ${{ secrets.SLACK_WEBHOOK_URL }}
    webhook-type: incoming-webhook
    payload: |
      text: "*GitHub Action build result*: ${{ job.status }}\n${{ github.event.pull_request.html_url || github.event.head_commit.url }}"
      blocks:
        - type: "section"
          text:
            type: "mrkdwn"
            text: "GitHub Action build result: ${{ job.status }}\n${{ github.event.pull_request.html_url || github.event.head_commit.url }}"
```

Payload from a file with templated variables (run `actions/checkout` first so the file exists):

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Forward a saved message
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    payload-file-path: "./example-workflows/Technique_3_Slack_Incoming_Webhook/saved.data.json"
    payload-templated: true
    webhook: ${{ secrets.SLACK_WEBHOOK_URL }}
    webhook-type: incoming-webhook
  env:
    SLACK_CHANNEL_ID: ${{ secrets.SLACK_CHANNEL_ID }}
```

## Options / Props

| Input | Purpose |
| --- | --- |
| `webhook` | Incoming webhook URL (keep it in a secret) |
| `webhook-type` | `incoming-webhook` |
| `payload` / `payload-file-path` | Message, inline or from a file |
| `payload-templated` | Substitute variables in the payload |

| Output | Type | Meaning |
| --- | --- | --- |
| `ok` | boolean | Request succeeded |
| `response` | string | Response as stringified JSON |
| `time` | number | Unix time the step ended |

## Notes

- Setup: add the `incoming-webhook` bot scope, install the app and select a channel, then store the URL as `SLACK_WEBHOOK_URL`. More webhooks can be made on the Incoming Webhooks page.
- Messages use `mrkdwn` or [Block Kit](https://docs.slack.dev/block-kit).
- With the default `errors: false`, a failed request only logs a warning and the job goes on. Set `errors: true`, or test the step's `ok` output, before later steps rely on the delivery.

## Related

- [configuration](./configuration.md)
