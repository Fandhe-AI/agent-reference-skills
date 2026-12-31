---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/canvas_create
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/canvas_copy
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/canvas_update_content
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/channel_canvas_create
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/share_canvas
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/share_canvas_in_thread
---

# Slack functions: canvases

Built-in steps that create, copy, update, and share canvases.

## Signature / Usage

(excerpts: `ExampleWorkflow` and `Schema` are defined or imported elsewhere)

```ts
const copyCanvasStep = ExampleWorkflow.addStep(
  Schema.slack.functions.CanvasCopy,
  {
    canvas_id: "CAN87654",
    title: "My new canvas",
    owner_id: "ABC123456"
  },
);
```

```ts
const shareCanvasStep = ExampleWorkflow.addStep(
  Schema.slack.functions.ShareCanvas,
  {
    canvas_id: "CAN123456",
    channel_ids: ["C111AAA111","C222BBB222"],
    user_ids: ["U333DDD333","U444EEE444"],
    access_level: "edit",
  },
);
```

Apps that use the canvas functions need these App Home settings in the manifest:

```yaml
features: {
  appHome: {
    messagesTabEnabled: true,
    messagesTabReadOnlyEnabled: false,
  },
},
```

## Options / Props

| Function | Required inputs | Optional inputs | Outputs | Scopes |
| --- | --- | --- | --- | --- |
| `CanvasCreate` | `owner_id`, `title` | `canvas_create_type`, `canvas_template_id`, `content`, `placeholder_values` | `canvas_id` | `canvases:read`, `canvases:write` |
| `CanvasCopy` | `canvas_id`, `owner_id`, `title` | `placeholder_values` | `canvas_id` | `canvases:read`, `canvases:write` |
| `CanvasUpdateContent` | `action`, `content` | `canvas_id`, `canvas_update_type`, `channel_id`, `section_id` | `canvas_id` | see Notes |
| `ChannelCanvasCreate` | `channel_id` | `canvas_create_type`, `canvas_template_id`, `content`, `placeholder_values` | `canvas_id` | `canvases:read`, `canvases:write` |
| `ShareCanvas` | `access_level`, `canvas_id` | `channel_ids` (max 10), `message`, `user_ids` (max 10) | optional `canvas_id` | see Notes |
| `ShareCanvasInThread` | `access_level`, `canvas_id`, `message_context` | `message`, `reply_broadcast` | optional `canvas_id`, `message_context` | see Notes |

| Input | Values | Default |
| --- | --- | --- |
| `canvas_create_type` | `blank`, `template` | `blank` |
| `action` | `append`, `prepend`, `replace` | `prepend` |
| `canvas_update_type` | `standalone`, `channel_canvas` | `standalone` |
| `access_level` | `view`, `edit` | none |

## Notes

- `canvas_template_id` and `placeholder_values` apply only to `template`; `content` applies only to `blank`.
- `CanvasUpdateContent` takes exactly one of `canvas_id` (`standalone`) or `channel_id` (`channel_canvas`).
- `CanvasUpdateContent`, `ShareCanvas`, and `ShareCanvasInThread` require `chat:write`, `im:write`, `chat:write.public`, `groups:write`, `canvases:read`, `canvases:write`.
- `content` uses the [`expanded_rich_text` type](https://docs.slack.dev/reference/types/expanded_rich_text-type).
- `ChannelCanvasCreate` needs a channel created by an earlier step of the same coded workflow.
- The invoking user must already be a member of that channel: add them through `CreateChannel` `manager_ids` or an `InviteUserToChannel` step.
- Source inconsistency: several examples write `content: { inputs.content }` or `message: { inputs.message }`, which is not valid TypeScript.
- Source inconsistency: the `channel_canvas_create` example passes `content` together with `canvas_create_type: "template"`.

## Related

- [Slack functions: channels and user groups](./slack-functions-channels.md)
- [App manifest](./app-manifest.md)
