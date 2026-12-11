---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/create
---

# gcloud compute target-pools create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-pools create

```text
NAME
    gcloud compute target-pools create - define a load-balanced pool of virtual
        machine instances

SYNOPSIS
    gcloud compute target-pools create NAME [--backup-pool=BACKUP_POOL]
        [--description=DESCRIPTION] [--failover-ratio=FAILOVER_RATIO]
        [--health-check=HEALTH_CHECK] [--http-health-check=HTTP_HEALTH_CHECK]
        [--region=REGION] [--session-affinity=SESSION_AFFINITY; default="NONE"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-pools create is used to create a target pool. A
    target pool resource defines a group of instances that can receive incoming
    traffic from forwarding rules. When a forwarding rule directs traffic to a
    target pool, Compute Engine picks an instance from the target pool based on
    a hash of the source and destination IP addresses and ports. For more
    information on load balancing, see
    https://cloud.google.com/compute/docs/load-balancing-and-autoscaling/

    To add instances to a target pool, use 'gcloud compute target-pools
    add-instances'.

POSITIONAL ARGUMENTS
     NAME
        The name of the target pool.

FLAGS
     --backup-pool=BACKUP_POOL
        Together with --failover-ratio, this flag defines the fallback behavior
        of the target pool (primary pool) to be created by this command. If the
        ratio of the healthy instances in the primary pool is at or below the
        specified --failover-ratio value, then traffic arriving at the
        load-balanced IP address will be directed to the backup pool. If this
        flag is provided, then --failover-ratio is required.

     --description=DESCRIPTION
        An optional description of this target pool.

     --failover-ratio=FAILOVER_RATIO
        Together with --backup-pool, defines the fallback behavior of the
        target pool (primary pool) to be created by this command. If the ratio
        of the healthy instances in the primary pool is at or below this
        number, traffic arriving at the load-balanced IP address will be
        directed to the backup pool. For example, if 0.4 is chosen as the
        failover ratio, then traffic will fail over to the backup pool if more
        than 40% of the instances become unhealthy. If not set, the traffic
        will be directed the instances in this pool in the force mode, where
        traffic will be spread to the healthy instances with the best effort,
        or to all instances when no instance is healthy. If this flag is
        provided, then --backup-pool is required.

     --health-check=HEALTH_CHECK
        DEPRECATED, use --http-health-check. Specifies an HTTP health check
        resource to use to determine the health of instances in this pool. If
        no health check is specified, traffic will be sent to all instances in
        this target pool as if the instances were healthy, but the health
        status of this pool will appear as unhealthy as a warning that this
        target pool does not have a health check.

     --http-health-check=HTTP_HEALTH_CHECK
        Specifies an HTTP health check resource to use to determine the health
        of instances in this pool. If no health check is specified, traffic
        will be sent to all instances in this target pool as if the instances
        were healthy, but the health status of this pool will appear as
        unhealthy as a warning that this target pool does not have a health
        check.

     --region=REGION
        Region of the target pool to create. If not specified, you might be
        prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --session-affinity=SESSION_AFFINITY; default="NONE"
        The type of session affinity to use. Supports both TCP and UDP.
        SESSION_AFFINITY must be one of:

         CLIENT_IP
            Route requests to instances based on the hash of the client's IP
            address.
         CLIENT_IP_PROTO
            Connections from the same client IP with the same IP protocol will
            go to the same VM in the pool while that VM remains healthy.
         NONE
            Session affinity is disabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-pools create

        $ gcloud beta compute target-pools create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-pools create NAME_ID
```

### gcloud beta compute target-pools create

```text
NAME
    gcloud beta compute target-pools create - define a load-balanced pool of
        virtual machine instances

SYNOPSIS
    gcloud beta compute target-pools create NAME [--backup-pool=BACKUP_POOL]
        [--description=DESCRIPTION] [--failover-ratio=FAILOVER_RATIO]
        [--health-check=HEALTH_CHECK] [--http-health-check=HTTP_HEALTH_CHECK]
        [--region=REGION] [--session-affinity=SESSION_AFFINITY; default="NONE"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-pools create

```text
NAME
    gcloud alpha compute target-pools create - define a load-balanced pool of
        virtual machine instances

SYNOPSIS
    gcloud alpha compute target-pools create NAME [--backup-pool=BACKUP_POOL]
        [--description=DESCRIPTION] [--failover-ratio=FAILOVER_RATIO]
        [--health-check=HEALTH_CHECK] [--http-health-check=HTTP_HEALTH_CHECK]
        [--region=REGION] [--session-affinity=SESSION_AFFINITY; default="NONE"]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-pools create` | `NAME` | POSITIONAL ARGUMENTS | The name of the target pool. |
| `gcloud compute target-pools create` | `--backup-pool=BACKUP_POOL` | FLAGS | Together with --failover-ratio, this flag defines the fallback behavior of the target pool (primary pool) to be created by this command. |
| `gcloud compute target-pools create` | `--description=DESCRIPTION` | FLAGS | An optional description of this target pool. |
| `gcloud compute target-pools create` | `--failover-ratio=FAILOVER_RATIO` | FLAGS | Together with --backup-pool, defines the fallback behavior of the target pool (primary pool) to be created by this command. |
| `gcloud compute target-pools create` | `--health-check=HEALTH_CHECK` | FLAGS | DEPRECATED, use --http-health-check. |
| `gcloud compute target-pools create` | `--http-health-check=HTTP_HEALTH_CHECK` | FLAGS | Specifies an HTTP health check resource to use to determine the health of instances in this pool. |
| `gcloud compute target-pools create` | `--region=REGION` | FLAGS | Region of the target pool to create. |
| `gcloud compute target-pools create` | `--session-affinity=SESSION_AFFINITY` | FLAGS | The type of session affinity to use. Default: "NONE". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute target-pools create` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute target-pools create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute target-pools create --health-check`: "DEPRECATED, use --http-health-check.".
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
