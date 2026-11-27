---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/update
---

# gcloud dataproc clusters update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc clusters update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`CLUSTER_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc clusters update - update labels and/or the number of worker
        nodes in a cluster

SYNOPSIS
    gcloud dataproc clusters update (CLUSTER : --region=REGION) [--async]
        [--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT]
        [--min-secondary-worker-fraction=MIN_SECONDARY_WORKER_FRACTION]
        [--num-secondary-workers=NUM_SECONDARY_WORKERS]
        [--num-workers=NUM_WORKERS]
        [--secondary-worker-flexible-config=[KEY=VALUE,...]]
        [--update-labels=[KEY=VALUE,...]]
        [--worker-flexible-config=[KEY=VALUE,...]]
        [--autoscaling-policy=AUTOSCALING_POLICY | --disable-autoscaling]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--delete-expiration-time=DELETE_EXPIRATION_TIME
          | --delete-max-age=DELETE_MAX_AGE | --no-delete-max-age]
        [--delete-max-idle=DELETE_MAX_IDLE | --no-delete-max-idle]
        [--identity-config-file=IDENTITY_CONFIG_FILE
          | --add-user-mappings=[KEY=VALUE,...]
          --remove-user-mappings=[KEY,...]]
        [--stop-expiration-time=STOP_EXPIRATION_TIME
          | --stop-max-age=STOP_MAX_AGE | --no-stop-max-age]
        [--stop-max-idle=STOP_MAX_IDLE | --no-stop-max-idle]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the number of worker nodes and/or the labels in a cluster.

EXAMPLES
    To resize a cluster, run:

        $ gcloud dataproc clusters update CLUSTER_ID --region=us-central1 \
            --num-workers=5 \
            --project=PROJECT_ID

    To change the number of secondary workers in a cluster, run:

        $ gcloud dataproc clusters update CLUSTER_ID --region=us-central1 \
            --num-secondary-workers=5 \
            --project=PROJECT_ID

    To add the label 'customer=acme' to a cluster, run:

        $ gcloud dataproc clusters update CLUSTER_ID --region=us-central1 \
            --update-labels=customer=acme \
            --project=PROJECT_ID

    To update the label 'customer=ackme' to 'customer=acme', run:

        $ gcloud dataproc clusters update CLUSTER_ID --region=us-central1 \
            --update-labels=customer=acme \
            --project=PROJECT_ID

    To remove the label whose key is 'customer', run:

        $ gcloud dataproc clusters update CLUSTER_ID --region=us-central1 \
            --remove-labels=customer \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Cluster resource - The name of the cluster to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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
          Dataproc region for the cluster. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT
        The graceful decommission timeout for decommissioning Node Managers in
        the cluster, used when removing nodes. Graceful decommissioning allows
        removing nodes from the cluster without interrupting jobs in progress.
        Timeout specifies how long to wait for jobs in progress to finish
        before forcefully removing nodes (and potentially interrupting jobs).
        Timeout defaults to 0 if not set (for forceful decommission), and the
        maximum allowed timeout is 1 day. See $ gcloud topic datetimes for
        information on duration formats.

     --min-secondary-worker-fraction=MIN_SECONDARY_WORKER_FRACTION
        Minimum fraction of new secondary worker nodes added in a scale up
        update operation, required to update the cluster. If it is not met,
        cluster updation will rollback the addition of secondary workers. Must
        be a decimal value between 0 and 1. Defaults to 0.0001.

     --num-secondary-workers=NUM_SECONDARY_WORKERS
        The new number of secondary worker nodes in the cluster.

     --num-workers=NUM_WORKERS
        The new number of worker nodes in the cluster.

     --secondary-worker-flexible-config=[KEY=VALUE,...]
        The flexible instance group configuration for secondary workers in High
        Obtainability (HO) clusters. Supported keys: num-instances
        (non-negative integer).

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --worker-flexible-config=[KEY=VALUE,...]
        The flexible instance group configuration for primary workers in High
        Obtainability (HO) clusters. Supported keys: num-instances (positive
        integer).

     At most one of these can be specified:

         Autoscaling policy resource - The autoscaling policy to use. This
         represents a Cloud resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
         + provide the argument --autoscaling-policy on the command line with
           a fully specified name;
         + provide the argument --project on the command line;
         + set the property core/project.

       To set the region attribute:
        + provide the argument --autoscaling-policy on the command line with
          a fully specified name;
        + provide the argument --region on the command line;
        + set the property dataproc/region.

         --autoscaling-policy=AUTOSCALING_POLICY
            ID of the autoscaling policy or fully qualified identifier for the
            autoscaling policy.

            To set the autoscaling_policy attribute:
         + provide the argument --autoscaling-policy on the command line.

       --disable-autoscaling
          Disable autoscaling, if it is enabled. This is an alias for passing
          the empty string to --autoscaling-policy'.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud dataproc clusters update CLUSTER_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud dataproc clusters update CLUSTER_ID --region=REGION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --delete-expiration-time=DELETE_EXPIRATION_TIME
          The time when the cluster will be auto-deleted, such as
          "2017-08-29T18:52:51.142Z". See $ gcloud topic datetimes for
          information on time formats.

       --delete-max-age=DELETE_MAX_AGE
          The lifespan of the cluster with auto-deletion upon completion, such
          as "2h" or "1d". See $ gcloud topic datetimes for information on
          duration formats.

       --no-delete-max-age
          Cancels the cluster auto-deletion by maximum cluster age (configured
          by --delete-max-age or --delete-expiration-time flags)

     At most one of these can be specified:

       --delete-max-idle=DELETE_MAX_IDLE
          The duration after the last job completes to auto-delete the cluster,
          such as "2h" or "1d". See $ gcloud topic datetimes for information on
          duration formats.

       --no-delete-max-idle
          Cancels the cluster auto-deletion by cluster idle duration
          (configured by --delete-max-idle flag)

     At most one of these can be specified:

       --identity-config-file=IDENTITY_CONFIG_FILE
          Path to a YAML (or JSON) file that contains the configuration for
          Secure Multi-Tenancy on the cluster. The path can be a Cloud Storage
          URL (example: 'gs://path/to/file') or a local filesystem path. The
          mappings provided in the file will overwrite existing mappings.

          The YAML file is formatted as follows:

                # Mapping header (first line) required.
                user_service_account_mapping:
                  bob@example.com: service-account-bob@project.iam.gserviceaccount.com
                  alice@example.com: service-account-alice@project.iam.gserviceaccount.com

       Or at least one of these can be specified:

         --add-user-mappings=[KEY=VALUE,...]
            List of user-to-service-account mappings to add to current
            mappings. If a mapping exists, its value is modified; otherwise,
            the new mapping is added.

         --remove-user-mappings=[KEY,...]
            List of user-to-service-account mappings to remove from the current
            mappings. If a mapping does not exist, it is ignored.

     At most one of these can be specified:

       --stop-expiration-time=STOP_EXPIRATION_TIME
          The time when the cluster will be auto-stopped, such as
          "2017-08-29T18:52:51.142Z". See $ gcloud topic datetimes for
          information on time formats.

       --stop-max-age=STOP_MAX_AGE
          The lifespan of the cluster, with auto-stop upon completion, such as
          "2h" or "1d". See $ gcloud topic datetimes for information on
          duration formats.

       --no-stop-max-age
          Cancels the cluster auto-stop by maximum cluster age (configured by
          --stop-max-age or --stop-expiration-time flags)

     At most one of these can be specified:

       --stop-max-idle=STOP_MAX_IDLE
          The duration after the last job completes to auto-stop the cluster,
          such as "2h" or "1d". See $ gcloud topic datetimes for information on
          duration formats.

       --no-stop-max-idle
          Cancels the cluster auto-stop by cluster idle duration (configured by
          --stop-max-idle flag)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc clusters update

        $ gcloud beta dataproc clusters update
