---
source: https://docs.slack.dev/ai/slackbot-mcp-client/returning-rich-responses
---

# Block Kit responses from MCP tools

Return native Slack UI in `_meta.slack.blocks` through the `io.slack/block-kit` extension.

## Signature / Usage

Slack advertises support at `initialize`:

```json
{
  "method": "initialize",
  "params": {
    "capabilities": {
      "extensions": {
        "io.slack/block-kit": {
          "mimeTypes": ["application/vnd.slack.blocks+json"]
        }
      }
    }
  }
}
```

A supporting tool sets `"_meta": { "slack": { "supportsBlockKit": true } }`. Tool result:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "Here are your opportunities"
      }
    ],
    "_meta": {
      "slack": {
        "blocks": [
          {
            "type": "header",
            "text": {
              "type": "plain_text",
              "text": "Your Salesforce Opportunities"
            }
          }
        ]
      }
    }
  }
}
```

A button that calls the `update_opportunity` tool:

```json
{
  "type": "button",
  "text": { "type": "plain_text", "text": "Mark Closed Won" },
  "action_id": "tool:update_opportunity",
  "value": "{\"id\":\"006xx\",\"stage\":\"Closed Won\"}"
}
```

## Options / Props

### Interactivity

| Element | Rule |
| --- | --- |
| Button | `action_id` = `tool:<name>`; `value` = JSON-encoded object string matching `inputSchema`, max 2000 characters; `"{}"` for no arguments |
| Select | `tool:` `action_id` on the element; arguments in each option's `value`; multi-select merges them |
| Form input | `action_id` = `input:<arg_name>`; submitted by a `tool:` button; form values override the button's `value` |
| `external_select` | Keep `action_id` as `tool:<tool_name>`; the input's `block_id` binds the value |
| Link | Use the button `url` |
| Other `action_id` | Stripped; element is inert |

### Allowed blocks

| Group | Types |
| --- | --- |
| Text and layout | `context`, `divider`, `header`, `markdown`, `rich_text`, `section` |
| Media | `file` (`source: "remote"`), `image`, `video` (embeddable, app-claimed `video_url`) |
| Interactive | `actions`, `carousel` (nests `card`), `input` |
| Tables and charts | `data_table` (interactive cells allowed), `data_visualization`, `table` (display only) |
| Containers | `card` (up to 3 action buttons), `container` (up to 10 `child_blocks`) |

### `data_visualization`

| Field | Constraint |
| --- | --- |
| `title` | Required, 1–50 characters |
| `chart.type` | `line`, `bar`, `area`, `pie` |
| `series` (not pie) | 1–12; unique `name` (1–20); one `{label, value}` per category |
| `axis_config.categories` | 1–20 unique labels, 1–20 characters each |
| `x_label` / `y_label` | Optional, up to 50 characters |
| `segments` (pie) | 1–12; unique `label` (1–20); `value` > 0 |
| `preview_images` | Do not send; Slack renders server-side |

At most 2 charts per response.

### Limits

| Rule | Value |
| --- | --- |
| Top-level blocks | 50 |
| Nesting depth | 20 |
| URLs | Public `https://` only; no embedded credentials or private hosts; external images must answer 200 without redirect |
| `slack_file` images | Only files the viewer can already see; `data:`/base64 rejected |
| Table characters | `table` 10,000; `data_table` 20,000; all tables 20,000 combined; equal column counts |

### Troubleshooting

| Symptom | Likely cause |
| --- | --- |
| Click does nothing | Missing `tool:` prefix or `value` |
| Tool called with empty arguments | `value` empty, a raw object, or not a JSON object |
| Message shows as plain text | Duplicate `action_id` in a block, invalid or disallowed block, or app not enabled for Block Kit rendering |
| Confirm dialog text differs | Slack substitutes its own `confirm` wording |
| Routing fields in `value` ignored | Slack derives routing itself |

## Notes

- Any rule violation or disallowed block (including nested) drops the whole `blocks` payload; `content` text still shows.
- `action_id` must be unique within a block: to call one tool twice, use separate `actions` blocks or one select.
- Returning new `_meta.slack.blocks` from an interaction replaces the message in place; omit interactive elements to consume the action.
- Forms are scoped to their own submit button; duplicate argument names keep the first; values not in `inputSchema` are ignored.

## Related

- [MCP Apps](./mcp-client-mcp-apps.md)
- [Slackbot MCP client](./mcp-client.md)
