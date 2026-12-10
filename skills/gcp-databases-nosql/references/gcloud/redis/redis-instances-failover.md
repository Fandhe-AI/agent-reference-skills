---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/instances/failover
---

# gcloud redis instances failover

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis instances failover

Adapted (not in the official docs): in this help text, the `failover` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis instances failover - failover a standard tier Cloud
        Memorystore for Redis instance from the master node to its replica

SYNOPSIS
    gcloud redis instances failover (INSTANCE : --region=REGION) [--async]
        [--data-protection-mode=DATA_PROTECTION_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Failover a standard tier Cloud Memorystore for Redis instance from the
    master node to its replica.

EXAMPLES
    To failover an instance with the name 'INSTANCE_ID' in region
    'us-central-1', run:

        $ gcloud redis instances failover INSTANCE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

    To failover an instance with the name 'INSTANCE_ID' in region
    'us-central-1' without attempting to limit data loss, run:

        $ gcloud redis instances failover INSTANCE_ID \
            --region=us-central1 --data-protection-mode=force-data-loss \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Arguments and flags that specify the standard tier
     Cloud Memorystore for Redis instance you want to failover. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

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

       --region=REGION
          The name of the Redis region of the instance. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --data-protection-mode=DATA_PROTECTION_MODE
        Data protection mode to use for the failover. If not specified,
        defaults to 'limited-data-loss'. DATA_PROTECTION_MODE must be one of:

         force-data-loss
            Failover without data loss protection. Can cause significant data
            loss.
         limited-data-loss
            Failover with data loss protection that ensures loss is within
            system thresholds.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis instances failover

        $ gcloud beta redis instances failover
```

### gcloud beta redis instances failover

```text
NAME
    gcloud beta redis instances failover - failover a standard tier Cloud
        Memorystore for Redis instance from the master node to its replica

SYNOPSIS
    gcloud beta redis instances failover (INSTANCE : --region=REGION) [--async]
        [--data-protection-mode=DATA_PROTECTION_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis instances failover

```text
NAME
    gcloud alpha redis instances failover - failover a standard tier Cloud
        Memorystore for Redis instance from the master node to its replica

SYNOPSIS
    gcloud alpha redis instances failover (INSTANCE : --region=REGION)
        [--async] [--data-protection-mode=DATA_PROTECTION_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis instances failover` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud redis instances failover` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the instance. |
| `gcloud redis instances failover` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis instances failover` | `--data-protection-mode=DATA_PROTECTION_MODE` | FLAGS | Data protection mode to use for the failover. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `failover` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/instances/failover (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
