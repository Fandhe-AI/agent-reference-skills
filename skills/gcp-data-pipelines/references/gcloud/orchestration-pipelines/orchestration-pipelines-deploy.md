---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/deploy
---

# gcloud orchestration-pipelines deploy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta orchestration-pipelines deploy

```text
NAME
    gcloud beta orchestration-pipelines deploy - deploy a pipelines bundle

SYNOPSIS
    gcloud beta orchestration-pipelines deploy --environment=ENVIRONMENT
        [--async] [--local] [--[no-]paused] [--pipeline=PIPELINE] [--rollback]
        [--substitutions=[KEY=VALUE,...]]
        [--substitutions-file=SUBSTITUTIONS_FILE] [--validate]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta orchestration-pipelines deploy \
    --environment=ENVIRONMENT \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta orchestration-pipelines deploy` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | The target environment for the deployment. |
| `gcloud beta orchestration-pipelines deploy` | `--async` | OPTIONAL FLAGS | If set, deploys asynchronously without waiting for the information about all the pipelines in the bundle to become available. |
| `gcloud beta orchestration-pipelines deploy` | `--local` | OPTIONAL FLAGS | If set, performs a local deployment without requiring Git. |
| `gcloud beta orchestration-pipelines deploy` | `--[no-]paused` | OPTIONAL FLAGS | Adds the deployed pipelines to the paused\_pipelines list. |
| `gcloud beta orchestration-pipelines deploy` | `--pipeline=PIPELINE` | OPTIONAL FLAGS | Deploy a specific pipeline by ID, name, or source file. |
| `gcloud beta orchestration-pipelines deploy` | `--rollback` | OPTIONAL FLAGS | If set, performs a rollback to a specified version. |
| `gcloud beta orchestration-pipelines deploy` | `--substitutions=[KEY=VALUE,...]` | OPTIONAL FLAGS | Variables to substitute in the pipeline configuration. |
| `gcloud beta orchestration-pipelines deploy` | `--substitutions-file=SUBSTITUTIONS_FILE` | OPTIONAL FLAGS | Path to a YAML file containing variable substitutions for the pipeline configuration. |
| `gcloud beta orchestration-pipelines deploy` | `--validate` | OPTIONAL FLAGS | If set, performs full validation for resources and pipelines. |
| `gcloud beta orchestration-pipelines deploy` | `--version=VERSION` | OPTIONAL FLAGS | The git SHA version to rollback to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta orchestration-pipelines deploy` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta orchestration-pipelines deploy`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/deploy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
