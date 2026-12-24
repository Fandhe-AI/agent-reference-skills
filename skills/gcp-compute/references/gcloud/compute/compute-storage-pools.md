---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/storage-pools
---

# gcloud compute storage-pools

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute storage-pools create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute storage-pools create - create a storage pool

SYNOPSIS
    gcloud compute storage-pools create STORAGE_POOL
        --provisioned-capacity=PROVISIONED_CAPACITY
        --storage-pool-type=STORAGE_POOL_TYPE [--async]
        [--capacity-provisioning-type=CAPACITY_PROVISIONING_TYPE]
        [--description=DESCRIPTION]
        [--performance-provisioning-type=PERFORMANCE_PROVISIONING_TYPE]
        [--provisioned-iops=PROVISIONED_IOPS]
        [--provisioned-throughput=PROVISIONED_THROUGHPUT]
        [--resource-manager-tags=[KEY=VALUE,...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a storage pool.

EXAMPLES
    To create a new storage pool named my-storage-pool, run the following
    command:

        $ gcloud compute storage-pools create my-storage-pool \
            --storage-pool-type=hyperdisk-throughput \
            --provisioned-capacity=10TB --provisioned-throughput=200 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Storage pool resource - The name of the storage pool you want to create.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the zone attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --zone on the command line;
      * set the property compute/zone.

     This must be specified.

       STORAGE_POOL
          ID of the storage pool or fully qualified identifier for the storage
          pool.

          To set the storage_pool attribute:
          + provide the argument storage_pool on the command line.

REQUIRED FLAGS
     --provisioned-capacity=PROVISIONED_CAPACITY
        Total storage capacity provisioned for the storage pool, specified as
        an integer followed by a binary size unit such as GB or TB (for
        example, 10TB or 10240GB). Must fall within the supported capacity
        limits for the selected storage pool type and zone.

     Storage pool type resource - Type of the storage pool. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --storage-pool-type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the zone attribute:
      * provide the argument --storage-pool-type on the command line with a
        fully specified name;
      * provide the argument --zone on the command line;
      * set the property compute/zone.

     This must be specified.

       --storage-pool-type=STORAGE_POOL_TYPE
          ID of the storage pool type or fully qualified identifier for the
          storage pool type.

          To set the storage-pool-type attribute:
          + provide the argument --storage-pool-type on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --capacity-provisioning-type=CAPACITY_PROVISIONING_TYPE
        Capacity provisioning type. CAPACITY_PROVISIONING_TYPE must be one of:
        advanced, standard.

     --description=DESCRIPTION
        Description of the storage pool.

     --performance-provisioning-type=PERFORMANCE_PROVISIONING_TYPE
        Performance provisioning type. PERFORMANCE_PROVISIONING_TYPE must be
        one of: advanced, standard.

     --provisioned-iops=PROVISIONED_IOPS
        Total number of provisioned Input/Output Operations Per Second (IOPS)
        for the storage pool, specified as an integer (for example, 50000).
        Allocates the aggregate disk I/O performance limit shared across all
        disks created in the pool; valid ranges depend on the provisioned
        capacity and storage pool type.

     --provisioned-throughput=PROVISIONED_THROUGHPUT
        Throughput in MB/s with which to provision the pool.

     --resource-manager-tags=[KEY=VALUE,...]
        Resource manager tags to be bound to the storage pool.

     --zone=ZONE
        For resources [storage-pool-type, storage_pool], provides fallback
        value for resource zone attribute. When the resource's full URI path is
        not provided, zone will fallback to this flag value.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools create

        $ gcloud beta compute storage-pools create
```

### gcloud compute storage-pools delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STORAGE_POOL_ID`), and adds `--zone=ZONE`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute storage-pools delete - delete a storage pool

SYNOPSIS
    gcloud compute storage-pools delete (STORAGE_POOL : --zone=ZONE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deleta a storage pool.

EXAMPLES
    To delete a single storage pool named STORAGE_POOL_ID, run the following
    command:

        $ gcloud compute storage-pools delete STORAGE_POOL_ID \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Storage pool resource - Name of the storage pool you want to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       STORAGE_POOL
          ID of the storage pool or fully qualified identifier for the storage
          pool.

          To set the storage_pool attribute:
          + provide the argument storage_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument storage_pool on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools delete

        $ gcloud beta compute storage-pools delete
```

### gcloud compute storage-pools describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STORAGE_POOL_ID`), and adds `--zone=ZONE`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute storage-pools describe - describe a storage pool

SYNOPSIS
    gcloud compute storage-pools describe (STORAGE_POOL : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a storage pool.

EXAMPLES
    To retrieve a single storage pool and print its properties, run the
    following command:

        $ gcloud compute storage-pools describe STORAGE_POOL_ID \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Storage pool resource - Name of the storage pool you want to inspect. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       STORAGE_POOL
          ID of the storage pool or fully qualified identifier for the storage
          pool.

          To set the storage_pool attribute:
          + provide the argument storage_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument storage_pool on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools describe

        $ gcloud beta compute storage-pools describe
```

### gcloud compute storage-pools get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--zone=ZONE`, which the SYNOPSIS requires with the short ID (Notes); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STORAGE_POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute storage-pools get-iam-policy - get the IAM policy of a
        storage pool

SYNOPSIS
    gcloud compute storage-pools get-iam-policy (STORAGE_POOL : --zone=ZONE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy of a storage pool.

EXAMPLES
    The following command retrieves the IAM configuration of the specified
    storage pool.

        $ gcloud compute storage-pools get-iam-policy STORAGE_POOL_ID \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Storage pool resource - Storage pool you want to get the IAM permissions
     of. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       STORAGE_POOL
          ID of the storage pool or fully qualified identifier for the storage
          pool.

          To set the storage_pool attribute:
          + provide the argument storage_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument storage_pool on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools get-iam-policy

        $ gcloud beta compute storage-pools get-iam-policy
```

### gcloud compute storage-pools list

```text
NAME
    gcloud compute storage-pools list - view storage pools

SYNOPSIS
    gcloud compute storage-pools list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    View storage pools.

    The compact, default output format is explained below:

    The type column contains all three types -- storage pool type, capacity and
    performance. For example, the value

    > "Hdb/Adv/Std"

    means the storage pool type is "hyperdisk-balanced", its capacity type is
    "advanced", and its performance type is "standard."

    The list of storage pool abbreviations is as follows:

      o HdB: Hyperdisk Balanced
      o HdT: Hyperdisk Throughput
      o Exa-HdB: Exapool Hyperdisk Balanced
      o Exa-HdT: Exapool Hyperdisk Throughput

    The list of capacity/performance abbreviations is as follows:

      o Adv: Advanced
      o Std: Standard

    The capacity column, and standard-performance iops and throughput columns
    describe the used, provisioned, and the utilization rate. For example, the
    following value for capacity:

    40 / 50 (80%)

    means 40 TB of it is used, 50 TB provisioned, and its utilization rate is
    80%. The utilization rate is equivalent to used capacity divided by
    provisioned capacity.

    For advanced-performance storage pools, the iops and throughput columns
    will simply show the provisioned values.

EXAMPLES
    To display all storage pools in all regions and zones, run the following
    command:

        $ gcloud compute storage-pools list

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools list

        $ gcloud beta compute storage-pools list
```

### gcloud compute storage-pools list-disks

Adapted (not in the official docs): in this help text, the `list-disks` example adds `--zone=ZONE`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute storage-pools list-disks - view the disks that are in a
        storage pool

SYNOPSIS
    gcloud compute storage-pools list-disks (STORAGE_POOL : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    View the disks that are in a given storage pool.

EXAMPLES
    The following command retrieves all disks belonging to a storage pool and
    lists them:

        $ gcloud compute storage-pools list-disks my-storage-pool \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Storage pool resource - Name of the storage pool you want to inspect. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       STORAGE_POOL
          ID of the storage pool or fully qualified identifier for the storage
          pool.

          To set the storage_pool attribute:
          + provide the argument storage_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument storage_pool on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools list-disks

        $ gcloud beta compute storage-pools list-disks
```

### gcloud compute storage-pools set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute storage-pools set-iam-policy - set the IAM policy of the
        given storage pool

SYNOPSIS
    gcloud compute storage-pools set-iam-policy (STORAGE_POOL : --zone=ZONE)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy of the given storage pool.

POSITIONAL ARGUMENTS
     Storage pool resource - Storage pool you want to get the IAM permissions
     of. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       STORAGE_POOL
          ID of the storage pool or fully qualified identifier for the storage
          pool.

          To set the storage_pool attribute:
          + provide the argument storage_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument storage_pool on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools set-iam-policy

        $ gcloud beta compute storage-pools set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud compute storage-pools get-iam-policy STORAGE_POOL_ID \
    --project=PROJECT_ID \
    --zone=ZONE
```

### gcloud compute storage-pools update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STORAGE_POOL_ID`), and adds `--zone=ZONE`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute storage-pools update - update a storage pool

SYNOPSIS
    gcloud compute storage-pools update (STORAGE_POOL : --zone=ZONE) [--async]
        [--description=DESCRIPTION]
        [--exapool-capacity-optimized-capacity=EXAPOOL_CAPACITY_OPTIMIZED_CAPACITY]
        [--exapool-read-optimized-capacity=EXAPOOL_READ_OPTIMIZED_CAPACITY]
        [--exapool-write-optimized-capacity=EXAPOOL_WRITE_OPTIMIZED_CAPACITY]
        [--provisioned-capacity=PROVISIONED_CAPACITY]
        [--provisioned-iops=PROVISIONED_IOPS]
        [--provisioned-throughput=PROVISIONED_THROUGHPUT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a storage pool.

EXAMPLES
    To update the size of a storage pool named 'STORAGE_POOL_ID', run the
    following command:

        $ gcloud compute storage-pools update STORAGE_POOL_ID \
            --provisioned-capacity=20TB \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Storage pool resource - Storage pool you want to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument storage_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       STORAGE_POOL
          ID of the storage pool or fully qualified identifier for the storage
          pool.

          To set the storage_pool attribute:
          + provide the argument storage_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument storage_pool on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the storage pool.

     --exapool-capacity-optimized-capacity=EXAPOOL_CAPACITY_OPTIMIZED_CAPACITY
        Provisioned capacity-optimized capacity of the exapool. Can only be
        specified for Exapool storage pools.

     --exapool-read-optimized-capacity=EXAPOOL_READ_OPTIMIZED_CAPACITY
        Provisioned read-optimized capacity of the exapool. Can only be
        specified for Exapool storage pools.

     --exapool-write-optimized-capacity=EXAPOOL_WRITE_OPTIMIZED_CAPACITY
        Provisioned write-optimized capacity of the exapool. Can only be
        specified for Exapool storage pools.

     --provisioned-capacity=PROVISIONED_CAPACITY
        Total provisioned storage capacity for the storage pool, specified as
        an integer followed by a binary size unit such as GB or TB (for
        example, 20TB or 20480GB). Must remain large enough to accommodate all
        existing disks in the pool and comply with the limits for the storage
        pool type.

     --provisioned-iops=PROVISIONED_IOPS
        Total number of provisioned Input/Output Operations Per Second (IOPS)
        to allocate to the storage pool, specified as a positive integer (for
        example, 25000). Must fall within the allowed limits for the configured
        storage pool type and location.

     --provisioned-throughput=PROVISIONED_THROUGHPUT
        Provisioned throughput for the storage pool, specified as an integer in
        megabytes per second (MB/s) (for example, 2500). Defines the maximum
        combined read and write data transfer rate allocated across all disks
        in the pool, within the limits supported by the storage pool type.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute storage-pools update

        $ gcloud beta compute storage-pools update
```

### gcloud beta compute storage-pools create

```text
NAME
    gcloud beta compute storage-pools create - create a storage pool

SYNOPSIS
    gcloud beta compute storage-pools create STORAGE_POOL
        --provisioned-capacity=PROVISIONED_CAPACITY
        --storage-pool-type=STORAGE_POOL_TYPE [--async]
        [--capacity-provisioning-type=CAPACITY_PROVISIONING_TYPE]
        [--description=DESCRIPTION]
        [--performance-provisioning-type=PERFORMANCE_PROVISIONING_TYPE]
        [--provisioned-iops=PROVISIONED_IOPS]
        [--provisioned-throughput=PROVISIONED_THROUGHPUT]
        [--resource-manager-tags=[KEY=VALUE,...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute storage-pools delete

```text
NAME
    gcloud beta compute storage-pools delete - delete a storage pool

SYNOPSIS
    gcloud beta compute storage-pools delete (STORAGE_POOL : --zone=ZONE)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute storage-pools describe

```text
NAME
    gcloud beta compute storage-pools describe - describe a storage pool

SYNOPSIS
    gcloud beta compute storage-pools describe (STORAGE_POOL : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute storage-pools get-iam-policy

```text
NAME
    gcloud beta compute storage-pools get-iam-policy - get the IAM policy of a
        storage pool

SYNOPSIS
    gcloud beta compute storage-pools get-iam-policy
        (STORAGE_POOL : --zone=ZONE) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute storage-pools list

```text
NAME
    gcloud beta compute storage-pools list - view storage pools

SYNOPSIS
    gcloud beta compute storage-pools list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute storage-pools list-disks

```text
NAME
    gcloud beta compute storage-pools list-disks - view the disks that are in a
        storage pool

SYNOPSIS
    gcloud beta compute storage-pools list-disks (STORAGE_POOL : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute storage-pools set-iam-policy

```text
NAME
    gcloud beta compute storage-pools set-iam-policy - set the IAM policy of
        the given storage pool

SYNOPSIS
    gcloud beta compute storage-pools set-iam-policy
        (STORAGE_POOL : --zone=ZONE) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute storage-pools test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--zone=ZONE`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute storage-pools test-iam-permissions - test IAM
        permissions for a storage pool

SYNOPSIS
    gcloud beta compute storage-pools test-iam-permissions
        (STORAGE_POOL : --zone=ZONE) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'compute.storagePools.getIamPolicy' permission on
    a storage pool, run:

        $ gcloud beta compute storage-pools test-iam-permissions \
            my-storage-pool --permissions=compute.storagePools.getIamPolicy \
            --project=PROJECT_ID \
            --zone=ZONE
```

### gcloud beta compute storage-pools update

```text
NAME
    gcloud beta compute storage-pools update - update a storage pool

SYNOPSIS
    gcloud beta compute storage-pools update (STORAGE_POOL : --zone=ZONE)
        [--async] [--description=DESCRIPTION]
        [--exapool-capacity-optimized-capacity=EXAPOOL_CAPACITY_OPTIMIZED_CAPACITY]
        [--exapool-read-optimized-capacity=EXAPOOL_READ_OPTIMIZED_CAPACITY]
        [--exapool-write-optimized-capacity=EXAPOOL_WRITE_OPTIMIZED_CAPACITY]
        [--provisioned-capacity=PROVISIONED_CAPACITY]
        [--provisioned-iops=PROVISIONED_IOPS]
        [--provisioned-throughput=PROVISIONED_THROUGHPUT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools create

```text
NAME
    gcloud alpha compute storage-pools create - create a storage pool

SYNOPSIS
    gcloud alpha compute storage-pools create STORAGE_POOL
        --provisioned-capacity=PROVISIONED_CAPACITY
        --storage-pool-type=STORAGE_POOL_TYPE [--async]
        [--capacity-provisioning-type=CAPACITY_PROVISIONING_TYPE]
        [--description=DESCRIPTION]
        [--performance-provisioning-type=PERFORMANCE_PROVISIONING_TYPE]
        [--provisioned-iops=PROVISIONED_IOPS]
        [--provisioned-throughput=PROVISIONED_THROUGHPUT]
        [--resource-manager-tags=[KEY=VALUE,...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools delete

```text
NAME
    gcloud alpha compute storage-pools delete - delete a storage pool

SYNOPSIS
    gcloud alpha compute storage-pools delete (STORAGE_POOL : --zone=ZONE)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools describe

```text
NAME
    gcloud alpha compute storage-pools describe - describe a storage pool

SYNOPSIS
    gcloud alpha compute storage-pools describe (STORAGE_POOL : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools get-iam-policy

```text
NAME
    gcloud alpha compute storage-pools get-iam-policy - get the IAM policy of a
        storage pool

SYNOPSIS
    gcloud alpha compute storage-pools get-iam-policy
        (STORAGE_POOL : --zone=ZONE) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools list

```text
NAME
    gcloud alpha compute storage-pools list - view storage pools

SYNOPSIS
    gcloud alpha compute storage-pools list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools list-disks

```text
NAME
    gcloud alpha compute storage-pools list-disks - view the disks that are in
        a storage pool

SYNOPSIS
    gcloud alpha compute storage-pools list-disks (STORAGE_POOL : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools set-iam-policy

```text
NAME
    gcloud alpha compute storage-pools set-iam-policy - set the IAM policy of
        the given storage pool

SYNOPSIS
    gcloud alpha compute storage-pools set-iam-policy
        (STORAGE_POOL : --zone=ZONE) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools test-iam-permissions

```text
NAME
    gcloud alpha compute storage-pools test-iam-permissions - test IAM
        permissions for a storage pool

SYNOPSIS
    gcloud alpha compute storage-pools test-iam-permissions
        (STORAGE_POOL : --zone=ZONE) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute storage-pools update

```text
NAME
    gcloud alpha compute storage-pools update - update a storage pool

SYNOPSIS
    gcloud alpha compute storage-pools update (STORAGE_POOL : --zone=ZONE)
        [--async] [--description=DESCRIPTION]
        [--exapool-capacity-optimized-capacity=EXAPOOL_CAPACITY_OPTIMIZED_CAPACITY]
        [--exapool-read-optimized-capacity=EXAPOOL_READ_OPTIMIZED_CAPACITY]
        [--exapool-write-optimized-capacity=EXAPOOL_WRITE_OPTIMIZED_CAPACITY]
        [--provisioned-capacity=PROVISIONED_CAPACITY]
        [--provisioned-iops=PROVISIONED_IOPS]
        [--provisioned-throughput=PROVISIONED_THROUGHPUT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute storage-pools create` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud compute storage-pools create` | `--provisioned-capacity=PROVISIONED_CAPACITY` | REQUIRED FLAGS | Total storage capacity provisioned for the storage pool, specified as an integer followed by a binary size unit such as GB or TB (for example, 10TB or 10240GB). |
| `gcloud compute storage-pools create` | `--storage-pool-type=STORAGE_POOL_TYPE` | REQUIRED FLAGS | ID of the storage pool type or fully qualified identifier for the storage pool type. |
| `gcloud compute storage-pools create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute storage-pools create` | `--capacity-provisioning-type=CAPACITY_PROVISIONING_TYPE` | OPTIONAL FLAGS | Capacity provisioning type. |
| `gcloud compute storage-pools create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the storage pool. |
| `gcloud compute storage-pools create` | `--performance-provisioning-type=PERFORMANCE_PROVISIONING_TYPE` | OPTIONAL FLAGS | Performance provisioning type. |
| `gcloud compute storage-pools create` | `--provisioned-iops=PROVISIONED_IOPS` | OPTIONAL FLAGS | Total number of provisioned Input/Output Operations Per Second (IOPS) for the storage pool, specified as an integer (for example, 50000). |
| `gcloud compute storage-pools create` | `--provisioned-throughput=PROVISIONED_THROUGHPUT` | OPTIONAL FLAGS | Throughput in MB/s with which to provision the pool. |
| `gcloud compute storage-pools create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | Resource manager tags to be bound to the storage pool. |
| `gcloud compute storage-pools create` | `--zone=ZONE` | OPTIONAL FLAGS | For resources \[storage-pool-type, storage\_pool\], provides fallback value for resource zone attribute. |
| `gcloud compute storage-pools delete` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud compute storage-pools delete` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute storage-pools delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute storage-pools describe` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud compute storage-pools describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute storage-pools get-iam-policy` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud compute storage-pools get-iam-policy` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute storage-pools get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute storage-pools get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute storage-pools get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute storage-pools get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute storage-pools list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute storage-pools list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute storage-pools list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute storage-pools list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute storage-pools list-disks` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud compute storage-pools list-disks` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute storage-pools set-iam-policy` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud compute storage-pools set-iam-policy` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute storage-pools set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute storage-pools update` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud compute storage-pools update` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute storage-pools update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute storage-pools update` | `--description=DESCRIPTION` | FLAGS | Description of the storage pool. |
| `gcloud compute storage-pools update` | `--exapool-capacity-optimized-capacity=EXAPOOL_CAPACITY_OPTIMIZED_CAPACITY` | FLAGS | Provisioned capacity-optimized capacity of the exapool. |
| `gcloud compute storage-pools update` | `--exapool-read-optimized-capacity=EXAPOOL_READ_OPTIMIZED_CAPACITY` | FLAGS | Provisioned read-optimized capacity of the exapool. |
| `gcloud compute storage-pools update` | `--exapool-write-optimized-capacity=EXAPOOL_WRITE_OPTIMIZED_CAPACITY` | FLAGS | Provisioned write-optimized capacity of the exapool. |
| `gcloud compute storage-pools update` | `--provisioned-capacity=PROVISIONED_CAPACITY` | FLAGS | Total provisioned storage capacity for the storage pool, specified as an integer followed by a binary size unit such as GB or TB (for example, 20TB or 20480GB). |
| `gcloud compute storage-pools update` | `--provisioned-iops=PROVISIONED_IOPS` | FLAGS | Total number of provisioned Input/Output Operations Per Second (IOPS) to allocate to the storage pool, specified as a positive integer (for example, 25000). |
| `gcloud compute storage-pools update` | `--provisioned-throughput=PROVISIONED_THROUGHPUT` | FLAGS | Provisioned throughput for the storage pool, specified as an integer in megabytes per second (MB/s) (for example, 2500). |
| `gcloud beta compute storage-pools test-iam-permissions` | `STORAGE_POOL` | POSITIONAL ARGUMENTS | ID of the storage pool or fully qualified identifier for the storage pool. |
| `gcloud beta compute storage-pools test-iam-permissions` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud beta compute storage-pools test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`STORAGE_POOL_ID`), also in their descriptions. Examples that omit the `--zone` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` / `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--zone` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--zone`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--zone=ZONE` and leave the project as the help gives it.
- Corrected from the official docs (IAM policy examples): the `gcloud beta compute storage-pools test-iam-permissions` / `gcloud compute storage-pools get-iam-policy` examples name the resource by a short ID and omit `--zone`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); these examples here add `--zone=ZONE` (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/storage-pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
