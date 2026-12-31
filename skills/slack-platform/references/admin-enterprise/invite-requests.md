---
source: https://docs.slack.dev/admins/managing-invite-requests
---

# Invite request management

APIs to approve or deny workspace invite requests across an Enterprise org when "Invite Request approval" is on (Enterprise plan only).

## Signature / Usage

```bash
curl -F token=xoxp-... -F team_id=T9876 -F invite_request_id=1234 https://slack.com/api/admin.inviteRequests.approve
curl -F token=xoxp-... -F team_id=T9876 -F invite_request_id=1234 https://slack.com/api/admin.inviteRequests.deny
curl -F token=xoxp-... -F team_id=T9876 https://slack.com/api/admin.inviteRequests.list
curl -F token=xoxp-... -F team_id=T9876 https://slack.com/api/admin.inviteRequests.approved.list
curl -F token=xoxp-... -F team_id=T9876 https://slack.com/api/admin.inviteRequests.denied.list
```

## Options / Props

| Item | Purpose |
| --- | --- |
| `admin.invites:read` | List requests, subscribe to `invite_requested` |
| `admin.invites:write` | Approve or deny |
| `invite_requested` event | User asks to invite someone new |

Fields of `invite_request`:

| Field | Type / values |
| --- | --- |
| `id` | string; pass as `invite_request_id` |
| `email` | string, the invitee |
| `invite_type` | `restricted` (multi-channel guest), `ultra_restricted` (single-channel guest), `full_member` |
| `date_created`, `date_expire` | int |
| `requester_ids`, `channel_ids` | string arrays |
| `real_name`, `request_reason` | string |
| `team` | `id`, `name`, `domain` |

## Notes

- Install on the Enterprise org (not one workspace), started by an org admin or owner.
- Once a subscribed app is installed on the org, owners and admins stop getting Slack's invite notifications.
- Reinstall after adding the event subscription.
- Pending entries from `admin.inviteRequests.list` have the same shape as the event's `invite_request`.

## Related

- [Channels and users](./channel-and-user-management.md)
