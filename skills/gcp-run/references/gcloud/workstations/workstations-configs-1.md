---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/configs
---

# gcloud workstations configs (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workstations configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--cluster=CLUSTER`, `--region=REGION`, which the SYNOPSIS requires; the example starts on its own line instead of after "run:" (Notes); the examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`CONFIG_ID --cluster=CLUSTER_ID --region=REGION --project=PROJECT_ID`) and join the lines that `gcloud help` wraps inside an argument; the `--ephemeral-directory` example names the snapshot with the placeholders `PROJECT_ID` and `SNAPSHOT`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations configs create - create a workstation configuration

SYNOPSIS
    gcloud workstations configs create
        (CONFIG : --cluster=CLUSTER --region=REGION)
        [--allowed-ports=[ALLOWED_PORTS,...]] [--async]
        [--boost-config=[BOOST_CONFIG,...]]
        [--boot-disk-size=BOOT_DISK_SIZE; default=50]
        [--container-args=[CONTAINER_ARGS,...]]
        [--container-command=[CONTAINER_COMMAND,...]]
        [--container-env=[CONTAINER_ENV,...]]
        [--container-run-as-user=CONTAINER_RUN_AS_USER]
        [--container-working-dir=CONTAINER_WORKING_DIR]
        [--disable-public-ip-addresses] [--disable-ssh-to-vm]
        [--disable-tcp-connections] [--enable-audit-agent]
        [--enable-confidential-compute] [--enable-nested-virtualization]
        [--enable-ssh-to-vm] [--endpoint-mode=ENDPOINT_MODE]
        [--ephemeral-directory=[PROPERTY=VALUE,...]]
        [--grant-workstation-admin-role-on-create]
        [--idle-timeout=IDLE_TIMEOUT; default=7200]
        [--instance-metadata=[INSTANCE_METADATA,...]] [--labels=[LABELS,...]]
        [--machine-type=MACHINE_TYPE]
        [--max-usable-workstations-count=MAX_USABLE_WORKSTATIONS_COUNT]
        [--network-tags=[NETWORK_TAGS,...]] [--pool-size=POOL_SIZE; default=1]
        [--replica-zones=[REPLICA_ZONES,...]]
        [--running-timeout=RUNNING_TIMEOUT; default=7200]
        [--service-account=SERVICE_ACCOUNT]
        [--service-account-scopes=[SERVICE_ACCOUNT_SCOPES,...]]
        [--shielded-integrity-monitoring] [--shielded-secure-boot]
        [--shielded-vtpm] [--startup-script-uri=STARTUP_SCRIPT_URI]
        [--vm-tags=[VM_TAGS,...]]
        [--accelerator-count=ACCELERATOR_COUNT
          : --accelerator-type=ACCELERATOR_TYPE]
        [--container-custom-image=CONTAINER_CUSTOM_IMAGE
          | --container-predefined-image=CONTAINER_PREDEFINED_IMAGE;
          default="codeoss"]
        [--kms-key=KMS_KEY : --kms-key-service-account=KMS_KEY_SERVICE_ACCOUNT]
        [--no-persistent-storage | --disk-archive-timeout=DISK_ARCHIVE_TIMEOUT
          --disk-provisioned-iops=DISK_PROVISIONED_IOPS
          --disk-provisioned-throughput=DISK_PROVISIONED_THROUGHPUT
          --disk-reclaim-policy=DISK_RECLAIM_POLICY;
          default="delete" --disk-type=DISK_TYPE --disk-size=DISK_SIZE
          | --disk-source-snapshot=DISK_SOURCE_SNAPSHOT
          | --pd-disk-type=PD_DISK_TYPE --pd-reclaim-policy=PD_RECLAIM_POLICY;
          default="delete" --pd-disk-size=PD_DISK_SIZE; default=200
          | --pd-source-snapshot=PD_SOURCE_SNAPSHOT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a workstation configuration.

EXAMPLES
    To create a configuration with the 'e2-standard-8' machine type and a
    IntelliJ image, run:

        $ gcloud workstations configs create CONFIG \
            --machine-type=e2-standard-8 \
            --container-predefined-image=intellij \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --region=REGION

    To create a configuration with a Shielded VM instance that enables Secure
    Boot, virtual trusted platform module (vTPM) and integrity monitoring, run:

        $ gcloud workstations configs create CONFIG \
            --machine-type=e2-standard-4 --shielded-secure-boot \
            --shielded-vtpm --shielded-integrity-monitoring \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --region=REGION

    To create a configuration with a non-default persistent disk containing
    10GB of PD SSD storage, run:

        $ gcloud workstations configs create CONFIG \
            --machine-type=e2-standard-4 --pd-disk-type=pd-ssd \
            --pd-disk-size=10 \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --region=REGION

POSITIONAL ARGUMENTS
     Config resource - The group of arguments defining a config The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONFIG
          ID of the config or fully qualified identifier for the config.

          To set the config attribute:
          + provide the argument config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster for the config.

          To set the cluster attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line;
          + set the property workstations/cluster.

       --region=REGION
          The region for the config.

          To set the region attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --allowed-ports=[ALLOWED_PORTS,...]
        A Single or Range of ports externally accessible in the workstation. If
        not specified defaults to ports 22, 80 and ports 1024-65535.

        To specify a single port, both first and last should be same.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --allowed-ports=first=9000,last=9090 --cluster=CLUSTER_ID \
                --region=REGION --project=PROJECT_ID
            $ gcloud workstations configs create CONFIG_ID \
                --allowed-ports=first=80,last=80 --cluster=CLUSTER_ID \
                --region=REGION --project=PROJECT_ID

        Sets allowed_ports value.

         first
            Required, sets first value.

         last
            Required, sets last value.

        Shorthand Example:

            --allowed-ports=first=int,last=int

        JSON Example:

            --allowed-ports='{"first": int, "last": int}'

        File Example:

            --allowed-ports=path_to_file.(yaml|json)

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --boost-config=[BOOST_CONFIG,...]
        Boost Configuration(s) that workstations running with this
        configuration can boost up to. This includes id (required),
        machine-type, accelerator-type, accelerator-count, pool-size,
        boot-disk-size, enable-nested-virtualization, and
        enable-automatic-failover.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --cluster=CLUSTER_ID --region=REGION \
                --boost-config=id=boost1,machine-type=n1-standard-4,accelerator-type=nvidia-tesla-t4,accelerator-count=1 \
                --project=PROJECT_ID

        Sets boost_config value.

         accelerator-count
            Sets accelerator-count value.

         accelerator-type
            Sets accelerator-type value.

         boot-disk-size
            Sets boot-disk-size value.

         enable-automatic-failover
            Sets enable-automatic-failover value.

         enable-nested-virtualization
            Sets enable-nested-virtualization value.

         id
            Required, sets id value.

         machine-type
            Sets machine-type value.

         pool-size
            Sets pool-size value.

        Shorthand Example:

            --boost-config=accelerator-count=int,accelerator-type=string,boot-disk-size=int,enable-automatic-failover=boolean,enable-nested-virtualization=boolean,id=string,machine-type=string,pool-size=int --boost-config=accelerator-count=int,accelerator-type=string,boot-disk-size=int,enable-automatic-failover=boolean,enable-nested-virtualization=boolean,id=string,machine-type=string,pool-size=int

        JSON Example:

            --boost-config='[{"accelerator-count": int, "accelerator-type": "string", "boot-disk-size": int, "enable-automatic-failover": boolean, "enable-nested-virtualization": boolean, "id": "string", "machine-type": "string", "pool-size": int}]'

        File Example:

            --boost-config=path_to_file.(yaml|json)

     --boot-disk-size=BOOT_DISK_SIZE; default=50
        Size of the boot disk in GB.

     --container-args=[CONTAINER_ARGS,...]
        Arguments passed to the entrypoint.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --container-args=arg_1,arg_2 \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --container-command=[CONTAINER_COMMAND,...]
        If set, overrides the default ENTRYPOINT specified by the image.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --container-command=executable,parameter_1,parameter_2 \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --container-env=[CONTAINER_ENV,...]
        Environment variables passed to the container.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --container-env=key1=value1,key2=value2 \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --container-run-as-user=CONTAINER_RUN_AS_USER
        If set, overrides the USER specified in the image with the given uid.

     --container-working-dir=CONTAINER_WORKING_DIR
        If set, overrides the default DIR specified by the image.

     --disable-public-ip-addresses
        Default value is false. If set, instances will have no public IP
        address.

     --disable-ssh-to-vm
        (DEPRECATED) Default value is False. If set, workstations disable SSH
        connections to the root VM.

        The --disable-ssh-to-vm option is deprecated; use --enable-ssh-to-vm
        instead.

     --disable-tcp-connections
        Default value is false. If set, workstations don't allow plain TCP
        connections.

     --enable-audit-agent
        Whether to enable Linux auditd logging on the workstation. When
        enabled, a service account must also be specified that has
        logging.buckets.write permission on the project.

     --enable-confidential-compute
        Default value is false. If set, instances will have confidential
        compute enabled.

     --enable-nested-virtualization
        Default value is false. If set, instances will have nested
        virtualization enabled.

     --enable-ssh-to-vm
        Default value is False. If set, workstations enable SSH connections to
        the root VM.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --ephemeral-directory=[PROPERTY=VALUE,...]
        Ephemeral directory which won't persist across workstation sessions. An
        ephemeral directory is backed by a Compute Engine persistent disk whose
        mount-path, source-snapshot, source-image, and read-only are
        configurable.

         mount-path
            Location of this directory in the running workstation.

         source-snapshot
            Name of the snapshot to use as the source for the disk. Must be
            empty if [source_image][] is set. Must be empty if [read_only][] is
            false. Updating [source_snapshot][] will update content in the
            ephemeral directory after the workstation is restarted.

         source-image
            Name of the disk image to use as the source for the disk. Must be
            empty if [source_snapshot][] is set. Updating [source_image][] will
            update content in the ephemeral directory after the workstation is
            restarted.

         read-only
            Whether the disk is read only. If true, the disk may be shared by
            multiple VMs and [source_snapshot][] must be set. Set to false when
            not specified and true when specified.

            Example:

                $ gcloud workstations configs create CONFIG_ID \
                    --ephemeral-directory="mount-path=/home2,disk-type=pd-balanced,source-snapshot=projects/PROJECT_ID/global/snapshots/SNAPSHOT,read-only=true" \
                    --cluster=CLUSTER_ID --region=REGION \
                    --project=PROJECT_ID

     --grant-workstation-admin-role-on-create
        Default value is false. If set, creator of a workstation will get
        roles/workstations.policyAdmin role along with roles/workstations.user
        role on the workstation created by them.

     --idle-timeout=IDLE_TIMEOUT; default=7200
        How long (in seconds) to wait before automatically stopping an instance
        that hasn't received any user traffic. A value of 0 indicates that this
        instance should never time out due to idleness.

     --instance-metadata=[INSTANCE_METADATA,...]
        Custom metadata to apply to Compute Engine instances.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --instance-metadata=key1=value1,key2=value2 \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --labels=[LABELS,...]
        Labels that are applied to the configuration and propagated to the
        underlying Compute Engine resources.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --labels=label1=value1,label2=value2 \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --machine-type=MACHINE_TYPE
        Machine type determines the specifications of the Compute Engine
        machines that the workstations created under this configuration will
        run on.

     --max-usable-workstations-count=MAX_USABLE_WORKSTATIONS_COUNT
        Maximum number of workstations under this configuration a user can have
        workstations.workstation.use permission on.

        If not specified, defaults to 0, which indicates a user can have
        unlimited number of workstations under this configuration.

     --network-tags=[NETWORK_TAGS,...]
        Network tags to add to the Google Compute Engine machines backing the
        Workstations.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --network-tags=tag_1,tag_2 \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --pool-size=POOL_SIZE; default=1
        Number of instances to pool for faster Workstation startup.

     --replica-zones=[REPLICA_ZONES,...]
        Specifies the zones the VM and disk resources will be replicated within
        the region. If set, exactly two zones within the workstation cluster's
        region must be specified.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --replica-zones=us-central1-a,us-central1-f \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --running-timeout=RUNNING_TIMEOUT; default=7200
        How long (in seconds) to wait before automatically stopping a
        workstation after it started. A value of 0 indicates that workstations
        using this config should never time out.

     --service-account=SERVICE_ACCOUNT
        Email address of the service account that will be used on VM instances
        used to support this config. This service account must have permission
        to pull the specified container image. If not set, VMs will run without
        a service account, in which case the image must be publicly accessible.

     --service-account-scopes=[SERVICE_ACCOUNT_SCOPES,...]
        Scopes to grant to the service_account. Various scopes are
        automatically added based on feature usage. When specified, users of
        workstations under this configuration must have
        iam.serviceAccounts.actAs on the service account.

     --shielded-integrity-monitoring
        Default value is false. If set, instances will have integrity
        monitoring enabled.

     --shielded-secure-boot
        Default value is false. If set, instances will have Secure Boot
        enabled.

     --shielded-vtpm
        Default value is false. If set, instances will have vTPM enabled.

     --startup-script-uri=STARTUP_SCRIPT_URI
        Link to the startup script stored in Cloud Storage. The script is
        executed on the workstation VM after it is booted.

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --startup-script-uri=gs://{bucket-name}/{object-name} \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     --vm-tags=[VM_TAGS,...]
        Resource manager tags to be bound to the instance. Tag keys and values
        have the same definition as
        https://cloud.google.com/resource-manager/docs/tags/tags-overview

        Example:

            $ gcloud workstations configs create CONFIG_ID \
                --vm-tags=tagKeys/key1=tagValues/value1,tagKeys/key2=tagValues/value2 \
                --cluster=CLUSTER_ID --region=REGION \
                --project=PROJECT_ID

     Accelerator settings

     --accelerator-count=ACCELERATOR_COUNT
        The number of accelerator cards exposed to the instance.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --accelerator-type=ACCELERATOR_TYPE
        The type of accelerator resource to attach to the instance, for
        example, "nvidia-tesla-p100".

     At most one of these can be specified:

       --container-custom-image=CONTAINER_CUSTOM_IMAGE
          A docker image for the workstation. This image must be accessible by
          the service account configured in this configuration
          (--service-account). If no service account is defined, this image
          must be public.

       --container-predefined-image=CONTAINER_PREDEFINED_IMAGE; default="codeoss"
          Code editor on base images. CONTAINER_PREDEFINED_IMAGE must be one
          of:

           base-image
              Base image - no IDE
           clion
              CLion
           codeoss
              Code OSS
           codeoss-cuda
              Code OSS + CUDA toolkit
           goland
              GoLand
           intellij
              IntelliJ IDEA Ultimate
           phpstorm
              PhpStorm
           pycharm
              PyCharm Professional
           rider
              Rider
           rubymine
              RubyMine
           webstorm
              WebStorm

     Encryption key settings

     --kms-key=KMS_KEY
        The customer-managed encryption key to use for this config. If not
        specified, a Google-managed encryption key is used.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-key-service-account=KMS_KEY_SERVICE_ACCOUNT
        The service account associated with the provided customer-managed
        encryption key.

     At most one of these can be specified:

       --no-persistent-storage
          If set, workstations under this configuration will not have a
          persistent directory.

       Or at least one of these can be specified:

         --disk-archive-timeout=DISK_ARCHIVE_TIMEOUT
            Number of seconds to wait after initially creating or subsequently
            shutting down the workstation before converting its disk into a
            snapshot to save costs. A value of 0 indicates that the disk will
            never be archived.

         --disk-provisioned-iops=DISK_PROVISIONED_IOPS
            Number of I/O operations per second that the disk can handle.
            Values must be between 3000 and 100,000.

         --disk-provisioned-throughput=DISK_PROVISIONED_THROUGHPUT
            Throughput in MB per second that the disk can handle. Values must
            be between 1 and 2,400.

         --disk-reclaim-policy=DISK_RECLAIM_POLICY; default="delete"
            What should happen to the disk after the Workstation is deleted.
            DISK_RECLAIM_POLICY must be one of:

             delete
                The persistent disk will be deleted with the Workstation.
             retain
                The persistent disk will be remain after the workstation is
                deleted and the administrator must manually delete the disk.

         --disk-type=DISK_TYPE
            Type of the persistent directory. DISK_TYPE must be one of:
            pd-standard, pd-balanced, pd-ssd, hyperdisk-balanced-ha.

         At most one of these can be specified:

           --disk-size=DISK_SIZE
              Size of the persistent directory in GB. DISK_SIZE must be one of:
              10, 50, 100, 200, 500, 1000.

           --disk-source-snapshot=DISK_SOURCE_SNAPSHOT
              Name of the snapshot to use as the source for the home disk.

       Or at least one of these can be specified:

         --pd-disk-type=PD_DISK_TYPE
            Type of the persistent directory. PD_DISK_TYPE must be one of:
            pd-standard, pd-balanced, pd-ssd.

         --pd-reclaim-policy=PD_RECLAIM_POLICY; default="delete"
            What should happen to the disk after the Workstation is deleted.
            PD_RECLAIM_POLICY must be one of:

             delete
                The persistent disk will be deleted with the Workstation.
             retain
                The persistent disk will be remain after the workstation is
                deleted and the administrator must manually delete the disk.

         At most one of these can be specified:

           --pd-disk-size=PD_DISK_SIZE; default=200
              Size of the persistent directory in GB. PD_DISK_SIZE must be one
              of: 10, 50, 100, 200, 500, 1000.

           --pd-source-snapshot=PD_SOURCE_SNAPSHOT
              Name of the snapshot to use as the source for the home disk.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations configs create

        $ gcloud beta workstations configs create
```

### gcloud workstations configs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--cluster=CLUSTER`, `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations configs delete - delete a workstation configuration

SYNOPSIS
    gcloud workstations configs delete
        (CONFIG : --cluster=CLUSTER --region=REGION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a workstation configuration.

EXAMPLES
    To delete a configuration, run:

        $ gcloud workstations configs delete WORKSTATION \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --region=REGION

POSITIONAL ARGUMENTS
     Config resource - The name of the configuration to delete. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONFIG
          ID of the config or fully qualified identifier for the config.

          To set the config attribute:
          + provide the argument config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the cluster containing the config.

          To set the cluster attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line;
          + set the property workstations/cluster.

       --region=REGION
          The name of the region of the config.

          To set the region attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations configs delete

        $ gcloud beta workstations configs delete
```

### gcloud workstations configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--cluster=CLUSTER`, `--region=REGION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations configs describe - describe a config

SYNOPSIS
    gcloud workstations configs describe
        (CONFIG : --cluster=CLUSTER --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a config.

EXAMPLES
    To describe a config, run:

        $ gcloud workstations configs describe CONFIG \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --region=REGION

POSITIONAL ARGUMENTS
     Config resource - The name of the config to display. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONFIG
          ID of the config or fully qualified identifier for the config.

          To set the config attribute:
          + provide the argument config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the cluster containing the config.

          To set the cluster attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line;
          + set the property workstations/cluster.

       --region=REGION
          The name of the region of the config.

          To set the region attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations configs describe

        $ gcloud beta workstations configs describe
```

### gcloud workstations configs get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--cluster=CLUSTER`, `--region=REGION`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations configs get-iam-policy - get the IAM policy for a
        configuration

SYNOPSIS
    gcloud workstations configs get-iam-policy
        (CONFIG : --cluster=CLUSTER --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud workstations configs get-iam-policy displays the IAM policy
    associated with a given configuration. If formatted as JSON, the output can
    be edited and used as a policy file for set-iam-policy. The output includes
    an "etag" field identifying the version emitted and allowing detection of
    concurrent policy updates; see $ {parent} set-iam-policy for additional
    details.

EXAMPLES
    To get the IAM policy for a given configuration, run:

        $ gcloud workstations configs get-iam-policy CONFIG \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --region=REGION

POSITIONAL ARGUMENTS
     Config resource - The configuration for which to display the IAM policy.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONFIG
          ID of the config or fully qualified identifier for the config.

          To set the config attribute:
          + provide the argument config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the cluster containing the config.

          To set the cluster attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line;
          + set the property workstations/cluster.

       --region=REGION
          The name of the region of the config.

          To set the region attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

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
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations configs get-iam-policy

        $ gcloud beta workstations configs get-iam-policy
```

### gcloud workstations configs list

```text
NAME
    gcloud workstations configs list - list workstation configurations

SYNOPSIS
    gcloud workstations configs list [--endpoint-mode=ENDPOINT_MODE]
        [--cluster=CLUSTER --region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all workstation configurations under the specified cluster.

EXAMPLES
    To list workstation configurations, run:

        $ gcloud workstations configs list

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     Cluster resource - The cluster of the configurations to display. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --cluster on the command line with a fully
        specified name;
      * set the property workstations/cluster with a fully specified name;
      * default is all clusters with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --cluster=CLUSTER
        ID of the cluster or fully qualified identifier for the cluster.

        To set the cluster attribute:
        * provide the argument --cluster on the command line;
        * set the property workstations/cluster;
        * default is all clusters .

     --region=REGION
        The name of the region of the cluster.

        To set the region attribute:
        * provide the argument --cluster on the command line with a fully
          specified name;
        * set the property workstations/cluster with a fully specified name;
        * default is all clusters with a fully specified name;
        * provide the argument --region on the command line;
        * set the property workstations/region;
        * default is all regions .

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
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations configs list

        $ gcloud beta workstations configs list
```

### gcloud workstations configs set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations configs set-iam-policy - set the IAM policy for a
        configuration

SYNOPSIS
    gcloud workstations configs set-iam-policy
        (CONFIG : --cluster=CLUSTER --region=REGION) POLICY_FILE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given configuration as defined in a JSON or
    YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Config resource - The configuration for which to display the IAM policy.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONFIG
          ID of the config or fully qualified identifier for the config.

          To set the config attribute:
          + provide the argument config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the cluster containing the config.

          To set the cluster attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line;
          + set the property workstations/cluster.

       --region=REGION
          The name of the region of the config.

          To set the region attribute:
          + provide the argument config on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations configs set-iam-policy

        $ gcloud beta workstations configs set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud workstations configs get-iam-policy CONFIG \
    --project=PROJECT_ID \
    --cluster=CLUSTER \
    --region=REGION
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workstations configs create` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud workstations configs create` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster for the config. |
| `gcloud workstations configs create` | `--region=REGION` | POSITIONAL ARGUMENTS | The region for the config. |
| `gcloud workstations configs create` | `--allowed-ports=[ALLOWED_PORTS,...]` | FLAGS | A Single or Range of ports externally accessible in the workstation. |
| `gcloud workstations configs create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workstations configs create` | `--boost-config=[BOOST_CONFIG,...]` | FLAGS | Boost Configuration(s) that workstations running with this configuration can boost up to. |
| `gcloud workstations configs create` | `--boot-disk-size=BOOT_DISK_SIZE` | FLAGS | Size of the boot disk in GB. Default: 50. |
| `gcloud workstations configs create` | `--container-args=[CONTAINER_ARGS,...]` | FLAGS | Arguments passed to the entrypoint. |
| `gcloud workstations configs create` | `--container-command=[CONTAINER_COMMAND,...]` | FLAGS | If set, overrides the default ENTRYPOINT specified by the image. |
| `gcloud workstations configs create` | `--container-env=[CONTAINER_ENV,...]` | FLAGS | Environment variables passed to the container. |
| `gcloud workstations configs create` | `--container-run-as-user=CONTAINER_RUN_AS_USER` | FLAGS | If set, overrides the USER specified in the image with the given uid. |
| `gcloud workstations configs create` | `--container-working-dir=CONTAINER_WORKING_DIR` | FLAGS | If set, overrides the default DIR specified by the image. |
| `gcloud workstations configs create` | `--disable-public-ip-addresses` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--disable-ssh-to-vm` | FLAGS | (DEPRECATED) Default value is False. |
| `gcloud workstations configs create` | `--disable-tcp-connections` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--enable-audit-agent` | FLAGS | Whether to enable Linux auditd logging on the workstation. |
| `gcloud workstations configs create` | `--enable-confidential-compute` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--enable-nested-virtualization` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--enable-ssh-to-vm` | FLAGS | Default value is False. |
| `gcloud workstations configs create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations configs create` | `--ephemeral-directory=[PROPERTY=VALUE,...]` | FLAGS | Ephemeral directory which won't persist across workstation sessions. |
| `gcloud workstations configs create` | `--grant-workstation-admin-role-on-create` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--idle-timeout=IDLE_TIMEOUT` | FLAGS | How long (in seconds) to wait before automatically stopping an instance that hasn't received any user traffic. Default: 7200. |
| `gcloud workstations configs create` | `--instance-metadata=[INSTANCE_METADATA,...]` | FLAGS | Custom metadata to apply to Compute Engine instances. |
| `gcloud workstations configs create` | `--labels=[LABELS,...]` | FLAGS | Labels that are applied to the configuration and propagated to the underlying Compute Engine resources. |
| `gcloud workstations configs create` | `--machine-type=MACHINE_TYPE` | FLAGS | Machine type determines the specifications of the Compute Engine machines that the workstations created under this configuration will run on. |
| `gcloud workstations configs create` | `--max-usable-workstations-count=MAX_USABLE_WORKSTATIONS_COUNT` | FLAGS | Maximum number of workstations under this configuration a user can have workstations.workstation.use permission on. |
| `gcloud workstations configs create` | `--network-tags=[NETWORK_TAGS,...]` | FLAGS | Network tags to add to the Google Compute Engine machines backing the Workstations. |
| `gcloud workstations configs create` | `--pool-size=POOL_SIZE` | FLAGS | Number of instances to pool for faster Workstation startup. Default: 1. |
| `gcloud workstations configs create` | `--replica-zones=[REPLICA_ZONES,...]` | FLAGS | Specifies the zones the VM and disk resources will be replicated within the region. |
| `gcloud workstations configs create` | `--running-timeout=RUNNING_TIMEOUT` | FLAGS | How long (in seconds) to wait before automatically stopping a workstation after it started. Default: 7200. |
| `gcloud workstations configs create` | `--service-account=SERVICE_ACCOUNT` | FLAGS | Email address of the service account that will be used on VM instances used to support this config. |
| `gcloud workstations configs create` | `--service-account-scopes=[SERVICE_ACCOUNT_SCOPES,...]` | FLAGS | Scopes to grant to the service\_account. |
| `gcloud workstations configs create` | `--shielded-integrity-monitoring` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--shielded-secure-boot` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--shielded-vtpm` | FLAGS | Default value is false. |
| `gcloud workstations configs create` | `--startup-script-uri=STARTUP_SCRIPT_URI` | FLAGS | Link to the startup script stored in Cloud Storage. |
| `gcloud workstations configs create` | `--vm-tags=[VM_TAGS,...]` | FLAGS | Resource manager tags to be bound to the instance. |
| `gcloud workstations configs create` | `--accelerator-count=ACCELERATOR_COUNT` | FLAGS | The number of accelerator cards exposed to the instance. |
| `gcloud workstations configs create` | `--accelerator-type=ACCELERATOR_TYPE` | FLAGS | The type of accelerator resource to attach to the instance, for example, "nvidia-tesla-p100". |
| `gcloud workstations configs create` | `--container-custom-image=CONTAINER_CUSTOM_IMAGE` | FLAGS | A docker image for the workstation. |
| `gcloud workstations configs create` | `--container-predefined-image=CONTAINER_PREDEFINED_IMAGE` | FLAGS | Code editor on base images. Default: "codeoss". |
| `gcloud workstations configs create` | `--kms-key=KMS_KEY` | FLAGS | The customer-managed encryption key to use for this config. |
| `gcloud workstations configs create` | `--kms-key-service-account=KMS_KEY_SERVICE_ACCOUNT` | FLAGS | The service account associated with the provided customer-managed encryption key. |
| `gcloud workstations configs create` | `--no-persistent-storage` | FLAGS | If set, workstations under this configuration will not have a persistent directory. |
| `gcloud workstations configs create` | `--disk-archive-timeout=DISK_ARCHIVE_TIMEOUT` | FLAGS | Number of seconds to wait after initially creating or subsequently shutting down the workstation before converting its disk into a snapshot to save costs. |
| `gcloud workstations configs create` | `--disk-provisioned-iops=DISK_PROVISIONED_IOPS` | FLAGS | Number of I/O operations per second that the disk can handle. |
| `gcloud workstations configs create` | `--disk-provisioned-throughput=DISK_PROVISIONED_THROUGHPUT` | FLAGS | Throughput in MB per second that the disk can handle. |
| `gcloud workstations configs create` | `--disk-reclaim-policy=DISK_RECLAIM_POLICY` | FLAGS | What should happen to the disk after the Workstation is deleted. Default: "delete". |
| `gcloud workstations configs create` | `--disk-type=DISK_TYPE` | FLAGS | Type of the persistent directory. |
| `gcloud workstations configs create` | `--disk-size=DISK_SIZE` | FLAGS | Size of the persistent directory in GB. |
| `gcloud workstations configs create` | `--disk-source-snapshot=DISK_SOURCE_SNAPSHOT` | FLAGS | Name of the snapshot to use as the source for the home disk. |
| `gcloud workstations configs create` | `--pd-disk-type=PD_DISK_TYPE` | FLAGS | Type of the persistent directory. |
| `gcloud workstations configs create` | `--pd-reclaim-policy=PD_RECLAIM_POLICY` | FLAGS | What should happen to the disk after the Workstation is deleted. Default: "delete". |
| `gcloud workstations configs create` | `--pd-disk-size=PD_DISK_SIZE` | FLAGS | Size of the persistent directory in GB. Default: 200. |
| `gcloud workstations configs create` | `--pd-source-snapshot=PD_SOURCE_SNAPSHOT` | FLAGS | Name of the snapshot to use as the source for the home disk. |
| `gcloud workstations configs delete` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud workstations configs delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the cluster containing the config. |
| `gcloud workstations configs delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the config. |
| `gcloud workstations configs delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workstations configs delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations configs describe` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud workstations configs describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the cluster containing the config. |
| `gcloud workstations configs describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the config. |
| `gcloud workstations configs describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations configs get-iam-policy` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud workstations configs get-iam-policy` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the cluster containing the config. |
| `gcloud workstations configs get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the config. |
| `gcloud workstations configs get-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations configs get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud workstations configs get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud workstations configs get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud workstations configs get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud workstations configs list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations configs list` | `--cluster=CLUSTER` | FLAGS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud workstations configs list` | `--region=REGION` | FLAGS | The name of the region of the cluster. |
| `gcloud workstations configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud workstations configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud workstations configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud workstations configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud workstations configs set-iam-policy` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud workstations configs set-iam-policy` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the cluster containing the config. |
| `gcloud workstations configs set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the config. |
| `gcloud workstations configs set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud workstations configs set-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--cluster` / `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--cluster=CLUSTER`, `--region=REGION`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--cluster` / `--region` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--cluster=CLUSTER`, `--region=REGION`.
- Corrected from the official docs (IAM policy examples): the `gcloud workstations configs get-iam-policy` example names the resource by a short ID and omits `--cluster` / `--region`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); the example here adds `--cluster=CLUSTER`, `--region=REGION` (Adapted).
- Corrected from the official docs: the help puts the `gcloud workstations configs create` example on the same line as the sentence before it ("... run:        $ gcloud workstations configs create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Adapted: the example commands inside the flag descriptions are part of the official `gcloud help` text; those that change resources add here (not in the official docs) the arguments that the SYNOPSIS requires and `--project=PROJECT_ID`, use placeholders for existing resources, and are written without a line break inside an argument; replace the placeholders with your values.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud workstations configs create --disable-ssh-to-vm`: "The --disable-ssh-to-vm option is deprecated; use --enable-ssh-to-vm instead.".
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
