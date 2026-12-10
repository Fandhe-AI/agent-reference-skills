---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/datascans/describe
---

# gcloud dataplex datascans describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex datascans describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex datascans describe - describe a Dataplex datascan resource

SYNOPSIS
    gcloud dataplex datascans describe (DATASCAN : --location=LOCATION)
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays all details of a Dataplex Datascan resource given a valid Datascan
    ID.

EXAMPLES
    To describe a Dataplex Datascan test-datascan in project PROJECT_ID
    location us-central1 , run:

        $ gcloud dataplex datascans describe test-datascan \
          --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Datascan resource - Arguments and flags that define the Dataplex Datascan
     you want to retrieve. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument datascan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASCAN
          ID of the datascan or fully qualified identifier for the datascan.

          To set the datascan attribute:
          + provide the argument datascan on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument datascan on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --view=VIEW
        Displays spec data based on the argument value. The default view is
        'basic'. VIEW must be one of:

         basic
            Does not include spec data in response.

         full
            Includes spec data in response.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex datascans describe
```

### gcloud alpha dataplex datascans describe

```text
NAME
    gcloud alpha dataplex datascans describe - describe a Dataplex datascan
        resource

SYNOPSIS
    gcloud alpha dataplex datascans describe (DATASCAN : --location=LOCATION)
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex datascans describe` | `DATASCAN` | POSITIONAL ARGUMENTS | ID of the datascan or fully qualified identifier for the datascan. |
| `gcloud dataplex datascans describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex datascans describe` | `--view=VIEW` | FLAGS | Displays spec data based on the argument value. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/datascans/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
