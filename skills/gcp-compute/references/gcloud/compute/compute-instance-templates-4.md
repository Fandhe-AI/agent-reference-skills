---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-templates
---

# gcloud compute instance-templates (part 4/4)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-templates remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`INSTANCE_TEMPLATE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-templates remove-iam-policy-binding - remove IAM
        policy binding from a Compute Engine instance template

SYNOPSIS
    gcloud compute instance-templates remove-iam-policy-binding
        INSTANCE_TEMPLATE --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from the IAM policy of a Compute Engine
    instance template. One binding consists of a member, a role, and an
    optional condition.

EXAMPLES
    To remove an IAM policy binding for the role of 'roles/compute.admin' for
    the user 'PRINCIPAL_EMAIL' with instance template 'INSTANCE_TEMPLATE_ID', run:

        $ gcloud compute instance-templates remove-iam-policy-binding \
            INSTANCE_TEMPLATE_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/compute.admin' \
            --project=PROJECT_ID

    To remove an IAM policy binding which expires at the end of the year 2018
    for the role of 'roles/compute.admin' and the user 'PRINCIPAL_EMAIL'
    with instance template 'INSTANCE_TEMPLATE_ID', run:

        $ gcloud compute instance-templates remove-iam-policy-binding \
            INSTANCE_TEMPLATE_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/compute.admin' \
            --condition='expression=request.time <
         timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Instance template resource - The instance template for which to remove IAM
     policy binding from. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument instance_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE_TEMPLATE
          ID of the instance_template or fully qualified identifier for the
          instance_template.

          To set the instance_template attribute:
          + provide the argument instance_template on the command line.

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

OPTIONAL FLAGS
     At most one of these can be specified:

       --all
          Remove all bindings with this role and principal, irrespective of any
          conditions.

       --condition=[KEY=VALUE,...]
          The condition of the binding that you want to remove. When the
          condition is explicitly specified as None (--condition=None), a
          binding without a condition is removed. Otherwise, only a binding
          with a condition that exactly matches the specified condition
          (including the optional description) is removed. For more on
          conditions, refer to the conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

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

        $ gcloud alpha compute instance-templates remove-iam-policy-binding

        $ gcloud beta compute instance-templates remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute instance-templates remove-iam-policy-binding INSTANCE_TEMPLATE_ID \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/compute.admin' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud compute instance-templates set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-templates set-iam-policy - set the IAM policy for a
        Compute Engine instance template

SYNOPSIS
    gcloud compute instance-templates set-iam-policy INSTANCE_TEMPLATE
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given instance template as defined in a JSON or
    YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Instance template resource - The instance template to set the IAM policy
     for. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE_TEMPLATE
          ID of the instance_template or fully qualified identifier for the
          instance_template.

          To set the instance_template attribute:
          + provide the argument instance_template on the command line.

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

        $ gcloud alpha compute instance-templates set-iam-policy

        $ gcloud beta compute instance-templates set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud compute instance-templates get-iam-policy INSTANCE_TEMPLATE_ID \
    --project=PROJECT_ID
```

### gcloud compute instance-templates test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-templates test-iam-permissions - test IAM
        permissions for a Compute Engine instance template

SYNOPSIS
    gcloud compute instance-templates test-iam-permissions INSTANCE_TEMPLATE
        --permissions=[PERMISSIONS,...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified instance template.

EXAMPLES
    To test if the caller has compute.instanceTemplates.get permission on an
    instance template, run:

        $ gcloud compute instance-templates test-iam-permissions \
            my-instance-template --permissions=compute.instanceTemplates.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance template resource - The instance template for which to test
     permissions. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE_TEMPLATE
          ID of the instance_template or fully qualified identifier for the
          instance_template.

          To set the instance_template attribute:
          + provide the argument instance_template on the command line.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        Permissions to be tested.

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

        $ gcloud alpha compute instance-templates test-iam-permissions

        $ gcloud beta compute instance-templates test-iam-permissions
```

