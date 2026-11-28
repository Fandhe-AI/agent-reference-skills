---
source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/instances
---

# gcloud notebooks instances (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud notebooks instances set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances set-iam-policy - set the IAM policy for an
        Instance

SYNOPSIS
    gcloud notebooks instances set-iam-policy (INSTANCE : --location=LOCATION)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud notebooks instances set-iam-policy sets the IAM policy for a
    Notebook instance given an instance ID and a JSON or YAML file that
    describes the IAM policy.

    Note: Setting the IAM policy for an Instance replaces existing IAM bindings
    for that account.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for policy file
    format and content details.

POSITIONAL ARGUMENTS
     Instance resource - The ID of the instance for which to display the IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

       --location=LOCATION
          The location of the notebook instance.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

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
    This command uses the notebooks/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/notebooks/docs/

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances set-iam-policy

        $ gcloud beta notebooks instances set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud notebooks instances get-iam-policy INSTANCE_ID \
    --location=us-central1-a \
    --project=PROJECT_ID
```

### gcloud notebooks instances start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances start - request for starting instances

SYNOPSIS
    gcloud notebooks instances start (INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for starting notebook instances.

EXAMPLES
    To start an instance, run:

        $ gcloud notebooks instances start example-instance \
          --location=us-central1-a \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - User-defined unique name of this instance. The
     instance name must be 1 to 63 characters long and contain only lowercase
     letters, numeric characters, and dashes. The first character must be a
     lowercase letter and the last character cannot be a dash. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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

       --location=LOCATION
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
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

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances start

        $ gcloud beta notebooks instances start
```

### gcloud notebooks instances stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances stop - request for stopping instances

