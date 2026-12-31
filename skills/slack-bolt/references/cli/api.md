---
source: https://docs.slack.dev/tools/slack-cli/reference/commands/slack_api
---

# slack api

Call any Web API method from the terminal.

## Signature / Usage

```text
slack api <method> [key=value ...] [flags]
```

```shell
$ slack api auth.test
$ slack api chat.postMessage channel=C0123456 text="Hello"
$ slack api chat.postMessage --json '{"channel":"C0123456","text":"Hello"}'
$ slack api conversations.history channel=C0123456
$ slack api blocks.validate --no-auth blocks='[{"type":"section","text":{"type":"mrkdwn","text":"Hello"}}]'
```

## Options / Props

| Flag | Type | Default | Purpose |
| --- | --- | --- | --- |
| `--data` | string | — | Form-encoded body string |
| `--json` | string | — | JSON body with Bearer header |
| `-H, --header` | strings | — | Extra header, `"Key: Value"` |
| `-i, --include` | — | — | Print status and response headers |
| `-X, --method` | string | `POST` | HTTP method |
| `--no-auth` | — | — | Send without a token |

| Positional input | Encoding |
| --- | --- |
| Several `key=value` | Form-encoded, token in body |
| One argument starting with `{` or `[` | JSON, Bearer header |
| None | Form-encoded, token in body |

| Token priority | Source |
| --- | --- |
| 1 | `--token` |
| 2 | `--app`: installs the app and uses its bot token (needs a project) |
| 3 | `SLACK_BOT_TOKEN` |
| 4 | `SLACK_USER_TOKEN` |
| 5 | Prompt inside a project for an installed app or "No app" |

## Notes

- With `GET` or `HEAD`, `key=value` and `--data` go in the query string and the token in the `Authorization` header; a JSON body is sent unchanged.
- Without any token the request is sent unauthenticated.
- The body is always printed. The exit status is an error for non-2xx HTTP or `"ok": false`.
- Method list: [Web API methods](https://docs.slack.dev/reference/methods). For method details use the `slack-web-api` skill.

## Related

- [env](./env.md)
