---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/remove-instances
---

# gcloud compute target-pools remove-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-pools remove-instances

```text
NAME
    gcloud compute target-pools remove-instances - remove instances from a
        target pool

SYNOPSIS
    gcloud compute target-pools remove-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--instances-zone=INSTANCES_ZONE]
        [--region=REGION] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-pools remove-instances is used to remove one or more
    instances from a target pool. For more information on health checks and
    load balancing, see
    https://cloud.google.com/compute/docs/load-balancing-and-autoscaling/

POSITIONAL ARGUMENTS
     NAME
        The name of the target pool from which to remove the instances.

REQUIRED FLAGS
     --instances=INSTANCE,[INSTANCE,...]
        Specifies a list of instances to remove from the target pool.

OPTIONAL FLAGS
     --instances-zone=INSTANCES_ZONE
        Zone of the instances to remove from the target pool. If not specified
        and the compute/zone property isn't set, you might be prompted to
        select a zone (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

     --region=REGION
        Region of the target pool to operate on. If not specified, it will be
        set to the region of the instances. Overrides the default
        compute/region property value for this command invocation.

     --zone=ZONE
        Zone of the instances to remove from the target pool. DEPRECATED, use
        --instances-zone. If not specified, you will be prompted to select a
        zone. Overrides the default compute/zone property value for this
        command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-pools remove-instances

        $ gcloud beta compute target-pools remove-instances
```

### gcloud beta compute target-pools remove-instances

```text
NAME
    gcloud beta compute target-pools remove-instances - remove instances from a
        target pool

SYNOPSIS
    gcloud beta compute target-pools remove-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--instances-zone=INSTANCES_ZONE]
        [--region=REGION] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-pools remove-instances

```text
NAME
    gcloud alpha compute target-pools remove-instances - remove instances from
        a target pool

SYNOPSIS
    gcloud alpha compute target-pools remove-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--instances-zone=INSTANCES_ZONE]
        [--region=REGION] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-pools remove-instances` | `NAME` | POSITIONAL ARGUMENTS | The name of the target pool from which to remove the instances. |
| `gcloud compute target-pools remove-instances` | `--instances=INSTANCE,[INSTANCE,...]` | REQUIRED FLAGS | Specifies a list of instances to remove from the target pool. |
| `gcloud compute target-pools remove-instances` | `--instances-zone=INSTANCES_ZONE` | OPTIONAL FLAGS | Zone of the instances to remove from the target pool. |
| `gcloud compute target-pools remove-instances` | `--region=REGION` | OPTIONAL FLAGS | Region of the target pool to operate on. |
| `gcloud compute target-pools remove-instances` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instances to remove from the target pool. (Deprecated in the help: "DEPRECATED, use --instances-zone."; see the Deprecated line in Notes.) |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute target-pools remove-instances --zone`: "DEPRECATED, use --instances-zone.".
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/remove-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