SYNOPSIS
    gcloud notebooks instances stop (INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for stopping notebook instances.

EXAMPLES
    To stop an instance, run:

        $ gcloud notebooks instances stop example-instance \
          --location=us-central1-a \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - User-defined unique name of this instance. The
     instance name must be 1 to 63 characters long and contain only lowercase
     letters, numeric characters, and dashes. The first character must be a
     lowercase letter and the last character cannot be a dash. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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

       --location=LOCATION
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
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

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances stop

        $ gcloud beta notebooks instances stop
```

### gcloud notebooks instances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances update - request for updating instances

SYNOPSIS
    gcloud notebooks instances update (INSTANCE : --location=LOCATION)
        (--accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE
          --labels=[KEY=VALUE,...] --machine-type=MACHINE_TYPE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for updating notebook instances.

EXAMPLES
    To update machine type for an instance, run:

        $ gcloud notebooks instances update example-instance \
          --machine-type=n1-standard-8 --location=us-central1-a \
          --project=PROJECT_ID

    To update labels for an instance, run:

        $ gcloud notebooks instances update example-instance \
          --labels=k1=v1,k2=v2 --location=us-central1-a \
          --project=PROJECT_ID

    To update labels and accelerator cores, run:

        $ gcloud notebooks instances update example-instance \
          --labels=k1=v1,k2=v2 --accelerator-core-count=2 \
          --location=us-central1-a \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - User-defined unique name of this instance. The
     instance name must be 1 to 63 characters long and contain only lowercase
     letters, numeric characters, and dashes. The first character must be a
     lowercase letter and the last character cannot be a dash. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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

       --location=LOCATION
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

REQUIRED FLAGS
     At least one of these must be specified:

       --accelerator-core-count=ACCELERATOR_CORE_COUNT
          Count of cores of this accelerator.

       --accelerator-type=ACCELERATOR_TYPE
          Type of this accelerator. ACCELERATOR_TYPE must be one of:
          NVIDIA_TESLA_A100, NVIDIA_TESLA_K80, NVIDIA_TESLA_P100,
          NVIDIA_TESLA_V100, NVIDIA_TESLA_P4, NVIDIA_TESLA_T4,
          NVIDIA_TESLA_T4_VWS, NVIDIA_TESLA_P100_VWS, NVIDIA_TESLA_P4_VWS,
          TPU_V2, TPU_V3, NVIDIA_L4, NVIDIA_H100_80GB, NVIDIA_H100_MEGA_80GB.

       --labels=[KEY=VALUE,...]
          Labels to apply to this instance. These can be later modified by the
          setLabels method.

       --machine-type=MACHINE_TYPE
          The Compute Engine machine type.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances update

        $ gcloud beta notebooks instances update
```

### gcloud notebooks instances upgrade

Adapted (not in the official docs): in this help text, the `upgrade` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances upgrade - request for upgrading instances

SYNOPSIS
    gcloud notebooks instances upgrade (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for upgrading notebook instances.

EXAMPLES
    To upgrade an instance, run:

        $ gcloud notebooks instances upgrade example-instance \
          --location=us-central1-a \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - User-defined unique name of this instance. The
     instance name must be 1 to 63 characters long and contain only lowercase
     letters, numeric characters, and dashes. The first character must be a
     lowercase letter and the last character cannot be a dash. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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

       --location=LOCATION
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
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

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances upgrade

        $ gcloud beta notebooks instances upgrade
```

### gcloud beta notebooks instances add-iam-policy-binding

```text
NAME
    gcloud beta notebooks instances add-iam-policy-binding - add IAM policy
        binding for an instance

SYNOPSIS
    gcloud beta notebooks instances add-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances create

```text
NAME
    gcloud beta notebooks instances create - request for creating an instance

SYNOPSIS
    gcloud beta notebooks instances create (INSTANCE : --location=LOCATION)
        [--async] [--instance-owners=INSTANCE_OWNERS]
        [--labels=[KEY=VALUE,...]]
        [--machine-type=MACHINE_TYPE; default="n1-standard-1"]
        [--metadata=[KEY=VALUE,...]]
        [--post-startup-script=POST_STARTUP_SCRIPT]
        [--service-account=SERVICE_ACCOUNT]
        [--no-shielded-integrity-monitoring] [--shielded-secure-boot]
        [--no-shielded-vtpm] [--tags=[TAGS,...]]
        [--accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE]
        [--boot-disk-size=BOOT_DISK_SIZE --boot-disk-type=BOOT_DISK_TYPE]
        [[--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG] | [--environment=ENVIRONMENT
          : --environment-location=ENVIRONMENT_LOCATION]
          | --vm-image-project=VM_IMAGE_PROJECT;
          default="deeplearning-platform-release"
          --vm-image-family=VM_IMAGE_FAMILY; default="common-cpu"
          | --vm-image-name=VM_IMAGE_NAME]
        [--custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH --install-gpu-driver]
        [--data-disk-size=DATA_DISK_SIZE
          --data-disk-type=DATA_DISK_TYPE --no-remove-data-disk]
        [--disk-encryption=DISK_ENCRYPTION [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [--network=NETWORK --no-proxy-access --no-public-ip [--subnet=SUBNET
          : --subnet-region=SUBNET_REGION]]
        [--reservation=RESERVATION --reservation-affinity=RESERVATION_AFFINITY;
          default="TYPE_UNSPECIFIED"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances delete

```text
NAME
    gcloud beta notebooks instances delete - request for deleting instances

SYNOPSIS
    gcloud beta notebooks instances delete (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances describe

```text
NAME
    gcloud beta notebooks instances describe - request for describing instances

SYNOPSIS
    gcloud beta notebooks instances describe (INSTANCE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances diagnose

```text
NAME
    gcloud beta notebooks instances diagnose - request for diagnose instances

SYNOPSIS
    gcloud beta notebooks instances diagnose (INSTANCE : --location=LOCATION)
        --gcs-bucket=GCS_BUCKET [--async] [--enable-copy-home-files]
        [--enable-packet-capture] [--enable-repair]
        [--relative-path=RELATIVE_PATH] [--timeout-minutes=TIMEOUT_MINUTES]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances get-iam-policy

```text
NAME
    gcloud beta notebooks instances get-iam-policy - get IAM policy for an
        instance

SYNOPSIS
    gcloud beta notebooks instances get-iam-policy
        (INSTANCE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances is-upgradeable

```text
NAME
    gcloud beta notebooks instances is-upgradeable - request for checking if a
        notebook instance is upgradeable

SYNOPSIS
    gcloud beta notebooks instances is-upgradeable
        (INSTANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances list

```text
NAME
    gcloud beta notebooks instances list - request for listing instances

SYNOPSIS
    gcloud beta notebooks instances list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances register

```text
NAME
    gcloud beta notebooks instances register - request for registering
        instances

SYNOPSIS
    gcloud beta notebooks instances register (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances remove-iam-policy-binding

```text
NAME
    gcloud beta notebooks instances remove-iam-policy-binding - remove IAM
        policy binding for an instance

SYNOPSIS
    gcloud beta notebooks instances remove-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances reset

```text
NAME
    gcloud beta notebooks instances reset - request for resetting instances

SYNOPSIS
    gcloud beta notebooks instances reset (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances set-iam-policy

```text
NAME
    gcloud beta notebooks instances set-iam-policy - set the IAM policy for an
        Instance

SYNOPSIS
    gcloud beta notebooks instances set-iam-policy
        (INSTANCE : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances start

```text
NAME
    gcloud beta notebooks instances start - request for starting instances

SYNOPSIS
    gcloud beta notebooks instances start (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances stop

```text
NAME
    gcloud beta notebooks instances stop - request for stopping instances

SYNOPSIS
    gcloud beta notebooks instances stop (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances update

```text
NAME
    gcloud beta notebooks instances update - request for updating instances

SYNOPSIS
    gcloud beta notebooks instances update (INSTANCE : --location=LOCATION)
        (--accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE
          --labels=[KEY=VALUE,...] --machine-type=MACHINE_TYPE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks instances upgrade

```text
NAME
    gcloud beta notebooks instances upgrade - request for upgrading instances

SYNOPSIS
    gcloud beta notebooks instances upgrade (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances add-iam-policy-binding

```text
NAME
    gcloud alpha notebooks instances add-iam-policy-binding - add IAM policy
        binding for an instance

SYNOPSIS
    gcloud alpha notebooks instances add-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances create

```text
NAME
    gcloud alpha notebooks instances create - request for creating an instance

SYNOPSIS
    gcloud alpha notebooks instances create (INSTANCE : --location=LOCATION)
        [--async] [--instance-owners=INSTANCE_OWNERS]
        [--labels=[KEY=VALUE,...]]
        [--machine-type=MACHINE_TYPE; default="n1-standard-1"]
        [--metadata=[KEY=VALUE,...]]
        [--post-startup-script=POST_STARTUP_SCRIPT]
        [--service-account=SERVICE_ACCOUNT]
        [--no-shielded-integrity-monitoring] [--shielded-secure-boot]
        [--no-shielded-vtpm] [--tags=[TAGS,...]]
        [--accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE]
        [--boot-disk-size=BOOT_DISK_SIZE --boot-disk-type=BOOT_DISK_TYPE]
        [[--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG] | [--environment=ENVIRONMENT
          : --environment-location=ENVIRONMENT_LOCATION]
          | --vm-image-project=VM_IMAGE_PROJECT;
          default="deeplearning-platform-release"
          --vm-image-family=VM_IMAGE_FAMILY; default="common-cpu"
          | --vm-image-name=VM_IMAGE_NAME]
        [--custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH --install-gpu-driver]
        [--data-disk-size=DATA_DISK_SIZE
          --data-disk-type=DATA_DISK_TYPE --no-remove-data-disk]
        [--disk-encryption=DISK_ENCRYPTION [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [--network=NETWORK --no-proxy-access --no-public-ip [--subnet=SUBNET
          : --subnet-region=SUBNET_REGION]]
        [--reservation=RESERVATION --reservation-affinity=RESERVATION_AFFINITY;
          default="TYPE_UNSPECIFIED"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances delete

```text
NAME
    gcloud alpha notebooks instances delete - request for deleting instances

SYNOPSIS
    gcloud alpha notebooks instances delete (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances describe

```text
NAME
    gcloud alpha notebooks instances describe - request for describing
        instances

SYNOPSIS
    gcloud alpha notebooks instances describe (INSTANCE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances diagnose

```text
NAME
    gcloud alpha notebooks instances diagnose - request for diagnose instances

SYNOPSIS
    gcloud alpha notebooks instances diagnose (INSTANCE : --location=LOCATION)
        --gcs-bucket=GCS_BUCKET [--async] [--enable-copy-home-files]
        [--enable-packet-capture] [--enable-repair]
        [--relative-path=RELATIVE_PATH] [--timeout-minutes=TIMEOUT_MINUTES]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances get-iam-policy

```text
NAME
    gcloud alpha notebooks instances get-iam-policy - get IAM policy for an
        instance

SYNOPSIS
    gcloud alpha notebooks instances get-iam-policy
        (INSTANCE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances is-upgradeable

```text
NAME
    gcloud alpha notebooks instances is-upgradeable - request for checking if a
        notebook instance is upgradeable

SYNOPSIS
    gcloud alpha notebooks instances is-upgradeable
        (INSTANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances list

```text
NAME
    gcloud alpha notebooks instances list - request for listing instances

SYNOPSIS
    gcloud alpha notebooks instances list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances register

```text
NAME
    gcloud alpha notebooks instances register - request for registering
        instances

SYNOPSIS
    gcloud alpha notebooks instances register (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances remove-iam-policy-binding

```text
NAME
    gcloud alpha notebooks instances remove-iam-policy-binding - remove IAM
        policy binding for an instance

SYNOPSIS
    gcloud alpha notebooks instances remove-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances reset

```text
NAME
    gcloud alpha notebooks instances reset - request for resetting instances

SYNOPSIS
    gcloud alpha notebooks instances reset (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances set-iam-policy

```text
NAME
    gcloud alpha notebooks instances set-iam-policy - set the IAM policy for an
        Instance

SYNOPSIS
    gcloud alpha notebooks instances set-iam-policy
        (INSTANCE : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances start

```text
NAME
    gcloud alpha notebooks instances start - request for starting instances

SYNOPSIS
    gcloud alpha notebooks instances start (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances stop

```text
NAME
    gcloud alpha notebooks instances stop - request for stopping instances

SYNOPSIS
    gcloud alpha notebooks instances stop (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances update

```text
NAME
    gcloud alpha notebooks instances update - request for updating instances

SYNOPSIS
    gcloud alpha notebooks instances update (INSTANCE : --location=LOCATION)
        (--accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE
          --labels=[KEY=VALUE,...] --machine-type=MACHINE_TYPE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks instances upgrade

```text
NAME
    gcloud alpha notebooks instances upgrade - request for upgrading instances

SYNOPSIS
    gcloud alpha notebooks instances upgrade (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud notebooks instances set-iam-policy` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the notebook instance. |
| `gcloud notebooks instances set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud notebooks instances start` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances start` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances start` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances stop` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances stop` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances stop` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances update` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances update` | `--accelerator-core-count=ACCELERATOR_CORE_COUNT` | REQUIRED FLAGS | Count of cores of this accelerator. |
| `gcloud notebooks instances update` | `--accelerator-type=ACCELERATOR_TYPE` | REQUIRED FLAGS | Type of this accelerator. |
| `gcloud notebooks instances update` | `--labels=[KEY=VALUE,...]` | REQUIRED FLAGS | Labels to apply to this instance. |
| `gcloud notebooks instances update` | `--machine-type=MACHINE_TYPE` | REQUIRED FLAGS | The Compute Engine machine type. |
| `gcloud notebooks instances update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances upgrade` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances upgrade` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances upgrade` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `start` / `stop` / `update` / `upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted (read-only example): the removed `set-iam-policy` example names the resource `my_instance`; the `gcloud notebooks instances create` help says the instance name "must be 1 to 63 characters long and contain only lowercase letters, numeric characters, and dashes", so the read-only example in its place writes the `INSTANCE_ID` placeholder (replace it with the name of your instance).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta notebooks instances add-iam-policy-binding`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances create`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances delete`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances describe`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances diagnose`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances get-iam-policy`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances is-upgradeable`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances list`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances register`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances remove-iam-policy-binding`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances reset`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances set-iam-policy`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances start`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances stop`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances update`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks instances upgrade`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances add-iam-policy-binding`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances create`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances delete`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances describe`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances diagnose`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances get-iam-policy`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances is-upgradeable`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances list`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances register`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances remove-iam-policy-binding`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances reset`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances set-iam-policy`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances start`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances stop`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances update`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks instances upgrade`: "This command is deprecated. Please use gcloud notebooks instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page says "On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed." and "Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says "On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs)." (https://docs.cloud.google.com/vertex-ai/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date). The successor is Workbench instances, which continue. `gcloud notebooks` calls the Notebooks API v1 (GA) or v1beta1 (alpha, beta) (`ApiVersionSelector` in `googlecloudsdk/api_lib/notebooks/util.py` of Google Cloud CLI 593.0.0); in the v1 Discovery document, `Runtime` is "The definition of a Runtime for a managed notebook instance." and `instances.migrate` "Migrates an existing User-Managed Notebook to Workbench Instances.". `gcloud workbench` calls v2 (`googlecloudsdk/api_lib/workbench/util.py`), the version of Workbench instances.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
