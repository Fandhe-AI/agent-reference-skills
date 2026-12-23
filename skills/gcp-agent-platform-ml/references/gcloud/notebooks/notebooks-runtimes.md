---
source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/runtimes
---

# gcloud notebooks runtimes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud notebooks runtimes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes create - request for creating an runtime

SYNOPSIS
    gcloud notebooks runtimes create (RUNTIME : --location=LOCATION)
        (--runtime-access-type=RUNTIME_ACCESS_TYPE
          --runtime-owner=RUNTIME_OWNER)
        (--runtime-type=RUNTIME_TYPE | [--machine-type=MACHINE_TYPE
          : --interface=INTERFACE --mode=MODE --source=SOURCE --type=TYPE])
        [--async]
        [--custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH
          --idle-shutdown-timeout=IDLE_SHUTDOWN_TIMEOUT
          --install-gpu-driver=INSTALL_GPU_DRIVER
          --post-startup-script=POST_STARTUP_SCRIPT
          --post-startup-script-behavior=POST_STARTUP_SCRIPT_BEHAVIOR]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for creating notebook runtimes.

EXAMPLES
    To create a runtime, run:

        $ gcloud notebooks runtimes create example-runtime \
            --runtime-access-type=SINGLE_USER \
            --runtime-owner=example@example.com \
            --machine-type=n1-standard-4 --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

REQUIRED FLAGS
     At least one of these must be specified:

       --runtime-access-type=RUNTIME_ACCESS_TYPE
          access type

       --runtime-owner=RUNTIME_OWNER
          runtime owner

     Exactly one of these must be specified:

       --runtime-type=RUNTIME_TYPE
          runtime type

       Or at least one of these can be specified:

         --machine-type=MACHINE_TYPE
            machine type

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --interface=INTERFACE
            runtime interface

         --mode=MODE
            runtime mode

         --source=SOURCE
            runtime source

         --type=TYPE
            runtime type

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH
        custom gpu driver path

     --idle-shutdown-timeout=IDLE_SHUTDOWN_TIMEOUT
        idle shutdown timeout

     --install-gpu-driver=INSTALL_GPU_DRIVER
        install gpu driver

     --post-startup-script=POST_STARTUP_SCRIPT
        post startup script

     --post-startup-script-behavior=POST_STARTUP_SCRIPT_BEHAVIOR
        post startup script behavior

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud notebooks runtimes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes delete - request for deleting runtimes

