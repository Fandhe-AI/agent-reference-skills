---
source: https://docs.cloud.google.com/sdk/gcloud/reference/infra-manager/automigrationconfig
---

# gcloud infra-manager automigrationconfig

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud infra-manager automigrationconfig describe

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "us-central1:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager automigrationconfig describe - describe an
        AutoMigrationConfig

SYNOPSIS
    gcloud infra-manager automigrationconfig describe [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an AutoMigrationConfig.

EXAMPLES
    To describe an AutoMigrationConfig for location us-central1:

        $ gcloud infra-manager automigrationconfig describe \
           --location=us-central1

FLAGS
     Location resource - The location to read the AutoMigrationConfig from.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property infra-manager/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property infra-manager/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

### gcloud infra-manager automigrationconfig disable-auto-migration

Adapted (not in the official docs): in this help text, the `disable-auto-migration` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "us-central1:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager automigrationconfig disable-auto-migration - disable
        AutoMigrationConfig

SYNOPSIS
    gcloud infra-manager automigrationconfig disable-auto-migration [--async]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disable AutoMigrationConfig.

EXAMPLES
    To disable AutoMigrationConfig for location us-central1:

        $ gcloud infra-manager automigrationconfig disable-auto-migration \
           --location=us-central1 \
           --project=PROJECT_ID

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Location resource - The location to disable AutoMigrationConfig for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property infra-manager/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property infra-manager/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

### gcloud infra-manager automigrationconfig enable-auto-migration

Adapted (not in the official docs): in this help text, the `enable-auto-migration` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "us-central1:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager automigrationconfig enable-auto-migration - enable
        AutoMigrationConfig

SYNOPSIS
    gcloud infra-manager automigrationconfig enable-auto-migration [--async]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable AutoMigrationConfig.

EXAMPLES
    To enable AutoMigrationConfig for location us-central1:

        $ gcloud infra-manager automigrationconfig enable-auto-migration \
           --location=us-central1 \
           --project=PROJECT_ID

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Location resource - The location to enable AutoMigrationConfig for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property infra-manager/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property infra-manager/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud infra-manager automigrationconfig describe` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud infra-manager automigrationconfig disable-auto-migration` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud infra-manager automigrationconfig disable-auto-migration` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud infra-manager automigrationconfig enable-auto-migration` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud infra-manager automigrationconfig enable-auto-migration` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable-auto-migration` / `enable-auto-migration` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the help puts the `gcloud infra-manager automigrationconfig describe` example on the same line as the sentence before it ("... us-central1:        $ gcloud infra-manager automigrationconfig describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud infra-manager automigrationconfig disable-auto-migration` example on the same line as the sentence before it ("... us-central1:        $ gcloud infra-manager automigrationconfig disable-auto-migration ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud infra-manager automigrationconfig enable-auto-migration` example on the same line as the sentence before it ("... us-central1:        $ gcloud infra-manager automigrationconfig enable-auto-migration ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/infra-manager/automigrationconfig (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
