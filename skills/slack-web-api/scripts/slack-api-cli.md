---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_api
  - https://docs.slack.dev/changelog/2026/12/07/slack-cli
  - https://docs.slack.dev/changelog/2026-11-get-head-requests-with-body
---

# Slack CLI: slack api

Call a Web API method through the Slack CLI. All command samples below come from https://docs.slack.dev/tools/slack-cli/reference/commands/slack_api. The leading `$` is the shell prompt; do not type it.

## Command syntax

```text
slack api <method> [key=value ...] [flags]
```

| Input or flag | Effect |
| --- | --- |
| `key=value` arguments, or none | Form-encoded; the token travels in the body |
| One argument starting with `{` or `[` | JSON body with a Bearer header |
| `--json` | JSON body with a Bearer header |
| `--data` | Form-encoded body given as one string |
| `-X`, `--method` | HTTP method, `POST` by default |
| `-H`, `--header` | Extra header, `Key: Value` |
| `-i`, `--include` | Also print the status code and response headers |
| `--no-auth` | Send no token |

With `GET` or `HEAD`, `key=value` pairs and `--data` become query parameters and the token moves to the header. A JSON body is still sent, so do not use `--json` with `GET`. Use CLI v4.12.0 or later and pass `GET` arguments as `key=value`.

## Token selection

The first available source wins: `--token` (`-` reads standard input), `--app` (installs the app and uses its bot token; needs a project), `SLACK_BOT_TOKEN`, `SLACK_USER_TOKEN`, then an app prompt inside a project. With none, the request goes out unauthenticated.

`SLACK_APP_TOKEN` is not on that list. For `apps.connections.open`, use the command in [curl.md](./curl.md).

## Connection and authentication check

Official examples (excerpt):

```console
# Test your API connection
$ slack api api.test

# Check authentication
$ slack api auth.test
```

## Read channels and messages

Reading messages needs the history scope of the conversation type (`channels:history` for public channels); the other three commands need the matching read scope (`channels:read`).

Official examples (excerpt):

```console
# Fetch messages from a channel
$ slack api conversations.history channel=C0123456

# Get channel details
$ slack api conversations.info channel=C0123456

# List channels
$ slack api conversations.list

# List members in a channel
$ slack api conversations.members channel=C0123456
```

## Read a user

Needs `users:read`.

Official example (excerpt):

```console
# Get user details
$ slack api users.info user=U0123456
```

## Send a message

Needs `chat:write`.

> **Warning**: each command sends a message to a channel.

Official examples (excerpt):

```console
# Send a message to a channel using form-encoded string
$ slack api chat.postMessage channel=C0123456 text="Hello"

# Send a message to a channel using JSON
$ slack api chat.postMessage --json '{"channel":"C0123456","text":"Hello"}'
```

## Update a message

Needs `chat:write`.

> **Warning**: this changes an existing message.

Official example (excerpt):

```console
# Update a message
$ slack api chat.update channel=C0123456 ts=1234567890.123456 text="Updated"
```

## Create a channel

Needs `channels:manage` with a bot token for a public channel.

> **Warning**: this creates a channel.

Official example (excerpt):

```console
# Create a channel
$ slack api conversations.create name=new-channel
```

## Validate Block Kit without a token

Official example (excerpt):

```console
# Validate Block Kit blocks (no auth required)
$ slack api blocks.validate --no-auth blocks='[{"type":"section","text":{"type":"mrkdwn","text":"Hello"}}]'
```

## Exit status in scripts

The command fails on an HTTP status outside 2xx or a JSON response with `"ok": false`. Since CLI v4.15.0, the `"ok": false` case exits with code 1. The response body is printed either way.
