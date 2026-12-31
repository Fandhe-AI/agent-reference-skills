---
source: https://docs.slack.dev/reference/methods/openid.connect.userInfo
---

# openid.connect.userInfo

Returns the identity of a user who authorized Sign in with Slack.

## Signature / Usage

```http
POST https://slack.com/api/openid.connect.userInfo
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api openid.connect.userInfo` |
| JavaScript (Bolt) | `app.client.openid.connect.userInfo` |
| Python (Bolt) | `app.client.openid_connect_userInfo` |
| Java (Bolt) | `app.client().openidConnectUserInfo` |

Example success response:

```json
{
  "ok": true,
  "sub": "U0R7JM",
  "https://slack.com/user_id": "U0R7JM",
  "https://slack.com/team_id": "T0R7GR",
  "email": "krane@slack-corp.com",
  "email_verified": true,
  "date_email_verified": 1622128723,
  "name": "krane",
  "picture": "https://secure.gravatar.com/....png",
  "given_name": "Bront",
  "family_name": "Labradoodle",
  "locale": "en-US",
  "https://slack.com/team_name": "kraneflannel",
  "https://slack.com/team_domain": "kraneflannel",
  "https://slack.com/user_image_24": "...",
  "https://slack.com/user_image_32": "...",
  "https://slack.com/user_image_48": "...",
  "https://slack.com/user_image_72": "...",
  "https://slack.com/user_image_192": "...",
  "https://slack.com/user_image_512": "...",
  "https://slack.com/team_image_34": "...",
  "https://slack.com/team_image_44": "...",
  "https://slack.com/team_image_68": "...",
  "https://slack.com/team_image_88": "...",
  "https://slack.com/team_image_102": "...",
  "https://slack.com/team_image_132": "...",
  "https://slack.com/team_image_230": "...",
  "https://slack.com/team_image_default": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `openid` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

## Notes

- Works for users who have already authenticated to your service through Sign in with Slack.
- Fields prefixed `https://slack.com/` are Slack-specific: `https://slack.com/user_id`, for instance, is the ID on Slack, not on your service.
- `team_image_default` is `true` for a default image and `false` for an uploaded one.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [openid methods](./README.md)
- [Scopes](../../scopes/README.md)
