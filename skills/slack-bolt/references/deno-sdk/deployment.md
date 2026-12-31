---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/deploying-to-slack
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/collaborating-with-teammates
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/using-environment-variables
---

# Deployment, collaboration, environment variables

`slack deploy` runs the app on Slack's managed infrastructure; custom functions read secrets and settings from `.env` in local runs and from `slack env` once deployed, whereas manifest and trigger definitions always read `.env`.

## Signature / Usage

Set a variable for the deployed app:

```zsh
slack env set MY_ENV_VAR shhhh
```

Read it in a custom function through `env`:

(excerpt: imports are omitted and `MyFunctionDefinition` is defined elsewhere)

```javascript
export default SlackFunction(MyFunctionDefinition, ({ env }) => {
  const myEnvVar = env["MY_ENV_VAR"];
  // ...
  return { outputs: {} };
});
```

Use `.env` values while building the manifest or triggers:

(excerpt: `Manifest` and `ExampleWorkflow` are imported elsewhere)

```javascript
import "std/dotenv/load.ts";

export default Manifest({
  name: "Chatbot4000",
  displayName: Deno.env.get("CHATBOT_DISPLAY_NAME"),
  description: "Workflows for communicating with an imagined chatbot",
  icon: "assets/icon.png",
  workflows: [ExampleWorkflow],
  outgoingDomains: [
    Deno.env.get("CHATBOT_API_URL")!,
  ],
  botScopes: ["commands", "chat:write"],
});
```

Debug logging for all function payloads:

```
SLACK_DEBUG=true
```

## Options / Props

| Context | Local app | Deployed app |
| --- | --- | --- |
| Custom function (`env`) | `.env` file | `slack env set` |
| Trigger or manifest definition (`Deno.env.get`) | `.env` file | `.env` file |

| Command / flag | Purpose |
| --- | --- |
| `slack deploy` | Deploy or redeploy the app |
| `--org-workspace-grant` | Grant the app access to an org workspace |
| `slack function access` | Choose who may use a function in Workflow Builder (applies on next deploy) |
| `slack env list` | List variables (values are decrypted) |
| `slack collaborator add` / `list` / `remove` | Manage collaborators by email or user ID |

| Built-in variable | Value |
| --- | --- |
| `SLACK_WORKSPACE` | Workspace name |
| `SLACK_ENV` | `local` or `deployed` |
| `SLACK_DEBUG` | `true` enables payload logging |

## Notes

- A deployed app has a different app ID from the local one and no development server starts. `.env` is not used by deployed functions.
- Quote values containing non-alphanumeric characters. Restart the local server after editing `.env`. Never commit `.env`.
- The import map needs a `std/` entry to use `std/dotenv/load.ts`; `deno cache manifest.ts` may be needed afterwards.
- A trailing `!` on `Deno.env.get()` only silences the type checker; nothing is checked at run time. For a required value, test for `undefined` and throw before building the definition.
- Corrected from the official docs: the guide says `!` throws when the variable is missing, but TypeScript removes the [non-null assertion](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-0.html#non-null-assertion-operator) from the emitted code.
- `SLACK_WORKSPACE` and `SLACK_ENV` are injected only when generating manifest or triggers; inside functions set them yourself.
- `npm:` dependencies are in beta for `slack deploy`; test them.
- Commit `.slack/apps.json` so collaborators update the same app; do not commit `apps.dev.json`.
- Removed collaborators may still hold tokens: rotate secrets and tokens.
- A later `slack deploy` overwrites an earlier one, so coordinate deployments.
- Admin-Approved Apps require approval before deploy and redeploy.
- Not from the official page: `SLACK_DEBUG=true` logs whole function payloads, which can carry tokens and user data; use it only while debugging.
- Not from the official page: A value given to `slack env set` on the command line stays in shell history; run it without the value to be prompted.

## Related

- [Security and admin approval](./security-and-admin-approval.md)
- [Custom function access](./custom-function-access.md)
