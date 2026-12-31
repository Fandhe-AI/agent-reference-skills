---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/utilizing-slack-and-custom-data-types
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-a-custom-type
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-types
---

# Data types and custom types

Parameters and datastore attributes use primitive types, built-in `Schema.slack` types, or custom types from `DefineType`.

## Signature / Usage

```javascript
// types/incident.ts
import { DefineType, Schema } from "deno-slack-sdk/mod.ts";

export const AnnouncementCustomType = DefineType({
  name: "Announcement",
  type: Schema.types.object,
  properties: {
    channel_id: {
      type: Schema.slack.types.channel_id,
    },
    success: {
      type: Schema.types.boolean,
    },
    permalink: {
      type: Schema.types.string,
    },
    error: {
      type: Schema.types.string,
    },
  },
  required: ["channel_id", "success"],
});
```

Register it in the manifest (excerpt of `Manifest`; `AnnouncementCustomType` is imported from its definition file):

```javascript
  types: [AnnouncementCustomType],
```

An array of a custom type, as its own type (excerpt; `DefineType`, `Schema`, and `AnnouncementCustomType` are imported elsewhere):

```javascript
export const AnnouncementArray = DefineType({
  name: "AnnouncementArray",
  type: Schema.types.array,
  items: {
    type: AnnouncementCustomType
  },
})
```

Optional sub-properties with `DefineProperty` (excerpt of a `properties` block; import `DefineProperty` and `Schema` from `deno-slack-sdk/mod.ts`):

```javascript
       msg_context: DefineProperty({
         type: Schema.types.object,
         properties: {
           message_ts: { type: Schema.types.string },
           channel_id: { type: Schema.types.string },
           user_id: { type: Schema.types.string },
         },
         required: ["message_ts"]
       })
```

## Options / Props

| Slack type usable as a datastore attribute |
| --- |
| `channel_id`, `date`, `message_ts`, `rich_text`, `timestamp`, `user_id`, `usergroup_id` |

## Notes

- Manifests use `Schema.slack` for non-primitive types.
- Custom types work in function and workflow parameters and in datastores, and must all be registered in `types`.
- When a custom type is used in an array, define the array as a custom type too. Array properties need `items`; untyped objects are not supported.
- Object types are currently unsupported in Workflow Builder.
- A parameter can override the custom type's `title`.
- Datastore attributes of a Slack type accept only the `type` property.
- The full Slack type catalog is at https://docs.slack.dev/reference/types.

## Related

- [Datastores](./datastores.md)
- [Custom functions](./functions.md)
- [App manifest](./app-manifest.md)
