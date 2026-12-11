---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/get-latest-recovery-time
---

# gcloud sql instances get-latest-recovery-time

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances get-latest-recovery-time

```text
NAME
    gcloud sql instances get-latest-recovery-time - displays the latest
        recovery time to which a Cloud SQL instance can be restored to

SYNOPSIS
    gcloud sql instances get-latest-recovery-time INSTANCE
        [--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud sql instances get-latest-recovery-time retrieves the latest recovery
    time for a Cloud SQL instance. This is the latest time that can be used to
    perform point in time recovery for the Cloud SQL instance.

EXAMPLES
    To retrieve the latest recovery time for an instance:

        $ gcloud sql instances get-latest-recovery-time instance-foo

    To retrieve the latest recovery time for an instance that has been deleted:

        $ gcloud sql instances get-latest-recovery-time instance-foo \
            --source-instance-deletion-time '2012-11-15T16:19:00.094Z'

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

FLAGS
     --source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME
        The deletion time of the source instance. This is used to identify the
        instance if it has been deleted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql instances get-latest-recovery-time

        $ gcloud beta sql instances get-latest-recovery-time
```

### gcloud beta sql instances get-latest-recovery-time

```text
NAME
    gcloud beta sql instances get-latest-recovery-time - displays the latest
        recovery time to which a Cloud SQL instance can be restored to

SYNOPSIS
    gcloud beta sql instances get-latest-recovery-time INSTANCE
        [--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql instances get-latest-recovery-time

```text
NAME
    gcloud alpha sql instances get-latest-recovery-time - displays the latest
        recovery time to which a Cloud SQL instance can be restored to

SYNOPSIS
    gcloud alpha sql instances get-latest-recovery-time INSTANCE
        [--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances get-latest-recovery-time` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql instances get-latest-recovery-time` | `--source-instance-deletion-time=SOURCE_INSTANCE_DELETION_TIME` | FLAGS | The deletion time of the source instance. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/get-latest-recovery-time (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
