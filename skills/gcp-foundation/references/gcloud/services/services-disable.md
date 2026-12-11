---
source: https://docs.cloud.google.com/sdk/gcloud/reference/services/disable
---

# gcloud services disable

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud services disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud services disable - disable a service for consumption for a project

SYNOPSIS
    gcloud services disable SERVICE [SERVICE ...] [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command disables one or more previously-enabled services for
    consumption.

    To see a list of the enabled services for a project, run:

        $ gcloud services list

    More information on listing services can be found at:
    https://cloud.google.com/service-usage/docs/list-services and on disabling
    a service at: https://cloud.google.com/service-usage/docs/enable-disable

EXAMPLES
    To disable a service called SERVICE_ID for the active project,
    run:

        $ gcloud services disable SERVICE_ID \
            --project=PROJECT_ID

    To run the same command asynchronously (non-blocking), run:

        $ gcloud services disable SERVICE_ID --async \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE [SERVICE ...]
        The name of the service(s) to disable.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --force
        If specified, the disable call will proceed even if there are enabled
        services which depend on the service to be disabled or disable the
        service used in last 30 days or was enabled in recent 3 days. Forcing
        the call means that the services which depend on the service to be
        disabled will also be disabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha services disable

        $ gcloud beta services disable
```

### gcloud beta services disable

```text
NAME
    gcloud beta services disable - disable a service for consumption for a
        project, folder or organization

SYNOPSIS
    gcloud beta services disable SERVICE [SERVICE ...] [--async]
        [--bypass-api-usage-check] [--force] [--validate-only]
        [--bypass-dependency-service-check | --disable-dependency-services]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services disable

```text
NAME
    gcloud alpha services disable - disable a service for consumption for a
        project, folder or organization

SYNOPSIS
    gcloud alpha services disable SERVICE [SERVICE ...] [--async]
        [--bypass-api-usage-check] [--force] [--validate-only]
        [--bypass-dependency-service-check | --disable-dependency-services]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud services disable` | `SERVICE [SERVICE ...]` | POSITIONAL ARGUMENTS | The name of the service(s) to disable. |
| `gcloud services disable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud services disable` | `--force` | FLAGS | If specified, the disable call will proceed even if there are enabled services which depend on the service to be disabled or disable the service used in last 30 days or was enabled in recent 3 days. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/services/disable (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