```

### gcloud beta dataproc clusters update

```text
NAME
    gcloud beta dataproc clusters update - update labels and/or the number of
        worker nodes in a cluster

SYNOPSIS
    gcloud beta dataproc clusters update (CLUSTER : --region=REGION) [--async]
        [--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT]
        [--min-secondary-worker-fraction=MIN_SECONDARY_WORKER_FRACTION]
        [--num-secondary-workers=NUM_SECONDARY_WORKERS]
        [--num-workers=NUM_WORKERS]
        [--secondary-worker-flexible-config=[KEY=VALUE,...]]
        [--update-labels=[KEY=VALUE,...]]
        [--worker-flexible-config=[KEY=VALUE,...]]
        [--autoscaling-policy=AUTOSCALING_POLICY | --disable-autoscaling]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--delete-expiration-time=DELETE_EXPIRATION_TIME
          | --delete-max-age=DELETE_MAX_AGE | --no-delete-max-age]
        [--delete-max-idle=DELETE_MAX_IDLE | --no-delete-max-idle]
        [--identity-config-file=IDENTITY_CONFIG_FILE
          | --add-user-mappings=[KEY=VALUE,...]
          --remove-user-mappings=[KEY,...]]
        [--stop-expiration-time=STOP_EXPIRATION_TIME
          | --stop-max-age=STOP_MAX_AGE | --no-stop-max-age]
        [--stop-max-idle=STOP_MAX_IDLE | --no-stop-max-idle]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc clusters update

