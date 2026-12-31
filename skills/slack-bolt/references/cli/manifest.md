---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_diff
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_info
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_sync
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_validate
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_sync
---

# slack manifest

Print, compare, sync and validate the app manifest.

## Signature / Usage

```text
slack manifest [flags]
slack manifest info [flags]
slack manifest diff [flags]
slack manifest sync [flags]
slack manifest validate [flags]
slack sync [flags]
```

Adapted (not in the official docs): the token is read from an environment variable.

```shell
$ slack manifest info --source remote
$ slack manifest diff --app A0123456789 --token "$SLACK_SERVICE_TOKEN"
$ slack manifest sync --manifest-source=local
$ slack manifest sync --manifest-source=remote
$ slack manifest validate
```

## Options / Props

| Command | Flag | Purpose |
| --- | --- | --- |
| `manifest`, `manifest info` | `--source` string | Read from `local` or `remote` |
| `manifest sync`, `sync` | `--manifest-source` string | Which side wins differences, without prompting: `local` or `remote` |

## Notes

- The remote manifest in app settings is the latest version. The local one comes from the `get-manifest` hook in `.slack/hooks.json`.
- `sync` compares both sides, resolves differences and leaves them identical; `local` pushes to app settings, `remote` pulls into the project.
- With `--manifest-source`, the other side's differing values are overwritten without a prompt; review `slack manifest diff` first.
- `validate` checks the manifest generated from a valid project directory.

## Related

- [Hooks](./hooks.md)
- [platform](./platform.md)