SYNOPSIS
    gcloud notebooks runtimes delete (RUNTIME : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for deleting notebook runtimes.

EXAMPLES
    To delete a runtime, run:

        $ gcloud notebooks runtimes delete example-runtime \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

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
```

### gcloud notebooks runtimes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes describe - request for describing runtimes

SYNOPSIS
    gcloud notebooks runtimes describe (RUNTIME : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for describing notebook runtimes.

EXAMPLES
    To describe a runtime, run:

        $ gcloud notebooks runtimes describe example-runtime \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud notebooks runtimes diagnose

Adapted (not in the official docs): in this help text, the `diagnose` example names the target project with the `PROJECT_ID` placeholder; the `--gcs-bucket` description of `diagnose` names the Cloud Storage permission `storage.objects.create` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes diagnose - request for diagnose runtimes

SYNOPSIS
    gcloud notebooks runtimes diagnose (RUNTIME : --location=LOCATION)
        --gcs-bucket=GCS_BUCKET [--async] [--enable-copy-home-files]
        [--enable-packet-capture] [--enable-repair]
        [--relative-path=RELATIVE_PATH] [--timeout-minutes=TIMEOUT_MINUTES]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for diagnose notebook runtimes.

EXAMPLES
    To diagnose an runtime, run:

        $ gcloud notebooks runtimes diagnose example-runtime \
          --location=us-central1 --gcs-bucket=gs://example-bucket \
          --project=PROJECT_ID

    To diagnose an runtime with a relative path:

        $ gcloud notebooks runtimes diagnose example-runtime \
          --location=us-central1 --gcs-bucket=gs://example-bucket \
          --relative-path=logs \
          --project=PROJECT_ID

    To diagnose an runtime, with packet capture:

        $ gcloud notebooks runtimes diagnose example-runtime \
          --location=us-central1 --gcs-bucket=gs://example-bucket \
          --enable-packet-capture \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

REQUIRED FLAGS
     --gcs-bucket=GCS_BUCKET
        The Cloud Storage bucket where the log files generated from the
        diagnose command will be stored. Permission to write objects to the bucket (storage.objects.create)
        must be given to project's service account or user credential. Format:
        gs://{gcs_bucket}

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --enable-copy-home-files
        Enables flag to copy all /home/jupyter folder contents

     --enable-packet-capture
        Enables flag to capture packets from the runtime for 30 seconds

     --enable-repair
        Enables flag to repair service for runtime

     --relative-path=RELATIVE_PATH
        Defines the relative storage path in the Cloud Storage bucket where the
        diagnostic logs will be written. Default path will be the root
        directory of the Cloud Storage bucketFormat of full path:
        gs://{gcs_bucket}/{relative_path}/

     --timeout-minutes=TIMEOUT_MINUTES
        Maximum amount of time in minutes before the operation times out

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud notebooks runtimes list

```text
NAME
    gcloud notebooks runtimes list - request for listing runtimes

SYNOPSIS
    gcloud notebooks runtimes list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for listing runtimes.

EXAMPLES
    To list runtimes in a particular location, run:

        $ gcloud notebooks runtimes list --location=us-central1

FLAGS
     Location resource - Location of this runtime. For example, us-central1-a
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property notebooks/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property notebooks/location.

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
```

### gcloud notebooks runtimes migrate

Adapted (not in the official docs): in this help text, the `migrate` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes migrate - request for migrating runtimes

SYNOPSIS
    gcloud notebooks runtimes migrate (RUNTIME : --location=LOCATION) [--async]
        [--post-startup-script-option=POST_STARTUP_SCRIPT_OPTION;
          default="POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED"]
        [--service-account=SERVICE_ACCOUNT]
        [--network=NETWORK [--subnet=SUBNET : --subnet-region=SUBNET_REGION]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for migrating notebook runtimes.

EXAMPLES
    To migrate a runtime, run:

        $ gcloud notebooks runtimes migrate example-runtime \
          --location=us-central1 \
          --project=PROJECT_ID

    To migrate a runtime with a new custom network, run:

        $ gcloud notebooks runtimes migrate example-runtime \
          --location=us-central1 \
          --network=projects/PROJECT_ID/global/networks/example-network \
            --subnet=projects/PROJECT_ID/regions/us-central1/subnetworks/example-subnetwork \
            --project=PROJECT_ID

    To migrate a runtime and reuse the post-startup script, run:

        $ gcloud notebooks runtimes migrate example-runtime \
          --location=us-central1 \
          --post-startup-script-option=POST_STARTUP_SCRIPT_OPTION_RERUN \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --post-startup-script-option=POST_STARTUP_SCRIPT_OPTION; default="POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED"
        Specifies the behavior of post startup script during migration.
        POST_STARTUP_SCRIPT_OPTION must be one of:
        POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED,
        POST_STARTUP_SCRIPT_OPTION_SKIP, POST_STARTUP_SCRIPT_OPTION_RERUN.

     --service-account=SERVICE_ACCOUNT
        The service account to be included in the Compute Engine instance of
        the new Workbench Instance when the Runtime uses single user only mode
        for permission. If not specified, the Compute Engine default service
        account
        (https://cloud.google.com/compute/docs/access/service-accounts#default_service_account)
        is used. When the Runtime uses service account mode for permission, it
        will reuse the same service account, and this field must be empty.

     Network configs.

     Network resource - The name of the VPC that this instance is in. Format:
     projects/{project_id}/global/networks/{network_id}. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --network=NETWORK
        ID of the network or fully qualified identifier for the network.

        To set the network attribute:
        * provide the argument --network on the command line.

     Subnetwork resource - The name of the subnet that this instance is in.
     Format:
     projects/{project_id}/regions/{region}/subnetworks/{subnetwork_id}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --subnet on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --subnet=SUBNET
        ID of the subnetwork or fully qualified identifier for the subnetwork.

        To set the subnet attribute:
        * provide the argument --subnet on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --subnet-region=SUBNET_REGION
        Google Cloud region of this subnetwork
        https://cloud.google.com/compute/docs/regions-zones/#locations.

        To set the subnet-region attribute:
        * provide the argument --subnet on the command line with a fully
          specified name;
        * provide the argument --subnet-region on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud notebooks runtimes reset

Adapted (not in the official docs): in this help text, the `reset` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes reset - request for resetting runtimes

SYNOPSIS
    gcloud notebooks runtimes reset (RUNTIME : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for resetting notebook runtimes.

EXAMPLES
    To reset a runtime, run:

        $ gcloud notebooks runtimes reset example-runtime \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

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
```

### gcloud notebooks runtimes start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes start - request for starting runtimes

SYNOPSIS
    gcloud notebooks runtimes start (RUNTIME : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for starting notebook runtimes.

EXAMPLES
    To start a runtime, run:

        $ gcloud notebooks runtimes start example-runtime \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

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
```

### gcloud notebooks runtimes stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes stop - request for stopping runtimes

SYNOPSIS
    gcloud notebooks runtimes stop (RUNTIME : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for stopping notebook runtimes.

EXAMPLES
    To stop a runtime, run:

        $ gcloud notebooks runtimes stop example-runtime \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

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
```

### gcloud notebooks runtimes switch

Adapted (not in the official docs): in this help text, the `switch` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks runtimes switch - request for switching runtimes

SYNOPSIS
    gcloud notebooks runtimes switch (RUNTIME : --location=LOCATION) [--async]
        [--machine-type=MACHINE_TYPE]
        [--accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for switching notebook runtimes.

EXAMPLES
    To switch a runtime, run:

        $ gcloud notebooks runtimes switch example-runtime \
          --machine-type=n1-standard-4 \
          --project=PROJECT_ID \
          --location=LOCATION

POSITIONAL ARGUMENTS
     Runtime resource - User-defined unique name of this runtime. The runtime
     name must be 1 to 63 characters long and contain only lowercase letters,
     numeric characters, and dashes. The first character must be a lowercase
     letter and the last character cannot be a dash. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the runtime attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location of this runtime
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument runtime on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --machine-type=MACHINE_TYPE
        machine type

     --accelerator-core-count=ACCELERATOR_CORE_COUNT
        Count of cores of this accelerator.

     --accelerator-type=ACCELERATOR_TYPE
        Type of this accelerator. ACCELERATOR_TYPE must be one of:
        NVIDIA_TESLA_A100, NVIDIA_TESLA_K80, NVIDIA_TESLA_P100,
        NVIDIA_TESLA_V100, NVIDIA_TESLA_P4, NVIDIA_TESLA_T4,
        NVIDIA_TESLA_T4_VWS, NVIDIA_TESLA_P100_VWS, NVIDIA_TESLA_P4_VWS,
        TPU_V2, TPU_V3.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud notebooks runtimes create` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes create` | `--runtime-access-type=RUNTIME_ACCESS_TYPE` | REQUIRED FLAGS | access type |
| `gcloud notebooks runtimes create` | `--runtime-owner=RUNTIME_OWNER` | REQUIRED FLAGS | runtime owner |
| `gcloud notebooks runtimes create` | `--runtime-type=RUNTIME_TYPE` | REQUIRED FLAGS | runtime type |
| `gcloud notebooks runtimes create` | `--machine-type=MACHINE_TYPE` | REQUIRED FLAGS | machine type |
| `gcloud notebooks runtimes create` | `--interface=INTERFACE` | REQUIRED FLAGS | runtime interface |
| `gcloud notebooks runtimes create` | `--mode=MODE` | REQUIRED FLAGS | runtime mode |
| `gcloud notebooks runtimes create` | `--source=SOURCE` | REQUIRED FLAGS | runtime source |
| `gcloud notebooks runtimes create` | `--type=TYPE` | REQUIRED FLAGS | runtime type |
| `gcloud notebooks runtimes create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes create` | `--custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH` | OPTIONAL FLAGS | custom gpu driver path |
| `gcloud notebooks runtimes create` | `--idle-shutdown-timeout=IDLE_SHUTDOWN_TIMEOUT` | OPTIONAL FLAGS | idle shutdown timeout |
| `gcloud notebooks runtimes create` | `--install-gpu-driver=INSTALL_GPU_DRIVER` | OPTIONAL FLAGS | install gpu driver |
| `gcloud notebooks runtimes create` | `--post-startup-script=POST_STARTUP_SCRIPT` | OPTIONAL FLAGS | post startup script |
| `gcloud notebooks runtimes create` | `--post-startup-script-behavior=POST_STARTUP_SCRIPT_BEHAVIOR` | OPTIONAL FLAGS | post startup script behavior |
| `gcloud notebooks runtimes delete` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes describe` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes diagnose` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes diagnose` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes diagnose` | `--gcs-bucket=GCS_BUCKET` | REQUIRED FLAGS | The Cloud Storage bucket where the log files generated from the diagnose command will be stored. |
| `gcloud notebooks runtimes diagnose` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes diagnose` | `--enable-copy-home-files` | OPTIONAL FLAGS | Enables flag to copy all /home/jupyter folder contents |
| `gcloud notebooks runtimes diagnose` | `--enable-packet-capture` | OPTIONAL FLAGS | Enables flag to capture packets from the runtime for 30 seconds |
| `gcloud notebooks runtimes diagnose` | `--enable-repair` | OPTIONAL FLAGS | Enables flag to repair service for runtime |
| `gcloud notebooks runtimes diagnose` | `--relative-path=RELATIVE_PATH` | OPTIONAL FLAGS | Defines the relative storage path in the Cloud Storage bucket where the diagnostic logs will be written. |
| `gcloud notebooks runtimes diagnose` | `--timeout-minutes=TIMEOUT_MINUTES` | OPTIONAL FLAGS | Maximum amount of time in minutes before the operation times out |
| `gcloud notebooks runtimes list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud notebooks runtimes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud notebooks runtimes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud notebooks runtimes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud notebooks runtimes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud notebooks runtimes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud notebooks runtimes migrate` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes migrate` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes migrate` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes migrate` | `--post-startup-script-option=POST_STARTUP_SCRIPT_OPTION` | FLAGS | Specifies the behavior of post startup script during migration. Default: "POST\_STARTUP\_SCRIPT\_OPTION\_UNSPECIFIED". |
| `gcloud notebooks runtimes migrate` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The service account to be included in the Compute Engine instance of the new Workbench Instance when the Runtime uses single user only mode for permission. |
| `gcloud notebooks runtimes migrate` | `--network=NETWORK` | FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud notebooks runtimes migrate` | `--subnet=SUBNET` | FLAGS | ID of the subnetwork or fully qualified identifier for the subnetwork. |
| `gcloud notebooks runtimes migrate` | `--subnet-region=SUBNET_REGION` | FLAGS | Google Cloud region of this subnetwork https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes reset` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes reset` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes reset` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes start` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes start` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes start` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes stop` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes stop` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes stop` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes switch` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud notebooks runtimes switch` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this runtime https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks runtimes switch` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks runtimes switch` | `--machine-type=MACHINE_TYPE` | FLAGS | machine type |
| `gcloud notebooks runtimes switch` | `--accelerator-core-count=ACCELERATOR_CORE_COUNT` | FLAGS | Count of cores of this accelerator. |
| `gcloud notebooks runtimes switch` | `--accelerator-type=ACCELERATOR_TYPE` | FLAGS | Type of this accelerator. |

## Notes

- Removed in Google Cloud CLI 595.0.0: the release notes say "Removed gcloud notebooks runtimes, gcloud notebooks instances and gcloud notebooks environments command groups. User-managed and Google-managed notebooks (Notebooks API v1) have reached end of life. Use gcloud workbench instances instead." (https://docs.cloud.google.com/sdk/docs/release-notes, retrieved 2026-12-23). This page keeps the help of 593.0.0 for older versions only; do not start new work with these commands.
- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `diagnose` / `migrate` / `reset` / `start` / `stop` / `switch` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: the `--gcs-bucket` description of `gcloud notebooks runtimes diagnose` in `gcloud help` says "storage.buckets.writer permissions must be given to project's service account or user credential". Cloud Storage has no IAM permission named `storage.buckets.writer` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14, lists the `storage.buckets.*` and `storage.objects.*` permissions); writing the log files to the bucket takes `storage.objects.create`, which is in, for example, Storage Object Creator (`roles/storage.objectCreator`) and Storage Legacy Bucket Writer (`roles/storage.legacyBucketWriter`). The help does not say which other permissions `diagnose` uses (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `example@google.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `example@example.com` for `example@google.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page says "On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed." and "Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says "On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs)." (https://docs.cloud.google.com/vertex-ai/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date). The successor is Workbench instances, which continue. `gcloud notebooks` calls the Notebooks API v1 (GA) or v1beta1 (alpha, beta) (`ApiVersionSelector` in `googlecloudsdk/api_lib/notebooks/util.py` of Google Cloud CLI 593.0.0); in the v1 Discovery document, `Runtime` is "The definition of a Runtime for a managed notebook instance." and `instances.migrate` "Migrates an existing User-Managed Notebook to Workbench Instances.". `gcloud workbench` calls v2 (`googlecloudsdk/api_lib/workbench/util.py`), the version of Workbench instances.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/runtimes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
