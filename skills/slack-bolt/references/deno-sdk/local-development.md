---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/developing-locally
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/developing-with-deno
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/developing-with-typescript
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/logging-function-and-app-behavior
---

# Local development and logging

`slack run` serves a `(local)` copy of the app and syncs code changes to the workspace; logs come from `console.log` and `slack activity`.

## Signature / Usage

```
$ slack run
```

The server is ready when the terminal prints `Connected, awaiting events`; stop it with `Ctrl`+`c`.

Log from a function (excerpt; `putResponse` is the result of a datastore `put` call):

Adapted (not in the official docs): only the stored item ID is logged instead of the whole response.

```javascript
  if (!putResponse.ok) {
    return { error: `Failed to store run: ${putResponse.error}` };
  }
  console.log(putResponse.item.id); // add this line
```

Deno denies network access unless granted; limit it to named domains:

```bash
deno run --watch --allow-net=example.com app.js
```

Pin remote module versions in import URLs:

```javascript
// 🚯 will always import the latest version. AVOID.
import { feathers } from "https://deno.land/x/feathers/mod.ts";

// 😎 imports a specific version, DO THIS INSTEAD
import { feathers } from "https://deno.land/x/feathers@v5.0.0-pre.3/mod.ts";
```

## Options / Props

| Tool | What it shows |
| --- | --- |
| `console.log` (local) | Printed in the `slack run` terminal |
| `slack activity` (local or deployed) | Workflow steps, function executions, errors |
| `slack activity` (deployed) | Also `console.log` output and external auth info, for the last seven days |

## Notes

- Deploying is optional; `slack run` suffices for one-off or occasional use.
- Admin-Approved Apps workspaces require approval before installation. In Enterprise organizations you may also be asked to choose a workspace.
- Link trigger URLs differ per workspace and between local and deployed apps; `slack run` lists only local triggers.
- If no trigger was created yet, `slack run` offers to create one from a definition file.
- Once a local link trigger is posted in a public channel, other members can use the app without deployment.
- For VS Code import errors such as `import-prefix-missing`, open the app folder itself (it needs `deno.enable: true` in `.vscode/settings.json` at the root).
- The Deno standard library has parts that need the `--unstable` flag.
- Corrected from the official docs: the logging guide prints the entire datastore response, which includes the stored item; logs of deployed apps are retained, so keep record contents out of them.

## Related

- [Triggers](./triggers.md)
- [Deployment, collaboration, environment variables](./deployment.md)
