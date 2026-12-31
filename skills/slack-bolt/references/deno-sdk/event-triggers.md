---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-event-triggers
---

# Event triggers

Event triggers start a workflow automatically when a supported Slack event occurs.

## Signature / Usage

(excerpt: the workflow import is omitted)

```js
import { Trigger } from "deno-slack-api/types.ts";
import { TriggerEventTypes, TriggerTypes, TriggerContextData } from "deno-slack-api/mod.ts";

const trigger: Trigger<typeof ExampleWorkflow.definition> = {
  type: TriggerTypes.Event,
  name: "Reactji response",
  description: "responds to a specific reactji",
  workflow: "#/workflows/myWorkflow",
  event: {
    event_type: TriggerEventTypes.ReactionAdded,
    channel_ids: ["C123ABC456"],
    filter: {
      version: 1,
      root: {
        statement: "{{data.reaction}} == sunglasses"
      }
    }
  },
  inputs: {
    stringtoSend: {
      value: "how cool is that",
    },
    channel: {
      value: "C123ABC456",
    },
  },
};

export default trigger;
```

```bash
slack trigger create --trigger-def "path/to/trigger.ts"
```

Pass event data to inputs (excerpt: one input of a trigger; `TriggerContextData` is imported from `deno-slack-api/mod.ts`):

```javascript
      value: TriggerContextData.Event.ReactionAdded.user_id, // Pulled from event response body and passed into the workflow
```

Combine filter conditions (excerpt: properties of `event.filter.root`):

```ts
        operator: "OR",
        inputs: [{
          statement: "{{data.reaction}} == sunglasses"
        },
        {
          statement: "{{data.reaction}} == smile"
        }],
```

## Options / Props

| Field | Required | Description |
| --- | --- | --- |
| `name`, `type` (`TriggerTypes.Event`), `workflow` | yes | Basics |
| `description`, `inputs` | no | Description, workflow inputs |
| `event.event_type` | yes | A `TriggerEventTypes` property |
| `event.team_ids` | Enterprise orgs | Team IDs |
| `event.channel_ids` | channel-based events | Excludes `all_resources` |
| `event.all_resources` | channel-based events | Default `false`; every channel the app is in |
| `event.filter` | no | `version` and `root` |

| `TriggerEventTypes.*` | Scopes |
| --- | --- |
| `AppMentioned` | `app_mentions:read` |
| `ChannelArchived`, `ChannelCreated`, `ChannelDeleted`, `ChannelRenamed`, `ChannelUnarchived` | `channels:read` |
| `ChannelShared`, `ChannelUnshared`, `UserJoinedChannel`, `UserLeftChannel` | `channels:read`, `groups:read` |
| `DndUpdated` | `dnd:read` |
| `EmojiChanged` | `emoji:read` |
| `MessagePosted` (filter required) | `channels:history`, `groups:history`, `im:history`, `mpim:history` |
| `MessageMetadataPosted` | `metadata.message:read` |
| `PinAdded`, `PinRemoved` | `pins:read` |
| `ReactionAdded`, `ReactionRemoved` | `reactions:read` |
| `SharedChannelInviteAccepted`, `SharedChannelInviteApproved`, `SharedChannelInviteDeclined` | `conversations.connect:manage` |
| `SharedChannelInviteReceived` | `conversations.connect:read` |
| `UserJoinedTeam` | `users:read` |

| Channel-based events (need `channel_ids` or `all_resources`) |
| --- |
| `app_mentioned`, `call_rejected`, `channel_history_changed`, `channel_id_changed`, `channel_shared`, `channel_unshared`, `member_left_channel`, `message_metadata_posted`, `message_posted`, `pin_added`, `pin_removed`, `reaction_added`, `reaction_removed`, `user_joined_channel` |

| Response property | Content |
| --- | --- |
| `data` | Event-specific fields (for reactions: `channel_id`, `message_ts`, `reaction`, `user_id`, and more) |
| `event_id`, `event_timestamp`, `type` | Event identity and time |
| `team_id`, `enterprise_id` | Where it happened |

| Filter operator | Operand types |
| --- | --- |
| `==` | `integer`, `double`, `boolean`, `string`, `null` |
| `>`, `<`, `>=`, `<=` | `int`, `double` |
| `CONTAINS` | string |
| `AND`, `OR`, `NOT` (with `inputs`) | Child blocks; `NOT` takes exactly one |

## Notes

- The app needs the event's scopes and must be a member of the channels it watches.
- Filter to avoid loops where the app reacts to its own messages; deleting the trigger stops a runaway loop.
- `all_resources: true` could cause additional charges because of many executions.
- All triggers matching one event run at about the same time; merge or chain workflows to order them.
- Filters nest at most 5 blocks and are not short-circuit evaluated.
- In Enterprise organizations, `team_ids` is required for workspace-based events such as channel creation/archiving, DND, emoji, team join, and shared channel invites.
- Event triggers are not interactive. Runtime creation needs `triggers:write`.
- Source inconsistencies: the `app_mentioned` payload has the key `user_id:` (extra colon); the table lists `UserLeftChannel` while the channel-based list says `member_left_channel` and names events missing from the table; the runtime example uses `await` in a non-async handler.
- Corrected from the official docs: the event table lists `TriggerEventTypes.SharedChannelInviteRequested`, which the SDK does not define (https://github.com/slackapi/deno-slack-api/blob/main/src/typed-method-types/workflows/triggers/trigger-event-types.ts). The governing-slack-connect-invites tutorial writes `event_type` as the string `"slack#/events/shared_channel_invite_requested"`.
- Corrected from the official docs: the event table labels two scopes `im:read` and `mpim:read`, but its links and the `message.im` / `message.mpim` event pages name `im:history` and `mpim:history`.

## Related

- [Triggers](./triggers.md)
- [Message metadata events](./message-metadata-events.md)
- [Webhook triggers](./webhook-triggers.md)
