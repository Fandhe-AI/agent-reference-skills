---
source: https://docs.slack.dev/reference/methods/users.profile.set
---

# users.profile.set

Updates a user's profile fields, including custom status.

## Signature / Usage

```http
POST https://slack.com/api/users.profile.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.profile.set` |
| JavaScript (Bolt) | `app.client.users.profile.set` |
| Python (Bolt) | `app.client.users_profile_set` |
| Java (Bolt) | `app.client().usersProfileSet` |

Example success response:

```json
{
  "ok": true,
  "profile": {
    "title": "Head of Coffee Production",
    "phone": "",
    "skype": "",
    "real_name": "John Smith",
    "real_name_normalized": "John Smith",
    "display_name": "john",
    "display_name_normalized": "john",
    "fields": {
      "Xf0111111": {
        "value": "Barista",
        "alt": ""
      },
      "Xf0222222": {
        "value": "2022-04-11",
        "alt": ""
      },
      "Xf0333333": {
        "value": "https://example.com",
        "alt": ""
      }
    },
    "status_text": "Watching cold brew steep",
    "status_emoji": ":coffee:",
    "status_emoji_display_info": [],
    "status_expiration": 0,
    "avatar_hash": "123xyz",
    "start_date": "2022-03-21",
    "email": "johnsmith@example.com",
    "pronouns": "they/them/theirs",
    "huddle_state": "default_unset",
    "huddle_state_expiration_ts": 0,
    "first_name": "john",
    "last_name": "smith",
    "image_24": "https://.../...-24.png",
    "image_32": "https://.../...-32.png",
    "image_48": "https://.../...-48.png",
    "image_72": "https://.../...-72.png",
    "image_192": "https://.../....-192png",
    "image_512": "https://.../...-512.png"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `users.profile:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `name` | string | no | — | Single key to set; only allowed when `profile` is not sent. Example: `first_name`. |
| `profile` | string | no | — | URL-encoded JSON hash of key:value pairs. Up to 50 fields, with field names limited to 255 characters. Example: `{ first_name: "John", ... }`. |
| `user` | string | no | — | ID of the user to modify; only admins on paid teams may pass it. |
| `value` | string | no | — | Value for the single key; only allowed when `profile` is not sent. Example: `John`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_update_admin_user` | An admin's profile can be updated only by a primary owner. |
| `email_taken` | The email is already taken. |
| `frontline_member_username_change_not_allowed` | Frontline members' usernames can be changed only by an admin, not by themselves. |
| `invalid_emoji_not_allowed` | That emoji is not allowed. |
| `invalid_ooo_message` | The Out of Office message is not valid. |
| `invalid_profile` | The profile object is not valid JSON; check that it is URL encoded. |
| `invalid_starts_with_at` | Names may not begin with `@`. |
| `must_clear_both_status_text_and_status_emoji` | To clear a status, set both `status_text` and `status_emoji` to `''`. |
| `name_not_allowed` | A name may not contain a URL. |
| `not_admin` | Editing another user's profile is admin-only, and some fields such as `email` can be changed only by an admin. |
| `not_app_admin` | Editing a bot user's profile is limited to team owners and selected members. |
| `partial_profile_set_failed` | Setting the user profile failed. |
| `permission_denied` | Permission was denied. |
| `profile_set_failed` | The user profile could not be set. |
| `reserved_name` | The first or last name is reserved. |
| `sudo_required` | A sudo session is needed for this request. |
| `too_long` | The custom status exceeds the 100 maximum. |
| `two_factor_recovery_frozen` | You cannot change your own email address at present; retry later. |
| `username_same` | The new username matches the current one. |

## Notes

- Needs an `xoxp-` token and Data source set to API. Editing others needs a paid plan and an Owner/Admin (Enterprise: Org Owner/Admin) ranked above the target; non-org Owners/Admins can still change usernames and display names. Org users cannot edit themselves.
- Use `name`/`value` for one field or `profile` for several; custom fields go in `fields`, keyed by `team.profile.get` IDs. Prefer `application/json` (form posts URL-encode `profile`). Workspace tokens need an `x-slack-user` header.
- Max length: `display_name` 80, `real_name` 50, `status_text` 100, `alt` 256. One-word `real_name` clears `last_name`; names cannot be `slackbot`. Email: admin-only on paid teams, not your own, applied after link confirmation.
- Custom limits: `text`/`link` 256, `long_text` 5,000 (`mrkdown`), `user` 25 comma-separated IDs, `tags` 50 per tag, 75 per element for end users. Take only IDs from `team.profile.get`, not its schema, for payloads.
- Empty `status_text` and `status_emoji` clear a status; expiration `0` or omitted never expires. `start_date` (Business+/Enterprise Grid) syncs with its custom field. Images use `users.setPhoto`; `skype` stays empty.
- Success fires `user_change` with the full user. Name Pronunciation is set by field ID; name recordings cannot be updated through the API.
- Profile updates have special rate limits: at most 10 per minute for a single user and 30 user profiles per minute per token, with some burst allowed.
- In the examples `fields` is an object keyed by field ID, each entry holding `value` and `alt`. The field's `type` limits `value`: `date` needs a real date and `options_list` takes a choice listed in the field's `possible_values`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
