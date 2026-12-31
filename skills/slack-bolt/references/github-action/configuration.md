---
source:
  - https://docs.slack.dev/tools/slack-github-action
  - https://docs.slack.dev/tools/slack-github-action/gathering-variables
  - https://docs.slack.dev/tools/slack-github-action/additional-configurations
---

# Techniques and common configuration

`slackapi/slack-github-action` sends data to Slack or runs Slack CLI commands from GitHub Actions.

## Signature / Usage

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Attempt to call an unknown method
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    errors: true
    method: chat.reverse
    token: ${{ secrets.SLACK_BOT_TOKEN }}
    payload: |
      text: "palindrome"
```

Proxy setup is identical across the sending techniques; retries are described for API method and webhook requests:

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags.

```yaml
- name: Post to a Slack channel via a proxy
  uses: slackapi/slack-github-action@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
  with:
    method: chat.postMessage
    proxy: "http://proxy.example.org:8080" # Change this to a custom value
    token: ${{ secrets.SLACK_BOT_TOKEN }}
    payload: |
      channel: ${{ secrets.SLACK_CHANNEL_ID }}
      text: "This message was sent through a proxy"
```

## Options / Props

| Technique | Page |
| --- | --- |
| Webhook that starts a Workflow Builder workflow | [send-workflow-webhook.md](./send-workflow-webhook.md) |
| Web API method with a token | [send-api-method.md](./send-api-method.md) |
| Incoming webhook message | [send-incoming-webhook.md](./send-incoming-webhook.md) |
| Slack CLI commands | [cli-commands.md](./cli-commands.md) |

| Input | Default | Purpose |
| --- | --- | --- |
| `errors` | `false` | `true` fails the step on a failed request; otherwise a warning and `ok` output |
| `payload-templated` | — | Replace templated variables with event context and payload values |
| `proxy` | — | HTTPS proxy; `HTTPS_PROXY` / `https_proxy` also work |
| `retries` | `5` | `0` none, `5` (five in five minutes), `10` (ten in about thirty minutes), `RAPID` burst |
| `api` | `https://slack.com/api/` | Base URL for `method` requests, for example for testing |

## Notes

- Invalid action inputs, such as a missing payload, always fail the step.
- Data comes from the default GitHub event context and payload, or from a custom payload with variables. Some techniques constrain what is valid.
- Retries use `@slack/web-api` for API methods and `@slack/webhook` for webhooks.
- Corrected from the official docs: the page names `axios-retry` for webhooks, but [src/webhook.js](https://github.com/slackapi/slack-github-action/blob/main/src/webhook.js) passes the retry policy to `@slack/webhook`, which retries with `p-retry`.
- Use the latest version; [release notes](https://github.com/slackapi/slack-github-action/releases) include migration guides from `@v1` through `@v4`. MIT licensed.

## Related

- [cli-commands](./cli-commands.md)
