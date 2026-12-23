# formatRepository

Source: https://syncpack.dev/config/format-repository/

When using the `format` command, enables formatting of the `repository` field of `package.json` into a shorthand format.

## Property

| Name | Type | Default |
|------|------|---------|
| `formatRepository` | `boolean` | `false` |

## Configuration

```json
{
  "formatRepository": false
}
```

## Notes

- Source: https://syncpack.dev/config/format-repository/ (tag `15.6.0`, retrieved 2026-12-23; behaviour from CHANGELOG 15.3.4)
- Since 15.3.4 a `repository.url` which starts with `github.com/`, such as `github.com/foo/bar`, is shortened to `foo/bar`, as `https://github.com/foo/bar` already was
- Only applies when the `repository` object has no `directory`; reported by `format --check` as `RepositoryPropertyIsNotFormatted`
- Applies only to the `format` command
- No corresponding CLI option is available; must be set in the config file
