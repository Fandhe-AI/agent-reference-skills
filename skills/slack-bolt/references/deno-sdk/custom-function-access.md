---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/controlling-access-to-custom-functions
---

# Custom function access

`slack function access` controls who can run workflows that reference a custom function.

## Signature / Usage

```cmd
$ slack function access --name get_next_song --users U1234567 --grant
```

Adapted (not in the official docs): the flag is written `--app-collaborators`, with a hyphen.

```cmd
$ slack function access --name notify_escal_team --app-collaborators --grant
```

```cmd
$ slack function access --name get_customer_profile --everyone --grant
```

Run without flags for an interactive prompt:

```cmd
$ slack function access
```

## Options / Props

| Flag | Meaning |
| --- | --- |
| `--name` | Function callback ID |
| `--users` | Comma-separated user IDs |
| `--app-collaborators` | All app collaborators |
| `--everyone` | Everyone in workspaces where the app has access |
| `--grant` / `--revoke` | Add or remove access |

## Notes

- The app must have been deployed at least once first, and must be redeployed after every access change.
- A function using any scope below blocks the workflow for guests and external users, who see an error.
  - History: `channels:history`, `groups:history`, `im:history`, `mpim:history`.
  - Management: `channels:manage`, `groups:write`, `im:write.topic`, `mpim:write.topic`, `usergroups:write`.
  - Content: `canvases:read`, `files:read`, `lists:read`, `reactions:read`.
- Corrected from the official docs: the guide writes `canvases.read`; the scope is named `canvases:read` in the [scope reference](https://docs.slack.dev/reference/scopes/canvases.read).
- Corrected from the official docs: the guide writes `--app_collaborators`, while the `slack function access` command reference lists `-A, --app-collaborators`.

## Related

- [Custom functions](./functions.md)
- [Deployment, collaboration, environment variables](./deployment.md)
