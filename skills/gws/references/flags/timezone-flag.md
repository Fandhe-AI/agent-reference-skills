# --timezone / --tz Flag

Override the timezone used by `calendar +agenda`.

## Signature / Usage

```bash
gws calendar +agenda --timezone <IANA_TIMEZONE>
# or
gws calendar +agenda --tz <IANA_TIMEZONE>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `--timezone <IANA_TIMEZONE>` | string | IANA timezone name (e.g., `America/New_York`) to use for the command. |
| `--tz <IANA_TIMEZONE>` | string | Alias for `--timezone`. |

## Notes

- When `--timezone` / `--tz` is not provided, the CLI fetches the account's configured timezone from the Google Calendar Settings API and caches the result for 24 hours.
- In v0.22.5 only `calendar +agenda` accepts this flag. Other commands, including the `gws workflow` helpers and Discovery methods, stop with an `unexpected argument` error. The time-aware `gws workflow` helpers always use the account timezone.
- Source: https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/calendar.rs and https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/workflows.rs
- Use IANA timezone names (e.g., `Europe/London`, `Asia/Tokyo`).

## Related

- [global-flags.md](./global-flags.md)
