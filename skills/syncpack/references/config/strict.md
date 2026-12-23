# strict

Source: https://syncpack.dev/config/strict/

Report Suspect status codes as errors instead of warnings. Suspect codes are warnings by default and do not affect the exit code; with `strict: true` they are errors and `lint` and `fix` exit `1`. An explicit entry in a group's `severity` map always wins over this default.

## Property

| Name | Type | Default |
|------|------|---------|
| `strict` | `boolean` | `false` |

## Configuration

```json
{
  "strict": false
}
```

## Behavior

| Value | Behavior |
|-------|----------|
| `false` (default) | Suspect status codes are warnings; exit code unaffected |
| `true` | Suspect status codes are errors; `lint` and `fix` exit `1` |

## Notes

- Source: https://syncpack.dev/config/strict/ (tag `15.6.0`, retrieved 2026-12-23)
- Enable `strict: true` in CI/CD pipelines to fail on Suspect codes such as `InvalidLocalVersion` or `DependsOnMissingSnapTarget`
- Source inconsistency: the 15.3.3 docs described `strict` as exiting non-zero on any version mismatch; the 15.6.0 page and `severity.md` define it only as the Suspect-to-error escalation. Fixable, Unfixable and Conflict codes already fail `lint` by default
- Related: [severity](./severity.md)
