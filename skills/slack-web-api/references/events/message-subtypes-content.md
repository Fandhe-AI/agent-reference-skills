---
source:
  - https://docs.slack.dev/reference/events/message
  - https://docs.slack.dev/reference/events/message/assistant_app_thread
  - https://docs.slack.dev/reference/events/message/bot_message
  - https://docs.slack.dev/reference/events/message/document_mention
  - https://docs.slack.dev/reference/events/message/file_mention
  - https://docs.slack.dev/reference/events/message/file_share
  - https://docs.slack.dev/reference/events/message/me_message
  - https://docs.slack.dev/reference/events/message/message_changed
  - https://docs.slack.dev/reference/events/message/message_deleted
  - https://docs.slack.dev/reference/events/message/message_replied
  - https://docs.slack.dev/reference/events/message/pinned_item
  - https://docs.slack.dev/reference/events/message/reminder_add
  - https://docs.slack.dev/reference/events/message/reply_broadcast
  - https://docs.slack.dev/reference/events/message/thread_broadcast
  - https://docs.slack.dev/reference/events/message/unpinned_item
---

# Message subtypes: content

Events of type `message` that carry a `subtype` field, one section per subtype.

## Signature / Usage

### assistant_app_thread

Subtype of the root message of an assistant thread started by an end user.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "message_changed",
        "message": {
            "text": "Chats from 2024-09-28T00:41:31.923Z",
            "subtype": "assistant_app_thread",
            "user": "U123456ABCD",
            "type": "message",
            "edited": {
                "user": "U123456ABCD",
                "ts": "1727484103.000000"
            },
            "team": "T123456ABCD",
            "thread_ts": "1727484091.821349",
            "reply_count": 1,
            "reply_users_count": 1,
            "latest_reply": "1727484101.719749",
            "reply_users": [
                "U123456ABCD"
            ],
            "is_locked": false,
            "blocks": [
                {}
            ],
            "assistant_app_thread": {
                "title": "Chats from 2024-09-28T00:41:31.923Z",
                "title_blocks": [],
                "artifacts": []
            },
            "ts": "1727484091.821349"
        },
        "previous_message": {
            "text": "Chats from 2024-09-28T00:41:31.923Z",
            "subtype": "assistant_app_thread",
            "user": "U123456ABCD",
            "type": "message",
            "ts": "1727484091.821349",
            "team": "T123456ABCD",
            "thread_ts": "1727484091.821349",
            "reply_count": 1,
            "reply_users_count": 1,
            "latest_reply": "1727484101.719749",
            "reply_users": [
                "U123456ABCD"
            ],
            "is_locked": false,
            "blocks": [
                {}
            ],
            "assistant_app_thread": {
                "title": "Chats from 2024-09-28T00:41:31.923Z",
                "title_blocks": [],
                "artifacts": []
            }
        },
        "channel": "D987654ABCD",
        "hidden": true,
        "ts": "1727484103.018100",
        "event_ts": "1727484103.018100",
        "channel_type": "im"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123456ABCD",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Created when a user clicks the assistant entry point (which raises `assistant_thread_started`) or starts a new chat with the app.
- The subtype is also included in other message subtype payloads, so message listeners can filter on it.
- Its message metadata can hold conversation data such as an external session ID or pointers to artifacts created along the way.

### bot_message

A message posted to a channel by an integration bot.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "bot_message",
        "ts": "1358877455.000010",
        "text": "Pushing is the answer",
        "bot_id": "BB12033",
        "username": "github",
        "icons": {}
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

- The `bot_message` form belongs to classic apps and resembles a user message without a user. With granular bot permission (current) apps, detect bot messages by `bot_id` and `bot_profile`.
- Pass `bot_id` to `bots.info` for the bot's username and icon; `username` or `icons` in the event, when present, override those defaults.
- The example is adjusted: trailing commas in the official sample were removed.

### document_mention

Sent when your bot is mentioned in the body of a canvas.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "user": "UA1BCD3EF",
        "subtype": "document_mention",
        "document_mention": {
            "file_id": "F123ABCDEFG",
            "section_id": "temp:C:GQL71204e5bd23942c79f0a22a51",
            "mentioning_user_ids": [
                "UA1BCD3EF"
            ]
        },
        "type": "app_mention",
        "ts": "1716411280.657549",
        "text": "<@U123456ABC7> was mentioned in a canvas",
        "team": "T1ABC2DE3",
        "blocks": [
            {
                "type": "section",
                "block_id": "gcn3v",
                "text": {
                    "type": "mrkdwn",
                    "text": "&gt;&gt;&gt;Hey <@U123456ABC7>",
                    "verbatim": false
                }
            }
        ],
        "channel": "C012ABCDEFG",
        "event_ts": "1716411280.657549"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "UA1BCD3EF",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- Always includes both `file_id` and `section_id`.
