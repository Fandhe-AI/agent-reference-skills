---
source: https://docs.cloud.google.com/sdk/gcloud/reference/quotas/adjuster
---

# gcloud quotas adjuster

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud quotas adjuster settings describe

```text
NAME
    gcloud quotas adjuster settings describe - gets details of the
        QuotaAdjusterSettings for a resource container

SYNOPSIS
    gcloud quotas adjuster settings describe
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command gets the QuotaAdjusterSettings for a resource container.

EXAMPLES
    To get the QuotaAdjusterSettings for 'projects/12321', run:

        $ gcloud quotas adjuster settings describe --project=12321

    To get the QuotaAdjusterSettings for 'folders/123', run:

        $ gcloud quotas adjuster settings describe --folder=123

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the container id.

       --organization=ORGANIZATION_ID
          Organization of the container id.

       --project=PROJECT_ID_OR_NUMBER
          Project of the container id.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta quotas adjuster settings describe
```

### gcloud quotas adjuster settings update

```text
NAME
    gcloud quotas adjuster settings update - update the QuotaAdjusterSettings
        of a resource container

SYNOPSIS
    gcloud quotas adjuster settings update --enablement=ENABLEMENT
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [--validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates the enablement state of a resource container.

EXAMPLES
    To update QuotaAdjusterSettings for projects/12321, run:

        $ gcloud quotas adjuster settings update --enablement=enabled \
            --project=12321

    To update QuotaAdjusterSettings for folders/123, run:

        $ gcloud quotas adjuster settings update --enablement=inherited \
            --folder=123

REQUIRED FLAGS
     --enablement=ENABLEMENT
        Enablement state of the QuotaAdjusterSettings. ENABLEMENT must be one
        of: enabled, disabled, inherited.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the container id.

       --organization=ORGANIZATION_ID
          Organization of the container id.

       --project=PROJECT_ID_OR_NUMBER
          Project of the container id.

OPTIONAL FLAGS
     --validate-only
        If specified, only validates the request, but does not actually update.
        Note that a request being valid does not mean that the request is
        guaranteed to be fulfilled. Default is false.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta quotas adjuster settings update
```

### gcloud beta quotas adjuster settings describe

```text
NAME
    gcloud beta quotas adjuster settings describe - gets details of the
        QuotaAdjusterSettings for a resource container

SYNOPSIS
    gcloud beta quotas adjuster settings describe
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta quotas adjuster settings update

```text
NAME
    gcloud beta quotas adjuster settings update - update the
        QuotaAdjusterSettings of a resource container

SYNOPSIS
    gcloud beta quotas adjuster settings update --enablement=ENABLEMENT
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud quotas adjuster settings describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the container id. |
| `gcloud quotas adjuster settings describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the container id. |
| `gcloud quotas adjuster settings describe` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project of the container id. |
| `gcloud quotas adjuster settings update` | `--enablement=ENABLEMENT` | REQUIRED FLAGS | Enablement state of the QuotaAdjusterSettings. |
| `gcloud quotas adjuster settings update` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the container id. |
| `gcloud quotas adjuster settings update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the container id. |
| `gcloud quotas adjuster settings update` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project of the container id. |
| `gcloud quotas adjuster settings update` | `--validate-only` | OPTIONAL FLAGS | If specified, only validates the request, but does not actually update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/quotas/adjuster (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
