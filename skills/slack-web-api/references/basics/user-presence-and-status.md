---
source: https://docs.slack.dev/apis/web-api/user-presence-and-status
---

# User presence and status

Custom status is part of the user profile; presence is `active` or `away`.

## Signature / Usage

Set a status with `users.profile.set` and a user token:

```http
POST /api/users.profile.set
Host: slack.com
Content-type: application/json; charset=utf-8
Authorization: Bearer xoxp-your-token

{
    "profile": {
        "status_text": "riding a train",
        "status_emoji": ":mountain_railway:",
        "status_expiration": 0
    }
}
```

## Options / Props

| Profile field | Type | Description |
| --- | --- | --- |
| `status_text` | string | Up to 100 characters; no markup or mentions, `:emoji:` allowed |
| `status_emoji` | string | Workspace emoji; animated ones appear frozen; clearing it applies `:speech_balloon:` |
| `status_expiration` | integer | Unix time in seconds; `0` or omitted means no expiry |

| Task | Method or event | Scope |
| --- | --- | --- |
| Read status | `users.info`, `users.list` | `users:read` |
| Read status | `users.profile.get` | `users.profile:read` |
| Write status | `users.profile.set` | `users.profile:write` |
| Status changes | `user_change` event | |
| Read presence | `users.getPresence` | |
| Set presence | `users.setPresence` (`away` or `auto`) | |

## Notes

- Clear a status with empty strings for both `status_text` and `status_emoji`.
- With form encoding, `profile` must be URL-encoded JSON; JSON bodies are recommended.
- Bot users have no profile or status. Admins on paid teams can set another user's status with the `user` parameter.
- Users go `away` after 10 minutes of inactivity (client-dependent; not bots). A manual `away` persists across connections and wins over automatic state; `active` cannot be forced.
- Events API bots can only toggle presence in app settings (*Bot Users* panel, or the *Live App Settings* panel for Marketplace apps; the Events API guide points to the **App Home** tab). When on, the profile has `always_active: true` and `presence` still reads `away`, yet clients show the bot as active.
- RTM bots are `active` while connected; `users.setPresence` can only set them `away`.
- Presence events are not available through the Events API.
- RTM (legacy): `presence_change` needs a `presence_sub` message listing every user ID each time (500 is a good maximum; it lasts only for the session). `presence_query` takes up to 500 IDs. Both are rate limited.
- RTM batched presence requires `batch_presence_aware=1` on `rtm.start` / `rtm.connect` (events carry a `users` array).

## Related

- [Events API](./events-api.md)
- [Rate limits](./rate-limits.md)
- [`users.profile.set`](https://docs.slack.dev/reference/methods/users.profile.set)
