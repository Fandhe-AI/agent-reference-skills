---
source:
  - https://docs.slack.dev/reference/types/blocks-type
  - https://docs.slack.dev/reference/types/rich_text-type
  - https://docs.slack.dev/reference/types/expanded_rich_text-type
  - https://docs.slack.dev/reference/types/options_select-type
  - https://docs.slack.dev/reference/types/options_field-type
---

# Rich content and dynamic option types

`blocks`, `rich_text`, `expanded_rich_text`, `options_select` and `options_field` types.

## Signature / Usage

```javascript
// ...
properties: {
  forecast: {
    type: Schema.slack.types.blocks,
  },
},
// ...
```

A `blocks` value is just the Block Kit array, without any wrapper object:

```json
[
  {
    "type": "section",
    "text": {
      "type": "plain_text",
      "text": "This is a plain text section block.",
      "emoji": true
    }
  }
]
```

Checklist and header items allowed by `expanded_rich_text`:

```javascript
            {
                "type": "rich_text_list",
                "style": "checked",
                "indent": 1,
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {
                                "type": "text",
                                "text": "two"
                            }
                        ]
                    }
                ],
                "border": 0
            },
```

Dynamic options as a multi-select menu:

```js
"step-with-dynamic-input": {
    "title": "Step that uses a dynamic input",
    "description": "This step uses a dynamic input rendered as a multi-select menu",
    "input_parameters": {
        "dynamic_multi_select": {
            "type": "array", // this must be of type array for multi-select
            "items": {
                "type": "string"
            },
            "title": "dynamic single select drop-down menu",
            "description": "A dynamically-populated multi-select drop-down menu",
            "dynamic_options": {
                "function": "#/functions/get-options",
                "inputs": {},
            },
        }
    },
    "output_parameters": {}
}
```

## Options / Props

| Type | Type string | Use |
| --- | --- | --- |
| `blocks` | `slack#/types/blocks` | Array of Block Kit JSON objects |
| `rich_text` | `slack#/types/rich_text` | Formatted text from a user |
| `expanded_rich_text` | `slack#/types/expanded_rich_text` | Superset of `rich_text`, for canvases |
| `options_select` | `object` | `options` output of a step feeding a dynamic drop-down |
| `options_field` | `object` | `options` output of a step feeding dynamic key/value fields |

### Extra `expanded_rich_text` elements

| Element | Description |
| --- | --- |
| `rich_text_header` | Header text as a `plain_text` text object |
| `rich_text_divider` | Divider |
| `rich_text_list` | As in `rich_text`, plus `checked` / `unchecked` styles for checklists |

### Dynamic input parameter type

| Rendering | Input parameter type |
| --- | --- |
| Single-select menu | `string` |
| Multi-select menu | `array` with `string` items |
| Set of fields | `object` (arrives as an untyped object) |

## Notes

- From Block Kit Builder, copy only the `blocks` array.
- Fields-style dynamic options use `"selection_type": "key-value"` inside `dynamic_options`. The source's `options_field` sample is missing a comma after `"inputs": {}`.

## Related

- [Primitive types](./types-primitive.md)
- [Block Kit](https://docs.slack.dev/block-kit)
- [rich_text_list element](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block#rich_text_list)
