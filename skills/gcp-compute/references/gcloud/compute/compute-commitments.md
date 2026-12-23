---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/commitments
---

# gcloud compute commitments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute commitments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute commitments create - create Compute Engine commitments

SYNOPSIS
    gcloud compute commitments create COMMITMENT --plan=PLAN
        (--resources=[local-ssd=LOCAL-SSD],[memory=MEMORY],[vcpu=VCPU]
          --resources-accelerator=[count=COUNT],[type=TYPE]) [--auto-renew]
        [--custom-end-time=CUSTOM_END_TIME]
        [--merge-source-commitments=MERGE_SOURCE_COMMITMENTS] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--split-source-commitment=SPLIT_SOURCE_COMMITMENT]
        [--type=TYPE; default="general-purpose"]
        [--existing-reservation=[name=NAME],[zone=ZONE]
          | --reservations-from-file=PATH_TO_FILE | [--reservation=RESERVATION
          : --reservation-zone=RESERVATION_ZONE
          --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[interface=INTERFACE],[size=SIZE]
          --machine-type=MACHINE_TYPE --min-cpu-platform=MIN_CPU_PLATFORM
          --require-specific-reservation --resource-policies=[KEY=VALUE,...]
          --vm-count=VM_COUNT --share-setting=SHARE_SETTING
          --share-with=SHARE_WITH,[SHARE_WITH,...]]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create Compute Engine commitments.

EXAMPLES
    To create a commitment called commitment-1 in the us-central1 region, with
    a 12-month plan, 9GB of memory and 4 vcpu cores, run:

        $ gcloud compute commitments create commitment-1 --plan=12-month \
            --resources=memory=9GB,vcpu=4 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     COMMITMENT
        Name of the commitment to create.

REQUIRED FLAGS
     --plan=PLAN
        Duration of the commitment. PLAN must be one of: 12-month, 36-month.

     Manage the commitment for particular resources.

     At least one of these must be specified:

       --resources=[local-ssd=LOCAL-SSD],[memory=MEMORY],[vcpu=VCPU]
          Resources to be included in the commitment. For details and examples
          of valid specifications, refer to the custom machine type guide
          (https://cloud.google.com/compute/docs/instances/creating-instance-with-custom-machine-type#specifications).
           memory
              The size of the memory, should include units (e.g. 3072MB or
              9GB). If no units are specified, GB is assumed.
           vcpu
              The number of the vCPU cores.
           local-ssd
              The size of local SSD.

       --resources-accelerator=[count=COUNT],[type=TYPE]
          Manage the configuration of the type and number of accelerator cards
          to include in the commitment.
           count
              The number of accelerators to include.
           type
              The specific type (e.g. nvidia-tesla-k80 for NVIDIA Tesla K80) of
              the accelerator. Use gcloud compute accelerator-types list to
              learn about all available accelerator types.

OPTIONAL FLAGS
     --auto-renew
        Automatic renewal configuration for the compute commitment. When set,
        the commitment automatically renews for another identical term upon
        expiration. If omitted for new commitments, the commitment expires at
        the end of its term. For existing commitments, omitting this flag
        leaves the setting unchanged (use --no-auto-renew to disable
        auto-renewal).

     --custom-end-time=CUSTOM_END_TIME
        Exact future expiration timestamp for the commitment, formatted as an
        RFC 3339 string (for example, 2027-12-31T23:59:59Z) or a date-only
        string (for example, 2027-12-31). Providing this value establishes a
        specific, tailored end date, extending the commitment's ongoing term
        directly to the provided boundary instead of relying on standard
        predefined time periods.

     --merge-source-commitments=MERGE_SOURCE_COMMITMENTS
        Creates the new commitment by merging the specified source commitments
        and combining their resources.

     --region=REGION
        Region of the commitment to create. If not specified, you might be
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

     --resource-manager-tags=[KEY=VALUE,...]
        Resource manager tags to be bound to the commitment.

     --split-source-commitment=SPLIT_SOURCE_COMMITMENT
        Creates the new commitment by splitting the specified source commitment
        and redistributing the specified resources.

     --type=TYPE; default="general-purpose"
        Type of commitment. memory-optimized indicates that the commitment is
        for memory-optimized VMs. TYPE must be one of: accelerator-optimized,
        accelerator-optimized-a3, accelerator-optimized-a3-mega,
        accelerator-optimized-a3-ultra, accelerator-optimized-a4,
        compute-optimized, compute-optimized-c2d, compute-optimized-c3,
        compute-optimized-c3d, compute-optimized-h3, compute-optimized-h4d,
        compute-optimized-h4d-3tb, general-purpose, general-purpose-c4,
        general-purpose-c4a, general-purpose-c4d, general-purpose-e2,
        general-purpose-e4a, general-purpose-n2, general-purpose-n2d,
        general-purpose-n4, general-purpose-n4a, general-purpose-n4d,
        general-purpose-t2d, graphics-optimized, graphics-optimized-g4,
        graphics-optimized-g4-vgpu, memory-optimized, memory-optimized-m3,
        memory-optimized-m4, memory-optimized-m4-6tb, memory-optimized-m4n,
        memory-optimized-m4n-6tb, memory-optimized-x4-1440-24t,
        memory-optimized-x4-16tb, memory-optimized-x4-1920-32t,
        memory-optimized-x4-24tb, memory-optimized-x4-32tb,
        memory-optimized-x4-480-6t, memory-optimized-x4-480-8t,
        memory-optimized-x4-960-12t, memory-optimized-x4-960-16t,
        memory-optimized-x5-1376-24t, memory-optimized-x5-1376-32t,
        memory-optimized-x5-2064-48t, memory-optimized-x5-688-12t,
        memory-optimized-x5-688-16t, network-optimized-c4n,
        network-optimized-u4c, network-optimized-u4p, network-optimized-u4s,
        storage-optimized-z3, storage-optimized-z4d4t, storage-optimized-z4dh,
        storage-optimized-z4ds, storage-optimized-z4m.

     Manage the reservations to be created with the commitment.

     At most one of these can be specified:

       --existing-reservation=[name=NAME],[zone=ZONE]
          Details of the existing on-demand reservation or auto-created future
          reservation that you want to attach to your commitment. Specify a new
          instance of this flag for every existing reservation that you want to
          attach. The reservations must be in the same region as the
          commitment.
           name
              The name of the reservation.
           zone
              The zone of the reservation. For example, to attach an existing
              reservation named reservation-name in the zone reservation-zone,
              use the following text:
              --existing-reservation=name=reservation-name,zone=reservation-zone

       --reservations-from-file=PATH_TO_FILE
          Path to a YAML file of multiple reservations' configuration. Use a
          full or relative path to a local file containing the value of
          reservations.

       Or at least one of these can be specified:

         Manage the reservation to be created with the commitment.

         --reservation=RESERVATION
            Name of the reservation to operate on.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --reservation-zone=RESERVATION_ZONE
            Zone of the reservation to operate on. If not specified and the
            compute/zone property isn't set, you might be prompted to select a
            zone (interactive mode only).

            To avoid prompting when this flag is omitted, you can set the
            compute/zone property:

                $ gcloud config set compute/zone ZONE

            A list of zones can be fetched by running:

                $ gcloud compute zones list

            To unset the property, run:

                $ gcloud config unset compute/zone

            Alternatively, the zone can be stored in the environment variable
            CLOUDSDK_COMPUTE_ZONE.

         Manage the specific SKU reservation properties to create.

         --accelerator=[count=COUNT],[type=TYPE]
            Manage the configuration of the type and number of accelerator
            cards attached.
             count
                The number of accelerators to attach to each instance in the
                reservation.
             type
                The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80)
                of accelerator to attach to instances in the reservation. Use
                gcloud compute accelerator-types list to learn about all
                available accelerator types.

         --local-ssd=[interface=INTERFACE],[size=SIZE]
            Manage the size and the interface of local SSD to use. See
            https://cloud.google.com/compute/docs/disks/local-ssd for more
            information.
             interface
                The kind of disk interface exposed to the VM for this SSD.
                Valid values are scsi and nvme. SCSI is the default and is
                supported by more guest operating systems. NVME may provide
                higher performance.
             size
                The size of the local SSD in base-2 GB.

         --machine-type=MACHINE_TYPE
            Name of the predefined or custom machine type to reserve (for
            example, n2-standard-4). To specify a custom machine type, format
            the string as custom-VCPUS-MEMORY, where VCPUS is the integer
            number of vCPUs and MEMORY is the integer amount of memory in MB.
            For example, custom-32-29440 configures 32 vCPUs and 29440 MB of
            memory.

            Different reservation types restrict the available machine series.
            To review the machine series and types that each reservation type
            supports, see
            https://docs.cloud.google.com/compute/docs/instances/choose-reservation-type#comparison.

         --min-cpu-platform=MIN_CPU_PLATFORM
            Optional minimum CPU platform of the reservation to create.

         --require-specific-reservation
            Indicates whether the reservation can be consumed by VMs with "any
            reservation" defined. If enabled, then only VMs that target this
            reservation by name using --reservation-affinity=specific can
            consume from this reservation.

         --resource-policies=[KEY=VALUE,...]
            The resource policies to include in this reservation. If you omit
            this flag, no resource policies are added. You can specify any
            string as the key, and specify the name of a resource policy as the
            value.

         --vm-count=VM_COUNT
            The number of VM instances that are allocated to this reservation.
            The value of this field must be an int in the range [1, 1000].

         Manage the properties of a shared reservation to create

         --share-setting=SHARE_SETTING
            The projects that can use the reservation. SHARE_SETTING must be
            one of:

             local
                Only your project can use the reservation. This is the default
                value.
             projects
                Your project and up to 100 other projects within your project's
                organization can use the reservation. If you specify this
                value, then you must also include the --share-with flag in the
                command.

         --share-with=SHARE_WITH,[SHARE_WITH,...]
            If this reservation is shared (--share-setting=projects), then
            specify a comma-separated list of projects to share the reservation
            with. List projects using project IDs or project numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute commitments create

        $ gcloud beta compute commitments create
```

### gcloud compute commitments create-license

Adapted (not in the official docs): in this help text, the `create-license` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute commitments create-license - create Compute Engine
        license-based commitments

SYNOPSIS
    gcloud compute commitments create-license COMMITMENT --amount=AMOUNT
        --license=LICENSE --plan=PLAN [--cores-per-license=CORES_PER_LICENSE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create Compute Engine license-based commitments.

EXAMPLES
    To create a commitment called commitment-1 in the us-central1 region with
    36-month plan, sles-sap-12 license, 1-2 cores, run:

        $ gcloud compute commitments create-license commitment-1 \
            --plan=36-month \
            --license=https://www.googleapis.com/compute/v1/projects/suse-sap-cloud/global/licenses/sles-sap-12 --region=us-central1 \
            --amount=1 --cores-per-license=1-2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     COMMITMENT
        Name of the commitment to create.

REQUIRED FLAGS
     --amount=AMOUNT
        Total number of licenses to purchase for the commitment, formatted as a
        positive integer. Defines the quantity of the specified license type to
        reserve and bill against the selected commitment plan.

     --license=LICENSE
        Fully qualified URI of the applicable license to associate with the
        license commitment. This string specifies the exact Compute Engine
        license resource path required for the commitment. For example:
        https://www.googleapis.com/compute/v1/projects/suse-sap-cloud/global/licenses/sles-sap-12.

        The supplied value must correctly format the resource path and point to
        a valid, existing software or operating system license.

     --plan=PLAN
        Duration of the commitment. PLAN must be one of: 12-month, 36-month.

OPTIONAL FLAGS
     --cores-per-license=CORES_PER_LICENSE
        Core range of the instance. Must be one of: 1-2, 3-4, 5+. Required for
        SAP licenses.

     --region=REGION
        Region of the commitment to create. If not specified, you might be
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute commitments create-license

        $ gcloud beta compute commitments create-license
```

### gcloud compute commitments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute commitments describe - describe a Compute Engine commitment

SYNOPSIS
    gcloud compute commitments describe COMMITMENT [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute commitments describe displays all data associated with a
    Compute Engine resource-based commitment.

    Note that the memory capacity returned by this command is in MB (where 1 MB
    = 2^20 bytes, equivalent to MiB).

    In contrast, the gcloud compute commitments create command and the Web
    Console default to GB (where 1 GB = 2^30 bytes, equivalent to GiB). If you
    plan to repurchase commitments for your resources by using the Google Cloud
    console or the gcloud compute commitments create command, then don't reuse
    the memory numbers directly from the output of the describe command. Make
    sure to convert the memory amount to GB first. Otherwise, you end up
    purchasing a commitment for 1024 times the intended amount.

    Local SSD capacity, however, is consistently measured in GB across both
    describe and create commands.

EXAMPLES
    To describe the commitment called commitment-1 in the us-central1 region,
    run:

        $ gcloud compute commitments describe commitment-1 \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     COMMITMENT
        Name of the commitment to describe.

FLAGS
     --region=REGION
        Region of the commitment to describe. If not specified, you might be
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute commitments describe

        $ gcloud beta compute commitments describe
```

### gcloud compute commitments list

```text
NAME
    gcloud compute commitments list - list Compute Engine commitments

SYNOPSIS
    gcloud compute commitments list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--regions=REGION,[REGION,...]] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Compute Engine commitments.

EXAMPLES
    To list commitments, run:

        $ gcloud compute commitments list

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     --regions=REGION,[REGION,...]
        If provided, only resources from the given regions are queried.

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

        $ gcloud alpha compute commitments list

        $ gcloud beta compute commitments list
```

### gcloud compute commitments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute commitments update - update Compute Engine commitments

SYNOPSIS
    gcloud compute commitments update COMMITMENT [--auto-renew]
        [--custom-end-time=CUSTOM_END_TIME] [--plan=PLAN] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update Compute Engine commitments.

EXAMPLES
    To enable auto renewal on a commitment called commitment-1 in the
    us-central1 region, run:

        $ gcloud compute commitments update commitment-1 --auto-renew \
            --region=us-central1 \
            --project=PROJECT_ID

    To disable auto renewal on a commitment called commitment-1 in the
    us-central1 region, run:

        $ gcloud compute commitments update commitment-1 --no-auto-renew \
            --region=us-central1 \
            --project=PROJECT_ID

    To upgrade the term of a commitment called commitment-1 from 12-month to
    36-month, in the us-central1 region, run:

        $ gcloud compute commitments update commitment-1 --plan=36-month \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     COMMITMENT
        Name of the commitment to update.

FLAGS
     --auto-renew
        Automatic renewal configuration for the compute commitment. When set,
        the commitment automatically renews for another identical term upon
        expiration. If omitted for new commitments, the commitment expires at
        the end of its term. For existing commitments, omitting this flag
        leaves the setting unchanged (use --no-auto-renew to disable
        auto-renewal).

     --custom-end-time=CUSTOM_END_TIME
        Exact future expiration timestamp for the commitment, formatted as an
        RFC 3339 string (for example, 2027-12-31T23:59:59Z) or a date-only
        string (for example, 2027-12-31). Providing this value establishes a
        specific, tailored end date, extending the commitment's ongoing term
        directly to the provided boundary instead of relying on standard
        predefined time periods.

     --plan=PLAN
        Duration of the commitment. PLAN must be (only one value is supported):
        36-month.

     --region=REGION
        Region of the commitment to update. If not specified, you might be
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute commitments update

        $ gcloud beta compute commitments update
```

### gcloud beta compute commitments create

```text
NAME
    gcloud beta compute commitments create - create Compute Engine commitments

SYNOPSIS
    gcloud beta compute commitments create COMMITMENT --plan=PLAN
        (--resources=[local-ssd=LOCAL-SSD],[memory=MEMORY],[vcpu=VCPU]
          --resources-accelerator=[count=COUNT],[type=TYPE]) [--auto-renew]
        [--custom-end-time=CUSTOM_END_TIME]
        [--merge-source-commitments=MERGE_SOURCE_COMMITMENTS] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--split-source-commitment=SPLIT_SOURCE_COMMITMENT]
        [--type=TYPE; default="general-purpose"]
        [--existing-reservation=[name=NAME],[zone=ZONE]
          | --reservations-from-file=PATH_TO_FILE | [--reservation=RESERVATION
          : --reservation-sharing-policy=RESERVATION_SHARING_POLICY
          --reservation-zone=RESERVATION_ZONE
          --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[interface=INTERFACE],[size=SIZE]
          --machine-type=MACHINE_TYPE
          --maintenance-interval=MAINTENANCE_INTERVAL
          --min-cpu-platform=MIN_CPU_PLATFORM --require-specific-reservation
          --resource-policies=[KEY=VALUE,...] --vm-count=VM_COUNT
          --share-setting=SHARE_SETTING
          --share-with=SHARE_WITH,[SHARE_WITH,...]]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute commitments create-license

```text
NAME
    gcloud beta compute commitments create-license - create Compute Engine
        license-based commitments

SYNOPSIS
    gcloud beta compute commitments create-license COMMITMENT --amount=AMOUNT
        --license=LICENSE --plan=PLAN [--cores-per-license=CORES_PER_LICENSE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute commitments describe

```text
NAME
    gcloud beta compute commitments describe - describe a Compute Engine
        commitment

SYNOPSIS
    gcloud beta compute commitments describe COMMITMENT [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute commitments list

```text
NAME
    gcloud beta compute commitments list - list Compute Engine commitments

SYNOPSIS
    gcloud beta compute commitments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute commitments update

```text
NAME
    gcloud beta compute commitments update - update Compute Engine commitments

SYNOPSIS
    gcloud beta compute commitments update COMMITMENT [--auto-renew]
        [--custom-end-time=CUSTOM_END_TIME] [--plan=PLAN] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute commitments update-reservations

Adapted (not in the official docs): in this help text, the `update-reservations` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute commitments update-reservations - update the resource
        shape of reservations within the commitment

SYNOPSIS
    gcloud beta compute commitments update-reservations COMMITMENT
        [--region=REGION]
        [--reservations-from-file=PATH_TO_FILE
          | [--dest-reservation=[machine-type=MACHINE-TYPE],
          [min-cpu-platform=MIN-CPU-PLATFORM],
          [require-specific-reservation=REQUIRE-SPECIFIC-RESERVATION],
          [reservation=RESERVATION],
          [reservation-zone=RESERVATION-ZONE],[vm-count=VM-COUNT]
          --source-reservation=[machine-type=MACHINE-TYPE],
          [min-cpu-platform=MIN-CPU-PLATFORM],
          [require-specific-reservation=REQUIRE-SPECIFIC-RESERVATION],
          [reservation=RESERVATION],
          [reservation-zone=RESERVATION-ZONE],[vm-count=VM-COUNT]
          : --dest-accelerator=[count=COUNT],[type=TYPE]
          --dest-local-ssd=[interface=INTERFACE],[size=SIZE]
          --dest-share-setting=DEST_SHARE_SETTING
          --dest-share-with=SHARE_WITH,[SHARE_WITH,...]
          --source-accelerator=[count=COUNT],[type=TYPE]
          --source-local-ssd=[interface=INTERFACE],[size=SIZE]
          --source-share-setting=SOURCE_SHARE_SETTING
          --source-share-with=SHARE_WITH,[SHARE_WITH,...]]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update reservations of the commitment called commitment-1 in the
    us-central1 region with values from reservations.yaml, run:

        $ gcloud beta compute commitments update-reservations commitment-1 \
            --reservations-from-file=reservations.yaml \
            --project=PROJECT_ID

    For detailed examples, please refer to
    https://cloud.google.com/compute/docs/instances/reserving-zonal-resources#modifying_reservations_that_are_attached_to_commitments
```

### gcloud alpha compute commitments calculate-cancellation-fee

Adapted (not in the official docs): in this help text, the `calculate-cancellation-fee` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute commitments calculate-cancellation-fee - calculate the
        cancellation fee for a Compute Engine commitment

SYNOPSIS
    gcloud alpha compute commitments calculate-cancellation-fee COMMITMENT
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To calculate the cancellation fee for the commitment called commitment-1 in
    the us-central1 region, run:

        $ gcloud alpha compute commitments calculate-cancellation-fee \
            commitment-1 --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha compute commitments create

```text
NAME
    gcloud alpha compute commitments create - create Compute Engine commitments

SYNOPSIS
    gcloud alpha compute commitments create COMMITMENT --plan=PLAN
        (--resources=[local-ssd=LOCAL-SSD],[memory=MEMORY],[vcpu=VCPU]
          --resources-accelerator=[count=COUNT],[type=TYPE]) [--auto-renew]
        [--custom-end-time=CUSTOM_END_TIME]
        [--merge-source-commitments=MERGE_SOURCE_COMMITMENTS] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--split-source-commitment=SPLIT_SOURCE_COMMITMENT]
        [--type=TYPE; default="general-purpose"]
        [--existing-reservation=[name=NAME],[zone=ZONE]
          | --reservations-from-file=PATH_TO_FILE | [--reservation=RESERVATION
          : --reservation-sharing-policy=RESERVATION_SHARING_POLICY
          --reservation-zone=RESERVATION_ZONE
          --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[interface=INTERFACE],[size=SIZE]
          --machine-type=MACHINE_TYPE
          --maintenance-interval=MAINTENANCE_INTERVAL
          --min-cpu-platform=MIN_CPU_PLATFORM --require-specific-reservation
          --resource-policies=[KEY=VALUE,...] --vm-count=VM_COUNT
          --share-setting=SHARE_SETTING
          --share-with=SHARE_WITH,[SHARE_WITH,...]]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute commitments create-license

```text
NAME
    gcloud alpha compute commitments create-license - create Compute Engine
        license-based commitments

SYNOPSIS
    gcloud alpha compute commitments create-license COMMITMENT --amount=AMOUNT
        --license=LICENSE --plan=PLAN [--cores-per-license=CORES_PER_LICENSE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute commitments describe

```text
NAME
    gcloud alpha compute commitments describe - describe a Compute Engine
        commitment

SYNOPSIS
    gcloud alpha compute commitments describe COMMITMENT [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute commitments list

```text
NAME
    gcloud alpha compute commitments list - list Compute Engine commitments

SYNOPSIS
    gcloud alpha compute commitments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute commitments test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute commitments test-iam-permissions - test IAM
        permissions for a Compute Engine commitment

SYNOPSIS
    gcloud alpha compute commitments test-iam-permissions
        (COMMITMENT : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'compute.commitments.get' permission on a
    commitment, run:

        $ gcloud alpha compute commitments test-iam-permissions \
            my-commitment --region=us-central1 \
            --permissions=compute.commitments.get \
            --project=PROJECT_ID
```

### gcloud alpha compute commitments update

```text
NAME
    gcloud alpha compute commitments update - update Compute Engine commitments

SYNOPSIS
    gcloud alpha compute commitments update COMMITMENT [--auto-renew]
        [--custom-end-time=CUSTOM_END_TIME] [--plan=PLAN] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute commitments update-reservations

```text
NAME
    gcloud alpha compute commitments update-reservations - update the resource
        shape of reservations within the commitment

SYNOPSIS
    gcloud alpha compute commitments update-reservations COMMITMENT
        [--region=REGION]
        [--reservations-from-file=PATH_TO_FILE
          | [--dest-reservation=[machine-type=MACHINE-TYPE],
          [min-cpu-platform=MIN-CPU-PLATFORM],
          [require-specific-reservation=REQUIRE-SPECIFIC-RESERVATION],
          [reservation=RESERVATION],
          [reservation-zone=RESERVATION-ZONE],[vm-count=VM-COUNT]
          --source-reservation=[machine-type=MACHINE-TYPE],
          [min-cpu-platform=MIN-CPU-PLATFORM],
          [require-specific-reservation=REQUIRE-SPECIFIC-RESERVATION],
          [reservation=RESERVATION],
          [reservation-zone=RESERVATION-ZONE],[vm-count=VM-COUNT]
          : --dest-accelerator=[count=COUNT],[type=TYPE]
          --dest-local-ssd=[interface=INTERFACE],[size=SIZE]
          --dest-share-setting=DEST_SHARE_SETTING
          --dest-share-with=SHARE_WITH,[SHARE_WITH,...]
          --source-accelerator=[count=COUNT],[type=TYPE]
          --source-local-ssd=[interface=INTERFACE],[size=SIZE]
          --source-share-setting=SOURCE_SHARE_SETTING
          --source-share-with=SHARE_WITH,[SHARE_WITH,...]]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute commitments create` | `COMMITMENT` | POSITIONAL ARGUMENTS | Name of the commitment to create. |
| `gcloud compute commitments create` | `--plan=PLAN` | REQUIRED FLAGS | Duration of the commitment. |
| `gcloud compute commitments create` | `--resources=[local-ssd=LOCAL-SSD],[memory=MEMORY],[vcpu=VCPU]` | REQUIRED FLAGS | Resources to be included in the commitment. |
| `gcloud compute commitments create` | `--resources-accelerator=[count=COUNT],[type=TYPE]` | REQUIRED FLAGS | Manage the configuration of the type and number of accelerator cards to include in the commitment. count The number of accelerators to include. type The specific type (e.g. nvidia-tesla-k80 for NVIDIA Tesla K80) of the accelerator. |
| `gcloud compute commitments create` | `--auto-renew` | OPTIONAL FLAGS | Automatic renewal configuration for the compute commitment. |
| `gcloud compute commitments create` | `--custom-end-time=CUSTOM_END_TIME` | OPTIONAL FLAGS | Exact future expiration timestamp for the commitment, formatted as an RFC 3339 string (for example, 2027-12-31T23:59:59Z) or a date-only string (for example, 2027-12-31). |
| `gcloud compute commitments create` | `--merge-source-commitments=MERGE_SOURCE_COMMITMENTS` | OPTIONAL FLAGS | Creates the new commitment by merging the specified source commitments and combining their resources. |
| `gcloud compute commitments create` | `--region=REGION` | OPTIONAL FLAGS | Region of the commitment to create. |
| `gcloud compute commitments create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | Resource manager tags to be bound to the commitment. |
| `gcloud compute commitments create` | `--split-source-commitment=SPLIT_SOURCE_COMMITMENT` | OPTIONAL FLAGS | Creates the new commitment by splitting the specified source commitment and redistributing the specified resources. |
| `gcloud compute commitments create` | `--type=TYPE` | OPTIONAL FLAGS | Type of commitment. memory-optimized indicates that the commitment is for memory-optimized VMs. Default: "general-purpose". |
| `gcloud compute commitments create` | `--existing-reservation=[name=NAME],[zone=ZONE]` | OPTIONAL FLAGS | Details of the existing on-demand reservation or auto-created future reservation that you want to attach to your commitment. |
| `gcloud compute commitments create` | `--reservations-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a YAML file of multiple reservations' configuration. |
| `gcloud compute commitments create` | `--reservation=RESERVATION` | OPTIONAL FLAGS | Name of the reservation to operate on. |
| `gcloud compute commitments create` | `--reservation-zone=RESERVATION_ZONE` | OPTIONAL FLAGS | Zone of the reservation to operate on. |
| `gcloud compute commitments create` | `--accelerator=[count=COUNT],[type=TYPE]` | OPTIONAL FLAGS | Manage the configuration of the type and number of accelerator cards attached. count The number of accelerators to attach to each instance in the reservation. type The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80) of accelerator to attach to instances in the reservation. |
| `gcloud compute commitments create` | `--local-ssd=[interface=INTERFACE],[size=SIZE]` | OPTIONAL FLAGS | Manage the size and the interface of local SSD to use. |
| `gcloud compute commitments create` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | Name of the predefined or custom machine type to reserve (for example, n2-standard-4). |
| `gcloud compute commitments create` | `--min-cpu-platform=MIN_CPU_PLATFORM` | OPTIONAL FLAGS | Optional minimum CPU platform of the reservation to create. |
| `gcloud compute commitments create` | `--require-specific-reservation` | OPTIONAL FLAGS | Indicates whether the reservation can be consumed by VMs with "any reservation" defined. |
| `gcloud compute commitments create` | `--resource-policies=[KEY=VALUE,...]` | OPTIONAL FLAGS | The resource policies to include in this reservation. |
| `gcloud compute commitments create` | `--vm-count=VM_COUNT` | OPTIONAL FLAGS | The number of VM instances that are allocated to this reservation. |
| `gcloud compute commitments create` | `--share-setting=SHARE_SETTING` | OPTIONAL FLAGS | The projects that can use the reservation. |
| `gcloud compute commitments create` | `--share-with=SHARE_WITH,[SHARE_WITH,...]` | OPTIONAL FLAGS | If this reservation is shared (--share-setting=projects), then specify a comma-separated list of projects to share the reservation with. |
| `gcloud compute commitments create-license` | `COMMITMENT` | POSITIONAL ARGUMENTS | Name of the commitment to create. |
| `gcloud compute commitments create-license` | `--amount=AMOUNT` | REQUIRED FLAGS | Total number of licenses to purchase for the commitment, formatted as a positive integer. |
| `gcloud compute commitments create-license` | `--license=LICENSE` | REQUIRED FLAGS | Fully qualified URI of the applicable license to associate with the license commitment. |
| `gcloud compute commitments create-license` | `--plan=PLAN` | REQUIRED FLAGS | Duration of the commitment. |
| `gcloud compute commitments create-license` | `--cores-per-license=CORES_PER_LICENSE` | OPTIONAL FLAGS | Core range of the instance. |
| `gcloud compute commitments create-license` | `--region=REGION` | OPTIONAL FLAGS | Region of the commitment to create. |
| `gcloud compute commitments describe` | `COMMITMENT` | POSITIONAL ARGUMENTS | Name of the commitment to describe. |
| `gcloud compute commitments describe` | `--region=REGION` | FLAGS | Region of the commitment to describe. |
| `gcloud compute commitments list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute commitments list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute commitments list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute commitments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute commitments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute commitments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute commitments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute commitments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute commitments update` | `COMMITMENT` | POSITIONAL ARGUMENTS | Name of the commitment to update. |
| `gcloud compute commitments update` | `--auto-renew` | FLAGS | Automatic renewal configuration for the compute commitment. |
| `gcloud compute commitments update` | `--custom-end-time=CUSTOM_END_TIME` | FLAGS | Exact future expiration timestamp for the commitment, formatted as an RFC 3339 string (for example, 2027-12-31T23:59:59Z) or a date-only string (for example, 2027-12-31). |
| `gcloud compute commitments update` | `--plan=PLAN` | FLAGS | Duration of the commitment. |
| `gcloud compute commitments update` | `--region=REGION` | FLAGS | Region of the commitment to update. |
| `gcloud beta compute commitments update-reservations` | `COMMITMENT` | POSITIONAL ARGUMENTS | Name of the commitment to update reservation. |
| `gcloud beta compute commitments update-reservations` | `--region=REGION` | FLAGS | Region of the commitment to update reservation. |
| `gcloud beta compute commitments update-reservations` | `--reservations-from-file=PATH_TO_FILE` | FLAGS | Path to a YAML file of two reservations' configuration. |
| `gcloud beta compute commitments update-reservations` | `--dest-reservation=[machine-type=MACHINE-TYPE],[min-cpu-platform=MIN-CPU-PLATFORM],[require-specific-reservation=REQUIRE-SPECIFIC-RESERVATION],[reservation=RESERVATION],[reservation-zone=RESERVATION-ZONE],[vm-count=VM-COUNT]` | FLAGS | destination reservation configuration. reservation Name of the destination reservation to operate on. reservation-zone Zone of the destination reservation to operate on. vm-count The number of VM instances that are allocated to this reservation. |
| `gcloud beta compute commitments update-reservations` | `--source-reservation=[machine-type=MACHINE-TYPE],[min-cpu-platform=MIN-CPU-PLATFORM],[require-specific-reservation=REQUIRE-SPECIFIC-RESERVATION],[reservation=RESERVATION],[reservation-zone=RESERVATION-ZONE],[vm-count=VM-COUNT]` | FLAGS | source reservation configuration. reservation Name of the source reservation to operate on. reservation-zone Zone of the source reservation to operate on. vm-count The number of VM instances that are allocated to this reservation. |
| `gcloud beta compute commitments update-reservations` | `--dest-accelerator=[count=COUNT],[type=TYPE]` | FLAGS | Manage the configuration of the type and number of accelerator cards attached. count The number of accelerators to attach to each instance in the reservation. type The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80) of accelerator to attach to instances in the reservation. |
| `gcloud beta compute commitments update-reservations` | `--dest-local-ssd=[interface=INTERFACE],[size=SIZE]` | FLAGS | Manage the size and the interface of local SSD to use. |
| `gcloud beta compute commitments update-reservations` | `--dest-share-setting=DEST_SHARE_SETTING` | FLAGS | The projects that can use the reservation. |
| `gcloud beta compute commitments update-reservations` | `--dest-share-with=SHARE_WITH,[SHARE_WITH,...]` | FLAGS | If this reservation is shared (--share-setting=projects), then specify a comma-separated list of projects to share the reservation with. |
| `gcloud beta compute commitments update-reservations` | `--source-accelerator=[count=COUNT],[type=TYPE]` | FLAGS | Manage the configuration of the type and number of accelerator cards attached. count The number of accelerators to attach to each instance in the reservation. type The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80) of accelerator to attach to instances in the reservation. |
| `gcloud beta compute commitments update-reservations` | `--source-local-ssd=[interface=INTERFACE],[size=SIZE]` | FLAGS | Manage the size and the interface of local SSD to use. |
| `gcloud beta compute commitments update-reservations` | `--source-share-setting=SOURCE_SHARE_SETTING` | FLAGS | The projects that can use the reservation. |
| `gcloud beta compute commitments update-reservations` | `--source-share-with=SHARE_WITH,[SHARE_WITH,...]` | FLAGS | If this reservation is shared (--share-setting=projects), then specify a comma-separated list of projects to share the reservation with. |
| `gcloud alpha compute commitments calculate-cancellation-fee` | `COMMITMENT` | POSITIONAL ARGUMENTS | Name of the commitment to calculate cancellation fee. |
| `gcloud alpha compute commitments calculate-cancellation-fee` | `--region=REGION` | FLAGS | Region of the commitment to calculate cancellation fee. |
| `gcloud alpha compute commitments test-iam-permissions` | `COMMITMENT` | POSITIONAL ARGUMENTS | ID of the commitment or fully qualified identifier for the commitment. |
| `gcloud alpha compute commitments test-iam-permissions` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud alpha compute commitments test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | The permissions to test. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `calculate-cancellation-fee` / `create` / `create-license` / `update` / `update-reservations` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute commitments list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute commitments list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/commitments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
