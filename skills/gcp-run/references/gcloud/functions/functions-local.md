---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/functions/local
---

# gcloud functions local

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha functions local call

```text
NAME
    gcloud alpha functions local call - call a locally deployed Google Cloud
        Function

SYNOPSIS
    gcloud alpha functions local call NAME
        [--cloud-event=CLOUD_EVENT | --data=DATA] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha functions local call NAME_ID \
    --project=PROJECT_ID
```

### gcloud alpha functions local delete

```text
NAME
    gcloud alpha functions local delete - delete a locally deployed Google
        Cloud Function

SYNOPSIS
    gcloud alpha functions local delete NAME [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha functions local delete NAME_ID \
    --project=PROJECT_ID
```

### gcloud alpha functions local deploy

```text
NAME
    gcloud alpha functions local deploy - deploy a Google Cloud Function
        locally

SYNOPSIS
    gcloud alpha functions local deploy NAME [--builder=BUILDER]
        [--entry-point=ENTRY_POINT] [--ignore-file=IGNORE_FILE]
        [--port=PORT; default=8080] [--runtime=RUNTIME] [--source=SOURCE]
        [--build-env-vars-file=FILE_PATH | --clear-build-env-vars
          | --set-build-env-vars=[KEY=VALUE,...]
          | --remove-build-env-vars=[KEY,...]
          --update-build-env-vars=[KEY=VALUE,...]]
        [--clear-env-vars | --env-vars-file=FILE_PATH
          | --set-env-vars=[KEY=VALUE,...]
          | --remove-env-vars=[KEY,...] --update-env-vars=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha functions local deploy NAME_ID \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha functions local call` | `NAME` | POSITIONAL ARGUMENTS | Name of the locally deployed Google Cloud function. |
| `gcloud alpha functions local call` | `--cloud-event=CLOUD_EVENT` | FLAGS | JSON encoded string with a CloudEvent in structured content mode. |
| `gcloud alpha functions local call` | `--data=DATA` | FLAGS | JSON string with data that will be passed to the function. |
| `gcloud alpha functions local delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the locally deployed Google Cloud function. |
| `gcloud alpha functions local deploy` | `NAME` | POSITIONAL ARGUMENTS | Name of the locally deployed Google Cloud function. |
| `gcloud alpha functions local deploy` | `--builder=BUILDER` | FLAGS | Name of the builder to use for pack, e.g. gcr.io/serverless-runtimes/google-22-full/builder/go. |
| `gcloud alpha functions local deploy` | `--entry-point=ENTRY_POINT` | FLAGS | Name of a Google Cloud Function (as defined in source code) that will be executed. |
| `gcloud alpha functions local deploy` | `--ignore-file=IGNORE_FILE` | FLAGS | Override the .gcloudignore file in the source directory and use the specified file instead. |
| `gcloud alpha functions local deploy` | `--port=PORT` | FLAGS | Port for the deployment to run on. Default: 8080. |
| `gcloud alpha functions local deploy` | `--runtime=RUNTIME` | FLAGS | Runtime in which to run the function. |
| `gcloud alpha functions local deploy` | `--source=SOURCE` | FLAGS | Location of source code to deploy. |
| `gcloud alpha functions local deploy` | `--build-env-vars-file=FILE_PATH` | FLAGS | Path to a local YAML file with definitions for all build environment variables. |
| `gcloud alpha functions local deploy` | `--clear-build-env-vars` | FLAGS | Remove all build environment variables. |
| `gcloud alpha functions local deploy` | `--set-build-env-vars=[KEY=VALUE,...]` | FLAGS | List of key-value pairs to set as build environment variables. |
| `gcloud alpha functions local deploy` | `--remove-build-env-vars=[KEY,...]` | FLAGS | List of build environment variables to be removed. |
| `gcloud alpha functions local deploy` | `--update-build-env-vars=[KEY=VALUE,...]` | FLAGS | List of key-value pairs to set as build environment variables. |
| `gcloud alpha functions local deploy` | `--clear-env-vars` | FLAGS | Remove all environment variables. |
| `gcloud alpha functions local deploy` | `--env-vars-file=FILE_PATH` | FLAGS | Path to a local YAML file with definitions for all environment variables. |
| `gcloud alpha functions local deploy` | `--set-env-vars=[KEY=VALUE,...]` | FLAGS | List of key-value pairs to set as environment variables. |
| `gcloud alpha functions local deploy` | `--remove-env-vars=[KEY,...]` | FLAGS | List of environment variables to be removed. |
| `gcloud alpha functions local deploy` | `--update-env-vars=[KEY=VALUE,...]` | FLAGS | List of key-value pairs to set as environment variables. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha functions local call` / `gcloud alpha functions local delete` / `gcloud alpha functions local deploy` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha functions local call` / `gcloud alpha functions local delete` / `gcloud alpha functions local deploy`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/functions/local (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
