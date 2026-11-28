---
source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/instances
---

# gcloud notebooks instances (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud notebooks instances add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances add-iam-policy-binding - add IAM policy binding
        for an instance

SYNOPSIS
    gcloud notebooks instances add-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of an instance, given an instance
    ID and the binding.

EXAMPLES
    To add an IAM policy binding for the role of roles/notebooks.admin for the
    user 'PRINCIPAL_EMAIL' on the instance 'instance-id', run:

        $ gcloud notebooks instances add-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/notebooks.admin' example-instance \
            --location=us-central1-a \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Instance resource - The ID of the instance to add the IAM binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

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

        $ gcloud alpha notebooks instances add-iam-policy-binding

        $ gcloud beta notebooks instances add-iam-policy-binding
```

### gcloud notebooks instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances create - request for creating an instance

SYNOPSIS
    gcloud notebooks instances create (INSTANCE : --location=LOCATION)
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

DESCRIPTION
    Request for creating notebook instances.

EXAMPLES
    To create an instance from an environment, run:

        $ gcloud notebooks instances create example-instance \
            --environment=example-env --environment-location=us-central1-a \
            --machine-type=n1-standard-4 --location=us-central1-b \
            --project=PROJECT_ID

    To create an instance from a VmImage family, run:

        $ gcloud notebooks instances create example-instance \
            --vm-image-project=deeplearning-platform-release \
            --vm-image-family=caffe1-latest-cpu-experimental \
            --machine-type=n1-standard-4 --location=us-central1-b \
            --project=PROJECT_ID

    To create an instance from a VmImage name, run:

        $ gcloud notebooks instances create example-instance \
            --vm-image-project=deeplearning-platform-release \
            --vm-image-name=tf2-2-1-cu101-notebooks-20200110 \
            --machine-type=n1-standard-4 --location=us-central1-b \
            --project=PROJECT_ID

    To create an instance from a Container Repository, run:

        $ gcloud notebooks instances create example-instance \
            --container-repository=gcr.io/deeplearning-platform-release/base-cpu --container-tag=test-tag --machine-type=n1-standard-4 \
            --location=us-central1-b \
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

     --instance-owners=INSTANCE_OWNERS
        The owners of this instance after creation. Format:alias@example.com.
        Currently supports one owner only.If not specified, all of the service
        account users of the VM instance's service account can use the
        instance.

     --labels=[KEY=VALUE,...]
        Labels to apply to this instance. These can be later modified by the
        setLabels method.

     --machine-type=MACHINE_TYPE; default="n1-standard-1"
        The Compute Engine machine type
        (https://cloud.google.com/sdk/gcloud/reference/compute/machine-types)
        of this instance.

     --metadata=[KEY=VALUE,...]
        Custom metadata to apply to this instance.

        For example, to specify a Cloud Storage bucket for automatic backup,
        you can use the gcs-data-bucket metadata tag. Format:
        "--metadata=gcs-data-bucket=BUCKET".

     --post-startup-script=POST_STARTUP_SCRIPT
        Path to a Bash script that automatically runs after a notebook instance
        fully boots up. The path must be a URL or Cloud Storage path
        (gs://path-to-file/file-name).

     --service-account=SERVICE_ACCOUNT
        The service account on this instance, giving access to other Google
        Cloud services. You can use any service account within the same
        project, but you must have the service account user permission to use
        the instance. If not specified, the Compute Engine default service
        account is used.

     --shielded-integrity-monitoring
        Enable monitoring of the boot integrity of the instance. Enabled by
        default, use --no-shielded-integrity-monitoring to disable.

     --shielded-secure-boot
        Boot instance with secure boot enabled. Disabled by default.

     --shielded-vtpm
        Boot instance with TPM (Trusted Platform Module) enabled. Enabled by
        default, use --no-shielded-vtpm to disable.

     --tags=[TAGS,...]
        Tags to apply to this instance.

     The hardware accelerator used on this instance. If you use accelerators,
     make sure that your configuration has enough vCPUs and memory to support
     the `machine_type` you have selected.

     --accelerator-core-count=ACCELERATOR_CORE_COUNT
        Count of cores of this accelerator.

     --accelerator-type=ACCELERATOR_TYPE
        Type of this accelerator. ACCELERATOR_TYPE must be one of:
        NVIDIA_TESLA_A100, NVIDIA_TESLA_K80, NVIDIA_TESLA_P100,
        NVIDIA_TESLA_V100, NVIDIA_TESLA_P4, NVIDIA_TESLA_T4,
        NVIDIA_TESLA_T4_VWS, NVIDIA_TESLA_P100_VWS, NVIDIA_TESLA_P4_VWS,
        TPU_V2, TPU_V3, NVIDIA_L4, NVIDIA_H100_80GB, NVIDIA_H100_MEGA_80GB.

     Boot disk configurations.

     --boot-disk-size=BOOT_DISK_SIZE
        Size of boot disk in GB attached to this instance, up to a maximum of
        64000 GB (64 TB). The minimum recommended value is 100 GB. If not
        specified, this defaults to 100.

     --boot-disk-type=BOOT_DISK_TYPE
        Type of boot disk attached to this instance, defaults to standard
        persistent disk (PD_STANDARD). BOOT_DISK_TYPE must be one of:
        PD_STANDARD, PD_SSD, PD_BALANCED, PD_EXTREME.

     At most one of these can be specified:

       --container-repository=CONTAINER_REPOSITORY
          The path to the container image repository. For example:
          gcr.io/{project_id}/{image_name}.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --container-tag=CONTAINER_TAG
          The tag of the container image. If not specified, this defaults to
          the latest tag.

       Environment resource - User-defined unique name of this environment. The
       environment name must be 1 to 63 characters long and contain only
       lowercase letters, numeric characters, and dashes. The first character
       must be a lowercase letter and the last character cannot be a dash. The
       arguments in this group can be used to specify the attributes of this
       resource. (NOTE) Some attributes are not given arguments in this group
       but can be set in other ways.

       To set the project attribute:
        + provide the argument --environment on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       --environment=ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument --environment on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --environment-location=ENVIRONMENT_LOCATION
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the environment-location attribute:
          + provide the argument --environment on the command line with a
            fully specified name;
          + provide the argument --environment-location on the command line;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

       --vm-image-project=VM_IMAGE_PROJECT; default="deeplearning-platform-release"
          The ID of the Google Cloud project that this VM image belongs to.
          Format: projects/{project_id}.

       At most one of these can be specified:

         --vm-image-family=VM_IMAGE_FAMILY; default="common-cpu"
            Use this VM image family to find the image; the newest image in
            this family will be used.

         --vm-image-name=VM_IMAGE_NAME
            Use this VM image name to find the image.

     GPU driver configurations.

     --custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH
        Specify a custom Cloud Storage path where the GPU driver is stored. If
        not specified, we'll automatically choose from official GPU drivers.

     --install-gpu-driver
        Whether the end user authorizes Google Cloud to install a GPU driver on
        this instance. If this field is empty or set to false, the GPU driver
        won't be installed. Only applicable to instances with GPUs.

     Data disk configurations.

     --data-disk-size=DATA_DISK_SIZE
        Size of data disk in GB attached to this instance, up to a maximum of
        64000 GB (64 TB). The minimum recommended value is 100 GB. If not
        specified, this defaults to 100.

     --data-disk-type=DATA_DISK_TYPE
        Type of data disk attached to this instance, defaults to standard
        persistent disk (PD_STANDARD). DATA_DISK_TYPE must be one of:
        PD_STANDARD, PD_SSD, PD_BALANCED, PD_EXTREME.

     --no-remove-data-disk
        If true, the data disk will not be auto deleted when deleting the
        instance.

     Disk encryption configurations.

     --disk-encryption=DISK_ENCRYPTION
        Disk encryption method used on the boot disk, defaults to GMEK.
        DISK_ENCRYPTION must be one of: GMEK, CMEK.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the instance. The 'Compute Engine Service Agent'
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

     --no-proxy-access
        If true, the notebook instance will not register with the proxy.

     --no-public-ip
        If specified, no public IP will be assigned to this instance.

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

     Specifies the reservation for the instance.

     --reservation=RESERVATION
        The name of the reservation, required when
        --reservation-affinity=SPECIFIC_RESERVATION.

     --reservation-affinity=RESERVATION_AFFINITY; default="TYPE_UNSPECIFIED"
        The type of reservation for the instance. RESERVATION_AFFINITY must be
        one of: TYPE_UNSPECIFIED, NO_RESERVATION, ANY_RESERVATION,
        SPECIFIC_RESERVATION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances create

        $ gcloud beta notebooks instances create
```

