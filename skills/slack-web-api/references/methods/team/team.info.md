---
source: https://docs.slack.dev/reference/methods/team.info
---

# team.info

Returns information about the current team.

## Signature / Usage

```http
GET https://slack.com/api/team.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.info` |
| JavaScript (Bolt) | `app.client.team.info` |
| Python (Bolt) | `app.client.team_info` |
| Java (Bolt) | `app.client().teamInfo` |

Example success response:

```json
{
  "ok": true,
  "team": {
    "id": "T12345",
    "name": "My Team",
    "domain": "example",
    "email_domain": "example.com",
    "icon": {
      "image_34": "https://...",
      "image_44": "https://...",
      "image_68": "https://...",
      "image_88": "https://...",
      "image_102": "https://...",
      "image_132": "https://...",
      "image_default": true
    },
    "enterprise_id": "E1234A12AB",
    "enterprise_name": "Umbrella Corporation"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `team:read` |
| User token scopes | `team:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `domain` | string | no | — | Look up by domain when `team` is null; works only for domains in the same enterprise as the token's team, belonging to a team rather than the enterprise. It is the 'Joining This Workspace' setting value: multiple domains are comma-separated, and it is empty if unset. |
| `team` | string | no | — | Team to describe; defaults to the current one. |
| `include_slackbot_availability` | boolean | no | `false` | Includes advisory information on Slackbot availability for one team in the caller's own workspace or organization; left out for external teams. It does not promise eligibility, remaining usage or app access. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `enterprise_not_found` | The `enterprise` could not be found. |
| `fail_to_get_teams_for_restricted_user` | Teams for the restricted user could not be retrieved. |
| `missing_user` | No matching `user` was found. |
| `org_not_found` | No such `org` was found. |
| `team_not_found` | The `team` value was not found. |
| `team_not_on_enterprise` | Querying by domain fails because the team is not on an Enterprise. |
| `user_not_found` | The `user` value matched no one. |

## Notes

- `include_slackbot_availability=true` adds `team.slackbot_availability` using `team:read`; installs lacking that scope must reauthorize.
- Values: `available`, `restricted` (limited to some people or workspaces), `unavailable` (plan, admin setting or other restriction), `unknown` (undetermined; do not read as unavailable).
- The field appears only for your own workspace or organization (including one chosen by `team` or `domain` within it); external and Slack Connect teams and bulk responses omit it.
- It is advisory: no guarantee of individual eligibility, remaining usage or app access, and checks at use time still apply.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
