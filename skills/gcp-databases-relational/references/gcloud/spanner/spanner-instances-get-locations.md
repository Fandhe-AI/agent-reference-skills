---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/instances/get-locations
---

# gcloud spanner instances get-locations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner instances get-locations

```text
NAME
    gcloud spanner instances get-locations - get the location of every replica
        in a Cloud Spanner instance

SYNOPSIS
    gcloud spanner instances get-locations INSTANCE [--verbose]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the location of every replica in a Cloud Spanner instance.

EXAMPLES
    To get the location of every replica in a Cloud Spanner instance in this
    project, run:

        $ gcloud spanner instances get-locations my-instance-id

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud Spanner instance ID.

FLAGS
     --verbose
        Indicates that both regions and types of replicas be returned.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner instances get-locations

        $ gcloud beta spanner instances get-locations
```

### gcloud beta spanner instances get-locations

```text
NAME
    gcloud beta spanner instances get-locations - get the location of every
        replica in a Cloud Spanner instance

SYNOPSIS
    gcloud beta spanner instances get-locations INSTANCE [--verbose]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner instances get-locations

```text
NAME
    gcloud alpha spanner instances get-locations - get the location of every
        replica in a Cloud Spanner instance

SYNOPSIS
    gcloud alpha spanner instances get-locations INSTANCE [--verbose]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner instances get-locations` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud Spanner instance ID. |
| `gcloud spanner instances get-locations` | `--verbose` | FLAGS | Indicates that both regions and types of replicas be returned. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/instances/get-locations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