### gcloud notebooks instances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances delete - request for deleting instances

SYNOPSIS
    gcloud notebooks instances delete (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for deleting notebook instances.

EXAMPLES
    To delete an instance, run:

        $ gcloud notebooks instances delete example-instance \
          --location=us-central1-b \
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

        $ gcloud alpha notebooks instances delete

        $ gcloud beta notebooks instances delete
```

### gcloud notebooks instances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances describe - request for describing instances

SYNOPSIS
    gcloud notebooks instances describe (INSTANCE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for describing notebook instances.

EXAMPLES
    To describe an instance, run:

        $ gcloud notebooks instances describe example-instance \
          --location=us-central1-b \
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances describe

        $ gcloud beta notebooks instances describe
```

### gcloud notebooks instances diagnose

Adapted (not in the official docs): in this help text, the `diagnose` example names the target project with the `PROJECT_ID` placeholder; the `--gcs-bucket` description of `diagnose` names the Cloud Storage permission `storage.objects.create` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances diagnose - request for diagnose instances

SYNOPSIS
    gcloud notebooks instances diagnose (INSTANCE : --location=LOCATION)
        --gcs-bucket=GCS_BUCKET [--async] [--enable-copy-home-files]
        [--enable-packet-capture] [--enable-repair]
        [--relative-path=RELATIVE_PATH] [--timeout-minutes=TIMEOUT_MINUTES]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for diagnose notebook instances.

EXAMPLES
    To diagnose an instance, run:

        $ gcloud notebooks instances diagnose example-instance \
          --location=us-west1-b --gcs-bucket=gs://example-bucket \
          --project=PROJECT_ID

    To diagnose an instance with a relative path:

        $ gcloud notebooks instances diagnose example-instance \
          --location=us-west1-b --gcs-bucket=gs://example-bucket \
          --relative-path=logs \
          --project=PROJECT_ID

    To diagnose an instance, with packet capture:

        $ gcloud notebooks instances diagnose example-instance \
          --location=us-west1-b --gcs-bucket=gs://example-bucket \
          --enable-packet-capture \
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
        Enables flag to capture packets from the instance for 30 seconds

     --enable-repair
        Enables flag to repair service for instance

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

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances diagnose

        $ gcloud beta notebooks instances diagnose
```

### gcloud notebooks instances get-health

```text
NAME
    gcloud notebooks instances get-health - request for checking if a notebook
        instance is healthy

SYNOPSIS
    gcloud notebooks instances get-health (INSTANCE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for checking if a notebook instance is healthy.

EXAMPLES
    To check if an instance is healthy, run:

        $ gcloud notebooks instances get-health example-instance \
          --location=us-central1-a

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud notebooks instances get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances get-iam-policy - get IAM policy for an instance

SYNOPSIS
    gcloud notebooks instances get-iam-policy (INSTANCE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud notebooks instances get-iam-policy displays the IAM policy
    associated with an instance. If formatted as JSON, the output can be edited
    and used as a policy file for set-iam-policy. The output includes an "etag"
    field identifying the version emitted and allowing detection of concurrent
    policy updates; see $ {parent} set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for a given folder, run:

        $ gcloud notebooks instances get-iam-policy INSTANCE_ID \
          --location=us-central1-a \
          --project=PROJECT_ID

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
    This command uses the notebooks/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/notebooks/docs/

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances get-iam-policy

        $ gcloud beta notebooks instances get-iam-policy
```

### gcloud notebooks instances is-upgradeable

Adapted (not in the official docs): in this help text, the `is-upgradeable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances is-upgradeable - request for checking if a
        notebook instance is upgradeable

SYNOPSIS
    gcloud notebooks instances is-upgradeable (INSTANCE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for checking if a notebook instance is upgradeable.

EXAMPLES
    To check if an instance can be upgraded, run:

        $ gcloud notebooks instances is-upgradeable example-instance \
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha notebooks instances is-upgradeable

        $ gcloud beta notebooks instances is-upgradeable
```

### gcloud notebooks instances list

```text
NAME
    gcloud notebooks instances list - request for listing instances

SYNOPSIS
    gcloud notebooks instances list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for listing instances.

EXAMPLES
    To list instances in a particular location, run:

        $ gcloud notebooks instances list --location=us-central1-a

FLAGS
     --location=LOCATION
        Google Cloud location of this environment
        https://cloud.google.com/compute/docs/regions-zones/#locations.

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

        $ gcloud alpha notebooks instances list

        $ gcloud beta notebooks instances list
```

### gcloud notebooks instances migrate

Adapted (not in the official docs): in this help text, the `migrate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances migrate - request for migrating instances

SYNOPSIS
    gcloud notebooks instances migrate (INSTANCE : --location=LOCATION)
        [--async]
        [--post-startup-script-option=POST_STARTUP_SCRIPT_OPTION;
          default="POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for migrating notebook instances.

EXAMPLES
    To migrate an instance, run:

        $ gcloud notebooks instances migrate example-instance \
          --location=us-central1 \
          --project=PROJECT_ID

    To migrate an instance and reuse the post-startup script, run:

        $ gcloud notebooks instances migrate example-instance \
          --location=us-central1 \
          --post-startup-script-option=POST_STARTUP_SCRIPT_OPTION_RERUN \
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

     --post-startup-script-option=POST_STARTUP_SCRIPT_OPTION; default="POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED"
        // Specifies the behavior of post startup script during migration.
        POST_STARTUP_SCRIPT_OPTION must be one of:
        POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED,
        POST_STARTUP_SCRIPT_OPTION_SKIP, POST_STARTUP_SCRIPT_OPTION_RERUN.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud notebooks instances register

Adapted (not in the official docs): in this help text, the `register` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances register - request for registering instances

SYNOPSIS
    gcloud notebooks instances register (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for registering notebook instances.

EXAMPLES
    To register an old type instance, run:

        $ gcloud notebooks instances register example-instance \
          --location=us-central1-b \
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

        $ gcloud alpha notebooks instances register

        $ gcloud beta notebooks instances register
```

### gcloud notebooks instances remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances remove-iam-policy-binding - remove IAM policy
        binding for an instance

SYNOPSIS
    gcloud notebooks instances remove-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding to the IAM policy of an instance, given an
    instance ID and the binding.

EXAMPLES
    To remove an IAM policy binding for the role of ROLE_ID for the user
    'PRINCIPAL_EMAIL' on the instance 'instance-id', run:

        $ gcloud notebooks instances remove-iam-policy-binding \
            example-instance --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' --location=us-central1-a \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Instance resource - The ID of the instance to remove the IAM binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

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

        $ gcloud alpha notebooks instances remove-iam-policy-binding

        $ gcloud beta notebooks instances remove-iam-policy-binding
```

### gcloud notebooks instances reset

Adapted (not in the official docs): in this help text, the `reset` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances reset - request for resetting instances

SYNOPSIS
    gcloud notebooks instances reset (INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for reseting notebook instances.

EXAMPLES
    To reset an instance, run:

        $ gcloud notebooks instances reset example-instance \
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

        $ gcloud alpha notebooks instances reset

        $ gcloud beta notebooks instances reset
```

### gcloud notebooks instances rollback

Adapted (not in the official docs): in this help text, the `rollback` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `rollback` example passes `--target-snapshot=` instead of `target-snapshot=` without the leading `--` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks instances rollback - request for rolling back instances

SYNOPSIS
    gcloud notebooks instances rollback (INSTANCE : --location=LOCATION)
        --target-snapshot=TARGET_SNAPSHOT [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for rolling back notebook instances.

EXAMPLES
    To rollback an instance, run:

        $ gcloud notebooks instances rollback example-instance \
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
        The saved snapshot to rollback to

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
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud notebooks instances add-iam-policy-binding` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the notebook instance. |
| `gcloud notebooks instances add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud notebooks instances add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud notebooks instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances create` | `--instance-owners=INSTANCE_OWNERS` | FLAGS | The owners of this instance after creation. |
| `gcloud notebooks instances create` | `--labels=[KEY=VALUE,...]` | FLAGS | Labels to apply to this instance. |
| `gcloud notebooks instances create` | `--machine-type=MACHINE_TYPE` | FLAGS | The Compute Engine machine type (https://cloud.google.com/sdk/gcloud/reference/compute/machine-types) of this instance. Default: "n1-standard-1". |
| `gcloud notebooks instances create` | `--metadata=[KEY=VALUE,...]` | FLAGS | Custom metadata to apply to this instance. |
| `gcloud notebooks instances create` | `--post-startup-script=POST_STARTUP_SCRIPT` | FLAGS | Path to a Bash script that automatically runs after a notebook instance fully boots up. |
| `gcloud notebooks instances create` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The service account on this instance, giving access to other Google Cloud services. |
| `gcloud notebooks instances create` | `--shielded-integrity-monitoring` | FLAGS | Enable monitoring of the boot integrity of the instance. |
| `gcloud notebooks instances create` | `--shielded-secure-boot` | FLAGS | Boot instance with secure boot enabled. |
| `gcloud notebooks instances create` | `--shielded-vtpm` | FLAGS | Boot instance with TPM (Trusted Platform Module) enabled. |
| `gcloud notebooks instances create` | `--tags=[TAGS,...]` | FLAGS | Tags to apply to this instance. |
| `gcloud notebooks instances create` | `--accelerator-core-count=ACCELERATOR_CORE_COUNT` | FLAGS | Count of cores of this accelerator. |
| `gcloud notebooks instances create` | `--accelerator-type=ACCELERATOR_TYPE` | FLAGS | Type of this accelerator. |
| `gcloud notebooks instances create` | `--boot-disk-size=BOOT_DISK_SIZE` | FLAGS | Size of boot disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). |
| `gcloud notebooks instances create` | `--boot-disk-type=BOOT_DISK_TYPE` | FLAGS | Type of boot disk attached to this instance, defaults to standard persistent disk (PD\_STANDARD). |
| `gcloud notebooks instances create` | `--container-repository=CONTAINER_REPOSITORY` | FLAGS | The path to the container image repository. |
| `gcloud notebooks instances create` | `--container-tag=CONTAINER_TAG` | FLAGS | The tag of the container image. |
| `gcloud notebooks instances create` | `--environment=ENVIRONMENT` | FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud notebooks instances create` | `--environment-location=ENVIRONMENT_LOCATION` | FLAGS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances create` | `--vm-image-project=VM_IMAGE_PROJECT` | FLAGS | The ID of the Google Cloud project that this VM image belongs to. Default: "deeplearning-platform-release". |
| `gcloud notebooks instances create` | `--vm-image-family=VM_IMAGE_FAMILY` | FLAGS | Use this VM image family to find the image; the newest image in this family will be used. Default: "common-cpu". |
| `gcloud notebooks instances create` | `--vm-image-name=VM_IMAGE_NAME` | FLAGS | Use this VM image name to find the image. |
| `gcloud notebooks instances create` | `--custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH` | FLAGS | Specify a custom Cloud Storage path where the GPU driver is stored. |
| `gcloud notebooks instances create` | `--install-gpu-driver` | FLAGS | Whether the end user authorizes Google Cloud to install a GPU driver on this instance. |
| `gcloud notebooks instances create` | `--data-disk-size=DATA_DISK_SIZE` | FLAGS | Size of data disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). |
| `gcloud notebooks instances create` | `--data-disk-type=DATA_DISK_TYPE` | FLAGS | Type of data disk attached to this instance, defaults to standard persistent disk (PD\_STANDARD). |
| `gcloud notebooks instances create` | `--no-remove-data-disk` | FLAGS | If true, the data disk will not be auto deleted when deleting the instance. |
| `gcloud notebooks instances create` | `--disk-encryption=DISK_ENCRYPTION` | FLAGS | Disk encryption method used on the boot disk, defaults to GMEK. |
| `gcloud notebooks instances create` | `--kms-key=KMS_KEY` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud notebooks instances create` | `--kms-keyring=KMS_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud notebooks instances create` | `--kms-location=KMS_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud notebooks instances create` | `--kms-project=KMS_PROJECT` | FLAGS | The Google Cloud project for the key. |
| `gcloud notebooks instances create` | `--network=NETWORK` | FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud notebooks instances create` | `--no-proxy-access` | FLAGS | If true, the notebook instance will not register with the proxy. |
| `gcloud notebooks instances create` | `--no-public-ip` | FLAGS | If specified, no public IP will be assigned to this instance. |
| `gcloud notebooks instances create` | `--subnet=SUBNET` | FLAGS | ID of the subnetwork or fully qualified identifier for the subnetwork. |
| `gcloud notebooks instances create` | `--subnet-region=SUBNET_REGION` | FLAGS | Google Cloud region of this subnetwork https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances create` | `--reservation=RESERVATION` | FLAGS | The name of the reservation, required when --reservation-affinity=SPECIFIC\_RESERVATION. |
| `gcloud notebooks instances create` | `--reservation-affinity=RESERVATION_AFFINITY` | FLAGS | The type of reservation for the instance. Default: "TYPE\_UNSPECIFIED". |
| `gcloud notebooks instances delete` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances describe` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances diagnose` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances diagnose` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances diagnose` | `--gcs-bucket=GCS_BUCKET` | REQUIRED FLAGS | The Cloud Storage bucket where the log files generated from the diagnose command will be stored. |
| `gcloud notebooks instances diagnose` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances diagnose` | `--enable-copy-home-files` | OPTIONAL FLAGS | Enables flag to copy all /home/jupyter folder contents |
| `gcloud notebooks instances diagnose` | `--enable-packet-capture` | OPTIONAL FLAGS | Enables flag to capture packets from the instance for 30 seconds |
| `gcloud notebooks instances diagnose` | `--enable-repair` | OPTIONAL FLAGS | Enables flag to repair service for instance |
| `gcloud notebooks instances diagnose` | `--relative-path=RELATIVE_PATH` | OPTIONAL FLAGS | Defines the relative storage path in the Cloud Storage bucket where the diagnostic logs will be written. |
| `gcloud notebooks instances diagnose` | `--timeout-minutes=TIMEOUT_MINUTES` | OPTIONAL FLAGS | Maximum amount of time in minutes before the operation times out |
| `gcloud notebooks instances get-health` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances get-health` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances get-iam-policy` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the notebook instance. |
| `gcloud notebooks instances get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud notebooks instances get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud notebooks instances get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud notebooks instances get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud notebooks instances is-upgradeable` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances is-upgradeable` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances list` | `--location=LOCATION` | FLAGS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud notebooks instances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud notebooks instances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud notebooks instances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud notebooks instances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud notebooks instances migrate` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances migrate` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances migrate` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances migrate` | `--post-startup-script-option=POST_STARTUP_SCRIPT_OPTION` | FLAGS | // Specifies the behavior of post startup script during migration. Default: "POST\_STARTUP\_SCRIPT\_OPTION\_UNSPECIFIED". |
| `gcloud notebooks instances register` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances register` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances register` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances remove-iam-policy-binding` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the notebook instance. |
| `gcloud notebooks instances remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud notebooks instances remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud notebooks instances reset` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances reset` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances reset` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks instances rollback` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud notebooks instances rollback` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks instances rollback` | `--target-snapshot=TARGET_SNAPSHOT` | REQUIRED FLAGS | The saved snapshot to rollback to |
| `gcloud notebooks instances rollback` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `diagnose` / `is-upgradeable` / `migrate` / `register` / `reset` / `rollback` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs: the `--gcs-bucket` description of `gcloud notebooks instances diagnose` in `gcloud help` says "storage.buckets.writer permissions must be given to project's service account or user credential". Cloud Storage has no IAM permission named `storage.buckets.writer` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14, lists the `storage.buckets.*` and `storage.objects.*` permissions); writing the log files to the bucket takes `storage.objects.create`, which is in, for example, Storage Object Creator (`roles/storage.objectCreator`) and Storage Legacy Bucket Writer (`roles/storage.legacyBucketWriter`). The help does not say which other permissions `diagnose` uses (Adapted).
- Corrected from the official docs: the `rollback` example of `gcloud notebooks instances rollback` passes `target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf` without the leading `--`; the SYNOPSIS requires `--target-snapshot=TARGET_SNAPSHOT`, and gcloud 593.0.0 rejects the example ("unrecognized arguments: target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf (did you mean '--target-snapshot'?)"). This page writes `--target-snapshot=...` in the example (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page says "On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed." and "Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says "On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs)." (https://docs.cloud.google.com/vertex-ai/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date). The successor is Workbench instances, which continue. `gcloud notebooks` calls the Notebooks API v1 (GA) or v1beta1 (alpha, beta) (`ApiVersionSelector` in `googlecloudsdk/api_lib/notebooks/util.py` of Google Cloud CLI 593.0.0); in the v1 Discovery document, `Runtime` is "The definition of a Runtime for a managed notebook instance." and `instances.migrate` "Migrates an existing User-Managed Notebook to Workbench Instances.". `gcloud workbench` calls v2 (`googlecloudsdk/api_lib/workbench/util.py`), the version of Workbench instances.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