```text
NAME
    gcloud alpha dataproc clusters update - update labels and/or the number of
        worker nodes in a cluster

SYNOPSIS
    gcloud alpha dataproc clusters update (CLUSTER : --region=REGION) [--async]
        [--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT]
        [--min-secondary-worker-fraction=MIN_SECONDARY_WORKER_FRACTION]
        [--num-secondary-workers=NUM_SECONDARY_WORKERS]
        [--num-workers=NUM_WORKERS]
        [--secondary-worker-flexible-config=[KEY=VALUE,...]]
        [--secondary-worker-standard-capacity-base=SECONDARY_WORKER_STANDARD_CAPACITY_BASE]
        [--update-labels=[KEY=VALUE,...]]
        [--worker-flexible-config=[KEY=VALUE,...]]
        [--autoscaling-policy=AUTOSCALING_POLICY | --disable-autoscaling]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--delete-expiration-time=DELETE_EXPIRATION_TIME
          | --delete-max-age=DELETE_MAX_AGE | --no-delete-max-age]
        [--delete-max-idle=DELETE_MAX_IDLE | --no-delete-max-idle]
        [--identity-config-file=IDENTITY_CONFIG_FILE
          | --add-user-mappings=[KEY=VALUE,...]
          --remove-user-mappings=[KEY,...]]
        [--stop-expiration-time=STOP_EXPIRATION_TIME
          | --stop-max-age=STOP_MAX_AGE | --no-stop-max-age]
        [--stop-max-idle=STOP_MAX_IDLE | --no-stop-max-idle]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc clusters update` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud dataproc clusters update` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the cluster. |
| `gcloud dataproc clusters update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc clusters update` | `--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT` | FLAGS | The graceful decommission timeout for decommissioning Node Managers in the cluster, used when removing nodes. |
| `gcloud dataproc clusters update` | `--min-secondary-worker-fraction=MIN_SECONDARY_WORKER_FRACTION` | FLAGS | Minimum fraction of new secondary worker nodes added in a scale up update operation, required to update the cluster. |
| `gcloud dataproc clusters update` | `--num-secondary-workers=NUM_SECONDARY_WORKERS` | FLAGS | The new number of secondary worker nodes in the cluster. |
| `gcloud dataproc clusters update` | `--num-workers=NUM_WORKERS` | FLAGS | The new number of worker nodes in the cluster. |
| `gcloud dataproc clusters update` | `--secondary-worker-flexible-config=[KEY=VALUE,...]` | FLAGS | The flexible instance group configuration for secondary workers in High Obtainability (HO) clusters. |
| `gcloud dataproc clusters update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud dataproc clusters update` | `--worker-flexible-config=[KEY=VALUE,...]` | FLAGS | The flexible instance group configuration for primary workers in High Obtainability (HO) clusters. |
| `gcloud dataproc clusters update` | `--autoscaling-policy=AUTOSCALING_POLICY` | FLAGS | ID of the autoscaling policy or fully qualified identifier for the autoscaling policy. |
| `gcloud dataproc clusters update` | `--disable-autoscaling` | FLAGS | Disable autoscaling, if it is enabled. |
| `gcloud dataproc clusters update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud dataproc clusters update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud dataproc clusters update` | `--delete-expiration-time=DELETE_EXPIRATION_TIME` | FLAGS | The time when the cluster will be auto-deleted, such as "2017-08-29T18:52:51.142Z". |
| `gcloud dataproc clusters update` | `--delete-max-age=DELETE_MAX_AGE` | FLAGS | The lifespan of the cluster with auto-deletion upon completion, such as "2h" or "1d". |
| `gcloud dataproc clusters update` | `--no-delete-max-age` | FLAGS | Cancels the cluster auto-deletion by maximum cluster age (configured by --delete-max-age or --delete-expiration-time flags) |
| `gcloud dataproc clusters update` | `--delete-max-idle=DELETE_MAX_IDLE` | FLAGS | The duration after the last job completes to auto-delete the cluster, such as "2h" or "1d". |
| `gcloud dataproc clusters update` | `--no-delete-max-idle` | FLAGS | Cancels the cluster auto-deletion by cluster idle duration (configured by --delete-max-idle flag) |
| `gcloud dataproc clusters update` | `--identity-config-file=IDENTITY_CONFIG_FILE` | FLAGS | Path to a YAML (or JSON) file that contains the configuration for Secure Multi-Tenancy on the cluster. |
| `gcloud dataproc clusters update` | `--add-user-mappings=[KEY=VALUE,...]` | FLAGS | List of user-to-service-account mappings to add to current mappings. |
| `gcloud dataproc clusters update` | `--remove-user-mappings=[KEY,...]` | FLAGS | List of user-to-service-account mappings to remove from the current mappings. |
| `gcloud dataproc clusters update` | `--stop-expiration-time=STOP_EXPIRATION_TIME` | FLAGS | The time when the cluster will be auto-stopped, such as "2017-08-29T18:52:51.142Z". |
| `gcloud dataproc clusters update` | `--stop-max-age=STOP_MAX_AGE` | FLAGS | The lifespan of the cluster, with auto-stop upon completion, such as "2h" or "1d". |
| `gcloud dataproc clusters update` | `--no-stop-max-age` | FLAGS | Cancels the cluster auto-stop by maximum cluster age (configured by --stop-max-age or --stop-expiration-time flags) |
| `gcloud dataproc clusters update` | `--stop-max-idle=STOP_MAX_IDLE` | FLAGS | The duration after the last job completes to auto-stop the cluster, such as "2h" or "1d". |
| `gcloud dataproc clusters update` | `--no-stop-max-idle` | FLAGS | Cancels the cluster auto-stop by cluster idle duration (configured by --stop-max-idle flag) |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud dataproc clusters update` (added: `CLUSTER_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `bob@company.com`, `alice@company.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `bob@example.com` for `bob@company.com`, `alice@example.com` for `alice@company.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
