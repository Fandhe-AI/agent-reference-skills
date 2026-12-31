---
source: https://docs.slack.dev/reference/methods/rtm.start
---

# rtm.start

Deprecated way to start an RTM session; use `rtm.connect`.

## Signature / Usage

```http
GET https://slack.com/api/rtm.start
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api rtm.start` |
| JavaScript (Bolt) | `app.client.rtm.start` |
| Python (Bolt) | `app.client.rtm_start` |
| Java (Bolt) | `app.client().rtmStart` |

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
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `simple_latest` | boolean | no | — | Return only the timestamp for each channel's latest message, for better performance. |
| `no_unreads` | boolean | no | — | Omit per-channel unread counts, for better performance. |
| `mpim_aware` | boolean | no | — | Include MPIMs in the response. |
| `presence_sub` | boolean | no | `true` | Send presence events only for subscriptions you request. |
| `batch_presence_aware` | boolean | no | `false` | Deliver presence in batches via subscription. Turning it on changes the shape of `presence_change` events. Example: `1`. |
| `no_latest` | boolean | no | `0` | Leave out latest timestamps for channels, groups, MPIMs and IMs. Also sets `no_unreads` to `1`. Example: `1`. |
| `include_locale` | boolean | no | — | `true` returns locale data for users and channels. Default `false`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `method_deprecated` | `rtm.start` is deprecated; call `rtm.connect` instead (see `/changelog/2021-10-rtm-start-to-stop`). |
| `migration_in_progress` | The workspace is moving between servers; see the `team_migration_started` event. |
| `rtm_connect_required` | `rtm.start` is deprecated; use `rtm.connect` (see `/changelog/2021-10-rtm-start-to-stop`). |

### Warnings

| Code | Meaning |
| --- | --- |
| `member_list_truncated` | A channel object's `members` array was cut off at 1500; use `conversations.members` to get everyone. |
| `method_deprecated` | `rtm.start` is deprecated; call `rtm.connect` instead (see `/changelog/2021-10-rtm-start-to-stop`). |

## Notes

- Deprecated since October 2021.
- Since September 27, 2022, existing apps calling `rtm.start` receive the `rtm.connect` response instead.
- The connection is made as a specific user or bot user on one team; the Events API often scales better across many teams.
- New Slack apps cannot use any RTM API method, and Socket Mode suits most applications better.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [rtm methods](./README.md)
- [Scopes](../../scopes/README.md)
