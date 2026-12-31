---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/create_channel
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/archive_channel
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/invite_user_to_channel
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/update_channel_topic
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/add_pin
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/add_bookmark
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/create_usergroup
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/add_user_to_usergroup
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/remove_user_from_usergroup
---

# Slack functions: channels and user groups

Built-in steps that manage channels, pins, bookmarks, and user groups.

## Signature / Usage

(excerpts: `ExampleWorkflow` and `Schema` are defined or imported elsewhere)

```ts
const createChannelStep = ExampleWorkflow.addStep(
  Schema.slack.functions.CreateChannel,
  {
    channel_name: "broadcast-jesse-promotion",
    is_private: false,
  },
);
```

```ts
const addBookmarkStep = ExampleWorkflow.addStep(
  Schema.slack.functions.AddBookmark,
  {
    channel_id: "C0123ABC456",
    name: "Great Wisconsin Cheese Festival",
    link: "https://cheesefest.org/",
  },
);
```

## Options / Props

| Function | Required inputs | Optional inputs | Outputs | Scopes |
| --- | --- | --- | --- | --- |
| `CreateChannel` | `channel_name` | `is_private`, `manager_ids`, `team_id` | `channel_id`; optional `manager_ids` | `channels:manage`, `groups:write` |
| `ArchiveChannel` | `channel_id` | none | `channel_id` | `channels:write`, `im:write`, `groups:write`, `mpim:write` |
| `InviteUserToChannel` | `channel_ids` (array) | `user_ids`, `usergroup_ids` | optional `user_ids`, `usergroup_ids` | `channels:manage`, `groups:write` |
| `UpdateChannelTopic` | `channel_id`, `topic` | none | `topic` | `channels:manage` |
| `AddPin` | `channel_id`, `message` (URL or timestamp) | none | none | `pins:write` |
| `AddBookmark` | `channel_id`, `name`, `link` | none | `bookmark_link`, `bookmark_name`, `channel_id` | `bookmarks:write` |
| `CreateUsergroup` | `usergroup_handle`, `usergroup_name` | `team_id` | `usergroup_id` | none additional |
| `AddUserToUsergroup` | `usergroup_id`, `user_ids` | none | optional `usergroup_id` | `usergroups:write` |
| `RemoveUserFromUsergroup` | `usergroup_id`, `user_ids` | none | optional `usergroup_id` | `usergroups:write` |

## Notes

- Treat `channel_name` as a suggestion: Slack may append or alter characters if the name is taken or contains unsupported ones.
- `InviteUserToChannel` works only on channels that the workflow itself created.
- `UpdateChannelTopic` requires the workflow to be a member of the conversation.
- Corrected from the official docs: the `invite_user_to_channel` parameter list names the input `channel_id`; the SDK definition and the official example use `channel_ids` (https://github.com/slackapi/deno-slack-sdk/blob/main/src/schema/slack/functions/invite_user_to_channel.ts).

## Related

- [Slack functions: messaging, forms, delay](./slack-functions-messaging.md)
- [Workflows](./workflows.md)
