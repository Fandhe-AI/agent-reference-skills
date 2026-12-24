---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/migration/machine-image-imports
---

# gcloud compute migration machine-image-imports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute migration machine-image-imports create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resource with a placeholder (`TARGET_PROJECT_ID`; the name `my-machine-image-import` that the example creates is left as it is; the description of the example in `gcloud help` calls it `my-image-import`), also in its description; the example starts on its own line instead of after "Run:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration machine-image-imports create - import machine
        images to Google Compute Engine

SYNOPSIS
    gcloud compute migration machine-image-imports create
        (IMAGE_IMPORT_NAME : --location=LOCATION) --source-file=SOURCE_FILE
        [--additional-licenses=[ADDITIONAL_LICENSES,...]]
        [--description=DESCRIPTION] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--machine-image-name=MACHINE_IMAGE_NAME]
        [--machine-type=MACHINE_TYPE]
        [--network-interface=[network=NETWORK],
          [networkTier=NETWORKTIER],[subnetwork=SUBNETWORK]]
        [--single-region-storage] [--tags=[TAGS,...]]
        [--target-project=TARGET_PROJECT]
        [--enable-integrity-monitoring --enable-vtpm --secure-boot=SECURE_BOOT]
        [--scopes=[SCOPES,...] --service-account=SERVICE_ACCOUNT]
        [--skip-os-adaptation | --adaptation-modifiers=ADAPTATION_MODIFIERS
          --boot-conversion=BOOT_CONVERSION
          --generalize --license-type=LICENSE_TYPE --rootfs-uuid=ROOTFS_UUID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration machine-image-imports create Imports machine
    images such as OVA and OVF files, from a Google Cloud Storage file
    (gs://...) to Google Compute Engine, using the Migrate to Virtual Machines
    service API. This command creates an Image Import resource with a nested
    Image Import Job resource. The Image Import Job resource tracks the image
    import progress. To use this command, you must enable VM Migration API in
    your project.

EXAMPLES
    To import ub-14.04.5.ova from my-images-bucket to TARGET_PROJECT_ID in
    us-central1, create my-image-import resource in PROJECT_ID in us-central1.
    Run:

        $ gcloud compute migration machine-image-imports create \
            my-machine-image-import \
            --source-file=gs://my-images-bucket/ub-14.04.5.ova \
            --image-name=my-ubuntu-machine-image --location=us-central1 \
            --target-project=projects/PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT_ID --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Image import resource - The Image Import resource you want to create. This
     would be the machine image name if --machine-image-name is not given. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument image_import_name on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IMAGE_IMPORT_NAME
          ID of the image_import or fully qualified identifier for the
          image_import.

          To set the image_import_name attribute:
          + provide the argument image_import_name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Resource location.

          To set the location attribute:
          + provide the argument image_import_name on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     --source-file=SOURCE_FILE
        The path to the Google Cloud Storage file from which the image should
        be imported.

OPTIONAL FLAGS
     --additional-licenses=[ADDITIONAL_LICENSES,...]
        Comma-separated list of the additional licenses to assign to the
        machine image.

     --description=DESCRIPTION
        A description of the machine image.

     --kms-key=KMS_KEY
        Fully qualified identifier for the Cloud KMS (Key Management Service)
        cryptokey that will be used to protect the image.

     --labels=[KEY=VALUE,...]
        A map of labels to associate with the machine image.

     --machine-image-name=MACHINE_IMAGE_NAME
        The name of the machine image that will be imported to Google Compute
        Engine. Default is the Image Import name.

     --machine-type=MACHINE_TYPE
        The machine type to create the machine image with. If not provided, the
        service will choose a relevant machine type series based on the
        information from the source image.

     --network-interface=[network=NETWORK],[networkTier=NETWORKTIER],[subnetwork=SUBNETWORK]
        The network interface to use for the instance created by the machine
        image. This is a dicionary with the following keys:
        * network: The network to use for this network interface.
        * subnetwork: The subnetwork to use for this network interface.
        * network-tier: The network tier to use for this network interface.
          This argument can be specified multiple times in case of multiple
          nics.

     --single-region-storage
        If true, the location of the imported machine image will be the region
        of the import job. Otherwise the closest multi-region is selected.
        Default is false.

     --tags=[TAGS,...]
        The tags to apply to the instance created by the machine image.

     --target-project=TARGET_PROJECT
        The target project resource path to which the machine image will be
        imported. Default is the host project. To get a list of the target
        projects run the gcloud alpha migration vms target-projects list
        command.

     Shielded instance configuration.

     --enable-integrity-monitoring
        Defines whether the instance created by the machine image has integrity
        monitoring enabled. This can be set to true only if the image boot
        option is EFI, and vTPM is enabled.

     --enable-vtpm
        Defines whether the instance created by the machine image has vTPM
        enabled. This can be set to true only if the image boot option is EFI.

     --secure-boot=SECURE_BOOT
        Defines whether the instance created by the machine image has Secure
        Boot enabled. This can be set to true only if the image boot option is
        EFI. If not specified we will use the configuration of the source.
        SECURE_BOOT must be one of: false, secure-boot-unspecified, true.

     The service account to assign to the instance created by the machine
     image.

     --scopes=[SCOPES,...]
        The list of scopes to be made available for the service account.

     --service-account=SERVICE_ACCOUNT
        Email address of the Identity and Access Management (IAM) service
        account to assign to the virtual machine instance created from the
        imported machine image (for example,
        my-service-account@my-project.iam.gserviceaccount.com).

     OS adaptation parameters.

     At most one of these can be specified:

       --skip-os-adaptation
          Bypass the guest operating system adaptation process during a machine
          image import. When specified, the import process skips installing
          Compute Engine drivers, network configurations, and bootloader
          modifications, leaving the source image exactly as-is. This is
          required when the source image is already fully optimized for Google
          Cloud or when custom adaptation is handled externally. By default,
          this value is false, meaning OS adaptation is performed
          automatically.

       Or at least one of these can be specified:

         --adaptation-modifiers=ADAPTATION_MODIFIERS
            A map of flags to pass to the OS adaptation process. The actual
            value depends on the modifier and can also be empty. e.g.
            --adaptation-modifiers=flag1=value1,flag2

         --boot-conversion=BOOT_CONVERSION
            This property will trigger an internal process which will convert
            the image from using the existing boot option to another. The size
            of the boot disk might be increased to allow the conversion.
            Currently only support BIOS_TO_EFI. BOOT_CONVERSION must be one of:
            bios-to-efi, boot-conversion-unspecified, none.

         --generalize
            If true, generalize the imported machine image. Default false. The
            generalization process enables co-existence of multiple VMs created
            from the same machine image. For Windows, generalizing the machine
            image removes computer-specific information such as installed
            drivers and the computer security identifier (SID).

         --license-type=LICENSE_TYPE
            The license to use post migration. LICENSE_TYPE must be one of:
            compute-engine-license-type-byol,
            compute-engine-license-type-default,
            compute-engine-license-type-payg.

         --rootfs-uuid=ROOTFS_UUID
            Universally unique identifier (UUID) of the target root file system
            to adapt during the machine image import. This string parameter
            provides the necessary operational context for the operating system
            adaptation process to correctly identify and modify the bootable
            file system, which is essential when the source disk media contains
            multiple partitions, volumes, or a non-standard layout.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vmmigration/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/migrate/virtual-machines

NOTES
    This variant is also available:

        $ gcloud alpha compute migration machine-image-imports create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute migration machine-image-imports create my-machine-image-import \
    --source-file=gs://my-images-bucket/ub-14.04.5.ova \
    --machine-image-name=my-ubuntu-machine-image \
    --location=us-central1 \
    --target-project=projects/PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT_ID \
    --project=PROJECT_ID
```

### gcloud compute migration machine-image-imports delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMAGE_IMPORT_NAME_ID`), also in its description; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration machine-image-imports delete - delete an Image
        Import resource

SYNOPSIS
    gcloud compute migration machine-image-imports delete
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration machine-image-imports delete deletes an Image
    Import resource. To use this command, you must enable VM Migration API in
    your project.

    This command does not delete any machine images imported to Google Compute
    Engine.

EXAMPLES
    To delete IMAGE_IMPORT_NAME_ID resource in us-central1 in the default project,
    run:

        $ gcloud compute migration machine-image-imports delete \
            IMAGE_IMPORT_NAME_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Image import resource - The Image Import resource you want to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument image_import_name on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IMAGE_IMPORT_NAME
          ID of the image_import or fully qualified identifier for the
          image_import.

          To set the image_import_name attribute:
          + provide the argument image_import_name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Resource location.

          To set the location attribute:
          + provide the argument image_import_name on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vmmigration/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/migrate/virtual-machines

NOTES
    This variant is also available:

        $ gcloud alpha compute migration machine-image-imports delete
```

### gcloud compute migration machine-image-imports describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMAGE_IMPORT_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration machine-image-imports describe - describe an Image
        Import

SYNOPSIS
    gcloud compute migration machine-image-imports describe
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration machine-image-imports describe describes an Image
    Import resource with a nested Image Import Job. The Image Import Job
    resource tracks the image import progress. To use this command, you must
    enable VM Migration API in your project.

EXAMPLES
    To describe IMAGE_IMPORT_NAME_ID resource in us-central1 in the default project,
    run:

        $ gcloud compute migration machine-image-imports describe \
            IMAGE_IMPORT_NAME_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Image import resource - The Image Import you want to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument image_import_name on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IMAGE_IMPORT_NAME
          ID of the image_import or fully qualified identifier for the
          image_import.

          To set the image_import_name attribute:
          + provide the argument image_import_name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Resource location.

          To set the location attribute:
          + provide the argument image_import_name on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vmmigration/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/migrate/virtual-machines

NOTES
    This variant is also available:

        $ gcloud alpha compute migration machine-image-imports describe
```

### gcloud compute migration machine-image-imports list

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration machine-image-imports list - list Image Imports

SYNOPSIS
    gcloud compute migration machine-image-imports list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration machine-image-imports list prints a detailed list
    of Image Import resources. To use this command, you must enable VM
    Migration API in your project.

EXAMPLES
    To list the Image Import resources in us-central1 in the default project,
    run:

        $ gcloud compute migration machine-image-imports list \
            --location=us-central1

FLAGS
     Location resource - The compute/region of the Image Import. To get a list
     of the available regions, run gcloud compute regions list command. If not
     specified, the value of the [compute/zone] property in the current gcloud
     configuration is used. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property compute/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property compute/region.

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

API REFERENCE
    This command uses the vmmigration/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/migrate/virtual-machines

NOTES
    This variant is also available:

        $ gcloud alpha compute migration machine-image-imports list
```

### gcloud alpha compute migration machine-image-imports create

```text
NAME
    gcloud alpha compute migration machine-image-imports create - import
        machine images to Google Compute Engine

SYNOPSIS
    gcloud alpha compute migration machine-image-imports create
        (IMAGE_IMPORT_NAME : --location=LOCATION) --source-file=SOURCE_FILE
        [--additional-licenses=[ADDITIONAL_LICENSES,...]]
        [--description=DESCRIPTION] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--machine-image-name=MACHINE_IMAGE_NAME]
        [--machine-type=MACHINE_TYPE]
        [--network-interface=[network=NETWORK],
          [networkTier=NETWORKTIER],[subnetwork=SUBNETWORK]]
        [--single-region-storage] [--tags=[TAGS,...]]
        [--target-project=TARGET_PROJECT]
        [--enable-integrity-monitoring --enable-vtpm --secure-boot=SECURE_BOOT]
        [--scopes=[SCOPES,...] --service-account=SERVICE_ACCOUNT]
        [--skip-os-adaptation | --adaptation-modifiers=ADAPTATION_MODIFIERS
          --boot-conversion=BOOT_CONVERSION
          --generalize --license-type=LICENSE_TYPE --rootfs-uuid=ROOTFS_UUID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute migration machine-image-imports delete

```text
NAME
    gcloud alpha compute migration machine-image-imports delete - delete an
        Image Import resource

SYNOPSIS
    gcloud alpha compute migration machine-image-imports delete
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute migration machine-image-imports describe

```text
NAME
    gcloud alpha compute migration machine-image-imports describe - describe an
        Image Import

SYNOPSIS
    gcloud alpha compute migration machine-image-imports describe
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute migration machine-image-imports list

```text
NAME
    gcloud alpha compute migration machine-image-imports list - list Image
        Imports

SYNOPSIS
    gcloud alpha compute migration machine-image-imports list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute migration machine-image-imports create` | `IMAGE_IMPORT_NAME` | POSITIONAL ARGUMENTS | ID of the image\_import or fully qualified identifier for the image\_import. |
| `gcloud compute migration machine-image-imports create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud compute migration machine-image-imports create` | `--source-file=SOURCE_FILE` | REQUIRED FLAGS | The path to the Google Cloud Storage file from which the image should be imported. |
| `gcloud compute migration machine-image-imports create` | `--additional-licenses=[ADDITIONAL_LICENSES,...]` | OPTIONAL FLAGS | Comma-separated list of the additional licenses to assign to the machine image. |
| `gcloud compute migration machine-image-imports create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the machine image. |
| `gcloud compute migration machine-image-imports create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | Fully qualified identifier for the Cloud KMS (Key Management Service) cryptokey that will be used to protect the image. |
| `gcloud compute migration machine-image-imports create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | A map of labels to associate with the machine image. |
| `gcloud compute migration machine-image-imports create` | `--machine-image-name=MACHINE_IMAGE_NAME` | OPTIONAL FLAGS | The name of the machine image that will be imported to Google Compute Engine. |
| `gcloud compute migration machine-image-imports create` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | The machine type to create the machine image with. |
| `gcloud compute migration machine-image-imports create` | `--network-interface=[network=NETWORK],[networkTier=NETWORKTIER],[subnetwork=SUBNETWORK]` | OPTIONAL FLAGS | The network interface to use for the instance created by the machine image. |
| `gcloud compute migration machine-image-imports create` | `--single-region-storage` | OPTIONAL FLAGS | If true, the location of the imported machine image will be the region of the import job. |
| `gcloud compute migration machine-image-imports create` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | The tags to apply to the instance created by the machine image. |
| `gcloud compute migration machine-image-imports create` | `--target-project=TARGET_PROJECT` | OPTIONAL FLAGS | The target project resource path to which the machine image will be imported. |
| `gcloud compute migration machine-image-imports create` | `--enable-integrity-monitoring` | OPTIONAL FLAGS | Defines whether the instance created by the machine image has integrity monitoring enabled. |
| `gcloud compute migration machine-image-imports create` | `--enable-vtpm` | OPTIONAL FLAGS | Defines whether the instance created by the machine image has vTPM enabled. |
| `gcloud compute migration machine-image-imports create` | `--secure-boot=SECURE_BOOT` | OPTIONAL FLAGS | Defines whether the instance created by the machine image has Secure Boot enabled. |
| `gcloud compute migration machine-image-imports create` | `--scopes=[SCOPES,...]` | OPTIONAL FLAGS | The list of scopes to be made available for the service account. |
| `gcloud compute migration machine-image-imports create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Email address of the Identity and Access Management (IAM) service account to assign to the virtual machine instance created from the imported machine image (for example, my-service-account@my-project.iam.gserviceaccount.com). |
| `gcloud compute migration machine-image-imports create` | `--skip-os-adaptation` | OPTIONAL FLAGS | Bypass the guest operating system adaptation process during a machine image import. |
| `gcloud compute migration machine-image-imports create` | `--adaptation-modifiers=ADAPTATION_MODIFIERS` | OPTIONAL FLAGS | A map of flags to pass to the OS adaptation process. |
| `gcloud compute migration machine-image-imports create` | `--boot-conversion=BOOT_CONVERSION` | OPTIONAL FLAGS | This property will trigger an internal process which will convert the image from using the existing boot option to another. |
| `gcloud compute migration machine-image-imports create` | `--generalize` | OPTIONAL FLAGS | If true, generalize the imported machine image. |
| `gcloud compute migration machine-image-imports create` | `--license-type=LICENSE_TYPE` | OPTIONAL FLAGS | The license to use post migration. |
| `gcloud compute migration machine-image-imports create` | `--rootfs-uuid=ROOTFS_UUID` | OPTIONAL FLAGS | Universally unique identifier (UUID) of the target root file system to adapt during the machine image import. |
| `gcloud compute migration machine-image-imports delete` | `IMAGE_IMPORT_NAME` | POSITIONAL ARGUMENTS | ID of the image\_import or fully qualified identifier for the image\_import. |
| `gcloud compute migration machine-image-imports delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud compute migration machine-image-imports describe` | `IMAGE_IMPORT_NAME` | POSITIONAL ARGUMENTS | ID of the image\_import or fully qualified identifier for the image\_import. |
| `gcloud compute migration machine-image-imports describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud compute migration machine-image-imports list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud compute migration machine-image-imports list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute migration machine-image-imports list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute migration machine-image-imports list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute migration machine-image-imports list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute migration machine-image-imports list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`IMAGE_IMPORT_NAME_ID`, `TARGET_PROJECT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud compute migration machine-image-imports create` example on the same line as the sentence before it ("... Run:        $ gcloud compute migration machine-image-imports create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud compute migration machine-image-imports delete` example on the same line as the sentence before it ("... run:        $ gcloud compute migration machine-image-imports delete ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud compute migration machine-image-imports describe` example on the same line as the sentence before it ("... run:        $ gcloud compute migration machine-image-imports describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud compute migration machine-image-imports list` example on the same line as the sentence before it ("... run:        $ gcloud compute migration machine-image-imports list ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example passes `--image-name`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --image-name=... (did you mean '--machine-image-name'?)"); the runnable form uses `--machine-image-name`, the flag in the SYNOPSIS.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/migration/machine-image-imports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
