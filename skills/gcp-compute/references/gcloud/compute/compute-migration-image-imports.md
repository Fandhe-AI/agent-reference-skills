---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/migration/image-imports
---

# gcloud compute migration image-imports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute migration image-imports create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TARGET_PROJECT_ID`), also in its description; the example starts on its own line instead of after "Run:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration image-imports create - import Virtual Disk images
        to Google Compute Engine

SYNOPSIS
    gcloud compute migration image-imports create
        (IMAGE_IMPORT_NAME : --location=LOCATION) --source-file=SOURCE_FILE
        [--additional-licenses=[ADDITIONAL_LICENSES,...]]
        [--description=DESCRIPTION] [--family-name=FAMILY_NAME]
        [--image-name=IMAGE_NAME] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--single-region-storage]
        [--target-project=TARGET_PROJECT]
        [--adaptation-modifiers=ADAPTATION_MODIFIERS
          --boot-conversion=BOOT_CONVERSION
          --generalize --license-type=LICENSE_TYPE --rootfs-uuid=ROOTFS_UUID
          | [--skip-os-adaptation
          : --guest-os-features=[GUEST_OS_FEATURES,...]]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration image-imports create imports images such as VMWare
    VMDK files and VHD files, from a Google Cloud Storage file (gs://...) to
    Google Compute Engine, using the Migrate to Virtual Machines service API.
    This command creates an Image Import resource with a nested Image Import
    Job resource. The Image Import Job resource tracks the image import
    progress. To use this command, you must enable VM Migration API in your
    project.

EXAMPLES
    To import my-ubuntu22.04.vmdk from my-images-bucket to TARGET_PROJECT_ID in
    us-central1, create my-image-import resource in PROJECT_ID in us-central1.
    Run:

        $ gcloud compute migration image-imports create my-image-import \
            --source-file=gs://my-images-bucket/my-ubuntu22.04.vmdk \
            --image-name=my-ubuntu-image --location=us-central1 \
            --target-project=projects/PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT_ID --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Image import resource - The Image Import resource you want to create. This
     would be the image name if --image-name is not given. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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
        Comma-separated list of the additional licenses to assign to the image.

     --description=DESCRIPTION
        A description of the image.

     --family-name=FAMILY_NAME
        The name of the image family to which the new image belongs.

     --image-name=IMAGE_NAME
        The name of the image that will be imported to Google Compute Engine.
        Default is the Image Import name.

     --kms-key=KMS_KEY
        Fully qualified identifier for the Cloud KMS (Key Management Service)
        cryptokey that will be used to protect the image.

     --labels=[KEY=VALUE,...]
        A map of labels to associate with the image.

     --single-region-storage
        If true, the location of the imported image will be the region of the
        import job. Otherwise the closest multi-region is selected. Default is
        false.

     --target-project=TARGET_PROJECT
        The target project resource path to which the image will be imported.
        Default is the customer project. To get a list of the target projects
        run the gcloud alpha migration vms target-projects list command.

     OS adaptation parameters

     At most one of these can be specified:

       --adaptation-modifiers=ADAPTATION_MODIFIERS
          A map of flags to pass to the OS adaptation process. The actual value
          depends on the modifier and can also be empty. e.g.
          --adaptation-modifiers=flag1=value1,flag2

       --boot-conversion=BOOT_CONVERSION
          This property will trigger an internal process which will convert the
          image from using the existing boot option to another. The size of the
          boot disk might be increased to allow the conversion. Currently only
          support BIOS_TO_EFI.

          BOOT_CONVERSION must be one of: bios-to-efi,
          boot-conversion-unspecified, none.

       --generalize
          If true, generalize the imported image. Default false. The
          generalization process enables co-existence of multiple VMs created
          from the same image. For Windows, generalizing the image removes
          computer-specific information such as installed drivers and the
          computer security identifier (SID).

       --license-type=LICENSE_TYPE
          The license to use post migration. LICENSE_TYPE must be one of:
          compute-engine-license-type-byol,
          compute-engine-license-type-default,
          compute-engine-license-type-payg.

       --rootfs-uuid=ROOTFS_UUID
          Universally unique identifier (UUID) of the root file system to adapt
          during the image import process. Specified as a standard 36-character
          string, this value is necessary when the migration tool cannot
          automatically detect the bootable root partition, explicitly
          directing the adapter to the correct file system to mount and
          convert.

       --skip-os-adaptation
          Bypass the operating system adaptation process during image import.
          When specified, the virtual disk is imported exactly as-is without
          installing Google Compute Engine guest environment packages, VirtIO
          drivers, or modifying system boot configurations. This option is
          typically used when migrating custom virtual appliances, third-party
          firewalls, or unsupported operating systems that manage their own
          boot requirements. By default, this setting is false and standard OS
          adaptation is performed.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --guest-os-features=[GUEST_OS_FEATURES,...]
          Guest OS features to enable on the imported image. This field does
          not change the OS of the image; it only marks the image with the
          specified features, so ensure they are compatible with the OS. If
          specified, --skip-os-adaptation must be specified.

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

        $ gcloud alpha compute migration image-imports create
```

### gcloud compute migration image-imports delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMAGE_IMPORT_NAME_ID`), also in its description; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration image-imports delete - delete an Image Import
        resource

SYNOPSIS
    gcloud compute migration image-imports delete
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration image-imports delete deletes an Image Import
    resource. To use this command, you must enable VM Migration API in your
    project.

    This command does not delete any images imported to Google Compute Engine.

EXAMPLES
    To delete IMAGE_IMPORT_NAME_ID resource in us-central1 in the default project,
    run:

        $ gcloud compute migration image-imports delete IMAGE_IMPORT_NAME_ID \
            --location=us-central1 \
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

        $ gcloud alpha compute migration image-imports delete
```

### gcloud compute migration image-imports describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMAGE_IMPORT_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration image-imports describe - describe an Image Import

SYNOPSIS
    gcloud compute migration image-imports describe
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration image-imports describe describes an Image Import
    resource with a nested Image Import Job. The Image Import Job resource
    tracks the image import progress. To use this command, you must enable VM
    Migration API in your project.

EXAMPLES
    To describe IMAGE_IMPORT_NAME_ID resource in us-central1 in the default project,
    run:

        $ gcloud compute migration image-imports describe IMAGE_IMPORT_NAME_ID \
            --location=us-central1 \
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

        $ gcloud alpha compute migration image-imports describe
```

### gcloud compute migration image-imports list

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute migration image-imports list - list Image Imports

SYNOPSIS
    gcloud compute migration image-imports list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute migration image-imports list prints a detailed list of Image
    Import resources. To use this command, you must enable VM Migration API in
    your project.

EXAMPLES
    To list the Image Import resources in us-central1 in the default project,
    run:

        $ gcloud compute migration image-imports list --location=us-central1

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

        $ gcloud alpha compute migration image-imports list
```

### gcloud alpha compute migration image-imports create

```text
NAME
    gcloud alpha compute migration image-imports create - import Virtual Disk
        images to Google Compute Engine

SYNOPSIS
    gcloud alpha compute migration image-imports create
        (IMAGE_IMPORT_NAME : --location=LOCATION) --source-file=SOURCE_FILE
        [--additional-licenses=[ADDITIONAL_LICENSES,...]]
        [--description=DESCRIPTION] [--family-name=FAMILY_NAME]
        [--image-name=IMAGE_NAME] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--single-region-storage]
        [--target-project=TARGET_PROJECT]
        [--adaptation-modifiers=ADAPTATION_MODIFIERS
          --boot-conversion=BOOT_CONVERSION
          --generalize --license-type=LICENSE_TYPE --rootfs-uuid=ROOTFS_UUID
          | [--skip-os-adaptation
          : --guest-os-features=[GUEST_OS_FEATURES,...]]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute migration image-imports delete

```text
NAME
    gcloud alpha compute migration image-imports delete - delete an Image
        Import resource

SYNOPSIS
    gcloud alpha compute migration image-imports delete
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute migration image-imports describe

```text
NAME
    gcloud alpha compute migration image-imports describe - describe an Image
        Import

SYNOPSIS
    gcloud alpha compute migration image-imports describe
        (IMAGE_IMPORT_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute migration image-imports list

```text
NAME
    gcloud alpha compute migration image-imports list - list Image Imports

SYNOPSIS
    gcloud alpha compute migration image-imports list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute migration image-imports create` | `IMAGE_IMPORT_NAME` | POSITIONAL ARGUMENTS | ID of the image\_import or fully qualified identifier for the image\_import. |
| `gcloud compute migration image-imports create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud compute migration image-imports create` | `--source-file=SOURCE_FILE` | REQUIRED FLAGS | The path to the Google Cloud Storage file from which the image should be imported. |
| `gcloud compute migration image-imports create` | `--additional-licenses=[ADDITIONAL_LICENSES,...]` | OPTIONAL FLAGS | Comma-separated list of the additional licenses to assign to the image. |
| `gcloud compute migration image-imports create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the image. |
| `gcloud compute migration image-imports create` | `--family-name=FAMILY_NAME` | OPTIONAL FLAGS | The name of the image family to which the new image belongs. |
| `gcloud compute migration image-imports create` | `--image-name=IMAGE_NAME` | OPTIONAL FLAGS | The name of the image that will be imported to Google Compute Engine. |
| `gcloud compute migration image-imports create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | Fully qualified identifier for the Cloud KMS (Key Management Service) cryptokey that will be used to protect the image. |
| `gcloud compute migration image-imports create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | A map of labels to associate with the image. |
| `gcloud compute migration image-imports create` | `--single-region-storage` | OPTIONAL FLAGS | If true, the location of the imported image will be the region of the import job. |
| `gcloud compute migration image-imports create` | `--target-project=TARGET_PROJECT` | OPTIONAL FLAGS | The target project resource path to which the image will be imported. |
| `gcloud compute migration image-imports create` | `--adaptation-modifiers=ADAPTATION_MODIFIERS` | OPTIONAL FLAGS | A map of flags to pass to the OS adaptation process. |
| `gcloud compute migration image-imports create` | `--boot-conversion=BOOT_CONVERSION` | OPTIONAL FLAGS | This property will trigger an internal process which will convert the image from using the existing boot option to another. |
| `gcloud compute migration image-imports create` | `--generalize` | OPTIONAL FLAGS | If true, generalize the imported image. |
| `gcloud compute migration image-imports create` | `--license-type=LICENSE_TYPE` | OPTIONAL FLAGS | The license to use post migration. |
| `gcloud compute migration image-imports create` | `--rootfs-uuid=ROOTFS_UUID` | OPTIONAL FLAGS | Universally unique identifier (UUID) of the root file system to adapt during the image import process. |
| `gcloud compute migration image-imports create` | `--skip-os-adaptation` | OPTIONAL FLAGS | Bypass the operating system adaptation process during image import. |
| `gcloud compute migration image-imports create` | `--guest-os-features=[GUEST_OS_FEATURES,...]` | OPTIONAL FLAGS | Guest OS features to enable on the imported image. |
| `gcloud compute migration image-imports delete` | `IMAGE_IMPORT_NAME` | POSITIONAL ARGUMENTS | ID of the image\_import or fully qualified identifier for the image\_import. |
| `gcloud compute migration image-imports delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud compute migration image-imports describe` | `IMAGE_IMPORT_NAME` | POSITIONAL ARGUMENTS | ID of the image\_import or fully qualified identifier for the image\_import. |
| `gcloud compute migration image-imports describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud compute migration image-imports list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud compute migration image-imports list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute migration image-imports list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute migration image-imports list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute migration image-imports list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute migration image-imports list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`IMAGE_IMPORT_NAME_ID`, `TARGET_PROJECT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud compute migration image-imports create` example on the same line as the sentence before it ("... Run:        $ gcloud compute migration image-imports create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud compute migration image-imports delete` example on the same line as the sentence before it ("... run:        $ gcloud compute migration image-imports delete ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud compute migration image-imports describe` example on the same line as the sentence before it ("... run:        $ gcloud compute migration image-imports describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud compute migration image-imports list` example on the same line as the sentence before it ("... run:        $ gcloud compute migration image-imports list ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/migration/image-imports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
