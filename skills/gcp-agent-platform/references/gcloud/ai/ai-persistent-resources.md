---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/persistent-resources
---

# gcloud ai persistent-resources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai persistent-resources create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the example in the `--resource-pool-spec` description uses the flag name `--resource-pool-spec` instead of `--worker-pool-spec`, which is not a flag of this command (Notes); the first `create` example adds `--persistent-resource-id=PERSISTENT_RESOURCE_ID`, which the SYNOPSIS requires (Notes); the `--config` description says that the file is a `PersistentResource` whose `resourcePools` field is the list (Notes); the YAML example in the `--config` description writes the `resourcePools` field of `PersistentResource` as a list (`- machineSpec:`) (Notes); the rest of the help text is verbatim (see Notes).

Note (not in the official docs): in the SYNOPSIS, `(--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])` is a group of which at least one must be specified, as the help text below says ("resource pool specification." and "At least one of these must be specified:"); the examples pass only `--resource-pool-spec`.

```text
NAME
    gcloud ai persistent-resources create - create a new persistent resource

SYNOPSIS
    gcloud ai persistent-resources create
        --persistent-resource-id=PERSISTENT_RESOURCE_ID
        (--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])
        [--display-name=DISPLAY_NAME] [--enable-custom-service-account]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK] [--region=REGION]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command will create a persistent resource on the users project to use
    with Vertex AI custom training jobs. Persistent resources remain active
    until they are deleted by the user.

EXAMPLES
    To create a PersistentResource under project PROJECT_ID in region us-central1,
    run:

        $ gcloud ai persistent-resources create \
            --persistent-resource-id=PERSISTENT_RESOURCE_ID --region=us-central1 \
            --project=PROJECT_ID \
            --resource-pool-spec=replica-count=1,machine-type='n1-standard-4' --display-name=example-resource

REQUIRED FLAGS
     --persistent-resource-id=PERSISTENT_RESOURCE_ID
        User-specified ID of the Persistent Resource.

     resource pool specification.

     At least one of these must be specified:

       --config=CONFIG
          Path to the Persistent Resource configuration file. This file should
          be a YAML document containing a PersistentResource whose resourcePools
          field is a list of ResourcePool If an option is
          specified both in the configuration file **and** via command-line
          arguments, the command-line arguments override the configuration
          file. Note that keys with underscore are invalid.

          Example(YAML):

              resourcePools:
              - machineSpec:
                  machineType: n1-standard-4
                replicaCount: 1

       --resource-pool-spec=[RESOURCE_POOL_SPEC,...]
          Defines a resource pool to be created in the Persistent Resource. You
          can include multiple resource pool specs in order to create a
          Persistent Resource with multiple resource pools.

          The spec can contain the following fields:

           machine-type
              (Required): The type of the machine. see
              https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types
              for supported types. This field corresponds to the
              machineSpec.machineType field in ResourcePool API message.
           replica-count
              (Required if autoscaling not enabled) The number of replicas to
              use when creating this resource pool. This field corresponds to
              the replicaCount field in 'ResourcePool' API message.
           min-replica-count
              (Optional) The minimum number of replicas that autoscaling will
              down-size to for this resource pool. Both min-replica-count and
              max-replica-count are required to enable autoscaling on this
              resource pool. The value for this parameter must be at least 1.
           max-replica-count
              (Optional) The maximum number of replicas that autoscaling will
              create for this resource pool. Both min-replica-count and
              max-replica-count are required to enable autoscaling on this
              resource pool. The maximum value for this parameter is 1000.
           accelerator-type
              (Optional) The type of GPU to attach to the machines. see
              https://cloud.google.com/vertex-ai/docs/training/configure-compute#specifying_gpus
              for more requirements. This field corresponds to the
              machineSpec.acceleratorType field in ResourcePool API message.
           accelerator-count
              (Required with accelerator-type) The number of GPUs for each VM
              in the resource pool to use. The default the value if 1. This
              field corresponds to the machineSpec.acceleratorCount field in
              ResourcePool API message.
           disk-type
              (Optional) The type of disk to use for each machine's boot disk
              in the resource pool. The default is pd-standard. This field
              corresponds to the diskSpec.bootDiskType field in ResourcePool
              API message.
           disk-size
              (Optional) The disk size in Gb for each machine's boot disk in
              the resource pool. The default is 100. This field corresponds to
              the diskSpec.bootDiskSizeGb field in ResourcePool API message.

          Example: --resource-pool-spec=replica-count=1,machine-type=n1-highmem-2

OPTIONAL FLAGS
     --display-name=DISPLAY_NAME
        Display name of the Persistent Resource.

     --enable-custom-service-account
        Whether or not to use a custom user-managed service account with this
        Persistent Resource.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --network=NETWORK
        Full name of the Google Compute Engine network to which the Job is
        peered with. Private services access must already have been configured.
        If unspecified, the Job is not peered with any network.

     Region resource - Cloud region to create a Persistent Resource. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the persistent resource. The 'Vertex AI Service Agent'
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --kms-key=KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai persistent-resources create

        $ gcloud beta ai persistent-resources create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud ai persistent-resources create \
    --persistent-resource-id=PERSISTENT_RESOURCE_ID \
    --region=us-central1 \
    --project=PROJECT_ID \
    --resource-pool-spec=replica-count=1,machine-type='n1-standard-4' \
    --display-name=example-resource
```

