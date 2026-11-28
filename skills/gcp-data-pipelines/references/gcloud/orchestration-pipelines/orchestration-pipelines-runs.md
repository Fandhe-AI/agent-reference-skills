---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/runs
---

# gcloud orchestration-pipelines runs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta orchestration-pipelines runs describe

```text
NAME
    gcloud beta orchestration-pipelines runs describe - describe an
        orchestration pipeline run

SYNOPSIS
    gcloud beta orchestration-pipelines runs describe --bundle=BUNDLE
        --pipeline=PIPELINE --run-id=RUN_ID
        (--environment=ENVIRONMENT | --runner=RUNNER)
        [--substitutions=[KEY=VALUE,...]]
        [--substitutions-file=SUBSTITUTIONS_FILE] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--environment=ENVIRONMENT`).

```bash
gcloud beta orchestration-pipelines runs describe \
    --bundle=BUNDLE \
    --pipeline=PIPELINE \
    --run-id=RUN_ID \
    --environment=ENVIRONMENT \
    --project=PROJECT_ID
```

### gcloud beta orchestration-pipelines runs list

```text
NAME
    gcloud beta orchestration-pipelines runs list - list orchestration pipeline
        run history

SYNOPSIS
    gcloud beta orchestration-pipelines runs list --bundle=BUNDLE
        --pipeline=PIPELINE (--environment=ENVIRONMENT | --runner=RUNNER)
        [--substitutions=[KEY=VALUE,...]]
        [--substitutions-file=SUBSTITUTIONS_FILE] [--version=VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--environment=ENVIRONMENT`).

```bash
gcloud beta orchestration-pipelines runs list \
    --bundle=BUNDLE \
    --pipeline=PIPELINE \
    --environment=ENVIRONMENT \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta orchestration-pipelines runs describe` | `--bundle=BUNDLE` | REQUIRED FLAGS | The ID of the bundle the pipeline belongs to. |
| `gcloud beta orchestration-pipelines runs describe` | `--pipeline=PIPELINE` | REQUIRED FLAGS | The ID of the pipeline the run belongs to. |
| `gcloud beta orchestration-pipelines runs describe` | `--run-id=RUN_ID` | REQUIRED FLAGS | The ID of the pipeline run. |
| `gcloud beta orchestration-pipelines runs describe` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | The target environment of the pipeline, as defined in deployment.yaml. |
| `gcloud beta orchestration-pipelines runs describe` | `--runner=RUNNER` | REQUIRED FLAGS | The full resource name of the runner to describe a pipeline run from. |
| `gcloud beta orchestration-pipelines runs describe` | `--substitutions=[KEY=VALUE,...]` | OPTIONAL FLAGS | Variables to substitute in the pipeline configuration. |
| `gcloud beta orchestration-pipelines runs describe` | `--substitutions-file=SUBSTITUTIONS_FILE` | OPTIONAL FLAGS | Path to a YAML file containing variable substitutions for the pipeline configuration. |
| `gcloud beta orchestration-pipelines runs list` | `--bundle=BUNDLE` | REQUIRED FLAGS | The ID of the bundle the pipeline runs belong to. |
| `gcloud beta orchestration-pipelines runs list` | `--pipeline=PIPELINE` | REQUIRED FLAGS | The ID of the pipeline to list pipeline runs for. |
| `gcloud beta orchestration-pipelines runs list` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | The target environment of the pipeline, as defined in deployment.yaml. |
| `gcloud beta orchestration-pipelines runs list` | `--runner=RUNNER` | REQUIRED FLAGS | The full resource name of the runner to list pipeline runs from. |
| `gcloud beta orchestration-pipelines runs list` | `--substitutions=[KEY=VALUE,...]` | OPTIONAL FLAGS | Variables to substitute in the pipeline configuration. |
| `gcloud beta orchestration-pipelines runs list` | `--substitutions-file=SUBSTITUTIONS_FILE` | OPTIONAL FLAGS | Path to a YAML file containing variable substitutions for the pipeline configuration. |
| `gcloud beta orchestration-pipelines runs list` | `--version=VERSION` | OPTIONAL FLAGS | The version of the bundle to list pipeline runs for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta orchestration-pipelines runs describe` / `gcloud beta orchestration-pipelines runs list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/runs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
