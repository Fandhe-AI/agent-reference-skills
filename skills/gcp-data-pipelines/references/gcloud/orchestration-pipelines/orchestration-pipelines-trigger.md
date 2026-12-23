---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/trigger
---

# gcloud orchestration-pipelines trigger

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta orchestration-pipelines trigger

Adapted (not in the official docs): in this help text, the `trigger` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta orchestration-pipelines trigger - trigger an orchestration
        pipeline

SYNOPSIS
    gcloud beta orchestration-pipelines trigger --bundle=BUNDLE
        --pipeline=PIPELINE (--environment=ENVIRONMENT | --runner=RUNNER)
        [--async] [--params=[KEY=VALUE,...]] [--substitutions=[KEY=VALUE,...]]
        [--substitutions-file=SUBSTITUTIONS_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To trigger a pipeline for the dev environment, run:

        $ gcloud beta orchestration-pipelines trigger --environment=dev \
            --bundle=my-bundle --pipeline=my-pipeline \
            --project=PROJECT_ID

    To trigger a pipeline with runtime parameters, run:

        $ gcloud beta orchestration-pipelines trigger --environment=dev \
            --bundle=my-bundle --pipeline=my-pipeline \
            --params=param1=val1,param2=val2 \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta orchestration-pipelines trigger` | `--bundle=BUNDLE` | REQUIRED FLAGS | The ID of the bundle the pipeline belongs to. |
| `gcloud beta orchestration-pipelines trigger` | `--pipeline=PIPELINE` | REQUIRED FLAGS | The ID of the pipeline to trigger. |
| `gcloud beta orchestration-pipelines trigger` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | The target environment of the pipeline, as defined in deployment.yaml. |
| `gcloud beta orchestration-pipelines trigger` | `--runner=RUNNER` | REQUIRED FLAGS | The full resource name of the runner to trigger a pipeline from. |
| `gcloud beta orchestration-pipelines trigger` | `--async` | OPTIONAL FLAGS | Whether to trigger the pipeline run asynchronously. |
| `gcloud beta orchestration-pipelines trigger` | `--params=[KEY=VALUE,...]` | OPTIONAL FLAGS | Dynamic runtime parameters to pass to the pipeline for the triggered run. |
| `gcloud beta orchestration-pipelines trigger` | `--substitutions=[KEY=VALUE,...]` | OPTIONAL FLAGS | Variables to substitute in the pipeline configuration. |
| `gcloud beta orchestration-pipelines trigger` | `--substitutions-file=SUBSTITUTIONS_FILE` | OPTIONAL FLAGS | Path to a YAML file containing variable substitutions for the pipeline configuration. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `trigger` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/trigger (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
