---
source:
  - https://docs.slack.dev/reference/types/channel_id-type
  - https://docs.slack.dev/reference/types/user_id-type
  - https://docs.slack.dev/reference/types/usergroup_id-type
  - https://docs.slack.dev/reference/types/team_id-type
  - https://docs.slack.dev/reference/types/file_id-type
  - https://docs.slack.dev/reference/types/canvas_id-type
  - https://docs.slack.dev/reference/types/canvas_template_id-type
  - https://docs.slack.dev/reference/types/list_id-type
---

# Slack ID types

Parameter types that hold IDs of channels, users, user groups, teams, files, canvases, canvas templates and lists.

## Signature / Usage

```json
// ...
"input_parameters": {
  "channel": {
    "type": "slack#/types/channel_id"
  }
}
// ...
```

```javascript
// ...
  input_parameters: {
    properties: {
      interactivity: {
        type: Schema.slack.types.interactivity,
      },
      channel: {
        type: Schema.slack.types.channel_id,
      },
    },
  },
// ...
```

A single uploaded file is an array of `file_id` with `maxItems: 1`:

```javascript
    {
      title: "Enter a file",
      name: "image-123",
      type: Schema.types.array,
      maxItems: 1,
      description: "",
      items: {
        type: Schema.slack.types.file_id,
        allowed_filetypes_group: "ALL"
      }
    },
```

## Options / Props

| Type string | SDK constant | Extra properties |
| --- | --- | --- |
| `slack#/types/channel_id` | `Schema.slack.types.channel_id` | `choices` |
| `slack#/types/user_id` | `Schema.slack.types.user_id` | `choices` |
| `slack#/types/usergroup_id` | `Schema.slack.types.usergroup_id` | `choices` |
| `slack#/types/team_id` | `Schema.slack.types.team_id` | `choices` |
| `slack#/types/file_id` | `Schema.slack.types.file_id` | `allowed_filetypes_group`, `allowed_filetypes` |
| `slack#/types/canvas_id` | `Schema.slack.types.canvas_id` | `choices`, `render_condition` |
| `slack#/types/canvas_template_id` | `Schema.slack.types.canvas_template_id` | `choices` |
| `slack#/types/list_id` | `Schema.slack.types.list_id` | — |

All also take `type`, `title`, `description`, `hint`, `default`, `examples`; see [primitive types](./types-primitive.md).

### `file_id` restrictions (OpenForm)

| Parameter | Type | Description |
| --- | --- | --- |
| `allowed_filetypes_group` | `string` | `ALL` or `IMAGES_ONLY` preset |
| `allowed_filetypes` | `array` of `strings` | Explicit list; overrides the preset; an empty array is not allowed |

### `render_condition` (`canvas_id`)

| Property | Type | Description |
| --- | --- | --- |
| `operator` | string | Logical operator over the conditions |
| `is_required` | boolean | Whether the property is required |
| `conditions` | array of objects | When to render the field |

## Notes

- `team_id` cannot be used in the OpenForm Slack function.
- The source's `usergroup_id` datastore sample writes `Schema.types.team_id` for the team column, unlike the `Schema.slack.types.team_id` constant on the `team_id` page.

## Related

- [Primitive types](./types-primitive.md)
- [Interactivity and auth types](./types-interactivity-and-auth.md)
- [OpenForm](https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/open_form)