### gcloud ai persistent-resources delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PERSISTENT_RESOURCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai persistent-resources delete - delete an active Persistent
        Resource

SYNOPSIS
    gcloud ai persistent-resources delete
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the Persistent Resource is not in the active state, the command will not
    perform any operation.

EXAMPLES
    To delete a persistent resource PERSISTENT_RESOURCE_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai persistent-resources delete PERSISTENT_RESOURCE_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Persistent resource resource - The persistent resource to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument persistent_resource on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PERSISTENT_RESOURCE
          ID of the persistent resource or fully qualified identifier for the
          persistent resource.

          To set the name attribute:
          + provide the argument persistent_resource on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the persistent resource.

          To set the region attribute:
          + provide the argument persistent_resource on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai persistent-resources delete

        $ gcloud beta ai persistent-resources delete
```

### gcloud ai persistent-resources describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PERSISTENT_RESOURCE_ID`), so that it checks a resource before a change with the same project, location and ID as the change (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai persistent-resources describe - get detailed information about a
        PersistentResource with a given id

SYNOPSIS
    gcloud ai persistent-resources describe
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the persistent resource with the PersistentResource id PERSISTENT_RESOURCE_ID under
    project PROJECT_ID in region us-central1, run:

        $ gcloud ai persistent-resources describe PERSISTENT_RESOURCE_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Persistent resource resource - The persistent resource to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument persistent_resource on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PERSISTENT_RESOURCE
          ID of the persistent resource or fully qualified identifier for the
          persistent resource.

          To set the name attribute:
          + provide the argument persistent_resource on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the persistent resource.

          To set the region attribute:
          + provide the argument persistent_resource on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai persistent-resources describe

        $ gcloud beta ai persistent-resources describe
```

### gcloud ai persistent-resources list

```text
NAME
    gcloud ai persistent-resources list - lists the active persistent resources

SYNOPSIS
    gcloud ai persistent-resources list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the persistent resources of project example in region us-central1,
    run:

        $ gcloud ai persistent-resources list --project=example \
            --region=us-central1

FLAGS
     Region resource - Cloud region to list persistent resources. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai persistent-resources list

        $ gcloud beta ai persistent-resources list
```

### gcloud ai persistent-resources reboot

Adapted (not in the official docs): in this help text, the `reboot` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PERSISTENT_RESOURCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai persistent-resources reboot - reboot a Persistent Resource

SYNOPSIS
    gcloud ai persistent-resources reboot
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To reboot a persistent resource PERSISTENT_RESOURCE_ID under project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai persistent-resources reboot PERSISTENT_RESOURCE_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Persistent resource resource - The persistent resource to reboot. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument persistent_resource on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PERSISTENT_RESOURCE
          ID of the persistent resource or fully qualified identifier for the
          persistent resource.

          To set the name attribute:
          + provide the argument persistent_resource on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the persistent resource.

          To set the region attribute:
          + provide the argument persistent_resource on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai persistent-resources reboot

        $ gcloud beta ai persistent-resources reboot
```

### gcloud beta ai persistent-resources create

Note (not in the official docs): in the SYNOPSIS, `(--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])` is a group of which at least one must be specified, as `gcloud beta ai persistent-resources create --help` of Google Cloud CLI 593.0.0 says ("resource pool specification." and "At least one of these must be specified:"), the same as the GA command; the examples of the GA command on this page pass only `--resource-pool-spec`.

```text
NAME
    gcloud beta ai persistent-resources create - create a new persistent
        resource

SYNOPSIS
    gcloud beta ai persistent-resources create
        --persistent-resource-id=PERSISTENT_RESOURCE_ID
        (--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])
        [--display-name=DISPLAY_NAME] [--enable-custom-service-account]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK] [--region=REGION]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai persistent-resources delete

```text
NAME
    gcloud beta ai persistent-resources delete - delete an active Persistent
        Resource

SYNOPSIS
    gcloud beta ai persistent-resources delete
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai persistent-resources describe

```text
NAME
    gcloud beta ai persistent-resources describe - get detailed information
        about a PersistentResource with a given id

SYNOPSIS
    gcloud beta ai persistent-resources describe
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai persistent-resources list

```text
NAME
    gcloud beta ai persistent-resources list - lists the active persistent
        resources

SYNOPSIS
    gcloud beta ai persistent-resources list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai persistent-resources reboot

```text
NAME
    gcloud beta ai persistent-resources reboot - reboot an active Persistent
        Resource

SYNOPSIS
    gcloud beta ai persistent-resources reboot
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai persistent-resources create

Note (not in the official docs): in the SYNOPSIS, `(--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])` is a group of which at least one must be specified, as `gcloud alpha ai persistent-resources create --help` of Google Cloud CLI 593.0.0 says ("resource pool specification." and "At least one of these must be specified:"), the same as the GA command; the examples of the GA command on this page pass only `--resource-pool-spec`.

```text
NAME
    gcloud alpha ai persistent-resources create - create a new persistent
        resource

