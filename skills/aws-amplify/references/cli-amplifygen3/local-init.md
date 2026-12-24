---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/init.html
---

# init

## Signature / Usage

### Description

Initialize a new Amplify app in the current directory: write an amplify.jsonc configuration file and, when the backend is active (fullstack), scaffold the local backend (migrations/ and .secrets/ directories, an amplify.local.json app file, and a gitignored local database password). When the backend is active and the directory has a package.json, also installs the backend client SDK (@aws-amplifygen3/backend-client-js, auth-js, postgrest-js and db-js) with the package manager the lock file names. For a Next.js app, whatever the `--type`, it also adds @aws-amplifygen3/adapter-nextjs as a devDependency with that package manager, like the other framework adapters, so the lock file pins the adapter version. A deploy block init keeps rather than generates, such as one you edited, gets no adapter. Pass `--skip-install` to leave package.json alone; init then prints the adapter’s install command. amplify.jsonc always carries the full config; `--type` only selects which blocks are commented out. No cloud resources are created; use `aws amplifygen3 create` or `aws amplifygen3 deploy` for that.

### Synopsis

```
  init
[--app <value>]
[--type <value>]
[--config <value>]
[--force]
[--skip-install]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--app` | string | — | App name. If you leave it out, `aws amplifygen3 local init` keeps the name already in amplify.jsonc. If there is none, it uses the name of the folder that holds the config file, which is the current directory unless `--config` points elsewhere. |
| `--type` | string | — | Which config blocks are active in amplify.jsonc (the file always contains both). "frontend-only" (default, also on a re-run of an existing app): deploy active, backend commented out. "fullstack": both active, local backend scaffolded.<br>• `frontend-only`<br>• `fullstack` |
| `--config` | string | — | Path to the configuration file. Defaults to amplify.jsonc in the current directory. |
| `--force` | boolean | — | Write amplify.jsonc again from scratch (and amplify.local.json, for a fullstack app). This discards your edits to amplify.jsonc, including backend.auth, and resets the name to `--app` or the folder name. Without `--force`, a re-run keeps the name and the env, deploy and backend settings you wrote. |
| `--skip-install` | boolean | — | Leave package.json alone: do not install the backend client SDK packages (with `--type` fullstack) or, for a Next.js app, the Next.js adapter, whose install command init prints instead. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/init.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/init.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-destroy](./local-destroy.md)
- [local-gen-types](./local-gen-types.md)
- [local-logs](./local-logs.md)
- [local-migration](./local-migration.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)
