---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_doctor
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_upgrade
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_version
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_feedback
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_skill
---

# doctor, upgrade, version, feedback, skill

Diagnostics, updates and utility commands.

## Signature / Usage

```text
slack doctor [flags]
slack upgrade [flags]
slack version [flags]
slack feedback [flags]
slack skill [flags]
```

```shell
$ slack doctor  # Create a status report of system dependencies
$ slack --version --skip-update  # Print version and skip update check
$ slack feedback --message "Run is slow" --type issue --field command=run
$ slack skill    # Print the agent skill using the command
```

## Options / Props

| `feedback` flag | Default | Purpose |
| --- | --- | --- |
| `--message` string | — | Message of up to 3000 characters |
| `--type` string | `comment` | `issue`, `idea`, `praise`, `comment` |
| `--field` stringArray | — | `key=value` detail, up to 20 |

| Command | What it reports or does |
| --- | --- |
| `doctor` | OS, Deno and Git versions anywhere; Deno Slack SDK, API and hooks versions plus available updates inside a project |
| `upgrade` | Checks CLI and project SDK updates and prompts to install |
| `version` | Semver with `v` prefix |
| `skill` | Prints an Agent Skills format markdown file, stamped with the CLI version |

## Notes

- Non-interactive runs still check for updates but skip the prompt; on commands other than `slack upgrade`, suppress them with `--skip-update` or `SLACK_SKIP_UPDATE`. With the `auto-update` experiment, script-installed CLIs update without asking.
- Development builds are versioned like `v3.0.1-7-g822d09a` (prior release, commits ahead, commit).
- Sending feedback requires login and gets no reply. For bugs or features, open a [GitHub issue](https://github.com/slackapi/slack-cli/issues).
- Print the skill again after upgrading to refresh a saved copy.

## Related

- [install](./install.md)
- [Hooks: check-update, doctor](./hooks.md)
