---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/import
---

# gcloud compute instances import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances import - create Compute Engine virtual machine
        instances from virtual appliance in OVA/OVF format

SYNOPSIS
    gcloud compute instances import INSTANCE_NAME --source-uri=SOURCE_URI
        [--no-address] [--async] [--byol] [--can-ip-forward]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--deletion-protection] [--description=DESCRIPTION]
        [--no-guest-environment] [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--hostname=HOSTNAME] [--labels=[KEY=VALUE,...]]
        [--log-location=LOG_LOCATION] [--machine-type=MACHINE_TYPE]
        [--network=NETWORK] [--network-tier=NETWORK_TIER] [--os=OS]
        [--private-network-ip=PRIVATE_NETWORK_IP] [--no-restart-on-failure]
        [--subnet=SUBNET] [--tags=TAG,[TAG,...]]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--node=NODE | --node-affinity-file=PATH_TO_FILE
          | --node-group=NODE_GROUP] [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances import creates Compute Engine virtual machine
    instances from virtual appliance in OVA/OVF format.

    Importing OVF involves:
      o Unpacking OVF package (if in OVA format) to Cloud Storage.
      o Import disks from OVF to Compute Engine.
      o Translate the boot disk to make it bootable in Compute Engine.
      o Create a VM instance using OVF metadata and imported disks and boot
        it.

    OVF import tool requires Cloud Build to be enabled. See
    https://cloud.google.com/compute/docs/import/import-ovf-files#enable-cloud-build
    Virtual machine instances, images and disks in Compute engine and files
    stored on Cloud Storage incur charges. See
    https://cloud.google.com/compute/docs/images/importing-virtual-disks#resource_cleanup.

EXAMPLES
    To import an OVF package from Cloud Storage into a VM named my-instance,
    run:

        $ gcloud compute instances import my-instance \
            --source-uri=gs://my-bucket/my-dir \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to import. For details on valid instance names,
        refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     --source-uri=SOURCE_URI
        Cloud Storage path to one of: OVF descriptor OVA file Directory with
        OVF package. For more information about Cloud Storage URIs, see
        https://cloud.google.com/storage/docs/request-endpoints#json-api.

OPTIONAL FLAGS
     --no-address
        If provided, the instances are not assigned external IP addresses. To
        pull container images, you must configure private Google access if
        using Container Registry or configure Cloud NAT for instances to access
        container images directly. For more information, see:
        * https://cloud.google.com/vpc/docs/configure-private-google-access
        * https://cloud.google.com/nat/docs/using-nat

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --byol
        Specifies that you want to import an image with an existing license.
        Importing an image with an existing license is known as bring your own
        license (BYOL).

        --byol can be specified in any of the following ways:

            + `--byol --os=rhel-8`: imports a RHEL 8 image with an existing license.
            + `--os=rhel-8-byol`: imports a RHEL 8 image with an existing license.
            + `--byol`: detects the OS contained on the disk, and imports
               the image with an existing license.

        For more information about BYOL, see:
        https://cloud.google.com/compute/docs/nodes/bringing-your-own-licenses

     --can-ip-forward
        If provided, allows the instances to send and receive packets with
        non-matching destination or source IP addresses.

     --cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT
        Image import and export tools use Cloud Build to import and export
        images to and from your project. Cloud Build uses a specific service
        account to execute builds on your behalf. The Cloud Build service
        account generates an access token for other service accounts and it is
        also used for authentication when building the artifacts for the image
        import tool.

        Use this flag to to specify a user-managed service account for image
        import and export. If you don't specify this flag, Cloud Build runs
        using your project's default Cloud Build service account. To set this
        option, specify the email address of the desired user-managed service
        account. Note: You must specify the --logs-location flag when you set a
        user-managed service account.

        At minimum, the specified user-managed service account needs to have
        the following roles assigned:

        * roles/compute.admin
        * roles/iam.serviceAccountTokenCreator
        * roles/iam.serviceAccountUser

     --compute-service-account=COMPUTE_SERVICE_ACCOUNT
        A temporary virtual machine instance is created in your project during
        instance import. Instance import tooling on this temporary instance
        must be authenticated.

        A Compute Engine service account is an identity attached to an
        instance. Its access tokens can be accessed through the instance
        metadata server and can be used to authenticate instance import tooling
        on the instance.

        To set this option, specify the email address corresponding to the
        required Compute Engine service account. If not provided, the instance
        import on the temporary instance uses the project's default Compute
        Engine service account.

        At a minimum, you need to grant the following roles to the specified
        Cloud Build service account:

        * roles/compute.storageAdmin
        * roles/storage.objectViewer

     --deletion-protection
        Enables deletion protection for the VM instance. When enabled, prevents
        the instance from being deleted until deletion protection is explicitly
        disabled using gcloud compute instances update
        --no-deletion-protection. Does not prevent the instance from being
        stopped, restarted, or otherwise modified.

     --description=DESCRIPTION
        Specifies a textual description of the VM instances.

     --guest-environment
        The guest environment will be installed on the instance. Enabled by
        default, use --no-guest-environment to disable.

     --guest-os-features=[GUEST_OS_FEATURE,...]
        Enables one or more features for VM instances that use the image for
        their boot disks. See the descriptions of supported features at:
        https://cloud.google.com/compute/docs/images/create-delete-deprecate-private-images#guest-os-features.
        GUEST_OS_FEATURE must be (only one value is supported):
        UEFI_COMPATIBLE.

     --hostname=HOSTNAME
        Specify the hostname of the VM instance to be imported. The specified
        hostname must be RFC1035 compliant. If hostname is not specified, the
        default hostname is [INSTANCE_NAME].c.[PROJECT_ID].internal when using
        the global DNS, and [INSTANCE_NAME].[ZONE].c.[PROJECT_ID].internal when
        using zonal DNS.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --log-location=LOG_LOCATION
        Directory in Cloud Storage to hold build logs. If not set,
        gs://<project num>.cloudbuild-logs.googleusercontent.com/ is created
        and used.

     --machine-type=MACHINE_TYPE
        Specifies the machine type used for the instances. To get a list of
        available machine types, run 'gcloud compute machine-types list'. If
        unspecified, the default type is n1-standard-1.

     --network=NETWORK
        Specifies the network that the VM instances are a part of. If --subnet
        is also specified, subnet must be a subnetwork of the network specified
        by this --network flag. If neither is specified, the default network is
        used.

     --network-tier=NETWORK_TIER
        Specifies the network tier that will be used to configure the instance.
        NETWORK_TIER must be one of: PREMIUM, STANDARD. The default value is
        PREMIUM.

     --os=OS
        Specifies the OS of the image being imported. OS must be one of:
        centos-7, centos-stream-8, centos-stream-9, debian-10, debian-11,
        debian-8, debian-9, opensuse-15, rhel-6, rhel-6-byol, rhel-7,
        rhel-7-byol, rhel-8, rhel-8-byol, rhel-9, rhel-9-byol, rocky-8,
        rocky-9, sles-12, sles-12-byol, sles-15, sles-15-byol, sles-sap-12,
        sles-sap-12-byol, sles-sap-15, sles-sap-15-byol, ubuntu-1404,
        ubuntu-1604, ubuntu-1804, ubuntu-2004, ubuntu-2204,
        windows-10-x64-byol, windows-10-x86-byol, windows-11-x64-byol,
        windows-2008r2, windows-2008r2-byol, windows-2012, windows-2012-byol,
        windows-2012r2, windows-2012r2-byol, windows-2016, windows-2016-byol,
        windows-2019, windows-2019-byol, windows-2022, windows-2022-byol,
        windows-7-x64-byol, windows-7-x86-byol, windows-8-x64-byol,
        windows-8-x86-byol.

     --private-network-ip=PRIVATE_NETWORK_IP
        Specifies the internal IPv4 address to assign to the instance. The IP
        should be in the subnet or legacy network IP range.

     --restart-on-failure
        The instances will be restarted if they are terminated by Compute
        Engine. This does not affect terminations performed by the user.
        Enabled by default, use --no-restart-on-failure to disable.

     --subnet=SUBNET
        Specifies the subnet that the VM instances are a part of. If --network
        is also specified, subnet must be a subnetwork of the network specified
        by the --network flag.

     --tags=TAG,[TAG,...]
        Specifies a list of tags to apply to the instance. These tags allow
        network firewall rules and routes to be applied to specified VM
        instances. See gcloud compute firewall-rules create(1) for more
        details.

        To read more about configuring network tags, read this guide:
        https://cloud.google.com/vpc/docs/add-remove-network-tags

        To list instances with their respective status and tags, run:

            $ gcloud compute instances list \
                --format='table(name,status,tags.list())'

        To list instances tagged with a specific tag, tag1, run:

            $ gcloud compute instances list --filter='tags:tag1'

     --timeout=TIMEOUT; default="2h"
        Maximum time an import can last before it fails as "TIMEOUT". For
        example, if you specify 2h, the process fails after 2 hours. See $
        gcloud topic datetimes for information about duration formats.

        This timeout option has a maximum value of 24 hours.

     --zone=ZONE
        Zone of the instance to import. If not specified and the compute/zone
        property isn't set, you might be prompted to select a zone (interactive
        mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

     Custom machine type extensions.

     --custom-cpu=CUSTOM_CPU
        Number of vCPUs required for a custom machine type configuration. Must
        be provided as a whole number (for example, 4) for dedicated cores, or
        as a specific string identifier (micro, small, or medium) when
        configuring shared-core machine families such as E2. Must be specified
        with --custom-memory.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --custom-memory=CUSTOM_MEMORY
        Amount of memory allocated for a custom machine type instance. A size
        unit can be provided (for example, 3072MB or 9GB). If no unit is
        specified, GB is assumed. Must be specified with --custom-cpu.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --custom-extensions
        Enables extended custom machine types for the instance, allowing the
        memory-to-vCPU ratio to exceed standard limitations. Must be specified
        with --custom-cpu and --custom-memory.

     --custom-vm-type=CUSTOM_VM_TYPE
        Base machine series used to construct a custom machine type when
        configuring custom vCPU and memory dimensions. Accepts a string value
        representing the machine family series (for example, n1, n2, e2, or
        n2d). The default is n1. Must be specified with --custom-cpu and
        --custom-memory. For more information, see Custom machine types
        (https://cloud.google.com/compute/docs/general-purpose-machines#custom_machine_types).

     Sole Tenancy.

     At most one of these can be specified:

       --node=NODE
          The name of the node to schedule this instance on.

       --node-affinity-file=PATH_TO_FILE
          The JSON/YAML file containing the configuration of desired nodes onto
          which this instance could be scheduled. These rules filter the nodes
          according to their node affinity labels. A node's affinity labels
          come from the node template of the group the node is in.

          The file should contain a list of a JSON/YAML objects. For an
          example, see
          https://cloud.google.com/compute/docs/nodes/provisioning-sole-tenant-vms#configure_node_affinity_labels.
          The following list describes the fields:

           key
              Corresponds to the node affinity label keys of the Node resource.
           operator
              Specifies the node selection type. Must be one of: IN: Requires
              Compute Engine to seek for matched nodes. NOT_IN: Requires
              Compute Engine to avoid certain nodes.
           values
              Optional. A list of values which correspond to the node affinity
              label values of the Node resource.

              Use a full or relative path to a local file containing the value
              of node_affinity_file.

       --node-group=NODE_GROUP
          The name of the node group to schedule this instance on.

     At most one of these can be specified:

       --scopes=[SCOPE,...]
          If not provided, the instance will be assigned the default scopes,
          described below. However, if neither --scopes nor --no-scopes are
          specified and the project has no default service account, then the VM
          instance is imported with no scopes. Note that the level of access
          that a service account has is determined by a combination of access
          scopes and IAM roles so you must configure both access scopes and IAM
          roles for the service account to work properly.

          SCOPE can be either the full URI of the scope or an alias. Default
          scopes are assigned to all instances. Available aliases are:

            Alias                  URI
            bigquery               https://www.googleapis.com/auth/bigquery
            cloud-platform         https://www.googleapis.com/auth/cloud-platform
            cloud-source-repos     https://www.googleapis.com/auth/source.full_control
            cloud-source-repos-ro  https://www.googleapis.com/auth/source.read_only
            compute-ro             https://www.googleapis.com/auth/compute.readonly
            compute-rw             https://www.googleapis.com/auth/compute
            datastore              https://www.googleapis.com/auth/datastore
            default                https://www.googleapis.com/auth/devstorage.read_only
                                   https://www.googleapis.com/auth/logging.write
                                   https://www.googleapis.com/auth/monitoring.write
                                   https://www.googleapis.com/auth/pubsub
                                   https://www.googleapis.com/auth/service.management.readonly
                                   https://www.googleapis.com/auth/servicecontrol
                                   https://www.googleapis.com/auth/trace.append
            gke-default            https://www.googleapis.com/auth/devstorage.read_only
                                   https://www.googleapis.com/auth/logging.write
                                   https://www.googleapis.com/auth/monitoring
                                   https://www.googleapis.com/auth/service.management.readonly
                                   https://www.googleapis.com/auth/servicecontrol
                                   https://www.googleapis.com/auth/trace.append
            logging-write          https://www.googleapis.com/auth/logging.write
            monitoring             https://www.googleapis.com/auth/monitoring
            monitoring-read        https://www.googleapis.com/auth/monitoring.read
            monitoring-write       https://www.googleapis.com/auth/monitoring.write
            pubsub                 https://www.googleapis.com/auth/pubsub
            service-control        https://www.googleapis.com/auth/servicecontrol
            service-management     https://www.googleapis.com/auth/service.management.readonly
            sql (deprecated)       https://www.googleapis.com/auth/sqlservice
            sql-admin              https://www.googleapis.com/auth/sqlservice.admin
            storage-full           https://www.googleapis.com/auth/devstorage.full_control
            storage-ro             https://www.googleapis.com/auth/devstorage.read_only
            storage-rw             https://www.googleapis.com/auth/devstorage.read_write
            taskqueue              https://www.googleapis.com/auth/taskqueue
            trace                  https://www.googleapis.com/auth/trace.append
            userinfo-email         https://www.googleapis.com/auth/userinfo.email

          DEPRECATION WARNING: https://www.googleapis.com/auth/sqlservice
          account scope and sql alias do not provide SQL instance management
          capabilities and have been deprecated. Please, use
          https://www.googleapis.com/auth/sqlservice.admin or sql-admin to
          manage your Google SQL Service instances.

       --no-scopes
          Import the instance without default Google Cloud API access scopes.
          When specified, the instance is configured without default access
          scopes, preventing attached service accounts from authenticating with
          Google Cloud APIs unless alternative credentials are provided.
          Mutually exclusive with --scopes.

     At most one of these can be specified:

       --service-account=SERVICE_ACCOUNT
          A service account is an identity attached to the instance. Its access
          tokens can be accessed through the instance metadata server and are
          used to authenticate applications on the instance. The account can be
          set using an email address corresponding to the required service
          account.

          If not provided, the instance will use the project's default service
          account.

       --no-service-account
          Import the instance without an attached service account. Applications
          running on the VM instance do not have automatic access to Google
          Cloud APIs. Must be specified with --no-scopes. This flag is mutually
          exclusive with --service-account.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances import

        $ gcloud beta compute instances import
```

### gcloud beta compute instances import

```text
NAME
    gcloud beta compute instances import - create Compute Engine virtual
        machine instances from virtual appliance in OVA/OVF format

SYNOPSIS
    gcloud beta compute instances import INSTANCE_NAME --source-uri=SOURCE_URI
        [--no-address] [--async] [--byol] [--can-ip-forward]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--deletion-protection] [--description=DESCRIPTION]
        [--no-guest-environment] [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--hostname=HOSTNAME] [--labels=[KEY=VALUE,...]]
        [--log-location=LOG_LOCATION] [--machine-type=MACHINE_TYPE]
        [--network=NETWORK] [--network-tier=NETWORK_TIER] [--os=OS]
        [--private-network-ip=PRIVATE_NETWORK_IP] [--no-restart-on-failure]
        [--subnet=SUBNET] [--tags=TAG,[TAG,...]]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--node=NODE | --node-affinity-file=PATH_TO_FILE
          | --node-group=NODE_GROUP] [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances import

```text
NAME
    gcloud alpha compute instances import - create Compute Engine virtual
        machine instances from virtual appliance in OVA/OVF format

SYNOPSIS
    gcloud alpha compute instances import INSTANCE_NAME --source-uri=SOURCE_URI
        [--no-address] [--async] [--byol] [--can-ip-forward]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--deletion-protection] [--description=DESCRIPTION]
        [--no-guest-environment] [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--hostname=HOSTNAME] [--labels=[KEY=VALUE,...]]
        [--log-location=LOG_LOCATION] [--machine-type=MACHINE_TYPE]
        [--network=NETWORK] [--network-tier=NETWORK_TIER] [--os=OS]
        [--private-network-ip=PRIVATE_NETWORK_IP] [--no-restart-on-failure]
        [--subnet=SUBNET] [--tags=TAG,[TAG,...]]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [--node=NODE | --node-affinity-file=PATH_TO_FILE
          | --node-group=NODE_GROUP] [--scopes=[SCOPE,...] | --no-scopes]
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances import` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to import. |
| `gcloud compute instances import` | `--source-uri=SOURCE_URI` | REQUIRED FLAGS | Cloud Storage path to one of: OVF descriptor OVA file Directory with OVF package. |
| `gcloud compute instances import` | `--no-address` | OPTIONAL FLAGS | If provided, the instances are not assigned external IP addresses. |
| `gcloud compute instances import` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute instances import` | `--byol` | OPTIONAL FLAGS | Specifies that you want to import an image with an existing license. |
| `gcloud compute instances import` | `--can-ip-forward` | OPTIONAL FLAGS | If provided, allows the instances to send and receive packets with non-matching destination or source IP addresses. |
| `gcloud compute instances import` | `--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Image import and export tools use Cloud Build to import and export images to and from your project. |
| `gcloud compute instances import` | `--compute-service-account=COMPUTE_SERVICE_ACCOUNT` | OPTIONAL FLAGS | A temporary virtual machine instance is created in your project during instance import. |
| `gcloud compute instances import` | `--deletion-protection` | OPTIONAL FLAGS | Enables deletion protection for the VM instance. |
| `gcloud compute instances import` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Specifies a textual description of the VM instances. |
| `gcloud compute instances import` | `--guest-environment` | OPTIONAL FLAGS | The guest environment will be installed on the instance. |
| `gcloud compute instances import` | `--guest-os-features=[GUEST_OS_FEATURE,...]` | OPTIONAL FLAGS | Enables one or more features for VM instances that use the image for their boot disks. |
| `gcloud compute instances import` | `--hostname=HOSTNAME` | OPTIONAL FLAGS | Specify the hostname of the VM instance to be imported. |
| `gcloud compute instances import` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud compute instances import` | `--log-location=LOG_LOCATION` | OPTIONAL FLAGS | Directory in Cloud Storage to hold build logs. |
| `gcloud compute instances import` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | Specifies the machine type used for the instances. |
| `gcloud compute instances import` | `--network=NETWORK` | OPTIONAL FLAGS | Specifies the network that the VM instances are a part of. |
| `gcloud compute instances import` | `--network-tier=NETWORK_TIER` | OPTIONAL FLAGS | Specifies the network tier that will be used to configure the instance. |
| `gcloud compute instances import` | `--os=OS` | OPTIONAL FLAGS | Specifies the OS of the image being imported. |
| `gcloud compute instances import` | `--private-network-ip=PRIVATE_NETWORK_IP` | OPTIONAL FLAGS | Specifies the internal IPv4 address to assign to the instance. |
| `gcloud compute instances import` | `--restart-on-failure` | OPTIONAL FLAGS | The instances will be restarted if they are terminated by Compute Engine. |
| `gcloud compute instances import` | `--subnet=SUBNET` | OPTIONAL FLAGS | Specifies the subnet that the VM instances are a part of. |
| `gcloud compute instances import` | `--tags=TAG,[TAG,...]` | OPTIONAL FLAGS | Specifies a list of tags to apply to the instance. |
| `gcloud compute instances import` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Maximum time an import can last before it fails as "TIMEOUT". Default: "2h". |
| `gcloud compute instances import` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to import. |
| `gcloud compute instances import` | `--custom-cpu=CUSTOM_CPU` | OPTIONAL FLAGS | Number of vCPUs required for a custom machine type configuration. |
| `gcloud compute instances import` | `--custom-memory=CUSTOM_MEMORY` | OPTIONAL FLAGS | Amount of memory allocated for a custom machine type instance. |
| `gcloud compute instances import` | `--custom-extensions` | OPTIONAL FLAGS | Enables extended custom machine types for the instance, allowing the memory-to-vCPU ratio to exceed standard limitations. |
| `gcloud compute instances import` | `--custom-vm-type=CUSTOM_VM_TYPE` | OPTIONAL FLAGS | Base machine series used to construct a custom machine type when configuring custom vCPU and memory dimensions. |
| `gcloud compute instances import` | `--node=NODE` | OPTIONAL FLAGS | The name of the node to schedule this instance on. |
| `gcloud compute instances import` | `--node-affinity-file=PATH_TO_FILE` | OPTIONAL FLAGS | The JSON/YAML file containing the configuration of desired nodes onto which this instance could be scheduled. |
| `gcloud compute instances import` | `--node-group=NODE_GROUP` | OPTIONAL FLAGS | The name of the node group to schedule this instance on. |
| `gcloud compute instances import` | `--scopes=[SCOPE,...]` | OPTIONAL FLAGS | If not provided, the instance will be assigned the default scopes, described below. |
| `gcloud compute instances import` | `--no-scopes` | OPTIONAL FLAGS | Import the instance without default Google Cloud API access scopes. |
| `gcloud compute instances import` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | A service account is an identity attached to the instance. |
| `gcloud compute instances import` | `--no-service-account` | OPTIONAL FLAGS | Import the instance without an attached service account. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute instances import --scopes`: "DEPRECATION WARNING: https://www.googleapis.com/auth/sqlservice account scope and sql alias do not provide SQL instance management capabilities and have been deprecated. Please, use https://www.googleapis.com/auth/sqlservice.admin or sql-admin to manage your Google SQL Service instances.".
- Corrected from the official docs (the help text above is verbatim): the `--cloudbuild-service-account` description says "You must specify the --logs-location flag when you set a user-managed service account", but this command has no `--logs-location` flag; the flag in the SYNOPSIS and FLAGS is `--log-location`.
- Access scopes limit only OAuth requests ("Access scopes don't apply for calls made using gRPC.", https://docs.cloud.google.com/compute/docs/access/service-accounts), so do not rely on `--no-scopes` to block API access.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
