---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances
---

# gcloud workbench instances (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workbench instances add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances add-iam-policy-binding - adds IAM policy binding
        for a workbench instance

SYNOPSIS
    gcloud workbench instances add-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of an instance, given an instance
    ID and the binding.

EXAMPLES
    To add an IAM policy binding for the role of roles/notebooks.admin for the
    user 'PRINCIPAL_EMAIL' on the instance 'instance-id', run:

        $ gcloud workbench instances add-iam-policy-binding \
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
          The location of the workbench instance.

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
    This command uses the notebooks/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/notebooks/docs/

NOTES
    This variant is also available:

        $ gcloud beta workbench instances add-iam-policy-binding
```

### gcloud workbench instances check-instance-upgradability

```text
NAME
    gcloud workbench instances check-instance-upgradability - checks if a
        workbench instance is upgradeable

SYNOPSIS
    gcloud workbench instances check-instance-upgradability
        (INSTANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Checks if a workbench instance is upgradeable.

EXAMPLES
    To check if an instance can be upgraded, run:

        $ gcloud workbench instances check-instance-upgradability \
          example-instance --location=us-central1-a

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
    This variant is also available:

        $ gcloud beta workbench instances check-instance-upgradability
```

### gcloud workbench instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances create - creates a workbench instance

SYNOPSIS
    gcloud workbench instances create (INSTANCE : --location=LOCATION)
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

DESCRIPTION
    Creates a workbench instance.

EXAMPLES
    To create an instance from a VmImage family, run:

        $ gcloud workbench instances create example-instance \
            --vm-image-project=cloud-notebooks-managed \
            --vm-image-family=workbench-instances \
            --machine-type=n1-standard-4 --location=us-central1-b \
            --project=PROJECT_ID

    To create an instance from a VmImage name, run:

        $ gcloud workbench instances create example-instance \
            --vm-image-project=cloud-notebooks-managed \
            --vm-image-name=workbench-instances-v20230925-debian-11-py310 \
            --machine-type=n1-standard-4 --location=us-central1-b \
            --project=PROJECT_ID

    To create an instance from a Container Repository, run:

        $ gcloud workbench instances create example-instance \
            --container-repository=gcr.io/deeplearning-platform-release/base-cpu --container-tag=latest --machine-type=n1-standard-4 \
            --location=us-central1-b \
            --project=PROJECT_ID

    To create an instance with shielded-secure-boot, shielded-vtpm and
    shielded-integrity-monitoring disabled, run:

        $ gcloud workbench instances create example-instance \
            --shielded-integrity-monitoring=false \
            --shielded-secure-boot=false --shielded-vtpm=false \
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

     --disable-proxy-access
        If true, the notebook instance will not register with the proxy.

     --enable-managed-euc
        If true, the notebook instance will be created with managed end user
        credentials enabled.

     --enable-third-party-identity
        If true, the notebook instance provide a proxy endpoint which allows
        for third party identity.

     --instance-owners=INSTANCE_OWNERS
        The owners of this instance after creation. Format: alias@example.com.
        Currently supports one owner only. If not specified, all of the service
        account users of the VM instance's service account can use the
        instance.

     --labels=[KEY=VALUE,...]
        Labels to apply to this instance. These can be later modified by the
        setLabels method.

     Gce Setup for the instance

     --confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE
        String. VM instance with CC (Confidential Compute) of type. Supported
        values: SEV.

     --disable-public-ip
        If specified, no public IP will be assigned to this instance.

     --enable-ip-forwarding
        If specified, IP forwarding will be enabled for this instance.

     --machine-type=MACHINE_TYPE
        The Compute Engine machine type
        (https://cloud.google.com/sdk/gcloud/reference/compute/machine-types)
        of this instance.

     --metadata=[KEY=VALUE,...]
        Custom metadata to apply to this instance.

     --min-cpu-platform=MIN_CPU_PLATFORM
        The minimum CPU platform to use for this instance. The list of valid
        values can be found in
        https://cloud.google.com/compute/docs/instances/specify-min-cpu-platform#availablezones

     The service account on this instance, giving access to other Google Cloud
     services. You can use any service account within the same project, but you
     must grant the service account user permission to use the instance. If not
     specified, the Compute Engine default service account is used.

     --service-account-email=SERVICE_ACCOUNT_EMAIL
        The service account on this instance, giving access to other Google
        Cloud services. You can use any service account within the same
        project, but you must grant the service account user permission to use
        the instance. If not specified, the Compute Engine default service
        account is used.

     --tags=[TAGS,...]
        Tags to apply to this instance.

     The hardware accelerator used on this instance. If you use accelerators,
     make sure that your configuration has enough vCPUs and memory to support
     the `machine_type` you have selected.

     --accelerator-core-count=ACCELERATOR_CORE_COUNT
        Count of cores of this accelerator.

     --accelerator-type=ACCELERATOR_TYPE
        Type of this accelerator. ACCELERATOR_TYPE must be one of:
        NVIDIA_TESLA_K80, NVIDIA_TESLA_P100, NVIDIA_TESLA_V100,
        NVIDIA_TESLA_P4, NVIDIA_TESLA_T4, NVIDIA_TESLA_A100, NVIDIA_A100_80GB,
        NVIDIA_TESLA_T4_VWS, NVIDIA_TESLA_P100_VWS, NVIDIA_TESLA_P4_VWS,
        NVIDIA_L4, NVIDIA_H100_80GB, NVIDIA_H100_MEGA_80GB, NVIDIA_H200_141GB,
        NVIDIA_B200, NVIDIA_RTX6000.

     Boot disk configurations.

     --boot-disk-encryption=BOOT_DISK_ENCRYPTION
        Disk encryption method used on the boot disk, defaults to GMEK.
        BOOT_DISK_ENCRYPTION must be one of: GMEK, CMEK.

     --boot-disk-size=BOOT_DISK_SIZE
        Size of boot disk in GB attached to this instance, up to a maximum of
        64000 GB (64 TB). The minimum recommended value is 100 GB. If not
        specified, this defaults to 100.

     --boot-disk-type=BOOT_DISK_TYPE
        Type of boot disk attached to this instance. Defaults to standard
        persistent disk (PD_STANDARD) on machine types that support Persistent
        Disk, and to HYPERDISK_BALANCED on Hyperdisk-only machine series (e.g.
        N4, C4, C4A, M4). BOOT_DISK_TYPE must be one of: PD_STANDARD, PD_SSD,
        PD_BALANCED, PD_EXTREME, HYPERDISK_BALANCED,
        HYPERDISK_BALANCED_HIGH_AVAILABILITY, HYPERDISK_ML.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the boot_disk. The 'Compute Engine Service Agent'
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --boot-disk-kms-key=BOOT_DISK_KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --boot-disk-kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --boot-disk-encryption-key-keyring=BOOT_DISK_ENCRYPTION_KEY_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --boot-disk-kms-key on the command line with a
          fully specified name;
        * provide the argument --boot-disk-encryption-key-keyring on the
          command line.

     --boot-disk-encryption-key-location=BOOT_DISK_ENCRYPTION_KEY_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --boot-disk-kms-key on the command line with a
          fully specified name;
        * provide the argument --boot-disk-encryption-key-location on the
          command line.

     --boot-disk-encryption-key-project=BOOT_DISK_ENCRYPTION_KEY_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --boot-disk-kms-key on the command line with a
          fully specified name;
        * provide the argument --boot-disk-encryption-key-project on the
          command line;
        * set the property core/project.

     At most one of these can be specified:

       --container-repository=CONTAINER_REPOSITORY
          The path to the container image repository. For example:
          gcr.io/{project_id}/{image_name}.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --container-tag=CONTAINER_TAG
          The tag of the container image. If not specified, this defaults to
          the latest tag.

       --vm-image-project=VM_IMAGE_PROJECT; default="cloud-notebooks-managed"
          The ID of the Google Cloud project that this VM image belongs to.
          Format: projects/{project_id}.

       Exactly one of these must be specified:

         --vm-image-family=VM_IMAGE_FAMILY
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

     --data-disk-encryption=DATA_DISK_ENCRYPTION
        Disk encryption method used on the data disk, defaults to GMEK.
        DATA_DISK_ENCRYPTION must be one of: GMEK, CMEK.

     --data-disk-resource-policies=[RESOURCE_POLICIES,...]
        Resource policies to apply to the data disk. Format:
        projects/{project}/regions/{region}/resourcePolicies/{policy}.

     --data-disk-size=DATA_DISK_SIZE
        Size of data disk in GB attached to this instance, up to a maximum of
        64000 GB (64 TB). The minimum recommended value is 100 GB. If not
        specified, this defaults to 100.

     --data-disk-type=DATA_DISK_TYPE
        Type of data disk attached to this instance. Defaults to standard
        persistent disk (PD_STANDARD) on machine types that support Persistent
        Disk, and to HYPERDISK_BALANCED on Hyperdisk-only machine series (e.g.
        N4, C4, C4A, M4). DATA_DISK_TYPE must be one of: PD_STANDARD, PD_SSD,
        PD_BALANCED, PD_EXTREME, HYPERDISK_BALANCED,
        HYPERDISK_BALANCED_HIGH_AVAILABILITY, HYPERDISK_ML, HYPERDISK_EXTREME,
        HYPERDISK_THROUGHPUT.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the data_disk. The 'Compute Engine Service Agent'
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --data-disk-kms-key=DATA_DISK_KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --data-disk-kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --data-disk-encryption-key-keyring=DATA_DISK_ENCRYPTION_KEY_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --data-disk-kms-key on the command line with a
          fully specified name;
        * provide the argument --data-disk-encryption-key-keyring on the
          command line.

     --data-disk-encryption-key-location=DATA_DISK_ENCRYPTION_KEY_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --data-disk-kms-key on the command line with a
          fully specified name;
        * provide the argument --data-disk-encryption-key-location on the
          command line.

     --data-disk-encryption-key-project=DATA_DISK_ENCRYPTION_KEY_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --data-disk-kms-key on the command line with a
          fully specified name;
        * provide the argument --data-disk-encryption-key-project on the
          command line;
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

     --nic-type=NIC_TYPE
        Type of the network interface card. NIC_TYPE must be one of:
        VIRTIO_NET, GVNIC.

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

     Reservation configs.

     --reservation-key=RESERVATION_KEY
        The label key of a reservation resource. To target a specific
        reservation by name, use compute.googleapis.com/reservation-name as the
        key and specify the name of your reservation as its value.

     --reservation-type=RESERVATION_TYPE; default="any"
        Type of the reservation. RESERVATION_TYPE must be one of:

         any
            Consume any available, matching reservation.
         none
            Do not consume from any reserved capacity.
         specific
            Must consume from a specific reservation.

     --reservation-values=[VALUES,...]
        The label value of a reservation resource. To target a specific
        reservation by name, use compute.googleapis.com/reservation-name as the
        key and specify the name of your reservation as its value.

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

        $ gcloud beta workbench instances create
```

### gcloud workbench instances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances delete - deletes a workbench instance

SYNOPSIS
    gcloud workbench instances delete (INSTANCE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a workbench instance.

EXAMPLES
    To delete an instance, run:

        $ gcloud workbench instances delete example-instance \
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
    This variant is also available:

        $ gcloud beta workbench instances delete
```

### gcloud workbench instances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances describe - describes a workbench instance

SYNOPSIS
    gcloud workbench instances describe (INSTANCE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a workbench instance.

EXAMPLES
    To describe an instance, run:

        $ gcloud workbench instances describe example-instance \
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
    This variant is also available:

        $ gcloud beta workbench instances describe
```

### gcloud workbench instances diagnose

Adapted (not in the official docs): in this help text, the `diagnose` example names the target project with the `PROJECT_ID` placeholder; the `--gcs-bucket` description of `diagnose` names the Cloud Storage permission `storage.objects.create` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances diagnose - diagnoses a workbench instance

SYNOPSIS
    gcloud workbench instances diagnose (INSTANCE : --location=LOCATION)
        --gcs-bucket=GCS_BUCKET [--async] [--enable-copy-home-files]
        [--enable-packet-capture] [--enable-repair]
        [--relative-path=RELATIVE_PATH] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Diagnoses a workbench instance.

EXAMPLES
    To diagnose an instance, run:

        $ gcloud workbench instances diagnose example-instance \
          --location=us-west1-b --gcs-bucket=gs://example-bucket \
          --project=PROJECT_ID

    To diagnose an instance with a relative path:

        $ gcloud workbench instances diagnose example-instance \
          --location=us-west1-b --gcs-bucket=gs://example-bucket \
          --relative-path=logs \
          --project=PROJECT_ID

    To diagnose an instance, with packet capture:

        $ gcloud workbench instances diagnose example-instance \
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench instances diagnose
```

### gcloud workbench instances get-config

```text
NAME
    gcloud workbench instances get-config - describes the valid configurations
        for workbench instances

SYNOPSIS
    gcloud workbench instances get-config [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes the valid configurations for workbench instances.

EXAMPLES
    For valid configurations, run:

        $ gcloud workbench instances get-config --location=us-west1-a

FLAGS
     --location=LOCATION
        Google Cloud location of this environment
        https://cloud.google.com/compute/docs/regions-zones/#locations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench instances get-config
```

### gcloud workbench instances get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances get-iam-policy - gets IAM policy for a workbench
        instance

SYNOPSIS
    gcloud workbench instances get-iam-policy (INSTANCE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud workbench instances get-iam-policy displays the IAM policy
    associated with an instance. If formatted as JSON, the output can be edited
    and used as a policy file for set-iam-policy. The output includes an "etag"
    field identifying the version emitted and allowing detection of concurrent
    policy updates; see $ {parent} set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for a given instance, run:

        $ gcloud workbench instances get-iam-policy INSTANCE_ID \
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
          The location of the workbench instance.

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
    This command uses the notebooks/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/notebooks/docs/

NOTES
    This variant is also available:

        $ gcloud beta workbench instances get-iam-policy
```

### gcloud workbench instances list

```text
NAME
    gcloud workbench instances list - lists workbench instances

SYNOPSIS
    gcloud workbench instances list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists workbench instances.

EXAMPLES
    To list instances in a particular location, run:

        $ gcloud workbench instances list --location=us-central1-a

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
    This variant is also available:

        $ gcloud beta workbench instances list
```

### gcloud workbench instances remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances remove-iam-policy-binding - removes IAM policy
        binding for a workbench instance

SYNOPSIS
    gcloud workbench instances remove-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding to the IAM policy of an instance, given an
    instance ID and the binding.

EXAMPLES
    To remove an IAM policy binding for the role of ROLE_ID for the user
    'PRINCIPAL_EMAIL' on the instance 'instance-id', run:

        $ gcloud workbench instances remove-iam-policy-binding \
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
          The location of the workbench instance.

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
    This command uses the notebooks/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/notebooks/docs/

NOTES
    This variant is also available:

        $ gcloud beta workbench instances remove-iam-policy-binding
```

### gcloud workbench instances reset

Adapted (not in the official docs): in this help text, the `reset` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances reset - resets a workbench instance

SYNOPSIS
    gcloud workbench instances reset (INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resets a workbench instance.

EXAMPLES
    To reset an instance, run:

        $ gcloud workbench instances reset example-instance \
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

        $ gcloud beta workbench instances reset
```

### gcloud workbench instances resize-disk

Adapted (not in the official docs): in this help text, the `resize-disk` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances resize-disk - resizes the workbench instance's
        disk

SYNOPSIS
    gcloud workbench instances resize-disk (INSTANCE : --location=LOCATION)
        (--boot-disk-size=BOOT_DISK_SIZE | --data-disk-size=DATA_DISK_SIZE)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resizes the workbench instance's disk.

EXAMPLES
    To increase the boot disk size for an instance, run:

        $ gcloud workbench instances resize-disk example-instance \
          --boot-disk-size=200 --location=us-central1-a \
          --project=PROJECT_ID

    To increase the data disk size for an instance, run:

        $ gcloud workbench instances resize-disk example-instance \
          --data-disk-size=200 --location=us-central1-a \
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
     Disk resizing configurations Amount needs to be greater than the existing
     size.

     Exactly one of these must be specified:

       --boot-disk-size=BOOT_DISK_SIZE
          Size of boot disk in GB attached to this instance, up to a maximum of
          64000 GB (64 TB).

       --data-disk-size=DATA_DISK_SIZE
          Size of data disk in GB attached to this instance, up to a maximum of
          64000 GB (64 TB).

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

        $ gcloud beta workbench instances resize-disk
```

### gcloud workbench instances restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench instances restore - restores the workbench instance to a
        snapshot state

SYNOPSIS
    gcloud workbench instances restore (INSTANCE : --location=LOCATION)
        (--snapshot=SNAPSHOT --snapshot-project=SNAPSHOT_PROJECT) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restores the workbench instance to a snapshot state.

EXAMPLES
    For valid configurations, run:

        $ gcloud workbench instances restore example-instance \
          --snapshot-project=example-project --snapshot=example-snapshot \
          --location=us-west1-a \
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
     Snapshot source to be restored from

     This must be specified.

       --snapshot=SNAPSHOT
          The snapshot name to be restored from.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --snapshot-project=SNAPSHOT_PROJECT
          The project id of the snapshot to be restored from.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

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

        $ gcloud beta workbench instances restore
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workbench instances add-iam-policy-binding` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the workbench instance. |
| `gcloud workbench instances add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud workbench instances add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud workbench instances check-instance-upgradability` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances check-instance-upgradability` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances create` | `--disable-proxy-access` | FLAGS | If true, the notebook instance will not register with the proxy. |
| `gcloud workbench instances create` | `--enable-managed-euc` | FLAGS | If true, the notebook instance will be created with managed end user credentials enabled. |
| `gcloud workbench instances create` | `--enable-third-party-identity` | FLAGS | If true, the notebook instance provide a proxy endpoint which allows for third party identity. |
| `gcloud workbench instances create` | `--instance-owners=INSTANCE_OWNERS` | FLAGS | The owners of this instance after creation. |
| `gcloud workbench instances create` | `--labels=[KEY=VALUE,...]` | FLAGS | Labels to apply to this instance. |
| `gcloud workbench instances create` | `--confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE` | FLAGS | String. |
| `gcloud workbench instances create` | `--disable-public-ip` | FLAGS | If specified, no public IP will be assigned to this instance. |
| `gcloud workbench instances create` | `--enable-ip-forwarding` | FLAGS | If specified, IP forwarding will be enabled for this instance. |
| `gcloud workbench instances create` | `--machine-type=MACHINE_TYPE` | FLAGS | The Compute Engine machine type (https://cloud.google.com/sdk/gcloud/reference/compute/machine-types) of this instance. |
| `gcloud workbench instances create` | `--metadata=[KEY=VALUE,...]` | FLAGS | Custom metadata to apply to this instance. |
| `gcloud workbench instances create` | `--min-cpu-platform=MIN_CPU_PLATFORM` | FLAGS | The minimum CPU platform to use for this instance. |
| `gcloud workbench instances create` | `--service-account-email=SERVICE_ACCOUNT_EMAIL` | FLAGS | The service account on this instance, giving access to other Google Cloud services. |
| `gcloud workbench instances create` | `--tags=[TAGS,...]` | FLAGS | Tags to apply to this instance. |
| `gcloud workbench instances create` | `--accelerator-core-count=ACCELERATOR_CORE_COUNT` | FLAGS | Count of cores of this accelerator. |
| `gcloud workbench instances create` | `--accelerator-type=ACCELERATOR_TYPE` | FLAGS | Type of this accelerator. |
| `gcloud workbench instances create` | `--boot-disk-encryption=BOOT_DISK_ENCRYPTION` | FLAGS | Disk encryption method used on the boot disk, defaults to GMEK. |
| `gcloud workbench instances create` | `--boot-disk-size=BOOT_DISK_SIZE` | FLAGS | Size of boot disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). |
| `gcloud workbench instances create` | `--boot-disk-type=BOOT_DISK_TYPE` | FLAGS | Type of boot disk attached to this instance. |
| `gcloud workbench instances create` | `--boot-disk-kms-key=BOOT_DISK_KMS_KEY` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud workbench instances create` | `--boot-disk-encryption-key-keyring=BOOT_DISK_ENCRYPTION_KEY_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud workbench instances create` | `--boot-disk-encryption-key-location=BOOT_DISK_ENCRYPTION_KEY_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud workbench instances create` | `--boot-disk-encryption-key-project=BOOT_DISK_ENCRYPTION_KEY_PROJECT` | FLAGS | The Google Cloud project for the key. |
| `gcloud workbench instances create` | `--container-repository=CONTAINER_REPOSITORY` | FLAGS | The path to the container image repository. |
| `gcloud workbench instances create` | `--container-tag=CONTAINER_TAG` | FLAGS | The tag of the container image. |
| `gcloud workbench instances create` | `--vm-image-project=VM_IMAGE_PROJECT` | FLAGS | The ID of the Google Cloud project that this VM image belongs to. Default: "cloud-notebooks-managed". |
| `gcloud workbench instances create` | `--vm-image-family=VM_IMAGE_FAMILY` | FLAGS | Use this VM image family to find the image; the newest image in this family will be used. |
| `gcloud workbench instances create` | `--vm-image-name=VM_IMAGE_NAME` | FLAGS | Use this VM image name to find the image. |
| `gcloud workbench instances create` | `--custom-gpu-driver-path=CUSTOM_GPU_DRIVER_PATH` | FLAGS | Specify a custom Cloud Storage path where the GPU driver is stored. |
| `gcloud workbench instances create` | `--install-gpu-driver` | FLAGS | Whether the end user authorizes Google Cloud to install a GPU driver on this instance. |
| `gcloud workbench instances create` | `--data-disk-encryption=DATA_DISK_ENCRYPTION` | FLAGS | Disk encryption method used on the data disk, defaults to GMEK. |
| `gcloud workbench instances create` | `--data-disk-resource-policies=[RESOURCE_POLICIES,...]` | FLAGS | Resource policies to apply to the data disk. |
| `gcloud workbench instances create` | `--data-disk-size=DATA_DISK_SIZE` | FLAGS | Size of data disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). |
| `gcloud workbench instances create` | `--data-disk-type=DATA_DISK_TYPE` | FLAGS | Type of data disk attached to this instance. |
| `gcloud workbench instances create` | `--data-disk-kms-key=DATA_DISK_KMS_KEY` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud workbench instances create` | `--data-disk-encryption-key-keyring=DATA_DISK_ENCRYPTION_KEY_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud workbench instances create` | `--data-disk-encryption-key-location=DATA_DISK_ENCRYPTION_KEY_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud workbench instances create` | `--data-disk-encryption-key-project=DATA_DISK_ENCRYPTION_KEY_PROJECT` | FLAGS | The Google Cloud project for the key. |
| `gcloud workbench instances create` | `--network=NETWORK` | FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud workbench instances create` | `--nic-type=NIC_TYPE` | FLAGS | Type of the network interface card. |
| `gcloud workbench instances create` | `--subnet=SUBNET` | FLAGS | ID of the subnetwork or fully qualified identifier for the subnetwork. |
| `gcloud workbench instances create` | `--subnet-region=SUBNET_REGION` | FLAGS | Google Cloud region of this subnetwork https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances create` | `--reservation-key=RESERVATION_KEY` | FLAGS | The label key of a reservation resource. |
| `gcloud workbench instances create` | `--reservation-type=RESERVATION_TYPE` | FLAGS | Type of the reservation. Default: "any". |
| `gcloud workbench instances create` | `--reservation-values=[VALUES,...]` | FLAGS | The label value of a reservation resource. |
| `gcloud workbench instances create` | `--shielded-integrity-monitoring=SHIELDED_INTEGRITY_MONITORING` | FLAGS | Boolean. |
| `gcloud workbench instances create` | `--shielded-secure-boot=SHIELDED_SECURE_BOOT` | FLAGS | Boolean. |
| `gcloud workbench instances create` | `--shielded-vtpm=SHIELDED_VTPM` | FLAGS | Boolean. |
| `gcloud workbench instances delete` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances describe` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances diagnose` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances diagnose` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances diagnose` | `--gcs-bucket=GCS_BUCKET` | REQUIRED FLAGS | The Cloud Storage bucket where the log files generated from the diagnose command will be stored. |
| `gcloud workbench instances diagnose` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances diagnose` | `--enable-copy-home-files` | OPTIONAL FLAGS | Enables flag to copy all /home/jupyter folder contents |
| `gcloud workbench instances diagnose` | `--enable-packet-capture` | OPTIONAL FLAGS | Enables flag to capture packets from the instance for 30 seconds |
| `gcloud workbench instances diagnose` | `--enable-repair` | OPTIONAL FLAGS | Enables flag to repair service for instance |
| `gcloud workbench instances diagnose` | `--relative-path=RELATIVE_PATH` | OPTIONAL FLAGS | Defines the relative storage path in the Cloud Storage bucket where the diagnostic logs will be written. |
| `gcloud workbench instances get-config` | `--location=LOCATION` | FLAGS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances get-iam-policy` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the workbench instance. |
| `gcloud workbench instances get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud workbench instances get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud workbench instances get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud workbench instances get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud workbench instances list` | `--location=LOCATION` | FLAGS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud workbench instances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud workbench instances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud workbench instances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud workbench instances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud workbench instances remove-iam-policy-binding` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the workbench instance. |
| `gcloud workbench instances remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud workbench instances remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud workbench instances reset` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances reset` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances reset` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances resize-disk` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances resize-disk` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances resize-disk` | `--boot-disk-size=BOOT_DISK_SIZE` | REQUIRED FLAGS | Size of boot disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). |
| `gcloud workbench instances resize-disk` | `--data-disk-size=DATA_DISK_SIZE` | REQUIRED FLAGS | Size of data disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). |
| `gcloud workbench instances resize-disk` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench instances restore` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud workbench instances restore` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench instances restore` | `--snapshot=SNAPSHOT` | REQUIRED FLAGS | The snapshot name to be restored from. |
| `gcloud workbench instances restore` | `--snapshot-project=SNAPSHOT_PROJECT` | REQUIRED FLAGS | The project id of the snapshot to be restored from. |
| `gcloud workbench instances restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `diagnose` / `reset` / `resize-disk` / `restore` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs: the `--gcs-bucket` description of `gcloud workbench instances diagnose` in `gcloud help` says "storage.buckets.writer permissions must be given to project's service account or user credential". Cloud Storage has no IAM permission named `storage.buckets.writer` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14, lists the `storage.buckets.*` and `storage.objects.*` permissions); writing the log files to the bucket takes `storage.objects.create`, which is in, for example, Storage Object Creator (`roles/storage.objectCreator`) and Storage Legacy Bucket Writer (`roles/storage.legacyBucketWriter`). The help does not say which other permissions `diagnose` uses (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
