---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances
---

# gcloud workbench instances (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workbench instances rollback

Adapted (not in the official docs): in this help text, the `rollback` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `rollback` example passes `--target-snapshot=` instead of `target-snapshot=` without the leading `--` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances rollback - rolls back a workbench instance

SYNOPSIS
    gcloud workbench instances rollback (INSTANCE : --location=LOCATION)
        --target-snapshot=TARGET_SNAPSHOT [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Rolls back a workbench instance.

EXAMPLES
    To rollback an instance, run:

        $ gcloud workbench instances rollback example-instance \
          --target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf --location=us-central1-a \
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
     --target-snapshot=TARGET_SNAPSHOT
        The saved snapshot to rollback to.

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
    This variant is also available:

        $ gcloud beta workbench instances rollback
```

### gcloud workbench instances set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances set-iam-policy - sets the IAM policy for a
        workbench instance

SYNOPSIS
    gcloud workbench instances set-iam-policy (INSTANCE : --location=LOCATION)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud workbench instances set-iam-policy sets the IAM policy for a
    Notebook instance given an instance ID and a JSON or YAML file that
    describes the IAM policy.

    Note: Setting the IAM policy for an Instance replaces existing IAM bindings
    for that account.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for policy file
    format and content details.

POSITIONAL ARGUMENTS
     Instance resource - The ID of the instance for which to set the IAM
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
          The location of the workbench instance.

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
    This command uses the notebooks/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/notebooks/docs/

NOTES
    This variant is also available:

        $ gcloud beta workbench instances set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud workbench instances get-iam-policy INSTANCE_ID \
    --location=us-central1-a \
    --project=PROJECT_ID
```

### gcloud workbench instances start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances start - starts a workbench instance

SYNOPSIS
    gcloud workbench instances start (INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Starts a workbench instance.

EXAMPLES
    To start an instance, run:

        $ gcloud workbench instances start example-instance \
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
    This variant is also available:

        $ gcloud beta workbench instances start
```

### gcloud workbench instances stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances stop - stops a workbench instance

SYNOPSIS
    gcloud workbench instances stop (INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Stops a workbench instance.

EXAMPLES
    To stop an instance, run:

        $ gcloud workbench instances stop example-instance \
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
    This variant is also available:

        $ gcloud beta workbench instances stop
```

### gcloud workbench instances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances update - updates a workbench instance

SYNOPSIS
    gcloud workbench instances update (INSTANCE : --location=LOCATION)
        [--async] [--labels=[KEY=VALUE,...]]
        [--data-disk-resource-policies=[RESOURCE_POLICIES,...]
          --machine-type=MACHINE_TYPE --metadata=[KEY=VALUE,...]
          --tags=[TAGS,...] --accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE
          [--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG]
          --custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH --install-gpu-driver
          --shielded-integrity-monitoring=SHIELDED_INTEGRITY_MONITORING
          --shielded-secure-boot=SHIELDED_SECURE_BOOT
          --shielded-vtpm=SHIELDED_VTPM] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a workbench instance.

EXAMPLES
    To update machine type for an instance, run:

        $ gcloud workbench instances update example-instance \
          --machine-type=n1-standard-8 --location=us-central1-a \
          --project=PROJECT_ID

    To update labels for an instance, run:

        $ gcloud workbench instances update example-instance \
          --labels=k1=v1,k2=v2 --location=us-central1-a \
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

     --labels=[KEY=VALUE,...]
        Labels to apply to this instance. These can be later modified by the
        setLabels method.

     Gce Setup for the instance

     Data disk configurations.

     --data-disk-resource-policies=[RESOURCE_POLICIES,...]
        Resource policies to apply to the data disk. Format:
        projects/{project}/regions/{region}/resourcePolicies/{policy}.

     --machine-type=MACHINE_TYPE
        The Compute Engine machine type
        (https://cloud.google.com/sdk/gcloud/reference/compute/machine-types)
        of this instance.

     --metadata=[KEY=VALUE,...]
        Custom metadata to apply to this instance.

     --tags=[TAGS,...]
        Tags to apply to this instance.

     Accelerator configurations.

     --accelerator-core-count=ACCELERATOR_CORE_COUNT
        Count of cores of this accelerator.

     --accelerator-type=ACCELERATOR_TYPE
        Type of this accelerator. ACCELERATOR_TYPE must be one of:
        NVIDIA_TESLA_K80, NVIDIA_TESLA_P100, NVIDIA_TESLA_V100,
        NVIDIA_TESLA_P4, NVIDIA_TESLA_T4, NVIDIA_TESLA_A100, NVIDIA_A100_80GB,
        NVIDIA_TESLA_T4_VWS, NVIDIA_TESLA_P100_VWS, NVIDIA_TESLA_P4_VWS,
        NVIDIA_L4, NVIDIA_H100_80GB, NVIDIA_H100_MEGA_80GB, NVIDIA_H200_141GB,
        NVIDIA_B200, NVIDIA_RTX6000.

     Container image configurations.

     --container-repository=CONTAINER_REPOSITORY
        The path to the container image repository. For example:
        gcr.io/{project_id}/{image_name}.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --container-tag=CONTAINER_TAG
        The tag of the container image. If not specified, this defaults to the
        latest tag.

     GPU driver configurations.

     --custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH
        custom gpu driver path

     --install-gpu-driver
        Install gpu driver

     Shielded VM configurations.

     --shielded-integrity-monitoring=SHIELDED_INTEGRITY_MONITORING
        Boolean. Enable monitoring of the boot integrity of the instance.
        Supported values: true, false.

     --shielded-secure-boot=SHIELDED_SECURE_BOOT
        Boolean. Boot instance with secure boot enabled. Supported values:
        true, false.

     --shielded-vtpm=SHIELDED_VTPM
        Boolean. Boot instance with TPM (Trusted Platform Module) enabled.
        Supported values: true, false.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench instances update
```

### gcloud workbench instances upgrade

Adapted (not in the official docs): in this help text, the `upgrade` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances upgrade - upgrades a workbench instance

SYNOPSIS
    gcloud workbench instances upgrade (INSTANCE : --location=LOCATION)
        [--async] [--image-family=IMAGE_FAMILY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upgrades a workbench instance.

EXAMPLES
    To upgrade an instance, run:

        $ gcloud workbench instances upgrade example-instance \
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

     --image-family=IMAGE_FAMILY
        The full Compute Engine image family resource name to upgrade to.
        Format: projects/{project_id}/global/images/family/{image_family}. If
        specified, the instance will be upgraded to the latest image in the
        specified image family, allowing upgrades across image families. If not
        specified, the instance will be upgraded to the latest image in its
        current image family.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench instances upgrade
```

### gcloud beta workbench instances add-iam-policy-binding

```text
NAME
    gcloud beta workbench instances add-iam-policy-binding - adds IAM policy
        binding for a workbench instance

SYNOPSIS
    gcloud beta workbench instances add-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances add-iam-policy-binding INSTANCE_ID \
    --location=LOCATION \
    --member=PRINCIPAL \
    --role=ROLE
```

### gcloud beta workbench instances check-instance-upgradability

```text
NAME
    gcloud beta workbench instances check-instance-upgradability - checks if a
        workbench instance is upgradeable

SYNOPSIS
    gcloud beta workbench instances check-instance-upgradability
        (INSTANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta workbench instances check-instance-upgradability INSTANCE_ID \
    --location=LOCATION
```

### gcloud beta workbench instances create

```text
NAME
    gcloud beta workbench instances create - creates a workbench instance

SYNOPSIS
    gcloud beta workbench instances create (INSTANCE : --location=LOCATION)
        [--async] [--disable-proxy-access] [--enable-managed-euc]
        [--enable-third-party-identity] [--instance-owners=INSTANCE_OWNERS]
        [--labels=[KEY=VALUE,...]]
        [--confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE
          --disable-public-ip --enable-ip-forwarding
          --machine-type=MACHINE_TYPE --metadata=[KEY=VALUE,...]
          --min-cpu-platform=MIN_CPU_PLATFORM
          --service-account-email=SERVICE_ACCOUNT_EMAIL --tags=[TAGS,...]
          --accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE
          --boot-disk-encryption=BOOT_DISK_ENCRYPTION
          --boot-disk-size=BOOT_DISK_SIZE --boot-disk-type=BOOT_DISK_TYPE
          [--boot-disk-kms-key=BOOT_DISK_KMS_KEY
          : --boot-disk-encryption-key-keyring=BOOT_DISK_ENCRYPTION_KEY_KEYRING
          --boot-disk-encryption-key-location=BOOT_DISK_ENCRYPTION_KEY_LOCATION
          --boot-disk-encryption-key-project=BOOT_DISK_ENCRYPTION_KEY_PROJECT]
          [--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG]
          | [(--vm-image-family=VM_IMAGE_FAMILY
          | --vm-image-name=VM_IMAGE_NAME)
          : --vm-image-project=VM_IMAGE_PROJECT;
          default="cloud-notebooks-managed"]
          --custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH --install-gpu-driver
          --data-disk-encryption=DATA_DISK_ENCRYPTION
          --data-disk-resource-policies=[RESOURCE_POLICIES,...]
          --data-disk-size=DATA_DISK_SIZE --data-disk-type=DATA_DISK_TYPE
          [--data-disk-kms-key=DATA_DISK_KMS_KEY
          : --data-disk-encryption-key-keyring=DATA_DISK_ENCRYPTION_KEY_KEYRING
          --data-disk-encryption-key-location=DATA_DISK_ENCRYPTION_KEY_LOCATION
          --data-disk-encryption-key-project=DATA_DISK_ENCRYPTION_KEY_PROJECT]
          --network=NETWORK --nic-type=NIC_TYPE [--subnet=SUBNET
          : --subnet-region=SUBNET_REGION] --reservation-key=RESERVATION_KEY
          --reservation-type=RESERVATION_TYPE; default="any"
          --reservation-values=[VALUES,...]
          --shielded-integrity-monitoring=SHIELDED_INTEGRITY_MONITORING
          --shielded-secure-boot=SHIELDED_SECURE_BOOT
          --shielded-vtpm=SHIELDED_VTPM] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances create INSTANCE_ID \
    --location=LOCATION
```

### gcloud beta workbench instances delete

```text
NAME
    gcloud beta workbench instances delete - deletes a workbench instance

SYNOPSIS
    gcloud beta workbench instances delete (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances delete INSTANCE_ID \
    --location=LOCATION
```

### gcloud beta workbench instances describe

```text
NAME
    gcloud beta workbench instances describe - describes a workbench instance

SYNOPSIS
    gcloud beta workbench instances describe (INSTANCE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta workbench instances describe INSTANCE_ID \
    --location=LOCATION
```

### gcloud beta workbench instances diagnose

```text
NAME
    gcloud beta workbench instances diagnose - diagnoses a workbench instance

SYNOPSIS
    gcloud beta workbench instances diagnose (INSTANCE : --location=LOCATION)
        --gcs-bucket=GCS_BUCKET [--async] [--enable-copy-home-files]
        [--enable-packet-capture] [--enable-repair]
        [--relative-path=RELATIVE_PATH] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances diagnose INSTANCE_ID \
    --location=LOCATION \
    --gcs-bucket=GCS_BUCKET
```

### gcloud beta workbench instances get-config

```text
NAME
    gcloud beta workbench instances get-config - describes the valid
        configurations for workbench instances

SYNOPSIS
    gcloud beta workbench instances get-config [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta workbench instances get-config
```

### gcloud beta workbench instances get-iam-policy

```text
NAME
    gcloud beta workbench instances get-iam-policy - gets IAM policy for a
        workbench instance

SYNOPSIS
    gcloud beta workbench instances get-iam-policy
        (INSTANCE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta workbench instances get-iam-policy INSTANCE_ID \
    --location=LOCATION
```

### gcloud beta workbench instances list

```text
NAME
    gcloud beta workbench instances list - lists workbench instances

SYNOPSIS
    gcloud beta workbench instances list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta workbench instances list
```

### gcloud beta workbench instances remove-iam-policy-binding

```text
NAME
    gcloud beta workbench instances remove-iam-policy-binding - removes IAM
        policy binding for a workbench instance

SYNOPSIS
    gcloud beta workbench instances remove-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances remove-iam-policy-binding INSTANCE_ID \
    --location=LOCATION \
    --member=PRINCIPAL \
    --role=ROLE
```

### gcloud beta workbench instances reset

```text
NAME
    gcloud beta workbench instances reset - resets a workbench instance

SYNOPSIS
    gcloud beta workbench instances reset (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances reset INSTANCE_ID \
    --location=LOCATION
```

### gcloud beta workbench instances resize-disk

```text
NAME
    gcloud beta workbench instances resize-disk - resizes the workbench
        instance's disk

SYNOPSIS
    gcloud beta workbench instances resize-disk
        (INSTANCE : --location=LOCATION)
        (--boot-disk-size=BOOT_DISK_SIZE | --data-disk-size=DATA_DISK_SIZE)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each required choice it uses the first alternative (`--boot-disk-size=BOOT_DISK_SIZE`); the flag takes an integer (GB), so `200`, the value of the help examples, is used; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances resize-disk INSTANCE_ID \
    --location=LOCATION \
    --boot-disk-size=200
```

### gcloud beta workbench instances restore

```text
NAME
    gcloud beta workbench instances restore - restores the workbench instance
        to a snapshot state

SYNOPSIS
    gcloud beta workbench instances restore (INSTANCE : --location=LOCATION)
        (--snapshot=SNAPSHOT --snapshot-project=SNAPSHOT_PROJECT) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each group of which at least one is required it uses the first flag (`--snapshot=SNAPSHOT`); gcloud also requires `--snapshot-project` together with `--snapshot`, so both are passed; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta workbench instances restore INSTANCE_ID \
    --location=LOCATION \
    --snapshot=SNAPSHOT \
    --snapshot-project=SNAPSHOT_PROJECT
```

### gcloud beta workbench instances rollback

```text
NAME
    gcloud beta workbench instances rollback - rolls back a workbench instance

SYNOPSIS
    gcloud beta workbench instances rollback (INSTANCE : --location=LOCATION)
        --target-snapshot=TARGET_SNAPSHOT [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench instances set-iam-policy

```text
NAME
    gcloud beta workbench instances set-iam-policy - sets the IAM policy for a
        workbench instance

SYNOPSIS
    gcloud beta workbench instances set-iam-policy
        (INSTANCE : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench instances start

```text
NAME
    gcloud beta workbench instances start - starts a workbench instance

SYNOPSIS
    gcloud beta workbench instances start (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench instances stop

```text
NAME
    gcloud beta workbench instances stop - stops a workbench instance

SYNOPSIS
    gcloud beta workbench instances stop (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench instances update

```text
NAME
    gcloud beta workbench instances update - updates a workbench instance

SYNOPSIS
    gcloud beta workbench instances update (INSTANCE : --location=LOCATION)
        [--async] [--labels=[KEY=VALUE,...]]
        [--data-disk-resource-policies=[RESOURCE_POLICIES,...]
          --machine-type=MACHINE_TYPE --metadata=[KEY=VALUE,...]
          --tags=[TAGS,...] --accelerator-core-count=ACCELERATOR_CORE_COUNT
          --accelerator-type=ACCELERATOR_TYPE
          [--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG]
          --custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH --install-gpu-driver
          --shielded-integrity-monitoring=SHIELDED_INTEGRITY_MONITORING
          --shielded-secure-boot=SHIELDED_SECURE_BOOT
          --shielded-vtpm=SHIELDED_VTPM] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench instances upgrade

```text
NAME
    gcloud beta workbench instances upgrade - upgrades a workbench instance

SYNOPSIS
    gcloud beta workbench instances upgrade (INSTANCE : --location=LOCATION)
        [--async] [--image-family=IMAGE_FAMILY] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workbench instances rollback` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances rollback` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances rollback` | `--target-snapshot=TARGET_SNAPSHOT` | REQUIRED FLAGS | The saved snapshot to rollback to. |
| `gcloud workbench instances rollback` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances set-iam-policy` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the workbench instance. |
| `gcloud workbench instances set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud workbench instances start` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances start` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances start` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances stop` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances stop` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances stop` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances update` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances update` | `--labels=[KEY=VALUE,...]` | FLAGS | Labels to apply to this instance. |
| `gcloud workbench instances update` | `--data-disk-resource-policies=[RESOURCE_POLICIES,...]` | FLAGS | Resource policies to apply to the data disk. |
| `gcloud workbench instances update` | `--machine-type=MACHINE_TYPE` | FLAGS | The Compute Engine machine type (https://cloud.google.com/sdk/gcloud/reference/compute/machine-types) of this instance. |
| `gcloud workbench instances update` | `--metadata=[KEY=VALUE,...]` | FLAGS | Custom metadata to apply to this instance. |
| `gcloud workbench instances update` | `--tags=[TAGS,...]` | FLAGS | Tags to apply to this instance. |
| `gcloud workbench instances update` | `--accelerator-core-count=ACCELERATOR_CORE_COUNT` | FLAGS | Count of cores of this accelerator. |
| `gcloud workbench instances update` | `--accelerator-type=ACCELERATOR_TYPE` | FLAGS | Type of this accelerator. |
| `gcloud workbench instances update` | `--container-repository=CONTAINER_REPOSITORY` | FLAGS | The path to the container image repository. |
| `gcloud workbench instances update` | `--container-tag=CONTAINER_TAG` | FLAGS | The tag of the container image. |
| `gcloud workbench instances update` | `--custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH` | FLAGS | custom gpu driver path |
| `gcloud workbench instances update` | `--install-gpu-driver` | FLAGS | Install gpu driver |
| `gcloud workbench instances update` | `--shielded-integrity-monitoring=SHIELDED_INTEGRITY_MONITORING` | FLAGS | Boolean. |
| `gcloud workbench instances update` | `--shielded-secure-boot=SHIELDED_SECURE_BOOT` | FLAGS | Boolean. |
| `gcloud workbench instances update` | `--shielded-vtpm=SHIELDED_VTPM` | FLAGS | Boolean. |
| `gcloud workbench instances upgrade` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances upgrade` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances upgrade` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances upgrade` | `--image-family=IMAGE_FAMILY` | FLAGS | The full Compute Engine image family resource name to upgrade to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta workbench instances add-iam-policy-binding` / `gcloud beta workbench instances check-instance-upgradability` / `gcloud beta workbench instances create` / `gcloud beta workbench instances delete` / `gcloud beta workbench instances describe` / `gcloud beta workbench instances diagnose` / `gcloud beta workbench instances get-config` / `gcloud beta workbench instances get-iam-policy` / `gcloud beta workbench instances list` / `gcloud beta workbench instances remove-iam-policy-binding` / `gcloud beta workbench instances reset` / `gcloud beta workbench instances resize-disk` / `gcloud beta workbench instances restore` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud beta workbench instances add-iam-policy-binding` / `gcloud beta workbench instances create` / `gcloud beta workbench instances delete` / `gcloud beta workbench instances diagnose` / `gcloud beta workbench instances remove-iam-policy-binding` / `gcloud beta workbench instances reset` / `gcloud beta workbench instances resize-disk` / `gcloud beta workbench instances restore`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `rollback` / `start` / `stop` / `update` / `upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `rollback` example of `gcloud workbench instances rollback` passes `target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf` without the leading `--`; the SYNOPSIS requires `--target-snapshot=TARGET_SNAPSHOT`, and gcloud 593.0.0 rejects the example ("unrecognized arguments: target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf (did you mean '--target-snapshot'?)"). This page writes `--target-snapshot=...` in the example (Adapted).
- Adapted (read-only example): the removed `set-iam-policy` example names the resource `my_instance`; the `gcloud workbench instances create` help says the instance name "must be 1 to 63 characters long and contain only lowercase letters, numeric characters, and dashes", so the read-only example in its place writes the `INSTANCE_ID` placeholder (replace it with the name of your instance).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
