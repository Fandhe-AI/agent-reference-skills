---
source: https://firebase.google.com/docs/cli
---

# Firebase CLI command reference

Commands by product, with the flags that you need most and the effect of commands that delete or overwrite data. Checked against `firebase-tools` 16.0.1. `[...]` marks optional arguments. Run `firebase COMMAND --help` for every flag.

## Signature / Usage

```bash
firebase help
firebase deploy --help
```

### Before you delete or overwrite

1. Check the target: `firebase use` shows the active project. Pass `--project PROJECT_ID` to name it in the command.
2. Read the prompt, and do not pass `--force` before you know what it lists.
3. Export the data first, if the product can export it.

A Realtime Database example. `database:set` replaces **everything** at the path, and `database:update` changes only the given children:

Adapted (not in the official docs): the commands of the official table are combined into a backup, a check, and a write.

```bash
firebase database:get /messages --project PROJECT_ID --output messages-backup.json
firebase database:get /messages --project PROJECT_ID --shallow
firebase database:set /messages messages.json --project PROJECT_ID
```

### Use secrets without exposing them

Adapted (not in the official docs): the value goes through standard input, so that it is not in the shell history or in the process list.

```bash
firebase apphosting:secrets:set SECRET_NAME --data-file - < /path/outside/the/repository/secret.txt
```

`functions:secrets:access` and `apphosting:secrets:access` print the secret value. Do not run them in CI logs.

## Options / Props

### Flags for all commands

| Flag | Description |
| --- | --- |
| `--help` | Arguments and flags of the command |
| `-P`, `--project ALIAS_OR_ID` | Project for this command |
| `--account EMAIL` | Google Account for this command |
| `-c`, `--config PATH` | Other `firebase.json` |
| `--non-interactive` | Fail instead of waiting for input |
| `-j`, `--json` | JSON output |
| `--debug` | Verbose log; also `DEBUG=true` |

### Commands that delete or overwrite

The last column shows what happens in non-interactive mode (`--non-interactive`, `--json`, no terminal, or a detected AI coding agent such as one that sets `CLAUDECODE`; `--interactive` turns it off). In both "Aborts" and "Fails", nothing changes.

| Command | Effect | Prompt | Non-interactive without `--force` |
| --- | --- | --- | --- |
| `database:set PATH [INFILE]` | Replaces all data at the path | Yes | Aborts |
| `database:update PATH [INFILE]` | Overwrites the given children | Yes | Aborts |
| `database:remove PATH` | Deletes all data at the path | Yes | Fails |
| `database:import PATH [INFILE]` | Writes a JSON file to an **empty** path; refuses a path that has data | Yes | Fails |
| `database:push PATH [INFILE]` | Adds a child | **No** | Runs |
| `database:settings:set PATH VALUE` | Changes an instance setting | **No** | Runs |
| `firestore:delete [PATH]` | Deletes documents; `--recursive`, `--shallow`, `--all-collections` | Yes | Aborts |
| `firestore:databases:delete DATABASE_ID` | Deletes the database (`--force` only, no `-f`) | Yes | **Still prompts**: `firebase-tools` 16.0.1 skips the non-interactive check here, so it can wait for an answer, and yes deletes the database |
| `functions:delete NAME...` | Deletes functions in **every region**, unless `--region` is set | Yes | Aborts |
| `functions:secrets:destroy NAME[@VERSION]` | Destroys the version (default: latest) | Yes | **Runs**; refused only while functions use the secret |
| `functions:secrets:prune` | Destroys all unused secret versions | Yes | Fails |
| `hosting:disable` | Stops serving the site | Yes | Fails |
| `hosting:clone SOURCE TARGET` | Releases a version to the target channel, also to `live` | **No** | Runs |
| `hosting:channel:delete CHANNEL_ID` | Deletes a preview channel | Yes | Aborts |
| `hosting:sites:delete SITE_ID` | Deletes a site permanently | Yes | Aborts |
| `apphosting:backends:delete BACKEND_ID` | Deletes a backend | Yes | Aborts |
| `remoteconfig:rollback` | Publishes an earlier template (default: the previous version) | Yes | Aborts |
| `remoteconfig:experiments:delete`, `remoteconfig:rollouts:delete` | Deletes an experiment or a rollout | Yes, no `--force` | Aborts |
| `dataconnect:sql:migrate` | Changes the Cloud SQL schema | Yes | **Runs** non-destructive changes; fails for destructive ones |
| `auth:import [DATA_FILE]` | Writes user accounts to the project | **No** | Runs |
| `appdistribution:testers:remove`, `appdistribution:groups:delete` | Removes testers or a group | **No** | Runs |
| `logout [EMAIL]` | Without `EMAIL`, signs out **all** accounts | Only when `EMAIL` is the default account and two or more other accounts exist (to choose the new default) | Runs; fails in that case |

