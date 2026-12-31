---
source:
  - https://docs.slack.dev/reference/types/string-type
  - https://docs.slack.dev/reference/types/integer-type
  - https://docs.slack.dev/reference/types/number-type
  - https://docs.slack.dev/reference/types/boolean-type
  - https://docs.slack.dev/reference/types/array-type
  - https://docs.slack.dev/reference/types/object-type
---

# Primitive Slack types

`string`, `integer`, `number`, `boolean`, `array` and `object` parameter types for custom functions and workflows.

## Signature / Usage

```json
// ...
"departments": {
  "title": "Your department",
  "type": "array",
  "items": {
    "type": "string",
    "enum": [
      "marketing", "design", "sales", "engineering"
    ]
  }
}
// ...
```

Deno Slack SDK form:

```javascript
// ...
{
  name: "meetings",
  title: "Number of meetings",
  type: Schema.types.integer,
}
// ...
```

Labels for `enum` values with `choices`:

```javascript
      elements: [{
          name: "Fruit",
          title: "The three best fruits",
          type: Schema.types.string,
          enum: ['mango', 'strawberry', 'plum'],
          choices: [
            {value: 'mango', title: 'Mango!', description: 'Wonderfully tropical'},
            {value: 'strawberry', title: 'Strawberry!', description: 'Absolutely fantastic'},
            {value: 'plum', title: 'Plum!', description: 'Tart, just the way I like em'},
          ]
      }]
```

Untyped object:

```javascript
properties: {
  flexibleObject: {
    type: Schema.types.object,
  }
},
```

## Options / Props

### Common to all types

| Property | Type | Description |
| --- | --- | --- |
| `type` | string | Parameter type |
| `title` | string | Optional title |
| `description` | string | Optional description |
| `hint` | string | Optional hint |
| `default` | The described type | Optional default |
| `examples` | Array of the described type | Optional examples |

### Type-specific

| Type | Property | Description |
| --- | --- | --- |
| `string` | `minLength`, `maxLength` | Character limits (number) |
| `string` | `format` | `url` or `email` |
| `string`, `integer`, `number` | `enum` | Restricts values; UIs render a dropdown |
| `string`, `integer`, `number`, `object` | `choices` | `EnumChoice[]` labelling `enum` values |
| `integer`, `number` | `minimum`, `maximum` | Bounds (number) |
| `array` | `items` | Item type: `channel_id`, `user_id`, `usergroup_id`, `timestamp`, `string`, `integer`, `number`, `boolean`, `list_id`, `canvas_id`, `canvas_template_id`, `channel_canvas_id`, `team_id`, `file_id` |
| `array` | `minItems`, `maxItems` | Item count bounds (integer) |

### `EnumChoice`

| Property | Type | Description |
| --- | --- | --- |
| `value` | Type it corresponds to | Must match a value in the sibling `enum` |
| `title` | string | Label shown |
| `description` | string | Optional description |

## Notes

- `array`: untyped objects are not supported as items, and an object item must be a custom type; otherwise a `failed_constraint` schema error for `items` can result. Define properties inside `items`.
- `object`: not supported in Workflow Builder for now; avoid it in functions used there. Typed objects use `properties` / [custom types](https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-a-custom-type); `DefineProperty` enforces required properties. Untyped objects are typed `any` in TypeScript.
- A `string` form field can set `long: true` for a multi-line input.
- Availability and structure of types may differ between SDKs.
- The source's full `choices` sample lacks a comma before `required`.

## Related

- [Slack ID types](./types-slack-ids.md)
- [Rich content types](./types-rich-content.md)
