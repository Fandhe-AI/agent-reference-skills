---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/getting-started
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/installing-deno
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-an-app
---

# Getting started

The Deno Slack SDK builds Slack-hosted workflow apps in TypeScript, scaffolded and run with the Slack CLI.

## Signature / Usage

Authorize the CLI, check the authorization, then create and run an app:

```zsh
slack login
```

```zsh
slack create my-app --template https://github.com/slack-samples/deno-starter-template
```

```zsh
cd my-app
```

```
slack run
```

`slack login` prints a `/slackauthticket` slash command to send in the workspace; approve the modal and paste the challenge code back into the terminal.

Link an app that was created without the CLI:

```bash
slack app link --app A0123456789 --team T0123456789 --environment "deployed"
```

Create from a specific template branch:

```bash
slack create my-welcome-bot-app -t https://github.com/slack-samples/deno-welcome-bot -b main
```

## Options / Props

| Building block | Role |
| --- | --- |
| Slack functions | Slack-native actions such as sending a message |
| Connector functions | Actions in services outside Slack |
| Custom functions | Your own code with defined inputs and outputs |
| Workflows | Functions executed in order |
| Triggers | Start workflows: link, schedule, event, webhook |
| Datastores | Slack-hosted data storage |

| `slack create` / `slack app link` option | Meaning |
| --- | --- |
| `--template`, `-t` | GitHub repo used as the template |
| `--branch`, `-b` | Template branch |
| `--environment` | `local` (saved to `.slack/apps.dev.json`) or `deployed` (saved to `.slack/apps.json`) |

## Notes

- Workflow apps require a paid plan; a Developer Program sandbox is available.
- Deno 1.37.0 is the minimum runtime version; check with `deno --version`. Install Deno as described in the [official installation guide](https://deno.land/manual/getting_started/installation), and the CLI from the [Slack CLI install page](../cli/install.md).
- VS Code users add the Deno extension (`denoland.vscode-deno`).
- `slack login` saves authorization data to `~/.slack/credentials.json`.
- Review third-party templates (outside `slack-samples`) before `slack create` or `slack deploy`.
- Without an app name, `slack create` generates a random alphanumeric one.
- Only one app ID can exist per team ID and environment, and the ID must already exist for `app link`.
- The app settings UI on `api.slack.com/apps` cannot configure workflow apps, and they are not eligible for the Slack Marketplace.
- Source inconsistency: the SDK overview's issue tracker line mentions Bolt for JavaScript.

## Related

- [App manifest](./app-manifest.md)
- [Local development and logging](./local-development.md)
- [Workflow app patterns](./patterns.md)