### Accounts and projects

| Command | Description |
| --- | --- |
| `login`, `login:add`, `login:list`, `login:use EMAIL` | Sign in, add an account, list accounts, choose one |
| `login:ci` | **Deprecated.** Use Application Default Credentials |
| `init [FEATURE]` | Set up the current directory |
| `use` | Active project and [aliases](./overview.md) |
| `open [LINK]` | Open a project page in the browser |
| `projects:list` | List your Firebase projects |
| `projects:create [PROJECT_ID]` | Create a Google Cloud project and add Firebase |
| `projects:addfirebase [PROJECT_ID]` | Add Firebase to an existing Google Cloud project; [cannot be undone](../projects/use-firebase-with-existing-cloud-project.md) |
| `apps:create [PLATFORM] [NAME]`, `apps:list [PLATFORM]` | Register or list apps (`IOS`, `ANDROID`, `WEB`) |
| `apps:sdkconfig [PLATFORM] [APP_ID]` | Print the app configuration; `-o [FILE]` writes it to a file |

### Deploy and test

| Command | Description |
| --- | --- |
| `deploy` | [Deploy](./overview.md) resources |
| `serve` | Serve Hosting and HTTP functions locally |
| `emulators:start`, `emulators:exec SCRIPT`, `emulators:export PATH` | [Local Emulator Suite](../emulator-suite/install_and_configure.md) |
| `target`, `target:apply`, `target:remove`, `target:clear` | [Deploy targets](./targets.md) |
| `experiments:list`, `experiments:enable`, `experiments:disable` | CLI experiments on this machine |

### App Check

| Command | Description |
| --- | --- |
| `appcheck:debugtokens:create [DEBUG_TOKEN]` | Register a debug token (UUID v4) and save it locally. `--app`, `--display-name`, `--no-save-local` (for CI) |
| `appcheck:debugtokens:list` | List tokens on the server, or with `--local` on this machine |
| `appcheck:debugtokens:delete DEBUG_TOKEN_ID` | Delete a token; needs `--force` in non-interactive mode |
| `appcheck:debugtokens:prune` | Remove stale local entries of the active project |

### App Hosting

| Command | Description |
| --- | --- |
| `apphosting:backends:create` | `--backend` and `--primary-region` (both required in non-interactive mode), `--app`, `--root-dir`, `--service-account` |
| `apphosting:backends:get BACKEND_ID`, `apphosting:backends:list` | Show backends |
| `apphosting:rollouts:create BACKEND_ID` | `--git-branch BRANCH` or `--git-commit COMMIT` |
| `apphosting:secrets:set SECRET_NAME` | Create or update a secret; `--data-file FILE` (`-` for standard input), `--location` |
| `apphosting:secrets:grantaccess SECRET_NAME`, `apphosting:secrets:revokeaccess SECRET_NAME` | `--emails EMAILS` or `--backend BACKEND_ID` |
| `apphosting:secrets:describe SECRET_NAME`, `apphosting:secrets:access SECRET_NAME[@VERSION]` | Metadata; secret value |

### Authentication, Firestore, and Realtime Database

