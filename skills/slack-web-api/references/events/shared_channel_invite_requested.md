---
source: https://docs.slack.dev/reference/events/shared_channel_invite_requested
---

# shared_channel_invite_requested

Someone requested a shared channel invitation.

## Signature / Usage

```json
{
    "actor": {
        "id": "U012345ABCD",
        "name": "primary-owner",
        "is_bot": false,
        "team_id": "E0123456ABC",
        "timezone": "",
        "real_name": "primary-owner",
        "display_name": ""
    },
    "channel_id": "C0123ABCDEF",
    "event_type": "slack#/events/shared_channel_invite_requested",
    "channel_name": "our-channel",
    "channel_type": "public",
    "target_users": [
        {
            "email": "user@some-corp.com",
            "invite_id": "I0123456ABC"
        }
    ],
    "teams_in_channel": [
        {
            "id": "E0123456ABC",
            "icon": {
                "image_34": "https://slack.com/some-corp/v123/img/abc_0123.png",
                "image_default": true
            },
            "name": "some_enterprise",
            "domain": "someenterprise",
            "is_verified": false,
            "date_created": 1637947110,
            "avatar_base_url": "https://slack.com/some-corp/",
            "requires_sponsorship": false
        },
        {
            "id": "T012345ABCD",
            "icon": {
                "image_34": "https://slack.com/another-corp/v456/img/def_4567.png",
                "image_default": true
            },
            "name": "another_enterprise",
            "domain": "anotherenterprise",
            "is_verified": false,
            "date_created": 1645550933,
            "avatar_base_url": "https://slack.com/another-corp/",
            "requires_sponsorship": false
        }
    ],
    "is_external_limited": true,
    "channel_date_created": 1718725442,
    "channel_message_latest_counted_timestamp": 1718745614025449
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Customers have to opt in to receive it. Once enabled, invitations to external users are held until approved.
- Approve with `conversations.requestSharedInvite.approve` or reject with `conversations.requestSharedInvite.deny`.
- The source shows separate payload examples for a workflow trigger and for the Events API.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
