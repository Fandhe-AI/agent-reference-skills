---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/service-config
---

# gcloud backup-dr service-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr service-config init

```text
NAME
    gcloud backup-dr service-config init - initialize a Backup and DR Service
        configuration

SYNOPSIS
    gcloud backup-dr service-config init --location=LOCATION
        --resource-type=RESOURCE_TYPE [--no-async]
        [--cloudsql-edition=CLOUDSQL_EDITION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Initialize a Backup and DR Service configuration.

EXAMPLES
    To initialize a new service configuration in location MY_LOCATION and
    project MY_PROJECT for resource type MY_RESOURCE_TYPE, run:

        $ gcloud backup-dr service-config init --project=MY_PROJECT \
            --location=MY_LOCATION --resource-type=MY_RESOURCE_TYPE

REQUIRED FLAGS
     Location resource - The location for which the service configuration
     should be created. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

     --resource-type=RESOURCE_TYPE
        The resource type to which the default service configuration will be
        applied. Examples include, "compute.<UNIVERSE_DOMAIN>.com/Instance"

OPTIONAL FLAGS
     --no-async
        Wait for the operation in progress to complete.

     --cloudsql-edition=CLOUDSQL_EDITION
        Cloud SQL Edition: (Required only for Cloud SQL instances, ignored
        otherwise). The edition of the Cloud SQL instance. Possible values:
        "ENTERPRISE" - Enterprise edition. "ENTERPRISE_PLUS" - Enterprise Plus
        edition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

BRIEF
    Initializes a Backup and DR Service configuration.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr service-config init

        $ gcloud beta backup-dr service-config init
```

### gcloud beta backup-dr service-config init

```text
NAME
    gcloud beta backup-dr service-config init - initialize a Backup and DR
        Service configuration

SYNOPSIS
    gcloud beta backup-dr service-config init --location=LOCATION
        --resource-type=RESOURCE_TYPE [--no-async]
        [--cloudsql-edition=CLOUDSQL_EDITION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr service-config init

```text
NAME
    gcloud alpha backup-dr service-config init - initialize a Backup and DR
        Service configuration

SYNOPSIS
    gcloud alpha backup-dr service-config init --location=LOCATION
        --resource-type=RESOURCE_TYPE [--no-async]
        [--cloudsql-edition=CLOUDSQL_EDITION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr service-config init` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud backup-dr service-config init` | `--resource-type=RESOURCE_TYPE` | REQUIRED FLAGS | The resource type to which the default service configuration will be applied. |
| `gcloud backup-dr service-config init` | `--no-async` | OPTIONAL FLAGS | Wait for the operation in progress to complete. |
| `gcloud backup-dr service-config init` | `--cloudsql-edition=CLOUDSQL_EDITION` | OPTIONAL FLAGS | Cloud SQL Edition: (Required only for Cloud SQL instances, ignored otherwise). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/service-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