| Command | Description |
| --- | --- |
| `auth:export [DATA_FILE]` | Write accounts, including password hashes, to a JSON or CSV file; do not commit it |
| `firestore:locations`, `firestore:indexes` | Locations; indexes of a database (`--database`) |
| `firestore:databases:create DATABASE_ID --location REGION` | `--edition`, `--delete-protection ENABLED`, `--point-in-time-recovery ENABLED` (both default to `DISABLED`) |
| `firestore:databases:list`, `firestore:databases:get [DATABASE_ID]`, `firestore:databases:update DATABASE_ID` | Show or change databases |
| `database:get PATH` | Read data; `--shallow`, `--order-by`, `--limit-to-first`, `--output FILE` |
| `database:instances:create NAME --location REGION`, `database:instances:list` | Instances; the default instance is created by `firebase init database` |
| `database:profile` | Profile operations |

Realtime Database paths start with `/`. `--instance NAME` selects another instance.

### Cloud Functions

| Command | Description |
| --- | --- |
| `functions:list`, `functions:log`, `functions:shell` | List functions, read logs, run the local shell |
| `functions:secrets:set NAME`, `functions:secrets:get NAME`, `functions:secrets:access NAME[@VERSION]` | Create or update, metadata, value |
| `functions:config:export` | Move `functions.config()` values to a secret |
| `functions:config:get`, `functions:config:set`, `functions:config:unset`, `functions:config:clone` | **Deprecated** |

### Hosting

| Command | Description |
| --- | --- |
| `hosting:sites:create [SITE_ID]`, `hosting:sites:get SITE_ID`, `hosting:sites:list` | [Sites](../hosting/multisites.md) |
| `hosting:channel:create [CHANNEL_ID]`, `hosting:channel:list`, `hosting:channel:open [CHANNEL_ID]` | Preview channels; `--site`, `--expires` (create) |
| `hosting:channel:deploy CHANNEL_ID` | Deploy to a preview channel; `--only TARGETS`, `--expires` (default 7 days, at most 30) |

`hosting:clone` takes `SITE_ID:CHANNEL_ID` or `SITE_ID@VERSION_ID` as the source, and `SITE_ID:CHANNEL_ID` as the target.

### Other products

| Command | Description |
| --- | --- |
| `remoteconfig:get`, `remoteconfig:versions:list` | Template (`--version-number`, `--output FILE`); versions (`--limit`, default 10) |
| `remoteconfig:experiments:list`, `remoteconfig:rollouts:list` | Experiments and rollouts; also `:get ID` |
| `dataconnect:services:list`, `dataconnect:sql:diff`, `dataconnect:sql:grant`, `dataconnect:sdk:generate` | SQL Connect services, schema differences, SQL roles, typed SDKs |
| `crashlytics:setup`, `crashlytics:sourcemap:upload` | Crashlytics for web apps; `--clean` deletes the local `.js.map` files after the upload |
| `ext:*` | Firebase Extensions, **deprecated** |

## Notes

- "Aborts" in the table: the prompt defaults to No, so the command ends without the change. Some of these commands then exit with code 0, for example `hosting:sites:delete`, so do not read the exit code as proof of the deletion. "Fails": the command reports an error.
- `functions:delete NAME`: if a codebase has the same name as a function, the CLI deletes the **codebase**. The CLI prints how to select the function instead.
- When `functions:secrets:destroy` destroys the last enabled version of a secret that the CLI manages, it also deletes the secret.
- `firebase-tools` 16.0.1 prints this warning after `ext:configure`, `ext:info`, `ext:install`, `ext:list`, `ext:sdk:install`, `ext:update`, and `ext:export` (except with `--mode functions`): "Firebase Extensions will shut down on March 31, 2027. We recommend migrating active instances to function kits." Most `ext:dev:*` publisher commands print a different shutdown notice, and `ext:uninstall` and `ext:migrate` print none. `ext:migrate` migrates an instance.
- The official table does not say that `logout` without an email signs out every account, or that `hosting:clone` runs without a prompt. Both come from the source of `firebase-tools` 16.0.1, as do the last two columns of the table.
- Omitted: commands for Android and Apple apps (`apps:android:sha:*`, `crashlytics:mappingfile:*`, `crashlytics:symbols:upload`), App Distribution uploads, and the Extensions publisher commands. See the [official command reference](https://firebase.google.com/docs/cli#command-reference).
- Source: https://firebase.google.com/docs/cli (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase CLI](./overview.md)
- [Configure your environment](../functions/config-env.md)
- [Manage hosting resources](../hosting/manage-hosting-resources.md)