- A mention in a threaded comment arrives as `app_mention` instead.

### file_mention

Message for a file mentioned in a channel, group or DM; no longer served.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "file_mention",
        "ts": "1358877455.000010",
        "text": "<@cal> mentioned a file: <https:...7.png|7.png>",
        "file": {},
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

- File mentions were phased out in favor of regular messages and threads.
- `file` holds a file object; `user` is whoever mentioned the file, not necessarily its uploader.
- The example is adjusted: trailing commas in the official sample were removed.

### file_share

Message for a file shared into a channel, group or DM; the docs mark it as no longer served.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "text": "We got one!",
        "files": [
            {
                "id": "F0RDC39U1",
                "created": 1529342081,
                "timestamp": 1529342081,
                "name": "ghostrap.png",
                "title": "ghostrap.png",
                "mimetype": "image/png",
                "filetype": "png",
                "pretty_type": "PNG",
                "user": "U061F7AUR",
                "editable": false,
                "size": 196920,
                "mode": "hosted",
                "is_external": false,
                "external_type": "",
                "is_public": false,
                "public_url_shared": false,
                "display_as_bot": false,
                "username": "",
                "url_private": "https://files.slack.com/files-pri/T061EG9R6-F0RDC39U1/ghostrap.png",
                "url_private_download": "https://files.slack.com/files-pri/T061EG9R6-F0RDC39U1/download/ghostrap.png",
                "thumb_64": "https://files.slack.com/files-tmb/T061EG9R6-F0RDC39U1-f8c7b072da/ghostrap_64.png",
                "thumb_80": "https://files.slack.com/files-tmb/T061EG9R6-F0RDC39U1-f8c7b072da/ghostrap_80.png",
                "thumb_360": "https://files.slack.com/files-tmb/T061EG9R6-F0RDC39U1-f8c7b072da/ghostrap_360.png",
                "thumb_360_w": 360,
                "thumb_360_h": 360,
                "thumb_480": "https://files.slack.com/files-tmb/T061EG9R6-F0RDC39U1-f8c7b072da/ghostrap_480.png",
                "thumb_480_w": 480,
                "thumb_480_h": 480,
                "thumb_160": "https://files.slack.com/files-tmb/T061EG9R6-F0RDC39U1-f8c7b072da/ghostrap_160.png",
                "image_exif_rotation": 1,
                "original_w": 512,
                "original_h": 512,
                "pjpeg": "https://files.slack.com/files-tmb/T061EG9R6-F0RDC39U1-f8c7b072da/ghostrap_pjpeg.jpg",
                "permalink": "https://episod-slackform.slack.com/files/U061F7AUR/F0RDC39U1/ghostrap.png",
                "permalink_public": "https://slack-files.com/T061EG9R6-F0RDC39U1-815d735817",
                "has_rich_preview": false
            }
        ],
        "user": "U123ABC456",
        "upload": true,
        "display_as_bot": false,
        "bot_id": null,
        "ts": "1529342088.000086",
        "channel": "D0L4B9P0Q",
        "event_ts": "1529342088.000086",
        "channel_type": "im"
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

- The docs also state it no longer dispatches over RTM,while Events API subscriptions and deliveries continue. File share events gave way to regular messages and threads.
- The payload now carries a `files` array of file objects instead of a `file` node.
- For files uploaded to a Slack Connect channel, Events API listeners cannot read the file properties right away: the file object carries `file_access` set to `check_file_info`, and the app must take a further step to view the metadata.
- `user` is the sharer, who may differ from the uploader. `upload` tells whether the share happened at upload time or later.
- The example is adjusted: trailing commas in the official sample were removed.

### me_message

Message sent when a channel member performs an action with the `/me` command.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "me_message",
        "channel": "C123ABC456",
        "user": "U123ABC456",
        "text": "is doing that thing",
        "ts": "1355517523.000005"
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

### message_changed

An existing message was edited.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "message_changed",
        "hidden": true,
        "channel": "C123ABC456",
        "ts": "1358878755.000001",
        "message": {
            "type": "message",
            "user": "U123ABC456",
            "text": "Hello, world!",
            "ts": "1355517523.000005",
            "edited": {
                "user": "U123ABC456",
                "ts": "1358878755.000001"
            }
        }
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

- Triggered by edits made with `chat.update`; the `message` property holds the new version of the message object.
- Slack's automatic language detection can also fire it by adding or updating language or locale metadata on a message.
- Clients should find the message in that `channel` with the matching `message.ts` and replace it.
- The example is adjusted: trailing commas in the official sample were removed.

