---
source:
  - https://docs.slack.dev/apis/web-api
  - https://docs.slack.dev/apis/events-api/using-socket-mode
  - https://docs.slack.dev/reference/methods/chat.postMessage
  - https://docs.slack.dev/reference/methods/conversations.list
  - https://docs.slack.dev/reference/methods/apps.connections.open
  - https://docs.slack.dev/reference/methods/auth.test
  - https://docs.slack.dev/changelog/2020-11-no-more-tokens-in-querystrings-for-newly-created-apps
  - https://docs.slack.dev/changelog/2026-11-get-head-requests-with-body
---

# curl

Official Web API request samples that send the token in the `Authorization` header. Check `ok` in each JSON response.

## Check a token with auth.test

Use the official `slack api auth.test` example in [slack-api-cli.md](./slack-api-cli.md). The method needs no scope.

## Post a message with chat.postMessage

> **Warning**: this sends a message to a channel.

cURL sample from https://docs.slack.dev/apis/web-api. Replace the channel ID with your own; the method requires `chat:write`.

Adapted (not in the official docs): the sample token is replaced with a double-quoted `$SLACK_BOT_TOKEN`, and a stray `<` after the URL is removed.

```sh
curl -X POST -H "Authorization: Bearer $SLACK_BOT_TOKEN" \
-H 'Content-type: application/json' \
--data '{"channel":"C123ABC456","text":"I hope the tour went well, Mr. Wonka.","attachments": [{"text":"Who wins the lifetime supply of chocolate?","fallback":"You could be telling the computer exactly what it can do with a lifetime supply of chocolate.","color":"#3AA3E3","attachment_type":"default","callback_id":"select_simple_1234","actions":[{"name":"winners_list","text":"Who should win?","type":"select","data_source":"users"}]}]}' \
https://slack.com/api/chat.postMessage
```

## List channels with conversations.list

HTTP request sample from https://docs.slack.dev/changelog/2020-11-no-more-tokens-in-querystrings-for-newly-created-apps.

Adapted (not in the official docs): the sample token is replaced with a placeholder.

```http
GET https://slack.com/api/conversations.list?limit=50
Authorization: Bearer xoxb-your-token
```

Scopes listed for the method: `channels:read`, `groups:read`, `im:read`, `mpim:read`. From 17 February 2027, a `GET` request that carries a body is rejected. For the next page, pass `response_metadata.next_cursor` back as `cursor`.

## Get a Socket Mode URL with apps.connections.open

cURL sample from https://docs.slack.dev/apis/events-api/using-socket-mode. It requires an app-level token with `connections:write`; passing that token as a POST parameter is an error. The response `url` is the WebSocket address.

Adapted (not in the official docs): the sample token is replaced with `$SLACK_APP_TOKEN`.

```sh
curl -X POST "https://slack.com/api/apps.connections.open" \
-H "Content-type: application/x-www-form-urlencoded" \
-H "Authorization: Bearer $SLACK_APP_TOKEN"
```

## Notes

- The `chat.postMessage` sample in the source ends its URL with a stray `<`, which is removed here.
