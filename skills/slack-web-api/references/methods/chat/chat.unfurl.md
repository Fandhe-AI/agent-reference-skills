---
source: https://docs.slack.dev/reference/methods/chat.unfurl
---

# chat.unfurl

Supplies custom unfurls for URLs that users post or type in the composer.

## Signature / Usage

```http
POST https://slack.com/api/chat.unfurl
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.unfurl` |
| JavaScript (Bolt) | `app.client.chat.unfurl` |
| Python (Bolt) | `app.client.chat_unfurl` |
| Java (Bolt) | `app.client().chatUnfurl` |

Example success response:

```json
{
  "ok": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `links:write` |
| User token scopes | `links:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | no | — | Channel ID of the message; pair it with `ts`, or use `unfurl_id` with `source` instead. Documented as required for public channels. |
| `ts` | string | no | — | Timestamp of the message to unfurl. Documented as required for public channels. |
| `unfurls` | string | no | — | URL-encoded JSON map from URLs in the message to their unfurl blocks or attachments. Documented as required for public channels. |
| `user_auth_message` | — | no | — | Simply formatted text sent ephemerally to invite the user to authenticate for full unfurling; shows `Not now` and `Never ask me again` buttons. |
| `user_auth_required` | boolean | no | `0` | `true` or `1` means the user must install your app before unfurls for this domain trigger. |
| `user_auth_url` | — | no | — | Custom URL where users complete authentication in your app to enable unfurling; URL-encode it. Example: `https://example.com/onboarding?user_id=xxx`. |
| `user_auth_blocks` | — | no | — | URL-encoded JSON array of blocks sent ephemerally to invite the user to authenticate for full unfurling. |
| `unfurl_id` | string | no | — | ID of the link to unfurl; pair it with `source`, or use `channel` with `ts` instead. Example: `Uxxxxxxx-909b5454-75f8-4ac4-b325-1b40e230bbd8`. |
| `source` | string | no | — | Where the link is: `composer` (in the message composer) or `conversations_history` (already posted). Values: `composer`, `conversations_history`. Example: `composer`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_auth_user` | Authentication of the current user failed. |
| `cannot_find_channel` | This token couldn't locate the channel. |
| `cannot_find_message` | No message matches the request's `ts`. |
| `cannot_find_service` | No record was found allowing your app to unfurl in this workspace. |
| `cannot_parse_attachment` | The `unfurls` argument couldn't be parsed or understood. |
| `cannot_prompt` | The current user already saw and dismissed a prompt for this application. |
| `cannot_unfurl_message` | The provided URL isn't present in the message, so it can't be unfurled. |
| `cannot_unfurl_url` | Unfurling failed; possible causes include not acknowledging a `link_shared` event for that URL or the domain being on a workspace admin blocklist. |
| `invalid_metadata_format` | JSON-decoding `metadata` into the expected format failed. |
| `invalid_source` | The source for the unfurl is not valid. |
| `invalid_unfurl_id` | The unfurl ID is not valid. |
| `invalid_unfurls_format` | `unfurls` could not be JSON-decoded into a map from URLs to attachments. |
| `missing_channel` | The `channel` parameter is missing. |
| `missing_source` | The `source` parameter is missing. |
| `missing_ts` | The `ts` parameter is missing. |
| `missing_unfurl_id` | The `unfurl_id` parameter is missing. |
| `missing_unfurls` | The `unfurls` parameter is missing. |

## Notes

- Needs the `links:write` scope; bot and user tokens work (bot recommended). Pass `channel` with `ts`, or `unfurl_id` with `source`. The message must contain a fully qualified URL on a domain registered to the app. Repeat calls modify the same attachments.
- `unfurls` is a URL-encoded JSON object keyed by URL (not an array), one attachment each, buttons allowed. Either `unfurls` or `metadata` is required.
- `metadata` is URL-encoded JSON with `entity_type` and `entity_payload`, used to build a Work Object.
- `preview` applies to composer unfurls and is ignored for posted messages. Without `preview` and `title`, Canvas unfurls cannot show title text. `hide_color: true` removes the color bar, only with a file block; combined with other blocks it errors.
- `user_auth_url` or `user_auth_message` implies `user_auth_required`; if both are given, `user_auth_message` wins. The message supports simple formatting and has default buttons.
- `user_auth_blocks` overrides the default buttons; with `user_auth_message` also set, the message shows in the notification and the blocks in the ephemeral message.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
