---
source:
  - https://docs.slack.dev/reference/events/message
  - https://docs.slack.dev/reference/events/message/channel_archive
  - https://docs.slack.dev/reference/events/message/channel_convert_to_private
  - https://docs.slack.dev/reference/events/message/channel_convert_to_public
  - https://docs.slack.dev/reference/events/message/channel_join
  - https://docs.slack.dev/reference/events/message/channel_leave
  - https://docs.slack.dev/reference/events/message/channel_name
  - https://docs.slack.dev/reference/events/message/channel_posting_permissions
  - https://docs.slack.dev/reference/events/message/channel_purpose
  - https://docs.slack.dev/reference/events/message/channel_topic
  - https://docs.slack.dev/reference/events/message/channel_unarchive
  - https://docs.slack.dev/reference/events/message/ekm_access_denied
  - https://docs.slack.dev/reference/events/message/group_archive
  - https://docs.slack.dev/reference/events/message/group_join
  - https://docs.slack.dev/reference/events/message/group_leave
  - https://docs.slack.dev/reference/events/message/group_name
  - https://docs.slack.dev/reference/events/message/group_purpose
  - https://docs.slack.dev/reference/events/message/group_topic
  - https://docs.slack.dev/reference/events/message/group_unarchive
---

# Message subtypes: channel changes

Events of type `message` that carry a `subtype` field, one section per subtype.

## Signature / Usage

### channel_archive

Message posted when a channel is archived.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_archive",
        "ts": "1361482916.000003",
        "text": "<U1234|@cal> archived the channel",
        "user": "U1234"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### channel_convert_to_private

Message posted when a channel is made private, after which viewing or joining it requires an invitation.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "subtype": "channel_convert_to_private",
        "user": "U1234ABCD",
        "text": "made this channel *private*. Now, it can only be viewed or joined by invitation.",
        "type": "message",
        "ts": "1730984822.596869",
        "channel": "C1234ABCD",
        "event_ts": "1730984822.596869",
        "channel_type": "group"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U1234ABCD",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### channel_convert_to_public

Message posted when a channel becomes public, so any workspace member can see and join it.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_convert_to_public",
        "ts": "1723680078.026719",
        "text": "made this channel *public*. Any member in this workspace can see and join it.",
        "user": "U123ABC456",
        "channel": "C123ABC456",
        "event_ts": "1614215651.001300",
        "channel_type": "channel"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### channel_join

Message indicating that a member joined a channel.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_join",
        "ts": "1358877458.000011",
        "user": "U2147483828",
        "text": "<@U2147483828|cal> has joined the channel",
        "inviter": "U123456789"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Delivery to the joining user's connections is not guaranteed; it is sometimes withheld.
- `inviter` (the inviting user's ID) is included only if the user was invited.
- Prefer `member_joined_channel` if you want a more atomic event.
- The example is adjusted: trailing commas in the official sample were removed.

### channel_leave

Message posted when a member leaves a channel.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_leave",
        "ts": "1358877455.000010",
        "user": "U2147483828",
        "text": "<@U2147483828|cal> has left the channel"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483828",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Prefer `member_left_channel` if you want a more atomic event.
- The example is adjusted: trailing commas in the official sample were removed.

### channel_name

Message posted when a channel is renamed.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_name",
        "ts": "1358877455.000010",
        "user": "U2147483828",
        "old_name": "random",
        "name": "watercooler",
        "text": "<@U2147483828|cal> has renamed the channek from \"random\" to \"watercooler\""
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483828",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### channel_posting_permissions

Message indicating that a user changed a channel's posting permissions.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_posting_permissions",
        "ts": "1614215651.001300",
        "user": "U123ABC456",
        "text": "changed channel posting permissions.",
        "channel": "C123ABC456",
        "event_ts": "1614215651.001300",
        "channel_type": "channel"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### channel_purpose

Message posted when a channel's purpose changes.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_purpose",
        "ts": "1358877455.000010",
        "user": "U123ABC456",
        "purpose": "whatever",
        "text": "<@U2147483828|cal> set the channel purpose: whatever"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Triggered by changing the purpose through `conversations.setPurpose` (the docs label it `channel.setPurpose`).
- The example is adjusted: trailing commas in the official sample were removed.

### channel_topic

Message posted when a channel's topic changes.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_topic",
        "ts": "1358877455.000010",
        "user": "U2147483828",
        "topic": "hello world",
        "text": "<@U2147483828|cal> set the channel topic: hello world"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### channel_unarchive

Message posted when a channel is unarchived.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "channel_unarchive",
        "ts": "1361482916.000003",
        "text": "<U1234|@cal> un-archived the channel",
        "user": "U1234"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### ekm_access_denied

Marks a message whose content was redacted under Enterprise Key Management (EKM).

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "ekm_access_denied",
        "ts": "1358877455.000010",
        "text": "Your admins have suspended everyone's access to this content.",
        "user": "U123ABC456"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Appears when workspace administrators redact original content; the real content is unavailable.
- The author of tombstoned content is shown as `UREVOKEDU`, a virtual ID that `users.info` and `users.list` cannot look up.
- The example is adjusted: trailing commas in the official sample were removed.

### group_archive

Message posted when a private group is archived.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "group_archive",
        "ts": "1361482916.000003",
        "text": "<U1234|@cal> archived the group",
        "user": "U123ABC456",
        "members": [
            "U1234",
            "U5678"
        ]
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### group_join

Message posted when a member joins a private group.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "group_join",
        "ts": "1358877458.000011",
        "user": "U2147483828",
        "text": "<@U2147483828|cal> has joined the group"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483828",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Invited users' messages include `inviter`, the inviting user's ID.
- The example is adjusted: trailing commas in the official sample were removed.

### group_leave

Message posted when a member leaves a private group.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "group_leave",
        "ts": "1358877455.000010",
        "user": "U2147483828",
        "text": "<@U2147483828|cal> has left the group"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483828",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### group_name

Message posted when a private group is renamed.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "group_name",
        "ts": "1358877455.000010",
        "user": "U2147483828",
        "old_name": "random",
        "name": "watercooler",
        "text": "<@U21474783828|cal> has renamed the group from \"random\" to \"watercooler\""
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483828",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The docs call the message sent on rename `channel_name`, although the page covers the `group_name` subtype.
- The example is adjusted: trailing commas in the official sample were removed.

### group_purpose

Message posted when a private group's purpose changes.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "group_purpose",
        "ts": "1358877455.000010",
        "user": "U2147483828",
        "purpose": "whatever",
        "text": "<@U2147483828|cal> set the group purpose: whatever"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483828",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Triggered by changing the purpose through `conversations.setPurpose` (the docs label it `group.setPurpose`).
- The example is adjusted: trailing commas in the official sample were removed.

### group_topic

Message posted when a private group's topic changes.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "group_topic",
        "ts": "1358877455.000010",
        "user": "U2147483828",
        "topic": "hello world",
        "text": "<@U2147483828|cal> set the group topic: hello world"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483828",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### group_unarchive

Message posted when a private group is unarchived.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "group_unarchive",
        "ts": "1361482916.000003",
        "text": "<U1234ABC56|@cal> un-archived the group",
        "user": "U1234ABC56"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U1234ABC56",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Other subtypes](https://docs.slack.dev/reference/events/message)
- [Events index](./README.md)
