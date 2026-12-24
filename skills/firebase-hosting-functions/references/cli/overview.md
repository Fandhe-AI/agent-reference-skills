---
source: https://firebase.google.com/docs/cli
---

# Firebase CLI

Install the `firebase` command, authenticate it, set up a project directory, and test and deploy from it. For the commands of each product, see the [command reference](./commands.md).

## Signature / Usage

### Install, update, uninstall

The CLI needs Node.js 22.0.0 or later. The same command installs and updates it:

```bash
npm install -g firebase-tools
```

```bash
npm uninstall -g firebase-tools
```

Without Node.js, download a standalone binary for [macOS](https://firebase.tools/bin/macos/latest), [Linux](https://firebase.tools/bin/linux/latest), or [Windows](https://firebase.tools/bin/win/instant/latest). [Cloud Shell](https://firebase.google.com/docs/cloud-shell) has the CLI preinstalled.

### Log in and test

```bash
firebase login
```

```bash
firebase projects:list
```

On a remote machine without access to `localhost`, use `firebase login --no-localhost`.

### Use the CLI in CI

Use Application Default Credentials. The CLI finds them without a flag. [Set them up](https://cloud.google.com/docs/authentication/provide-credentials-adc) with your CI provider's keyless method if it has one; otherwise point the variable at a service account key file that is outside the repository.

Adapted (not in the official docs): an example of the variable that the official command table names, with a deployment that never waits for input.

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/outside/the/repository/key.json"
firebase deploy --only hosting --project PROJECT_ID --non-interactive
```

`firebase login:ci`, `FIREBASE_TOKEN`, and `--token` are deprecated, and a future major version removes them. To revoke an old token, use `firebase logout --token TOKEN`.

### Initialize a project directory

Create the directory first, then run in it:

```bash
firebase init
```

The command asks for the default Firebase project and the products, and writes `firebase.json` (what to deploy) and `.firebaserc` (project aliases).

> [!CAUTION]
> Running `firebase init` again for a product resets its section of `firebase.json` to the default. Commit the file first.

### `firebase.json`

`firebase deploy` needs this file. Use `--config PATH` for another file.

Corrected: `location` in the official `dataconnect` section is removed, because the schema of `firebase-tools` 16.0.1 does not allow it there. Adapted (not in the official docs): only some sections of the official example are kept.

```json
{
  "$schema": "https://raw.githubusercontent.com/firebase/firebase-tools/master/schema/firebase-config.json",
  "hosting": {
    "public": "public",
    "ignore": ["firebase.json", "**/.*", "**/node_modules/**"],
    "cleanUrls": true,
    "trailingSlash": false
  },
  "firestore": {
    "rules": "firestore.rules",
    "indexes": "firestore.indexes.json"
  },
  "storage": {
    "rules": "storage.rules"
  },
  "database": {
    "rules": "database.rules.json"
  },
  "dataconnect": {
    "source": "dataconnect"
  },
  "functions": [
    {
      "source": "functions",
      "codebase": "default",
      "ignore": ["**/.*", "**/node_modules/**"],
      "predeploy": [
        "npm --prefix \"$RESOURCE_DIR\" run lint",
        "npm --prefix \"$RESOURCE_DIR\" run build"
      ]
    }
  ],
  "auth": {
    "providers": {
      "emailPassword": true
    }
  },
  "remoteconfig": {
    "template": "remoteconfig.template.json"
  }
}
```

Several Firestore databases, one entry each:

Adapted (not in the official docs): the outer braces are added, and the trailing comma is removed.

```json
{
  "firestore": [
    {
      "database": "(default)",
      "rules": "firestore.default.rules",
      "indexes": "firestore.default.indexes.json"
    },
    {
      "database": "ecommerce",
      "rules": "firestore.ecommerce.rules",
      "indexes": "firestore.ecommerce.indexes.json"
    }
  ]
}
```

### Project aliases

Add an alias for another project, for example `staging`, then switch to it:

```bash
firebase use --add
```

```bash
firebase use staging
```

Use another project for one command only:

```bash
firebase deploy --project=prod
```

### Serve locally

`firebase serve` serves Hosting content and local HTTP functions. The [Emulator Suite](../emulator-suite/overview.md) covers more products.

Corrected: the official commands end with `// ...` comments, which a shell passes as arguments. They are removed.

```bash
firebase serve --only functions,hosting
```

To test from other devices, listen on all interfaces. Everyone on the network can then reach the content, so use a network that you trust:

```bash
firebase serve --only hosting --host 0.0.0.0
```

With `--only hosting`, rewrites to functions call the **deployed** functions.

### Deploy

Check the active project, validate, then deploy:

Adapted (not in the official docs): the first two commands are added to the official deploy command.

```bash
firebase use
firebase deploy --only hosting,storage --dry-run
firebase deploy --only hosting,storage -m "Deploying the best new feature ever."
```

> [!CAUTION]
> Without `--only`, the command deploys everything in `firebase.json`. Security Rules in the project directory **overwrite** the rules that were edited in the console, and a release of rules cannot be rolled back with the CLI. `--force` also **deletes** deployed resources that are missing from the project directory, without a prompt: Cloud Functions, Firestore indexes, extension instances, and AI Logic templates.

### Hooks

`predeploy` and `postdeploy` run shell commands. A `firebase.json` section:

Adapted (not in the official docs): the outer braces are added, and the comment is removed.

```json
{
  "hosting": {
    "postdeploy": "./messageSlack.sh 'Just deployed to Firebase Hosting'",
    "public": "public"
  }
}
```

`messageSlack.sh`:

Corrected: in the official script, `$1` is inside single quotes and is not expanded, the line break has no `\`, and the URL starts with `\https`. The webhook URL is a secret, so this version reads it from the environment, and `jq` builds the JSON so that quotes in the message are escaped.

```bash
#!/bin/bash
set -euo pipefail

jq -n --arg text "$1" '{text: $text}' |
  curl --fail -sS -X POST -H 'Content-type: application/json' --data @- "$SLACK_WEBHOOK_URL"
```

## Options / Props

| `--only` value | Deploys |
| --- | --- |
| `ailogic` | AI Logic server prompt templates |
| `apphosting` | App Hosting backend from local source |
| `auth` | Authentication provider configuration |
| `database` | Realtime Database Security Rules |
| `dataconnect` | SQL Connect schemas and connectors |
| `extensions` | Extension instances in the manifest |
| `firestore` | Security Rules and indexes of all configured databases |
| `functions` | Cloud Functions |
| `hosting` | Hosting content and configuration |
| `remoteconfig` | Remote Config template |
| `storage` | Cloud Storage Security Rules |

| `firebase deploy` flag | Description |
| --- | --- |
| `--only TARGETS`, `--except TARGETS` | Comma-separated targets to deploy or to skip |
| `--dry-run` | Validate and build without a deployment; can still enable APIs in the project |
| `-m`, `--message MESSAGE` | Comment shown in the Hosting release history |
| `-p`, `--public PATH` | Override the Hosting public directory |
| `-f`, `--force` | Skip prompts, and delete the resources that are not in the directory (see the caution above) |

| `firebase use` | Description |
| --- | --- |
| (no argument) | List aliases and the active project |
| `PROJECT_ID` or `ALIAS` | Set the active project |
| `--add` | Choose a project and give it an alias |
| `--clear` | Clear the active project |
| `--unalias ALIAS` | Remove an alias |

| `firebase serve` flag | Default |
| --- | --- |
| `--only`, `--except` | `hosting` and `functions` |
| `-p`, `--port` | `5000` |
| `-o`, `--host` | `localhost` |

| Hook variable | Value |
| --- | --- |
| `GCLOUD_PROJECT` | Active project ID |
| `PROJECT_DIR` | Directory of `firebase.json` |
| `RESOURCE_DIR` | Directory of the Hosting or Functions resources; for other products, the project directory |

## Notes

- Commit `.firebaserc` in a team repository. Leave it out of open source projects and starter templates.
- Functions files ignored by default: `node_modules`, `.git`, `firebase-debug.log`, `firebase-debug.*.log`, `.runtimeconfig.json`. A custom `ignore` replaces the first two, so list them again.
- Do not put secrets in functions source files. Files that `ignore` does not match are uploaded.
- A failed `predeploy` hook cancels the deployment. After a failed deployment, `postdeploy` hooks do not run.
- For `HTTP 429 Quota` errors, deploy fewer resources at a time with `--only`.
- Hosting releases can be rolled back in the console. Rules releases cannot.
- Corrected: the official table of deploy targets omits `ailogic`, `apphosting`, `extensions`, and `remoteconfig`, which `firebase-tools` 16.0.1 accepts.
- Omitted: the install script (`curl ... | bash`), which runs downloaded code without a check. If you need it, download it from https://firebase.tools/, read it, and then run it.
- Source: https://firebase.google.com/docs/cli (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Command reference](./commands.md)
- [Deploy targets](./targets.md)
- [Manage functions](../functions/manage-functions.md)
- [Test, preview, and deploy a site](../hosting/test-preview-deploy.md)
- [Configure multiple projects](../projects/multiprojects.md)
