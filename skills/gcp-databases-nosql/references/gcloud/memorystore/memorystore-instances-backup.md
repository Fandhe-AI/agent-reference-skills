---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/backup
---

# gcloud memorystore instances backup

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memorystore instances backup

Adapted (not in the official docs): in this help text, the `gcloud memorystore instances backup` example adds the arguments that the SYNOPSIS requires (`INSTANCE --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore instances backup - backup instances

SYNOPSIS
    gcloud memorystore instances backup (INSTANCE : --location=LOCATION)
        [--async] [--backup-id=BACKUP_ID] [--ttl=TTL] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    backup instances

EXAMPLES
    To backup all instances, run:

        $ gcloud memorystore instances backup INSTANCE --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Instance resource name using the form:
     projects/{project_id}/locations/{location_id}/instances/{instance_id}
     where location_id refers to a Google Cloud region. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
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

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --backup-id=BACKUP_ID
        The id of the backup to be created. If not specified, the default value
        ([YYYYMMDDHHMMSS][Shortened Instance UID] is used.

     --ttl=TTL
        TTL for the backup to expire. Value range is 1 day to 100 years. If not
        specified, the default value is 100 years.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore instances backup

        $ gcloud beta memorystore instances backup
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore instances backup INSTANCE_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud beta memorystore instances backup

```text
NAME
    gcloud beta memorystore instances backup - backup instances

SYNOPSIS
    gcloud beta memorystore instances backup (INSTANCE : --location=LOCATION)
        [--async] [--backup-id=BACKUP_ID] [--ttl=TTL] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore instances backup

```text
NAME
    gcloud alpha memorystore instances backup - backup instances

SYNOPSIS
    gcloud alpha memorystore instances backup (INSTANCE : --location=LOCATION)
        [--async] [--backup-id=BACKUP_ID] [--ttl=TTL] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memorystore instances backup` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud memorystore instances backup` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud memorystore instances backup` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud memorystore instances backup` | `--backup-id=BACKUP_ID` | FLAGS | The id of the backup to be created. |
| `gcloud memorystore instances backup` | `--ttl=TTL` | FLAGS | TTL for the backup to expire. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `backup` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the example of `gcloud memorystore instances backup` (added: `INSTANCE --location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples give only the command, without the instance and `--location` that the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); the runnable form adds sample values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/backup (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
