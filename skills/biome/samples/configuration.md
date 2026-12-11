# Configuration

Configure formatter, linter, and per-language options in `biome.json`.

```json
{
  "$schema": "https://biomejs.dev/schemas/2.6.10/schema.json",
  "formatter": {
    "enabled": true,
    "indentStyle": "space",
    "indentWidth": 2,
    "lineWidth": 100
  },
  "linter": {
    "enabled": true,
    "rules": {
      "preset": "recommended",
      "suspicious": {
        "noDebugger": "off"
      }
    }
  },
  "javascript": {
    "formatter": {
      "quoteStyle": "single",
      "semicolons": "asNeeded",
      "trailingCommas": "all"
    }
  },
  "files": {
    "includes": ["src/**", "!src/generated/**"]
  },
  "overrides": [
    {
      "includes": ["**/*.config.js"],
      "javascript": {
        "formatter": { "quoteStyle": "double" }
      }
    }
  ]
}
```

## Notes

- Default `indentStyle` is `tab`; switch to `space` when the project requires it
- Rule severity levels: `"error"`, `"warn"`, `"info"`, `"on"`, `"off"`
- `files.includes` with `!` prefix excludes paths; `!!` completely excludes (scanner ignores them too)
- When several `overrides` entries match a file and set the same option, the last one takes precedence (2.6 official "Use different settings for some files"; the earlier note that the first match wins was incorrect)
- `linter.rules.preset` replaces the deprecated `linter.rules.recommended` boolean (the 2.6.10 schema marks `recommended` as deprecated; `biome migrate` updates it)
