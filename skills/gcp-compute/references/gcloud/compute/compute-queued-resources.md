---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/queued-resources
---

# gcloud compute queued-resources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute queued-resources cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute queued-resources cancel - cancel Compute Engine queued
        resources

SYNOPSIS
    gcloud alpha compute queued-resources cancel NAME [NAME ...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel Compute Engine queued resources with the names
    'queued-resource-1' and 'queued-resource-2', run:

        $ gcloud alpha compute queued-resources cancel queued-resource-1 \
            queued-resource-2 \
            --project=PROJECT_ID
```

### gcloud alpha compute queued-resources create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute queued-resources create - create a Compute Engine
        queued resource

SYNOPSIS
    gcloud alpha compute queued-resources create NAME
        (--name-pattern=NAME_PATTERN | --predefined-names=[INSTANCE_NAME,...])
        (--valid-until-duration=VALID_UNTIL_DURATION
          | --valid-until-time=VALID_UNTIL_TIME)
        [--accelerator=[count=COUNT],[type=TYPE]] [--no-address] [--async]
        [--no-boot-disk-auto-delete]
        [--boot-disk-device-name=BOOT_DISK_DEVICE_NAME]
        [--boot-disk-interface=BOOT_DISK_INTERFACE]
        [--boot-disk-kms-key-service-account=BOOT_DISK_KMS_KEY_SERVICE_ACCOUNT]
        [--boot-disk-provisioned-iops=BOOT_DISK_PROVISIONED_IOPS]
        [--boot-disk-provisioned-throughput=BOOT_DISK_PROVISIONED_THROUGHPUT]
        [--boot-disk-size=BOOT_DISK_SIZE] [--boot-disk-type=BOOT_DISK_TYPE]
        [--can-ip-forward] [--count=COUNT] [--create-disk=[PROPERTY=VALUE,...]]
        [--description=DESCRIPTION]
        [--discard-local-ssds-at-termination-timestamp=DISCARD_LOCAL_SSDS_AT_TERMINATION_TIMESTAMP]
        [--disk=[boot=BOOT],
          [device-name=DEVICE-NAME],[name=NAME],[scope=SCOPE]]
        [--enable-display-device] [--[no-]enable-nested-virtualization]
        [--[no-]enable-uefi-networking] [--enable-watchdog-timer]
        [--erase-windows-vss-signature] [--graceful-shutdown]
        [--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION]
        [--host-error-timeout-seconds=HOST_ERROR_TIMEOUT_SECONDS]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE]
        [--instance-termination-action=INSTANCE_TERMINATION_ACTION]
        [--labels=[KEY=VALUE,...]]
        [--local-ssd=[device-name=DEVICE-NAME],
          [interface=INTERFACE],[size=SIZE]]
        [--local-ssd-recovery-timeout=LOCAL_SSD_RECOVERY_TIMEOUT]
        [--location-policy=[ZONE=POLICY,...]] [--machine-type=MACHINE_TYPE]
        [--maintenance-interval=MAINTENANCE_INTERVAL]
        [--max-run-duration=MAX_RUN_DURATION]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]]
        [--min-count=MIN_COUNT] [--min-cpu-platform=PLATFORM]
        [--min-node-cpu=MIN_NODE_CPU] [--network=NETWORK]
        [--network-interface=[PROPERTY=VALUE,...]]
        [--network-performance-configs=[PROPERTY=VALUE,...]]
        [--network-tier=NETWORK_TIER] [--numa-node-count=NUMA_NODE_COUNT]
        [--per-instance-hostnames=[INSTANCE_NAME=INSTANCE_HOSTNAME,...]]
        [--performance-monitoring-unit=PERFORMANCE_MONITORING_UNIT]
        [--post-key-revocation-action-type=POLICY] [--preemptible]
        [--preemption-notice-duration=PREEMPTION_NOTICE_DURATION]
        [--provisioning-model=PROVISIONING_MODEL]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--resource-policies=[RESOURCE_POLICY,...]] [--no-restart-on-failure]
        [--secure-tags=SECURE_TAG,[SECURE_TAG,...]]
        [--shielded-integrity-monitoring] [--shielded-secure-boot]
        [--shielded-vtpm] [--[no-]skip-guest-os-shutdown]
        [--source-instance-template=SOURCE_INSTANCE_TEMPLATE]
        [--stack-type=STACK_TYPE] [--subnet=SUBNET]
        [--svsm-config=[PROPERTY=VALUE,...]] [--tags=TAG,[TAG,...]]
        [--target-distribution-shape=SHAPE]
        [--termination-time=TERMINATION_TIME]
        [--threads-per-core=THREADS_PER_CORE] [--turbo-mode=TURBO_MODE]
        [--visible-core-count=VISIBLE_CORE_COUNT] [--vsock-mode=VSOCK_MODE]
        [--zone=ZONE]
        [--boot-disk-kms-key=BOOT_DISK_KMS_KEY
          : --boot-disk-kms-keyring=BOOT_DISK_KMS_KEYRING
          --boot-disk-kms-location=BOOT_DISK_KMS_LOCATION
          --boot-disk-kms-project=BOOT_DISK_KMS_PROJECT]
        [--confidential-compute
          | --confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--image-project=IMAGE_PROJECT
          --source-snapshot-region=SOURCE_SNAPSHOT_REGION --image=IMAGE
          | --image-family=IMAGE_FAMILY | --source-snapshot=SOURCE_SNAPSHOT]
        [--maintenance-policy=MAINTENANCE_POLICY
          | --on-host-maintenance=MAINTENANCE_POLICY]
        [--public-dns | --no-public-dns]
        [--reservation=RESERVATION
          --reservation-affinity=RESERVATION_AFFINITY; default="any"]
        [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a queued resource, run:

        $ gcloud alpha compute queued-resources create queued-resource-1 \
            --count=1 --name-pattern=instance-# --valid-until-duration=7d \
            --zone=us-central1-a \
            --project=PROJECT_ID
```

### gcloud alpha compute queued-resources delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute queued-resources delete - delete Compute Engine queued
        resources

SYNOPSIS
    gcloud alpha compute queued-resources delete NAME [NAME ...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete Compute Engine queued resources with the names
    'queued-resource-1' and 'queued-resource-2', run:

        $ gcloud alpha compute queued-resources delete queued-resource-1 \
            queued-resource-2 \
            --project=PROJECT_ID
```

### gcloud alpha compute queued-resources describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute queued-resources describe - describe a Compute Engine
        queued resource

SYNOPSIS
    gcloud alpha compute queued-resources describe NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Compute Engine queued resource with the name
    'queued-resource-1', run:

        $ gcloud alpha compute queued-resources describe queued-resource-1 \
            --project=PROJECT_ID
```

### gcloud alpha compute queued-resources list

```text
NAME
    gcloud alpha compute queued-resources list - list Google Compute Engine
        queued resources

SYNOPSIS
    gcloud alpha compute queued-resources list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--zones=ZONE,[ZONE,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all queued resources in a project in table form, run:

        $ gcloud alpha compute queued-resources list

    To list the URIs of all queued resources in a project, run:

        $ gcloud alpha compute queued-resources list --uri

    To list all queued resources in the us-central1-b and europe-west1-d zones,
    run:

        $ gcloud alpha compute queued-resources list \
            --filter="zone:( us-central1-b europe-west1-d )"
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute queued-resources cancel` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the queued resources to cancel. |
| `gcloud alpha compute queued-resources cancel` | `--zone=ZONE` | FLAGS | Zone of the queued resources to cancel. |
| `gcloud alpha compute queued-resources create` | `NAME` | POSITIONAL ARGUMENTS | Name of the queued resource to create. |
| `gcloud alpha compute queued-resources create` | `--name-pattern=NAME_PATTERN` | REQUIRED FLAGS | Name pattern for generating instance names. |
| `gcloud alpha compute queued-resources create` | `--predefined-names=[INSTANCE_NAME,...]` | REQUIRED FLAGS | List of predefined names for the Compute Engine virtual machines being created. |
| `gcloud alpha compute queued-resources create` | `--valid-until-duration=VALID_UNTIL_DURATION` | REQUIRED FLAGS | Relative deadline for waiting for capacity. |
| `gcloud alpha compute queued-resources create` | `--valid-until-time=VALID_UNTIL_TIME` | REQUIRED FLAGS | Absolute deadline for waiting for capacity in RFC3339 text format. |
| `gcloud alpha compute queued-resources create` | `--accelerator=[count=COUNT],[type=TYPE]` | OPTIONAL FLAGS | Attaches accelerators (e.g. GPUs) to the instances. |
| `gcloud alpha compute queued-resources create` | `--no-address` | OPTIONAL FLAGS | If provided, the instances are not assigned external IP addresses. |
| `gcloud alpha compute queued-resources create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-auto-delete` | OPTIONAL FLAGS | Automatically delete boot disks when their instances are deleted. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-device-name=BOOT_DISK_DEVICE_NAME` | OPTIONAL FLAGS | The name the guest operating system will see for the boot disk. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-interface=BOOT_DISK_INTERFACE` | OPTIONAL FLAGS | Indicates the interface to use for the boot disk. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-kms-key-service-account=BOOT_DISK_KMS_KEY_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Email address of the service account to use to request boot disk protection with a KMS key. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-provisioned-iops=BOOT_DISK_PROVISIONED_IOPS` | OPTIONAL FLAGS | Indicates how many IOPS to provision for the disk. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-provisioned-throughput=BOOT_DISK_PROVISIONED_THROUGHPUT` | OPTIONAL FLAGS | Indicates how much throughput to provision for the disk. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-size=BOOT_DISK_SIZE` | OPTIONAL FLAGS | The size of the boot disk. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-type=BOOT_DISK_TYPE` | OPTIONAL FLAGS | The type of the boot disk. |
| `gcloud alpha compute queued-resources create` | `--can-ip-forward` | OPTIONAL FLAGS | If provided, allows the instances to send and receive packets with non-matching destination or source IP addresses. |
| `gcloud alpha compute queued-resources create` | `--count=COUNT` | OPTIONAL FLAGS | Number of Compute Engine virtual machines to create. |
| `gcloud alpha compute queued-resources create` | `--create-disk=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | Creates and attaches persistent disks to the instances. |
| `gcloud alpha compute queued-resources create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Specifies a textual description of the instances. |
| `gcloud alpha compute queued-resources create` | `--discard-local-ssds-at-termination-timestamp=DISCARD_LOCAL_SSDS_AT_TERMINATION_TIMESTAMP` | OPTIONAL FLAGS | Required to be set to true and only allowed for VMs that have one or more local SSDs, use --instance-termination-action=STOP, and use either --max-run-duration or --termination-time. |
| `gcloud alpha compute queued-resources create` | `--disk=[boot=BOOT],[device-name=DEVICE-NAME],[name=NAME],[scope=SCOPE]` | OPTIONAL FLAGS | Attaches persistent disks to the instances. |
| `gcloud alpha compute queued-resources create` | `--enable-display-device` | OPTIONAL FLAGS | Enable a display device on VM instances. |
| `gcloud alpha compute queued-resources create` | `--[no-]enable-nested-virtualization` | OPTIONAL FLAGS | If set to true, enables nested virtualization for the instance. |
| `gcloud alpha compute queued-resources create` | `--[no-]enable-uefi-networking` | OPTIONAL FLAGS | If set to true, enables UEFI networking for the instance creation. |
| `gcloud alpha compute queued-resources create` | `--enable-watchdog-timer` | OPTIONAL FLAGS | Enable a watchdog timer device on VM instances. |
| `gcloud alpha compute queued-resources create` | `--erase-windows-vss-signature` | OPTIONAL FLAGS | Specifies whether the disk restored from source snapshots or source machine image should erase Windows specific VSS signature. |
| `gcloud alpha compute queued-resources create` | `--graceful-shutdown` | OPTIONAL FLAGS | Enables graceful shutdown for the instance. |
| `gcloud alpha compute queued-resources create` | `--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION` | OPTIONAL FLAGS | Specifies the maximum time for the graceful shutdown. |
| `gcloud alpha compute queued-resources create` | `--host-error-timeout-seconds=HOST_ERROR_TIMEOUT_SECONDS` | OPTIONAL FLAGS | The timeout in seconds for host error detection. |
| `gcloud alpha compute queued-resources create` | `--identity=IDENTITY` | OPTIONAL FLAGS | The workload identity to use for the instance. |
| `gcloud alpha compute queued-resources create` | `--[no-]identity-certificate` | OPTIONAL FLAGS | Enables or disables managed workload identity certificates on a VM. |
| `gcloud alpha compute queued-resources create` | `--identity-type=IDENTITY_TYPE` | OPTIONAL FLAGS | Configures the identity type to use for the instance. |
| `gcloud alpha compute queued-resources create` | `--instance-termination-action=INSTANCE_TERMINATION_ACTION` | OPTIONAL FLAGS | Specifies the termination action that will be taken upon VM preemption (--provisioning-model=SPOT) or automatic instance termination (--max-run-duration or --termination-time). |
| `gcloud alpha compute queued-resources create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud alpha compute queued-resources create` | `--local-ssd=[device-name=DEVICE-NAME],[interface=INTERFACE],[size=SIZE]` | OPTIONAL FLAGS | Attaches a local SSD to the instances. |
| `gcloud alpha compute queued-resources create` | `--local-ssd-recovery-timeout=LOCAL_SSD_RECOVERY_TIMEOUT` | OPTIONAL FLAGS | Specifies the maximum amount of time a Local Ssd Vm should wait while recovery of the Local Ssd state is attempted. |
| `gcloud alpha compute queued-resources create` | `--location-policy=[ZONE=POLICY,...]` | OPTIONAL FLAGS | Policy for which zones to include or exclude during bulk instance creation within a region. |
| `gcloud alpha compute queued-resources create` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | Specifies the machine type used for the instances. |
| `gcloud alpha compute queued-resources create` | `--maintenance-interval=MAINTENANCE_INTERVAL` | OPTIONAL FLAGS | Specifies how infrastructure upgrades should be applied to the VM. |
| `gcloud alpha compute queued-resources create` | `--max-run-duration=MAX_RUN_DURATION` | OPTIONAL FLAGS | Limits how long this VM instance can run, specified as a duration relative to the last time when the VM began running. |
| `gcloud alpha compute queued-resources create` | `--metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Metadata to be made available to the guest operating system running on the instances. |
| `gcloud alpha compute queued-resources create` | `--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]` | OPTIONAL FLAGS | Comma-separated list of key-value pairs where the key is the metadata entry name and the value is the path to a local file containing the metadata content (for example, startup-script=./startup.sh,ssh-keys=./keys.pub). |
| `gcloud alpha compute queued-resources create` | `--min-count=MIN_COUNT` | OPTIONAL FLAGS | The minimum number of Compute Engine virtual machines that must be successfully created for the operation to be considered a success. |
| `gcloud alpha compute queued-resources create` | `--min-cpu-platform=PLATFORM` | OPTIONAL FLAGS | When specified, the VM will be scheduled on host with specified CPU architecture or a newer one. |
| `gcloud alpha compute queued-resources create` | `--min-node-cpu=MIN_NODE_CPU` | OPTIONAL FLAGS | Minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. |
| `gcloud alpha compute queued-resources create` | `--network=NETWORK` | OPTIONAL FLAGS | Specifies the network that the VM instances are a part of. |
| `gcloud alpha compute queued-resources create` | `--network-interface=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | Adds a network interface to the instance. |
| `gcloud alpha compute queued-resources create` | `--network-performance-configs=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | Network performance configuration settings for the instance, formatted as a comma-separated list of key-value pairs. |
| `gcloud alpha compute queued-resources create` | `--network-tier=NETWORK_TIER` | OPTIONAL FLAGS | Specifies the network tier that will be used to configure the instance. |
| `gcloud alpha compute queued-resources create` | `--numa-node-count=NUMA_NODE_COUNT` | OPTIONAL FLAGS | The number of virtual NUMA nodes for the instance. |
| `gcloud alpha compute queued-resources create` | `--per-instance-hostnames=[INSTANCE_NAME=INSTANCE_HOSTNAME,...]` | OPTIONAL FLAGS | Specify the hostname of the instance to be created. |
| `gcloud alpha compute queued-resources create` | `--performance-monitoring-unit=PERFORMANCE_MONITORING_UNIT` | OPTIONAL FLAGS | The type of performance monitoring counters (PMCs) to enable in the instance. |
| `gcloud alpha compute queued-resources create` | `--post-key-revocation-action-type=POLICY` | OPTIONAL FLAGS | Specifies the behavior of the instance when the KMS key of one of its attached disks is revoked. |
| `gcloud alpha compute queued-resources create` | `--preemptible` | OPTIONAL FLAGS | If provided, instances will be preemptible and time-limited. |
| `gcloud alpha compute queued-resources create` | `--preemption-notice-duration=PREEMPTION_NOTICE_DURATION` | OPTIONAL FLAGS | Only allowed with --provisioning-model=SPOT. |
| `gcloud alpha compute queued-resources create` | `--provisioning-model=PROVISIONING_MODEL` | OPTIONAL FLAGS | Specifies the provisioning model for your VM instances. |
| `gcloud alpha compute queued-resources create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | Specifies a list of resource manager tags to apply to the instance. |
| `gcloud alpha compute queued-resources create` | `--resource-policies=[RESOURCE_POLICY,...]` | OPTIONAL FLAGS | A list of resource policy names to be added to the instance. |
| `gcloud alpha compute queued-resources create` | `--restart-on-failure` | OPTIONAL FLAGS | The instances will be restarted if they are terminated by Compute Engine. |
| `gcloud alpha compute queued-resources create` | `--secure-tags=SECURE_TAG,[SECURE_TAG,...]` | OPTIONAL FLAGS | Specifies a list of secure tags to apply to the instance. |
| `gcloud alpha compute queued-resources create` | `--shielded-integrity-monitoring` | OPTIONAL FLAGS | Enables monitoring and attestation of the boot integrity of the instance. |
| `gcloud alpha compute queued-resources create` | `--shielded-secure-boot` | OPTIONAL FLAGS | The instance boots with secure boot enabled. |
| `gcloud alpha compute queued-resources create` | `--shielded-vtpm` | OPTIONAL FLAGS | The instance boots with the TPM (Trusted Platform Module) enabled. |
| `gcloud alpha compute queued-resources create` | `--[no-]skip-guest-os-shutdown` | OPTIONAL FLAGS | If enabled, then, when the instance is stopped or deleted, the instance is immediately stopped without giving time to the guest OS to cleanly shut down. |
| `gcloud alpha compute queued-resources create` | `--source-instance-template=SOURCE_INSTANCE_TEMPLATE` | OPTIONAL FLAGS | The name of the instance template that the instance will be created from. |
| `gcloud alpha compute queued-resources create` | `--stack-type=STACK_TYPE` | OPTIONAL FLAGS | Specifies whether IPv6 is enabled on the default network interface. |
| `gcloud alpha compute queued-resources create` | `--subnet=SUBNET` | OPTIONAL FLAGS | Specifies the subnet that the VM instances are a part of. |
| `gcloud alpha compute queued-resources create` | `--svsm-config=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | Secure VM Service Module (SVSM) is supported on AMD Secure Nested Paging (SEV-SNP) VMs for additional security. |
| `gcloud alpha compute queued-resources create` | `--tags=TAG,[TAG,...]` | OPTIONAL FLAGS | Specifies a list of tags to apply to the instance. |
| `gcloud alpha compute queued-resources create` | `--target-distribution-shape=SHAPE` | OPTIONAL FLAGS | Specifies whether and how to distribute VMs across multiple zones in a region or to enforce placement of VMs in a single zone. |
| `gcloud alpha compute queued-resources create` | `--termination-time=TERMINATION_TIME` | OPTIONAL FLAGS | Limits how long this VM instance can run, specified as a time. |
| `gcloud alpha compute queued-resources create` | `--threads-per-core=THREADS_PER_CORE` | OPTIONAL FLAGS | The number of visible threads per physical core. |
| `gcloud alpha compute queued-resources create` | `--turbo-mode=TURBO_MODE` | OPTIONAL FLAGS | Turbo mode to use for the instance. |
| `gcloud alpha compute queued-resources create` | `--visible-core-count=VISIBLE_CORE_COUNT` | OPTIONAL FLAGS | The number of physical cores to expose to the instance's guest operating system. |
| `gcloud alpha compute queued-resources create` | `--vsock-mode=VSOCK_MODE` | OPTIONAL FLAGS | Specifies the vsock mode for the instance. |
| `gcloud alpha compute queued-resources create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the queued resource to create. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-kms-key=BOOT_DISK_KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-kms-keyring=BOOT_DISK_KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-kms-location=BOOT_DISK_KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alpha compute queued-resources create` | `--boot-disk-kms-project=BOOT_DISK_KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alpha compute queued-resources create` | `--confidential-compute` | OPTIONAL FLAGS | (DEPRECATED) The instance boots with Confidential Computing enabled. |
| `gcloud alpha compute queued-resources create` | `--confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE` | OPTIONAL FLAGS | The instance boots with Confidential Computing enabled. |
| `gcloud alpha compute queued-resources create` | `--custom-cpu=CUSTOM_CPU` | OPTIONAL FLAGS | Number of vCPUs required for a custom machine type configuration. |
| `gcloud alpha compute queued-resources create` | `--custom-memory=CUSTOM_MEMORY` | OPTIONAL FLAGS | Amount of memory allocated for a custom machine type instance. |
| `gcloud alpha compute queued-resources create` | `--custom-extensions` | OPTIONAL FLAGS | Enables extended custom machine types for the instance, allowing the memory-to-vCPU ratio to exceed standard limitations. |
| `gcloud alpha compute queued-resources create` | `--custom-vm-type=CUSTOM_VM_TYPE` | OPTIONAL FLAGS | Base machine series used to construct a custom machine type when configuring custom vCPU and memory dimensions. |
| `gcloud alpha compute queued-resources create` | `--image-project=IMAGE_PROJECT` | OPTIONAL FLAGS | The Google Cloud project against which all image and image family references will be resolved. |
| `gcloud alpha compute queued-resources create` | `--source-snapshot-region=SOURCE_SNAPSHOT_REGION` | OPTIONAL FLAGS | Sets the region for the --source-snapshot flag. |
| `gcloud alpha compute queued-resources create` | `--image=IMAGE` | OPTIONAL FLAGS | Specifies the boot image for the instances. |
| `gcloud alpha compute queued-resources create` | `--image-family=IMAGE_FAMILY` | OPTIONAL FLAGS | The image family for the operating system that the boot disk will be initialized with. |
| `gcloud alpha compute queued-resources create` | `--source-snapshot=SOURCE_SNAPSHOT` | OPTIONAL FLAGS | The name of the source disk snapshot that the instance boot disk will be created from. |
| `gcloud alpha compute queued-resources create` | `--maintenance-policy=MAINTENANCE_POLICY` | OPTIONAL FLAGS | (DEPRECATED) Specifies the behavior of the VMs when their host machines undergo maintenance. |
| `gcloud alpha compute queued-resources create` | `--on-host-maintenance=MAINTENANCE_POLICY` | OPTIONAL FLAGS | Specifies the behavior of the VMs when their host machines undergo maintenance. |
| `gcloud alpha compute queued-resources create` | `--public-dns` | OPTIONAL FLAGS | Assigns a public DNS name to the instance. |
| `gcloud alpha compute queued-resources create` | `--no-public-dns` | OPTIONAL FLAGS | If provided, the instance will not be assigned a public DNS name. |
| `gcloud alpha compute queued-resources create` | `--reservation=RESERVATION` | OPTIONAL FLAGS | The name of the reservation, required when --reservation-affinity is one of: specific, specific-then-any-reservation or specific-then-no-reservation. |
| `gcloud alpha compute queued-resources create` | `--reservation-affinity=RESERVATION_AFFINITY` | OPTIONAL FLAGS | The type of reservation for the instance. Default: "any". |
| `gcloud alpha compute queued-resources create` | `--scopes=[SCOPE,...]` | OPTIONAL FLAGS | If not provided, the instance will be assigned the default scopes, described below. |
| `gcloud alpha compute queued-resources create` | `--no-scopes` | OPTIONAL FLAGS | Create the instance without default Google Cloud API access scopes. |
| `gcloud alpha compute queued-resources create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | A service account is an identity attached to the instance. |
| `gcloud alpha compute queued-resources create` | `--no-service-account` | OPTIONAL FLAGS | Create the instance without an attached service account. |
| `gcloud alpha compute queued-resources delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the queued resources to delete. |
| `gcloud alpha compute queued-resources delete` | `--zone=ZONE` | FLAGS | Zone of the queued resources to delete. |
| `gcloud alpha compute queued-resources describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the queued resource to describe. |
| `gcloud alpha compute queued-resources describe` | `--zone=ZONE` | FLAGS | Zone of the queued resource to describe. |
| `gcloud alpha compute queued-resources list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud alpha compute queued-resources list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud alpha compute queued-resources list` | `--zones=ZONE,[ZONE,...]` | FLAGS | If provided, only resources from the given zones are queried. |
| `gcloud alpha compute queued-resources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute queued-resources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute queued-resources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute queued-resources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute queued-resources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/queued-resources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
