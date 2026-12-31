---
source: https://docs.slack.dev/tools/slack-github-action/sending-data-slack-api-method
---

# Send data with a Web API method

Call any [Slack API method](https://docs.slack.dev/reference/methods) with a bot, user or other token.

## Signature / Usage

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Post text to a Slack channel
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    method: chat.postMessage
    token: ${{ secrets.SLACK_BOT_TOKEN }}
    payload: |
      channel: ${{ secrets.SLACK_CHANNEL_ID }}
      text: "howdy <!channel>!"
```

Update or thread a message by using an earlier step's `ts` output (the parent step needs an `id`):

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Conclude the deployment
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    method: chat.postMessage
    token: ${{ secrets.SLACK_BOT_TOKEN }}
    payload: |
      channel: ${{ secrets.SLACK_CHANNEL_ID }}
      thread_ts: "${{ steps.deployment_message.outputs.ts }}"
      text: "Deployment finished! :rocket:"
```

Upload a file (run `actions/checkout` first):

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Share a file to that channel
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    method: files.uploadV2
    token: ${{ secrets.SLACK_BOT_TOKEN }}
    payload: |
      channel_id: ${{ secrets.SLACK_CHANNEL_ID }}
      initial_comment: "the results are in!"
      file: "./path/to/results.out"
      filename: "results-${{ github.sha }}.out"
```

## Options / Props

| Input | Purpose |
| --- | --- |
| `method` | Web API method name |
| `token` | Token with the method's scopes |
| `payload` | Method arguments (YAML or JSON) |

| Output | Type | Meaning |
| --- | --- | --- |
| `ok` | boolean | Request succeeded |
| `response` | string | Response as stringified JSON |
| `time` | number | Unix time the step ended |
| `channel_id` | string | Returned by some methods |
| `ts` | string | Message or event timestamp, some methods |
| `thread_ts` | string | Parent message timestamp, some methods |

## Notes

- Setup: create or reuse an app, add the method's scopes under OAuth & Permissions, install, store the token as a secret such as `SLACK_BOT_TOKEN`. A token works for one workspace only.
- Methods needing an app configuration token use the workspace's [configuration token](https://docs.slack.dev/authentication/tokens), not an app token.
- `chat.postMessage` and `chat.update` need the `chat:write` scope; `files.uploadV2` needs `files:write`.
- For `chat.postMessage`, invite the app's bot to the channel.
- `<!channel>` in the first example notifies everyone in the channel; drop it for routine messages.
- With the default `errors: false`, a failed request only logs a warning and the job goes on. Set `errors: true`, or test the step's `ok` output, before later steps rely on the delivery.
- Payloads can include `blocks` and `attachments`; `chat.update` needs `channel` and `ts`.

## Related

- [configuration](./configuration.md)
