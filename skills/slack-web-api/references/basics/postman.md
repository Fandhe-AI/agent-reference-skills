---
source: https://docs.slack.dev/apis/web-api/using-web-api-with-postman
---

# Using the Web API with Postman

Try Web API methods from the Postman client with a bot or user OAuth token.

## Signature / Usage

`conversations.create` failure with a missing argument:

```json
{
    "ok": false,
    "error": "missing_argument",
    "arg": "team_id"
}
```

`admin.conversations.createForObjects` success:

```json
{
  "ok": true,
  "channel_id": "C123456ABC"
}
```

## Options / Props

| Request | Parameters | Token and scope |
| --- | --- | --- |
| `POST https://slack.com/api/conversations.create` | `name`, `is_private`, `team_id` (Enterprise orgs only) | Bot (`xoxb-`), `channels:manage` |
| `POST https://slack.com/api/chat.postMessage` | `channel`, `text` | Bot (`xoxb-`), `chat:write` |
| `POST https://slack.com/api/admin.conversations.createForObjects` | `object_id`, `salesforce_org_id` | User (`xoxp-`), `admin.conversations:manage_objects` |

| Postman tab | Setting |
| --- | --- |
| Authorization | Type **Bearer Token** |
| Headers | `Content-type: application/x-www-form-urlencoded` |
| Params | One key-value pair per argument |
| Body | Not used in these examples |

## Notes

- Create an app, add bot and user scopes under **OAuth & Permissions**, then install it to the workspace (or enable org readiness and install to the organization, then add the app to a workspace).
- `admin.*` scopes are highly privileged and need an administrator to grant them.
- Private channels would also need scopes such as `groups:write` and `im:write`.
- `not_in_channel` from `chat.postMessage`: add the app to the channel (for example by mentioning it).
- `not_allowed_token_type` from the admin method: a bot token was used instead of a user token.
- Keep tokens in Postman environment variables; never commit or share them.
- The source spells the admin scope both `admin.conversations:manage_objects` and `admin.conversations.manage_objects`.

## Related

- [Web API basics](./web-api.md)
- [Token types](https://docs.slack.dev/authentication/tokens)
