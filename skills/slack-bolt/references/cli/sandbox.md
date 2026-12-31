---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_sandbox
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_sandbox_create
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_sandbox_delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_sandbox_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_sandbox_signup
---

# slack sandbox

Manage developer sandboxes and join the Developer Program.

## Signature / Usage

```text
slack sandbox <subcommand> [flags]
slack sandbox create [flags]
slack sandbox delete [flags]
slack sandbox list [flags]
slack sandbox signup [flags]
```

```shell
$ slack sandbox signup --team T0123456 --postal-code 90210 --country US --newsletter
$ slack sandbox create --name test-box --archive-ttl 1d
$ slack sandbox list --status active  # List active sandboxes only
$ slack sandbox delete --sandbox-id E0123456
```

## Options / Props

| `create` flag | Type | Purpose |
| --- | --- | --- |
| `--name` | string | Sandbox name |
| `--domain` | string | Team domain, generated if omitted; not settable for basic sandboxes |
| `--password` | string | Sign-in password; otherwise a login link is emailed |
| `--template` | string | Sample data: `default` or `empty` |
| `--locale` | string | For example `en-us` |
| `--archive-date` | string | `yyyy-mm-dd`; excludes `--archive-ttl` |
| `--archive-ttl` | string | Lifetime such as `1d`, `2w`, `3mo`; excludes `--archive-date` |
| `--event-code` | string | Event code |
| `--owning-org-id` | string | Enterprise team ID managing your developer account |
| `--partner` | — | Partner sandbox, for Partner program developers |

| Command | Flag | Type | Purpose |
| --- | --- | --- | --- |
| `delete` | `--sandbox-id` | string | Sandbox team ID |
| `delete` | `--force` | — | Skip confirmation |
| `list` | `--status` | string | `active` or `archived` |
| `signup` | `--accept-terms` | string | Accept program terms and privacy policies (`may2024` is the value used when the flag is passed bare) |
| `signup` | `--first-name`, `--last-name` | string | Your name |
| `signup` | `--country` | string | ISO 3166-1 alpha-2 code |
| `signup` | `--postal-code` | string | Postal code |
| `signup` | `--newsletter` | — | Subscribe to the developer newsletter |

## Notes

- `--team` selects which authentication these commands use.
- `list` shows sandboxes of the developer program account matching your email.
- `delete` permanently removes the sandbox and its data.
- Web UI and sign-up: <https://api.slack.com/developer-program>.
- Not from the official page: A `--password` value typed on the command line stays in shell history.

## Related

- [authorization](./authorization.md)
- [Sandbox errors](./errors-auth-and-access.md)
