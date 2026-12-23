# formatBugs

Source: https://syncpack.dev/config/format-bugs/

When using the `format` command, enables formatting of the `bugs` field of `package.json` into a shorthand format. Only a `bugs` object whose sole property is `url` is shortened, so nothing else, such as an `email`, is lost.

## Property

| Name | Type | Default |
|------|------|---------|
| `formatBugs` | `boolean` | `false` |

## Configuration

```json
{
  "formatBugs": false
}
```

```json
{
  "bugs": {
    "url": "https://github.com/User/repo/issues"
  }
}
```

is formatted as:

```json
{
  "bugs": "https://github.com/User/repo/issues"
}
```

## Notes

- Source: https://syncpack.dev/config/format-bugs/ (tag `15.6.0`, retrieved 2026-12-23)
- Reported by `format --check` as `BugsPropertyIsNotFormatted`
- Before 15.5.0, any `bugs` object which had a `url` was replaced by the URL alone, losing other properties such as `email`
- Applies only to the `format` command
- No corresponding CLI option is available; must be set in the config file