SYNOPSIS
    gcloud alpha ai persistent-resources create
        --persistent-resource-id=PERSISTENT_RESOURCE_ID
        (--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])
        [--display-name=DISPLAY_NAME] [--enable-custom-service-account]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK] [--region=REGION]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai persistent-resources delete

```text
NAME
    gcloud alpha ai persistent-resources delete - delete an active Persistent
        Resource

SYNOPSIS
    gcloud alpha ai persistent-resources delete
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai persistent-resources describe

```text
NAME
    gcloud alpha ai persistent-resources describe - get detailed information
        about a PersistentResource with a given id

SYNOPSIS
    gcloud alpha ai persistent-resources describe
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai persistent-resources list

```text
NAME
    gcloud alpha ai persistent-resources list - lists the active persistent
        resources

SYNOPSIS
    gcloud alpha ai persistent-resources list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai persistent-resources reboot

```text
NAME
    gcloud alpha ai persistent-resources reboot - reboot an active Persistent
        Resource

SYNOPSIS
    gcloud alpha ai persistent-resources reboot
        (PERSISTENT_RESOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai persistent-resources create` | `--persistent-resource-id=PERSISTENT_RESOURCE_ID` | REQUIRED FLAGS | User-specified ID of the Persistent Resource. |
| `gcloud ai persistent-resources create` | `--config=CONFIG` | REQUIRED FLAGS | Path to the Persistent Resource configuration file. |
| `gcloud ai persistent-resources create` | `--resource-pool-spec=[RESOURCE_POOL_SPEC,...]` | REQUIRED FLAGS | Defines a resource pool to be created in the Persistent Resource. |
| `gcloud ai persistent-resources create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the Persistent Resource. |
| `gcloud ai persistent-resources create` | `--enable-custom-service-account` | OPTIONAL FLAGS | Whether or not to use a custom user-managed service account with this Persistent Resource. |
| `gcloud ai persistent-resources create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai persistent-resources create` | `--network=NETWORK` | OPTIONAL FLAGS | Full name of the Google Compute Engine network to which the Job is peered with. |
| `gcloud ai persistent-resources create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai persistent-resources create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud ai persistent-resources create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud ai persistent-resources create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud ai persistent-resources create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud ai persistent-resources delete` | `PERSISTENT_RESOURCE` | POSITIONAL ARGUMENTS | ID of the persistent resource or fully qualified identifier for the persistent resource. |
| `gcloud ai persistent-resources delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the persistent resource. |
| `gcloud ai persistent-resources describe` | `PERSISTENT_RESOURCE` | POSITIONAL ARGUMENTS | ID of the persistent resource or fully qualified identifier for the persistent resource. |
| `gcloud ai persistent-resources describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the persistent resource. |
| `gcloud ai persistent-resources list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai persistent-resources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai persistent-resources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai persistent-resources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai persistent-resources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai persistent-resources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai persistent-resources reboot` | `PERSISTENT_RESOURCE` | POSITIONAL ARGUMENTS | ID of the persistent resource or fully qualified identifier for the persistent resource. |
| `gcloud ai persistent-resources reboot` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the persistent resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `reboot` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`PERSISTENT_RESOURCE_ID`), also in their descriptions.
- Corrected from the official docs: the `--resource-pool-spec` description of `gcloud ai persistent-resources create` ends with "Example: --worker-pool-spec=replica-count=1,machine-type=n1-highmem-2", the flag name of `gcloud ai custom-jobs create`; `persistent-resources create` has no `--worker-pool-spec` flag (Google Cloud CLI 593.0.0: "unrecognized arguments: --worker-pool-spec=... (did you mean '--resource-pool-spec'?)"), so this page writes `--resource-pool-spec=` in that example (Adapted).
- Corrected from the official docs: the first `create` example omits `--persistent-resource-id`, a required flag (SYNOPSIS and REQUIRED FLAGS: "User-specified ID of the Persistent Resource"; gcloud 593.0.0: "argument --persistent-resource-id: Must be specified."); the help gives no sample ID, so this page adds the SYNOPSIS placeholder `--persistent-resource-id=PERSISTENT_RESOURCE_ID` to the example and its runnable form (Adapted).
- Corrected from the official docs: the `--config` description says "This file should be a YAML document containing a list of ResourcePool", but the file is read as a `PersistentResource` (see the line on the YAML example), a mapping whose `resourcePools` field holds the list; this page writes "a YAML document containing a PersistentResource whose resourcePools field is a list of ResourcePool" there (Adapted).
- Corrected from the official docs: the YAML example in the `--config` description of `gcloud ai persistent-resources create` writes `resourcePoolSpecs:` with a single mapping under it, while the description says "This file should be a YAML document containing a list of ResourcePool" and the field of `PersistentResource` is `resourcePools` (`array` of `GoogleCloudAiplatformV1ResourcePool` in the Discovery document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14). With Google Cloud CLI 593.0.0, the command reads `--config` with `export_util.Import` into `PersistentResource`, which keeps `resourcePoolSpecs` as an unrecognized field and leaves `resourcePools` empty; the list form under `resourcePools` reads as one `ResourcePool` (measured with the bundled libraries). This page writes `resourcePools:` with a one-item list (`- machineSpec:`) (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` and the same placeholders for the resources as the examples that change them, so that they check the resource that a change acts on; specify the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/persistent-resources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
