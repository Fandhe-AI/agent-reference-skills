---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/project-info
---

# gcloud dns project-info

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dns project-info describe

```text
NAME
    gcloud dns project-info describe - view Cloud DNS related information for a
        project

SYNOPSIS
    gcloud dns project-info describe PROJECT_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command displays Cloud DNS related information for your project
    including quotas for various resources and operations.

EXAMPLES
    To display Cloud DNS related information for your project, run:

        $ gcloud dns project-info describe my_project_id

POSITIONAL ARGUMENTS
     PROJECT_ID
        The identifier for the project you want DNS related info for.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns project-info describe

        $ gcloud beta dns project-info describe
```

### gcloud beta dns project-info describe

```text
NAME
    gcloud beta dns project-info describe - view Cloud DNS related information
        for a project

SYNOPSIS
    gcloud beta dns project-info describe PROJECT_ID [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns project-info describe

```text
NAME
    gcloud alpha dns project-info describe - view Cloud DNS related information
        for a project

SYNOPSIS
    gcloud alpha dns project-info describe PROJECT_ID [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dns project-info describe` | `PROJECT_ID` | POSITIONAL ARGUMENTS | The identifier for the project you want DNS related info for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/project-info (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
