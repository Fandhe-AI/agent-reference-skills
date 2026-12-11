---
source: https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/enable-resource-monitoring
---

# gcloud assured workloads enable-resource-monitoring

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud assured workloads enable-resource-monitoring

Adapted (not in the official docs): in this help text, the `enable-resource-monitoring` example names the existing resources with placeholders (`ORGANIZATION_ID`, `WORKLOAD_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud assured workloads enable-resource-monitoring - enables Resource
        Monitoring for an Assured Workloads environment

SYNOPSIS
    gcloud assured workloads enable-resource-monitoring
        (WORKLOAD : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable resource violation monitoring for a workload.

EXAMPLES
    To enable resource violation monitoring for a workload in the us-central1
    region, belonging to an organization with ID 123, with workload ID 456,
    run:

        $ gcloud assured workloads enable-resource-monitoring \
            organizations/ORGANIZATION_ID/locations/us-central1/workloads/WORKLOAD_ID

POSITIONAL ARGUMENTS
     Workload resource - The Assured Workloads environment resource to
     enable-resource-monitoring. The arguments in this group can be used to
     specify the attributes of this resource.

     This must be specified.

       WORKLOAD
          ID of the workload or fully qualified identifier for the workload.

          To set the workload attribute:
          + provide the argument workload on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workload.

          To set the location attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The parent organization for the workload.

          To set the organization attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --organization on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha assured workloads enable-resource-monitoring

        $ gcloud beta assured workloads enable-resource-monitoring
```

### gcloud beta assured workloads enable-resource-monitoring

```text
NAME
    gcloud beta assured workloads enable-resource-monitoring - enables Resource
        Monitoring for an Assured Workloads environment

SYNOPSIS
    gcloud beta assured workloads enable-resource-monitoring
        (WORKLOAD : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha assured workloads enable-resource-monitoring

```text
NAME
    gcloud alpha assured workloads enable-resource-monitoring - enables
        Resource Monitoring for an Assured Workloads environment

SYNOPSIS
    gcloud alpha assured workloads enable-resource-monitoring
        (WORKLOAD : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud assured workloads enable-resource-monitoring` | `WORKLOAD` | POSITIONAL ARGUMENTS | ID of the workload or fully qualified identifier for the workload. |
| `gcloud assured workloads enable-resource-monitoring` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workload. |
| `gcloud assured workloads enable-resource-monitoring` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The parent organization for the workload. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `enable-resource-monitoring` examples in `gcloud help` name existing resources with fixed IDs. Assured Workloads commands take their target from the full resource name or from `--organization`, `--location` and the workload ID, not from `--project`, so the examples here do not add `--project`. Replace the placeholders in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same organization, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/enable-resource-monitoring (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
