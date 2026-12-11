---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/project-views
---

# gcloud compute project-views

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute project-views describe

```text
NAME
    gcloud compute project-views describe - describe the Compute Engine
        project-view resource

SYNOPSIS
    gcloud compute project-views describe --region=REGION [--project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute project-views describe displays all data associated with the
    Compute Engine project-view resource.

EXAMPLES
    To describe the project-view resource for region us-central1:

        $ gcloud compute project-views describe --region=us-central1

REQUIRED FLAGS
     --region=REGION
        Region of the project view.

OPTIONAL FLAGS
     --project=PROJECT
        Project ID for this request.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute project-views describe

        $ gcloud beta compute project-views describe
```

### gcloud beta compute project-views describe

```text
NAME
    gcloud beta compute project-views describe - describe the Compute Engine
        project-view resource

SYNOPSIS
    gcloud beta compute project-views describe --region=REGION
        [--project=PROJECT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-views describe

```text
NAME
    gcloud alpha compute project-views describe - describe the Compute Engine
        project-view resource

SYNOPSIS
    gcloud alpha compute project-views describe --region=REGION
        [--project=PROJECT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute project-views describe` | `--region=REGION` | REQUIRED FLAGS | Region of the project view. |
| `gcloud compute project-views describe` | `--project=PROJECT` | OPTIONAL FLAGS | Project ID for this request. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/project-views (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