### message_deleted

A message was removed from a channel, usually through `chat.delete`.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "message_deleted",
        "hidden": true,
        "channel": "C123ABC456",
        "ts": "1358878755.000001",
        "deleted_ts": "1358878749.000002"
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

- `deleted_ts` is the timestamp of the removed message. Clients holding a message with that `deleted_ts` and `channel` should drop it from their local model and UI.
- History calls no longer return the original message.
- Any message type can be deleted, not only those sent by users.
- The example is adjusted: trailing commas in the official sample were removed.

### message_replied

A message thread got a reply to its parent message.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "message": {
            "type": "message",
            "user": "U123ABC456",
            "text": "Was there was there was there what was there was there what was there was there there was there.",
            "thread_ts": "1482960137.003543",
            "reply_count": 1,
            "replies": [
                {
                    "user": "U2222222",
                    "ts": "1483037603.017503"
                }
            ],
            "ts": "1482960137.003543"
        },
        "subtype": "message_replied",
        "hidden": true,
        "channel": "C123ABC456",
        "event_ts": "1483037604.017506",
        "ts": "1483037604.017506"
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

- `thread_ts` on the message identifies the parent.
- Known bug: the `subtype` field is missing when delivered through the Events API. Until fixed, treat a message event with `thread_ts` as a reply.
- To confirm, compare `thread_ts` with the top-level `ts`: if they differ, the `ts` message is a reply to the `thread_ts` message.
- The example is adjusted: trailing commas in the official sample were removed.

### pinned_item

Something was pinned to a channel.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "pinned_item",
        "user": "U123ABC456",
        "item_type": "F",
        "text": "<@U024BE7LH|cal> pinned their Image <https:...7.png|7.png> to this channel.",
        "item": {},
        "channel": "C123ABC456",
        "ts": "1360782804.083113"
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

### reminder_add

Someone added a reminder to the channel.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "reminder_add",
        "user": "U12345678",
        "team": "T12345678",
        "ts": "1361482916.000003",
        "text": "set up a reminder to “get reminded” in this channel at 8PM every day, Pacific Standard Time."
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U12345678",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

- The example is adjusted: trailing commas in the official sample were removed.

### reply_broadcast

No longer served: formerly signaled that a thread reply was broadcast to the channel.

- The `reply_broadcast` subtype has been replaced by `thread_broadcast`; handle that one instead.

### thread_broadcast

A thread reply was also broadcast to the whole channel by a user or bot user.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "thread_broadcast",
        "text": "broadcasting this reply",
        "user": "U123ABC456",
        "ts": "1673464745.620769",
        "thread_ts": "1673464730.703009",
        "root": {
            "client_msg_id": "123abc456-...",
            "type": "message",
            "text": "This is the original message",
            "user": "U123ABC456",
            "ts": "1673464730.703009",
            "blocks": [
                {
                    "type": "rich_text",
                    "block_id": "qTg",
                    "elements": [
                        {
                            "type": "rich_text_section",
                            "elements": [
                                {
                                    "type": "text",
                                    "text": "This is the original message"
                                }
                            ]
                        }
                    ]
                }
            ],
            "team": "T123ABC456",
            "thread_ts": "1673464730.703009",
            "reply_count": 1,
            "reply_users_count": 1,
            "latest_reply": "1673464745.620769",
            "reply_users": [
                "U123ABC456"
            ],
            "is_locked": false
        },
        "blocks": [
            {
                "type": "rich_text",
                "block_id": "BVp",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {
                                "type": "text",
                                "text": "broadcasting this reply"
                            }
                        ]
                    }
                ]
            }
        ],
        "client_msg_id": "123abc456-...",
        "channel": "C123ABC456",
        "event_ts": "1673464745.620769",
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

- Acts as an informational pointer to the thread rather than a full description of the message; the reference cannot carry attachments or message buttons.
- `message` includes a `root` field, a modified form of the thread's original message intended for rendering by Slack client apps.
- The example is adjusted: trailing commas in the official sample were removed.

### unpinned_item

An item was removed from a channel's pins.

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "subtype": "unpinned_item",
        "user": "U123ABC456",
        "item_type": "G",
        "text": "<@U024BE7LH|cal> unpinned the message you pinned to the secretplans group.",
        "item": {},
        "channel": "G024BE91L",
        "ts": "1360782804.083113"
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

- Slack (the system user) sends it to whoever originally pinned the item, and only when a different user did the unpinning.
- `item_type` values include `C` (channel message), `G` (private group message), `F` (file) and `Fc` (file comments).
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Other subtypes](./message-subtypes-channel.md)
- [Events index](./README.md)
