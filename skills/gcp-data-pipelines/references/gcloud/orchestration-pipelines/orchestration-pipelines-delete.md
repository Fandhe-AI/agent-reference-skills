---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/delete
---

# gcloud orchestration-pipelines delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta orchestration-pipelines delete

```text
NAME
    gcloud beta orchestration-pipelines delete - delete a pipelines bundle from
        a runner

SYNOPSIS
    gcloud beta orchestration-pipelines delete --bundle=BUNDLE
        (--environment=ENVIRONMENT | --runner=RUNNER)
        [--substitutions=[KEY=VALUE,...]]
        [--substitutions-file=SUBSTITUTIONS_FILE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta orchestration-pipelines delete` | `--bundle=BUNDLE` | REQUIRED FLAGS | The ID of the bundle to delete. |
| `gcloud beta orchestration-pipelines delete` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | The target environment of the pipeline, as defined in deployment.yaml. |
| `gcloud beta orchestration-pipelines delete` | `--runner=RUNNER` | REQUIRED FLAGS | The full resource name of the runner to delete a pipeline from. |
| `gcloud beta orchestration-pipelines delete` | `--substitutions=[KEY=VALUE,...]` | OPTIONAL FLAGS | Variables to substitute in the pipeline configuration. |
| `gcloud beta orchestration-pipelines delete` | `--substitutions-file=SUBSTITUTIONS_FILE` | OPTIONAL FLAGS | Path to a YAML file containing variable substitutions for the pipeline configuration. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- No example (not in the official docs): the help of `gcloud beta orchestration-pipelines delete` has no EXAMPLES in any release track on this page, and its SYNOPSIS has no required argument that names the resource to change (the resource is given with optional flags), so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/orchestration-pipelines/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