### gcloud beta compute instance-templates add-iam-policy-binding

```text
NAME
    gcloud beta compute instance-templates add-iam-policy-binding - add IAM
        policy binding to a Compute Engine instance template

SYNOPSIS
    gcloud beta compute instance-templates add-iam-policy-binding
        INSTANCE_TEMPLATE --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates create

```text
NAME
    gcloud beta compute instance-templates create - create a Compute Engine
        virtual machine instance template

SYNOPSIS
    gcloud beta compute instance-templates create NAME
        [--accelerator=[count=COUNT],[type=TYPE]] [--no-boot-disk-auto-delete]
        [--boot-disk-device-name=BOOT_DISK_DEVICE_NAME]
        [--boot-disk-interface=BOOT_DISK_INTERFACE]
        [--boot-disk-kms-key-service-account=BOOT_DISK_KMS_KEY_SERVICE_ACCOUNT]
        [--boot-disk-provisioned-iops=BOOT_DISK_PROVISIONED_IOPS]
        [--boot-disk-provisioned-throughput=BOOT_DISK_PROVISIONED_THROUGHPUT]
        [--boot-disk-size=BOOT_DISK_SIZE] [--boot-disk-type=BOOT_DISK_TYPE]
        [--can-ip-forward] [--configure-disk=[PROPERTY=VALUE,...]]
        [--create-disk=[PROPERTY=VALUE,...]] [--description=DESCRIPTION]
        [--discard-local-ssds-at-termination-timestamp=DISCARD_LOCAL_SSDS_AT_TERMINATION_TIMESTAMP]
        [--disk=[auto-delete=AUTO-DELETE],[boot=BOOT],[device-name=DEVICE-NAME],
          [interface=INTERFACE],[mode=MODE],[name=NAME]]
        [--enable-display-device] [--[no-]enable-nested-virtualization]
        [--[no-]enable-uefi-networking] [--[no-]expose-host-topology]
        [--external-ipv6-address=EXTERNAL_IPV6_ADDRESS]
        [--external-ipv6-prefix-length=EXTERNAL_IPV6_PREFIX_LENGTH]
        [--graceful-shutdown]
        [--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION]
        [--host-error-timeout-seconds=HOST_ERROR_TIMEOUT_SECONDS]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE]
        [--instance-template-region=INSTANCE_TEMPLATE_REGION]
        [--instance-termination-action=INSTANCE_TERMINATION_ACTION]
        [--internal-ipv6-address=INTERNAL_IPV6_ADDRESS]
        [--internal-ipv6-prefix-length=INTERNAL_IPV6_PREFIX_LENGTH]
        [--ipv6-network-tier=IPV6_NETWORK_TIER]
        [--key-revocation-action-type=POLICY] [--labels=[KEY=VALUE,...]]
        [--local-ssd=[device-name=DEVICE-NAME],
          [interface=INTERFACE],[size=SIZE]]
        [--local-ssd-recovery-timeout=LOCAL_SSD_RECOVERY_TIMEOUT]
        [--machine-type=MACHINE_TYPE]
        [--maintenance-interval=MAINTENANCE_INTERVAL]
        [--maintenance-policy=MAINTENANCE_POLICY]
        [--max-run-duration=MAX_RUN_DURATION]
        [--mesh=[gke-cluster=GKE-CLUSTER],[workload=WORKLOAD]]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]]
        [--min-cpu-platform=PLATFORM] [--min-node-cpu=MIN_NODE_CPU]
        [--network=NETWORK] [--network-interface=[PROPERTY=VALUE,...]]
        [--network-performance-configs=[PROPERTY=VALUE,...]]
        [--network-tier=NETWORK_TIER]
        [--partner-metadata=[NAMESPACE/KEY=VALUE,...]]
        [--partner-metadata-from-file=LOCAL_FILE_PATH]
        [--performance-monitoring-unit=PERFORMANCE_MONITORING_UNIT]
        [--post-key-revocation-action-type=POLICY] [--preemptible]
        [--preemption-notice-duration=PREEMPTION_NOTICE_DURATION]
        [--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE]
        [--private-network-ip=PRIVATE_NETWORK_IP]
        [--provisioning-model=PROVISIONING_MODEL] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--resource-policies=[RESOURCE_POLICY,...]] [--no-restart-on-failure]
        [--shielded-integrity-monitoring] [--shielded-secure-boot]
        [--shielded-vtpm] [--[no-]skip-guest-os-shutdown]
        [--source-instance=SOURCE_INSTANCE]
        [--source-instance-zone=SOURCE_INSTANCE_ZONE] [--stack-type=STACK_TYPE]
        [--subnet=SUBNET] [--svsm-config=[PROPERTY=VALUE,...]]
        [--tags=TAG,[TAG,...]] [--termination-time=TERMINATION_TIME]
        [--threads-per-core=THREADS_PER_CORE] [--turbo-mode=TURBO_MODE]
        [--visible-core-count=VISIBLE_CORE_COUNT]
        [--address=ADDRESS | --no-address]
        [--boot-disk-kms-key=BOOT_DISK_KMS_KEY
          : --boot-disk-kms-keyring=BOOT_DISK_KMS_KEYRING
          --boot-disk-kms-location=BOOT_DISK_KMS_LOCATION
          --boot-disk-kms-project=BOOT_DISK_KMS_PROJECT]
        [--confidential-compute
          | --confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--image-project=IMAGE_PROJECT --image=IMAGE
          | --image-family=IMAGE_FAMILY]
        [--node=NODE | --node-affinity-file=PATH_TO_FILE
          | --node-group=NODE_GROUP]
        [--reservation=RESERVATION
          --reservation-affinity=RESERVATION_AFFINITY; default="any"]
        [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [--service-proxy=[enabled],[intercept-all-outbound-traffic],
          [use-regional-control-plane],[access-log=ACCESS-LOG],
          [envoy-bootstrap=ENVOY-BOOTSTRAP],
          [exclude-outbound-ip-ranges=EXCLUDE-OUTBOUND-IP-RANGES],
          [exclude-outbound-port-ranges=EXCLUDE-OUTBOUND-PORT-RANGES],
          [mesh=MESH],[network=NETWORK],[project-number=PROJECT-NUMBER],
          [proxy-port=PROXY-PORT],
          [scope=SCOPE],[serving-ports=SERVING-PORTS],[tracing=TRACING]
          --service-proxy-labels=[KEY=VALUE, ...,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates create-with-container

```text
NAME
    gcloud beta compute instance-templates create-with-container - creates a
        Compute Engine a virtual machine instance template that runs a Docker
        container

SYNOPSIS
    gcloud beta compute instance-templates create-with-container NAME
        [--accelerator=[count=COUNT],[type=TYPE]] [--no-boot-disk-auto-delete]
        [--boot-disk-device-name=BOOT_DISK_DEVICE_NAME]
        [--boot-disk-interface=BOOT_DISK_INTERFACE]
        [--boot-disk-provisioned-iops=BOOT_DISK_PROVISIONED_IOPS]
        [--boot-disk-provisioned-throughput=BOOT_DISK_PROVISIONED_THROUGHPUT]
        [--boot-disk-size=BOOT_DISK_SIZE] [--boot-disk-type=BOOT_DISK_TYPE]
        [--can-ip-forward] [--container-arg=CONTAINER_ARG]
        [--container-command=CONTAINER_COMMAND]
        [--container-env=[KEY=VALUE, ...,...]]
        [--container-env-file=CONTAINER_ENV_FILE]
        [--container-image=CONTAINER_IMAGE]
        [--container-mount-disk=[mode=MODE],
          [mount-path=MOUNT-PATH],[name=NAME],[partition=PARTITION]]
        [--container-mount-host-path=[host-path=HOSTPATH,
          mount-path=MOUNTPATH[,mode=MODE],...]]
        [--container-mount-tmpfs=[mount-path=MOUNTPATH,...]]
        [--container-privileged]
        [--container-restart-policy=POLICY; default="always"]
        [--container-stdin] [--container-tty]
        [--create-disk=[PROPERTY=VALUE,...]] [--description=DESCRIPTION]
        [--disk=[auto-delete=AUTO-DELETE],[boot=BOOT],[device-name=DEVICE-NAME],
          [interface=INTERFACE],[mode=MODE],[name=NAME]]
        [--external-ipv6-address=EXTERNAL_IPV6_ADDRESS]
        [--external-ipv6-prefix-length=EXTERNAL_IPV6_PREFIX_LENGTH]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE]
        [--internal-ipv6-address=INTERNAL_IPV6_ADDRESS]
        [--internal-ipv6-prefix-length=INTERNAL_IPV6_PREFIX_LENGTH]
        [--ipv6-network-tier=IPV6_NETWORK_TIER] [--labels=[KEY=VALUE,...]]
        [--local-ssd=[device-name=DEVICE-NAME],[interface=INTERFACE]]
        [--machine-type=MACHINE_TYPE] [--maintenance-policy=MAINTENANCE_POLICY]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]]
        [--min-cpu-platform=PLATFORM] [--network=NETWORK]
        [--network-interface=[PROPERTY=VALUE,...]]
        [--network-tier=NETWORK_TIER] [--preemptible]
        [--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE]
        [--private-network-ip=PRIVATE_NETWORK_IP]
        [--provisioning-model=PROVISIONING_MODEL] [--region=REGION]
        [--resource-policies=[RESOURCE_POLICY,...]] [--no-restart-on-failure]
        [--shielded-integrity-monitoring] [--shielded-secure-boot]
        [--shielded-vtpm] [--[no-]skip-guest-os-shutdown]
        [--stack-type=STACK_TYPE] [--subnet=SUBNET] [--tags=TAG,[TAG,...]]
        [--address=ADDRESS | --no-address]
        [--confidential-compute
          | --confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--image-project=IMAGE_PROJECT --image=IMAGE
          | --image-family=IMAGE_FAMILY]
        [--reservation=RESERVATION
          --reservation-affinity=RESERVATION_AFFINITY; default="any"]
        [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates delete

```text
NAME
    gcloud beta compute instance-templates delete - delete Compute Engine
        virtual machine instance templates

SYNOPSIS
    gcloud beta compute instance-templates delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates describe

```text
NAME
    gcloud beta compute instance-templates describe - describe a virtual
        machine instance template

SYNOPSIS
    gcloud beta compute instance-templates describe NAME [--view=VIEW]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates export

```text
NAME
    gcloud beta compute instance-templates export - export an instance template

SYNOPSIS
    gcloud beta compute instance-templates export NAME
        [--destination=DESTINATION] [--endpoint-mode=ENDPOINT_MODE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates get-iam-policy

```text
NAME
    gcloud beta compute instance-templates get-iam-policy - get the IAM policy
        for a Compute Engine instance template

SYNOPSIS
    gcloud beta compute instance-templates get-iam-policy INSTANCE_TEMPLATE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates import

```text
NAME
    gcloud beta compute instance-templates import - import an instance template

SYNOPSIS
    gcloud beta compute instance-templates import NAME
        [--endpoint-mode=ENDPOINT_MODE] [--source=SOURCE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates list

```text
NAME
    gcloud beta compute instance-templates list - list Google Compute Engine
        instance templates

SYNOPSIS
    gcloud beta compute instance-templates list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--view=VIEW]
        [--global | --regions=[REGION,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates remove-iam-policy-binding

```text
NAME
    gcloud beta compute instance-templates remove-iam-policy-binding - remove
        IAM policy binding from a Compute Engine instance template

SYNOPSIS
    gcloud beta compute instance-templates remove-iam-policy-binding
        INSTANCE_TEMPLATE --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates set-iam-policy

```text
NAME
    gcloud beta compute instance-templates set-iam-policy - set the IAM policy
        for a Compute Engine instance template

SYNOPSIS
    gcloud beta compute instance-templates set-iam-policy INSTANCE_TEMPLATE
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-templates test-iam-permissions

```text
NAME
    gcloud beta compute instance-templates test-iam-permissions - test IAM
        permissions for a Compute Engine instance template

SYNOPSIS
    gcloud beta compute instance-templates test-iam-permissions
        INSTANCE_TEMPLATE --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates add-iam-policy-binding

```text
NAME
    gcloud alpha compute instance-templates add-iam-policy-binding - add IAM
        policy binding to a Compute Engine instance template

SYNOPSIS
    gcloud alpha compute instance-templates add-iam-policy-binding
        INSTANCE_TEMPLATE --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates create

```text
NAME
    gcloud alpha compute instance-templates create - create a Compute Engine
        virtual machine instance template

SYNOPSIS
    gcloud alpha compute instance-templates create NAME
        [--accelerator=[count=COUNT],[type=TYPE]] [--no-boot-disk-auto-delete]
        [--boot-disk-device-name=BOOT_DISK_DEVICE_NAME]
        [--boot-disk-interface=BOOT_DISK_INTERFACE]
        [--boot-disk-kms-key-service-account=BOOT_DISK_KMS_KEY_SERVICE_ACCOUNT]
        [--boot-disk-provisioned-iops=BOOT_DISK_PROVISIONED_IOPS]
        [--boot-disk-provisioned-throughput=BOOT_DISK_PROVISIONED_THROUGHPUT]
        [--boot-disk-size=BOOT_DISK_SIZE] [--boot-disk-type=BOOT_DISK_TYPE]
        [--can-ip-forward] [--configure-disk=[PROPERTY=VALUE,...]]
        [--create-disk=[PROPERTY=VALUE,...]] [--description=DESCRIPTION]
        [--discard-local-ssds-at-termination-timestamp=DISCARD_LOCAL_SSDS_AT_TERMINATION_TIMESTAMP]
        [--disk=[auto-delete=AUTO-DELETE],[boot=BOOT],[device-name=DEVICE-NAME],
          [interface=INTERFACE],[mode=MODE],[name=NAME]]
        [--enable-display-device] [--[no-]enable-nested-virtualization]
        [--[no-]enable-uefi-networking] [--enable-watchdog-timer]
        [--[no-]expose-host-topology]
        [--external-ipv6-address=EXTERNAL_IPV6_ADDRESS]
        [--external-ipv6-prefix-length=EXTERNAL_IPV6_PREFIX_LENGTH]
        [--graceful-shutdown]
        [--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION]
        [--host-error-timeout-seconds=HOST_ERROR_TIMEOUT_SECONDS]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE]
        [--instance-template-region=INSTANCE_TEMPLATE_REGION]
        [--instance-termination-action=INSTANCE_TERMINATION_ACTION]
        [--internal-ipv6-address=INTERNAL_IPV6_ADDRESS]
        [--internal-ipv6-prefix-length=INTERNAL_IPV6_PREFIX_LENGTH]
        [--ipv6-address=IPV6_ADDRESS] [--ipv6-network-tier=IPV6_NETWORK_TIER]
        [--ipv6-prefix-length=IPV6_PREFIX_LENGTH]
        [--key-revocation-action-type=POLICY] [--labels=[KEY=VALUE,...]]
        [--[no-]latency-tolerant] [--local-nvdimm=[size=SIZE]]
        [--local-ssd=[device-name=DEVICE-NAME],
          [interface=INTERFACE],[size=SIZE]]
        [--local-ssd-recovery-timeout=LOCAL_SSD_RECOVERY_TIMEOUT]
        [--machine-type=MACHINE_TYPE]
        [--maintenance-interval=MAINTENANCE_INTERVAL]
        [--max-run-duration=MAX_RUN_DURATION]
        [--mesh=[gke-cluster=GKE-CLUSTER],[workload=WORKLOAD]]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]]
        [--min-cpu-platform=PLATFORM] [--min-node-cpu=MIN_NODE_CPU]
        [--network=NETWORK] [--network-interface=[PROPERTY=VALUE,...]]
        [--network-performance-configs=[PROPERTY=VALUE,...]]
        [--network-tier=NETWORK_TIER] [--numa-node-count=NUMA_NODE_COUNT]
        [--partner-metadata=[NAMESPACE/KEY=VALUE,...]]
        [--partner-metadata-from-file=LOCAL_FILE_PATH]
        [--performance-monitoring-unit=PERFORMANCE_MONITORING_UNIT]
        [--post-key-revocation-action-type=POLICY] [--preemptible]
        [--preemption-notice-duration=PREEMPTION_NOTICE_DURATION]
        [--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE]
        [--private-network-ip=PRIVATE_NETWORK_IP]
        [--provisioning-model=PROVISIONING_MODEL] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--resource-policies=[RESOURCE_POLICY,...]] [--no-restart-on-failure]
        [--shielded-integrity-monitoring] [--shielded-secure-boot]
        [--shielded-vtpm] [--[no-]skip-guest-os-shutdown]
        [--source-instance=SOURCE_INSTANCE]
        [--source-instance-zone=SOURCE_INSTANCE_ZONE] [--stack-type=STACK_TYPE]
        [--subnet=SUBNET] [--subnet-region=SUBNET_REGION]
        [--svsm-config=[PROPERTY=VALUE,...]] [--tags=TAG,[TAG,...]]
        [--termination-time=TERMINATION_TIME]
        [--threads-per-core=THREADS_PER_CORE] [--turbo-mode=TURBO_MODE]
        [--visible-core-count=VISIBLE_CORE_COUNT] [--vsock-mode=VSOCK_MODE]
        [--windows-license-optimization-mode=WINDOWS_LICENSE_OPTIMIZATION_MODE]
        [--address=ADDRESS | --no-address]
        [--boot-disk-kms-key=BOOT_DISK_KMS_KEY
          : --boot-disk-kms-keyring=BOOT_DISK_KMS_KEYRING
          --boot-disk-kms-location=BOOT_DISK_KMS_LOCATION
          --boot-disk-kms-project=BOOT_DISK_KMS_PROJECT]
        [--confidential-compute
          | --confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--image-project=IMAGE_PROJECT --image=IMAGE
          | --image-family=IMAGE_FAMILY]
        [--maintenance-policy=MAINTENANCE_POLICY
          | --on-host-maintenance=MAINTENANCE_POLICY]
        [--node=NODE | --node-affinity-file=PATH_TO_FILE
          | --node-group=NODE_GROUP]
        [--reservation=RESERVATION
          --reservation-affinity=RESERVATION_AFFINITY; default="any"]
        [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [--service-proxy=[enabled],[intercept-all-outbound-traffic],
          [intercept-dns],[use-regional-control-plane],[access-log=ACCESS-LOG],
          [envoy-bootstrap=ENVOY-BOOTSTRAP],
          [exclude-outbound-ip-ranges=EXCLUDE-OUTBOUND-IP-RANGES],
          [exclude-outbound-port-ranges=EXCLUDE-OUTBOUND-PORT-RANGES],
          [mesh=MESH],[network=NETWORK],[project-number=PROJECT-NUMBER],
          [proxy-port=PROXY-PORT],[scope=SCOPE],
          [serving-ports=SERVING-PORTS],[source=SOURCE],[tracing=TRACING]
          --service-proxy-labels=[KEY=VALUE, ...,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates create-with-container

```text
NAME
    gcloud alpha compute instance-templates create-with-container - creates a
        Compute Engine a virtual machine instance template that runs a Docker
        container

SYNOPSIS
    gcloud alpha compute instance-templates create-with-container NAME
        [--accelerator=[count=COUNT],[type=TYPE]] [--no-boot-disk-auto-delete]
        [--boot-disk-device-name=BOOT_DISK_DEVICE_NAME]
        [--boot-disk-interface=BOOT_DISK_INTERFACE]
        [--boot-disk-provisioned-iops=BOOT_DISK_PROVISIONED_IOPS]
        [--boot-disk-provisioned-throughput=BOOT_DISK_PROVISIONED_THROUGHPUT]
        [--boot-disk-size=BOOT_DISK_SIZE] [--boot-disk-type=BOOT_DISK_TYPE]
        [--can-ip-forward] [--container-arg=CONTAINER_ARG]
        [--container-command=CONTAINER_COMMAND]
        [--container-env=[KEY=VALUE, ...,...]]
        [--container-env-file=CONTAINER_ENV_FILE]
        [--container-image=CONTAINER_IMAGE]
        [--container-mount-disk=[mode=MODE],
          [mount-path=MOUNT-PATH],[name=NAME],[partition=PARTITION]]
        [--container-mount-host-path=[host-path=HOSTPATH,
          mount-path=MOUNTPATH[,mode=MODE],...]]
        [--container-mount-tmpfs=[mount-path=MOUNTPATH,...]]
        [--container-privileged]
        [--container-restart-policy=POLICY; default="always"]
        [--container-stdin] [--container-tty]
        [--create-disk=[PROPERTY=VALUE,...]] [--description=DESCRIPTION]
        [--disk=[auto-delete=AUTO-DELETE],[boot=BOOT],[device-name=DEVICE-NAME],
          [interface=INTERFACE],[mode=MODE],[name=NAME]]
        [--external-ipv6-address=EXTERNAL_IPV6_ADDRESS]
        [--external-ipv6-prefix-length=EXTERNAL_IPV6_PREFIX_LENGTH]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE]
        [--internal-ipv6-address=INTERNAL_IPV6_ADDRESS]
        [--internal-ipv6-prefix-length=INTERNAL_IPV6_PREFIX_LENGTH]
        [--ipv6-address=IPV6_ADDRESS] [--ipv6-network-tier=IPV6_NETWORK_TIER]
        [--ipv6-prefix-length=IPV6_PREFIX_LENGTH] [--labels=[KEY=VALUE,...]]
        [--local-nvdimm=[size=SIZE]]
        [--local-ssd=[device-name=DEVICE-NAME],
          [interface=INTERFACE],[size=SIZE]] [--machine-type=MACHINE_TYPE]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]]
        [--min-cpu-platform=PLATFORM] [--network=NETWORK]
        [--network-interface=[PROPERTY=VALUE,...]]
        [--network-tier=NETWORK_TIER] [--preemptible]
        [--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE]
        [--private-network-ip=PRIVATE_NETWORK_IP]
        [--provisioning-model=PROVISIONING_MODEL] [--region=REGION]
        [--resource-policies=[RESOURCE_POLICY,...]] [--no-restart-on-failure]
        [--shielded-integrity-monitoring] [--shielded-secure-boot]
        [--shielded-vtpm] [--[no-]skip-guest-os-shutdown]
        [--stack-type=STACK_TYPE] [--subnet=SUBNET]
        [--subnet-region=SUBNET_REGION] [--tags=TAG,[TAG,...]]
        [--vsock-mode=VSOCK_MODE] [--address=ADDRESS | --no-address]
        [--confidential-compute
          | --confidential-compute-type=CONFIDENTIAL_COMPUTE_TYPE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--image-project=IMAGE_PROJECT --image=IMAGE
          | --image-family=IMAGE_FAMILY]
        [--maintenance-policy=MAINTENANCE_POLICY
          | --on-host-maintenance=MAINTENANCE_POLICY]
        [--reservation=RESERVATION
          --reservation-affinity=RESERVATION_AFFINITY; default="any"]
        [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates delete

```text
NAME
    gcloud alpha compute instance-templates delete - delete Compute Engine
        virtual machine instance templates

SYNOPSIS
    gcloud alpha compute instance-templates delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates describe

```text
NAME
    gcloud alpha compute instance-templates describe - describe a virtual
        machine instance template

SYNOPSIS
    gcloud alpha compute instance-templates describe NAME [--view=VIEW]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates export

```text
NAME
    gcloud alpha compute instance-templates export - export an instance
        template

SYNOPSIS
    gcloud alpha compute instance-templates export NAME
        [--destination=DESTINATION] [--endpoint-mode=ENDPOINT_MODE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates get-iam-policy

```text
NAME
    gcloud alpha compute instance-templates get-iam-policy - get the IAM policy
        for a Compute Engine instance template

SYNOPSIS
    gcloud alpha compute instance-templates get-iam-policy INSTANCE_TEMPLATE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates import

```text
NAME
    gcloud alpha compute instance-templates import - import an instance
        template

SYNOPSIS
    gcloud alpha compute instance-templates import NAME
        [--endpoint-mode=ENDPOINT_MODE] [--source=SOURCE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates list

```text
NAME
    gcloud alpha compute instance-templates list - list Google Compute Engine
        instance templates

SYNOPSIS
    gcloud alpha compute instance-templates list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--view=VIEW]
        [--global | --regions=[REGION,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates remove-iam-policy-binding

```text
NAME
    gcloud alpha compute instance-templates remove-iam-policy-binding - remove
        IAM policy binding from a Compute Engine instance template

SYNOPSIS
    gcloud alpha compute instance-templates remove-iam-policy-binding
        INSTANCE_TEMPLATE --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates set-iam-policy

```text
NAME
    gcloud alpha compute instance-templates set-iam-policy - set the IAM policy
        for a Compute Engine instance template

SYNOPSIS
    gcloud alpha compute instance-templates set-iam-policy INSTANCE_TEMPLATE
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-templates test-iam-permissions

```text
NAME
    gcloud alpha compute instance-templates test-iam-permissions - test IAM
        permissions for a Compute Engine instance template

SYNOPSIS
    gcloud alpha compute instance-templates test-iam-permissions
        INSTANCE_TEMPLATE --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-templates remove-iam-policy-binding` | `INSTANCE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the instance\_template or fully qualified identifier for the instance\_template. |
| `gcloud compute instance-templates remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud compute instance-templates remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud compute instance-templates remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud compute instance-templates remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud compute instance-templates remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud compute instance-templates set-iam-policy` | `INSTANCE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the instance\_template or fully qualified identifier for the instance\_template. |
| `gcloud compute instance-templates set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute instance-templates test-iam-permissions` | `INSTANCE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the instance\_template or fully qualified identifier for the instance\_template. |
| `gcloud compute instance-templates test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`INSTANCE_TEMPLATE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1, whose wording differs in many places from the previous release, including what it says about required and mutually exclusive flags; example values in them such as `my-project` are the help's own, so replace them with yours.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 596.0.1 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta compute instance-templates create-with-container`: "The option to deploy a container during VM creation using the container startup agent is deprecated. Use alternative services to run containers on your VMs. Learn more at https://cloud.google.com/compute/docs/containers/migrate-containers."; `gcloud alpha compute instance-templates create-with-container`: "The option to deploy a container during VM creation using the container startup agent is deprecated. Use alternative services to run containers on your VMs. Learn more at https://cloud.google.com/compute/docs/containers/migrate-containers.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
