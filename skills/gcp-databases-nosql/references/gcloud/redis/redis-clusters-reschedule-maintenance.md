---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/reschedule-maintenance
---

# gcloud redis clusters reschedule-maintenance

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis clusters reschedule-maintenance

Adapted (not in the official docs): in this help text, the `reschedule-maintenance` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters reschedule-maintenance - reschedule maintenance
        window for a Memorystore for Redis Cluster instance

SYNOPSIS
    gcloud redis clusters reschedule-maintenance (CLUSTER : --region=REGION)
        --reschedule-type=RESCHEDULE_TYPE [--async]
        [--schedule-time=SCHEDULE_TIME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reschedule maintenance window for a Memorystore for Redis Cluster instance.

EXAMPLES
    To reschedule maintenance window for an instance with the name
    'CLUSTER_ID' in region 'us-central-1' with immediate, run:

        $ gcloud redis clusters reschedule-maintenance CLUSTER_ID \
            --region=us-central1 --reschedule-type=IMMEDIATE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Cluster resource - Arguments and flags that specify the Cloud Memorystore
     for Redis cluster instance you want to reschedule maintenance window. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Redis region of the cluster. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

REQUIRED FLAGS
     --reschedule-type=RESCHEDULE_TYPE
        Reschedule type to use for the reschedule maintenance window.
        RESCHEDULE_TYPE must be one of:

         immediate
            Reschedule the maintenance to perform now.
         specific-time
            Reschedule the maintenance to a specific time.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --schedule-time=SCHEDULE_TIME
        Time in RFC3339 format, for example: 2012-11-15T16:19:00.094Z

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

        $ gcloud alpha redis clusters reschedule-maintenance

        $ gcloud beta redis clusters reschedule-maintenance
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud redis clusters reschedule-maintenance CLUSTER_ID \
    --region=us-central1 \
    --reschedule-type=immediate \
    --project=PROJECT_ID
```

### gcloud beta redis clusters reschedule-maintenance

```text
NAME
    gcloud beta redis clusters reschedule-maintenance - reschedule maintenance
        window for a Memorystore for Redis Cluster instance

SYNOPSIS
    gcloud beta redis clusters reschedule-maintenance
        (CLUSTER : --region=REGION) --reschedule-type=RESCHEDULE_TYPE [--async]
        [--schedule-time=SCHEDULE_TIME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters reschedule-maintenance

```text
NAME
    gcloud alpha redis clusters reschedule-maintenance - reschedule maintenance
        window for a Memorystore for Redis Cluster instance

SYNOPSIS
    gcloud alpha redis clusters reschedule-maintenance
        (CLUSTER : --region=REGION) --reschedule-type=RESCHEDULE_TYPE [--async]
        [--schedule-time=SCHEDULE_TIME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis clusters reschedule-maintenance` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud redis clusters reschedule-maintenance` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the cluster. |
| `gcloud redis clusters reschedule-maintenance` | `--reschedule-type=RESCHEDULE_TYPE` | REQUIRED FLAGS | Reschedule type to use for the reschedule maintenance window. |
| `gcloud redis clusters reschedule-maintenance` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters reschedule-maintenance` | `--schedule-time=SCHEDULE_TIME` | OPTIONAL FLAGS | Time in RFC3339 format, for example: 2012-11-15T16:19:00.094Z |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reschedule-maintenance` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes `--reschedule-type=IMMEDIATE`, while REQUIRED FLAGS lists the values as `immediate` and `specific-time`; gcloud 593.0.0 also accepts the upper-case form, but the runnable form uses the documented value `immediate`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/reschedule-maintenance (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
