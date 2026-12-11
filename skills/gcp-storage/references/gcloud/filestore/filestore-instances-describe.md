---
source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/describe
---

# gcloud filestore instances describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud filestore instances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--zone=ZONE`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore instances describe - show metadata for a Filestore
        instance

SYNOPSIS
    gcloud filestore instances describe (INSTANCE : --zone=ZONE)
        [--location=LOCATION] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for a Filestore instance.

EXAMPLES
    The following command shows the metadata for the Filestore instance named
    NAME in us-central1-c.

        $ gcloud filestore instances describe NAME --location=us-central1-c \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Instance resource - The instance to describe. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The zone of the instance.

          To set the zone attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + provide the argument region on the command line;
          + provide the argument location on the command line;
          + set the property filestore/zone;
          + set the property filestore/region;
          + set the property filestore/location.

FLAGS
     --location=LOCATION
        Location of the Cloud Filestore instance/operation.

     --region=REGION
        Region of the Cloud Filestore instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha filestore instances describe

        $ gcloud beta filestore instances describe
```

### gcloud beta filestore instances describe

```text
NAME
    gcloud beta filestore instances describe - show metadata for a Filestore
        instance

SYNOPSIS
    gcloud beta filestore instances describe (INSTANCE : --zone=ZONE)
        [--location=LOCATION] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore instances describe

```text
NAME
    gcloud alpha filestore instances describe - show metadata for a Filestore
        instance

SYNOPSIS
    gcloud alpha filestore instances describe (INSTANCE : --zone=ZONE)
        [--location=LOCATION] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud filestore instances describe` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud filestore instances describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The zone of the instance. |
| `gcloud filestore instances describe` | `--location=LOCATION` | FLAGS | Location of the Cloud Filestore instance/operation. |
| `gcloud filestore instances describe` | `--region=REGION` | FLAGS | Region of the Cloud Filestore instance. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--zone` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
