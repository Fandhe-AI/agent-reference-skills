# indent

Source: https://syncpack.dev/config/indent/

When syncpack writes to package.json files, determines which characters to indent the JSON with.

## Property

| Name | Type | Default |
|------|------|---------|
| `indent` | `string` | unset (detected per file) |

Unset by default: syncpack detects the indentation each file already uses and preserves it, falling back to two spaces only when a file has none to detect. Set `indent` to force one style everywhere.

## Configuration

```json
{
  "indent": "    "
}
```

## Common Values

| Value | Description |
|-------|-------------|
| `"  "` | Two spaces (fallback when a file has no indentation to detect) |
| `"    "` | Four spaces |
| `"\t"` | Tab character |

## Notes

- Source: https://syncpack.dev/config/indent/ (tag `15.6.0`, retrieved 2026-12-23)
- Controls whitespace applied during all syncpack write operations
- Set this to match your project's existing formatting preferences
