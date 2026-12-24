---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/import
---

# gcloud compute images import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the example in the `--family` description names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute images import - import an image into Compute Engine

SYNOPSIS
    gcloud compute images import IMAGE_NAME --cmd-deprecated
        (--source-file=SOURCE_FILE | --source-image=SOURCE_IMAGE
          | --aws-access-key-id=AWS_ACCESS_KEY_ID --aws-region=AWS_REGION
          --aws-secret-access-key=AWS_SECRET_ACCESS_KEY
          --aws-session-token=AWS_SESSION_TOKEN
          (--aws-source-ami-file-path=AWS_SOURCE_AMI_FILE_PATH
          | --aws-ami-export-location=AWS_AMI_EXPORT_LOCATION
          --aws-ami-id=AWS_AMI_ID)) [--no-address] [--async]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--description=DESCRIPTION] [--family=FAMILY] [--no-guest-environment]
        [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--log-location=LOG_LOCATION] [--network=NETWORK]
        [--storage-location=STORAGE_LOCATION] [--subnet=SUBNET]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE]
        [--data-disk | --byol --os=OS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is being deprecated. Instead, use the gcloud
    migration vms image-imports command. For more information, see
    https://cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import.

    gcloud compute images import imports Virtual Disk images, such as VMWare
    VMDK files and VHD files, into Compute Engine.

    Importing images involves four steps:
      o Upload the virtual disk file to Cloud Storage.
      o Import the image to Compute Engine.
      o Detect the OS and bootloader contained on the disk.
      o Translate the image to make a bootable image. This command performs
        all four of these steps as required, depending on the input arguments
        specified.

    Before importing an image, set up access to Cloud Storage and grant
    required roles to the user accounts and service accounts. For more
    information, see
    https://cloud.google.com/compute/docs/import/requirements-export-import-images.

    To override the detected OS, specify the --os flag. You can omit the
    translation step using the --data-disk flag.

    If you exported your disk from Compute Engine then you don't need to
    re-import it. Instead, use gcloud compute images create to create more
    images from the disk.

    Files stored on Cloud Storage and images in Compute Engine incur charges.
    See
    https://cloud.google.com/compute/docs/images/importing-virtual-disks#resource_cleanup.

    Troubleshooting: Image import/export tools rely on CloudBuild default
    behavior. They has been using the default CloudBuild service account in
    order to import/export images to/from Google Cloud Platform. However, Cloud
    Build has changed this default behavior and in new projects a custom user
    managed service account may need to be provided to perform the builds. If
    you get a CloudBuild service account related error, run gcloud with
    --cloudbuild-service-account=<custom service account>. See gcloud compute
    images import --help for details.

EXAMPLES
    To import a centos-7 VMDK file, run:

        $ gcloud compute images import myimage-name --os=centos-7 \
            --source-file=mysourcefile \
            --project=PROJECT_ID

    To import a data disk without operating system, run:

        $ gcloud compute images import myimage-name --data-disk \
            --source-file=mysourcefile \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE_NAME
        Name of the disk image to create.

REQUIRED FLAGS
     --cmd-deprecated
        The command you're using is deprecated and will be removed by December
        31, 2025. We recommend using gcloud compute migration image-imports
        instead. See our official documentation for more information.
        https://cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import.

     Exactly one of these must be specified:

       Image import from local file, Cloud Storage or Compute Engine image.

       At most one of these can be specified:

         --source-file=SOURCE_FILE
            A local file, or the Cloud Storage URI of the virtual disk file to
            import. For example: gs://my-bucket/my-image.vmdk or
            ./my-local-image.vmdk. For more information about Cloud Storage
            URIs, see
            https://cloud.google.com/storage/docs/request-endpoints#json-api.

         --source-image=SOURCE_IMAGE
            An existing Compute Engine image from which to import.

       Image import from AWS.

       --aws-access-key-id=AWS_ACCESS_KEY_ID
          Access key ID for a temporary AWS credential. This ID must be
          generated using the AWS Security Token Service.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --aws-region=AWS_REGION
          AWS region of the image that you want to import.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --aws-secret-access-key=AWS_SECRET_ACCESS_KEY
          Secret access key for a temporary AWS credential. This key must be
          generated using the AWS Security Token Service.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --aws-session-token=AWS_SESSION_TOKEN
          Session token for a temporary AWS credential. This session token must
          be generated using the AWS Security Token Service.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Specify whether to import from an AMI or disk image.

       Exactly one of these must be specified:

         If importing a disk image, specify the following:

         --aws-source-ami-file-path=AWS_SOURCE_AMI_FILE_PATH
            S3 resource path of the exported image file that you want to
            import.

         If importing an AMI, specify the following two flags:

         --aws-ami-export-location=AWS_AMI_EXPORT_LOCATION
            An AWS S3 bucket location where the converted image file can be
            temporarily exported to before the import to Cloud Storage.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --aws-ami-id=AWS_AMI_ID
            AWS AMI ID of the image to import.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

OPTIONAL FLAGS
     --no-address
        Temporary VMs are created in your project during image import. Set this
        flag so that these temporary VMs are not assigned external IP
        addresses.

        Note: The image import process requires package managers to be
        installed on the operating system for the virtual disk. These package
        managers might need to make requests to package repositories that are
        outside Google Cloud. To allow access for these updates, you need to
        configure Cloud NAT and Private Google Access. For more information,
        see
        https://cloud.google.com/compute/docs/import/importing-virtual-disks#no-external-ip.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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
        image import. Image import tooling on this temporary instance must be
        authenticated.

        A Compute Engine service account is an identity attached to an
        instance. Its access tokens can be accessed through the instance
        metadata server and can be used to authenticate image import tooling on
        the instance.

        To set this option, specify the email address corresponding to the
        required Compute Engine service account. If not provided, the image
        import on the temporary instance uses the project's default Compute
        Engine service account.

        At a minimum, you need to grant the following roles to the specified
        Cloud Build service account:

        * roles/compute.storageAdmin
        * roles/storage.objectViewer

     --description=DESCRIPTION
        Description to set for the imported image.

     --family=FAMILY
        Name of the image family to assign to the imported image. Grouping
        related images into a family makes it easier to reference the most
        recent non-deprecated image in that group without needing its exact
        name. The family name must be a string consisting only of lowercase
        letters, numbers, and hyphens.

        Example:

            $ gcloud compute images import web-frontend-v1 \
                --source-file=gs://images-bucket/ubuntu-disk.vmdk \
                --os=ubuntu-2204 --family=web-frontend-servers --cmd-deprecated \
                --project=PROJECT_ID

     --guest-environment
        Installs the guest environment on the image. See
        https://cloud.google.com/compute/docs/images/guest-environment. Enabled
        by default, use --no-guest-environment to disable.

     --guest-os-features=[GUEST_OS_FEATURE,...]
        Enables one or more features for VM instances that use the image for
        their boot disks. See the descriptions of supported features at:
        https://cloud.google.com/compute/docs/images/create-delete-deprecate-private-images#guest-os-features.
        GUEST_OS_FEATURE must be (only one value is supported):
        UEFI_COMPATIBLE.

     --log-location=LOG_LOCATION
        Directory in Cloud Storage to hold build logs. If not set,
        gs://<project num>.cloudbuild-logs.googleusercontent.com/ is created
        and used.

     --network=NETWORK
        Name of the network in your project to use for the image import. When
        you import an image, the import tool creates and uses temporary VMs in
        your project for the import process. Use this flag to specify the
        network to use for these temporary VMs.

     --storage-location=STORAGE_LOCATION
        Specifies a Cloud Storage location, either regional or multi-regional,
        where image content is to be stored. If not specified, the multi-region
        location closest to the source is chosen automatically.

     --subnet=SUBNET
        Name of the subnetwork in your project to use for the image import.
        When you import an image, the import tool creates and uses temporary
        VMs in your project for the import process. Use this flag to specify
        the subnetwork to use for these temporary VMs.
        * If the network resource is in legacy mode, do not provide this
          property.
        * If the network is in auto subnet mode, specifying the subnetwork is
          optional.
        * If the network is in custom subnet mode, then this field must be
          specified.

     --timeout=TIMEOUT; default="2h"
        Maximum time an import can last before it fails as "TIMEOUT". For
        example, if you specify 2h, the process fails after 2 hours. See $
        gcloud topic datetimes for information about duration formats.

        This timeout option has a maximum value of 24 hours.

        If you are importing a large image that takes longer than 24 hours to
        import, either use the RAW disk format to reduce the time needed for
        converting the image, or split the data into several smaller images.

     --zone=ZONE
        Zone to use when importing the image. When you import an image, the
        import tool creates and uses temporary VMs in your project for the
        import process. Use this flag to specify the zone to use for these
        temporary VMs. Overrides the default compute/zone property value for
        this command invocation.

     At most one of these can be specified:

       --data-disk
          Specifies that the disk has no bootable OS installed on it. Imports
          the disk without making it bootable or installing Google tools on it.

       Or at least one of these can be specified:

         --byol
            Specifies that you want to import an image with an existing
            license. Importing an image with an existing license is known as
            bring your own license (BYOL).

            --byol can be specified in any of the following ways:

                + `--byol --os=rhel-8`: imports a RHEL 8 image with an existing license.
                + `--os=rhel-8-byol`: imports a RHEL 8 image with an existing license.
                + `--byol`: detects the OS contained on the disk, and imports
                   the image with an existing license.

            For more information about BYOL, see:
            https://cloud.google.com/compute/docs/nodes/bringing-your-own-licenses

         --os=OS
            Specifies the OS of the disk image being imported. OS must be one
            of: centos-7, centos-stream-8, centos-stream-9, debian-10,
            debian-11, debian-8, debian-9, opensuse-15, rhel-6, rhel-6-byol,
            rhel-7, rhel-7-byol, rhel-8, rhel-8-byol, rhel-9, rhel-9-byol,
            rocky-8, rocky-9, sles-12, sles-12-byol, sles-15, sles-15-byol,
            sles-sap-12, sles-sap-12-byol, sles-sap-15, sles-sap-15-byol,
            ubuntu-1404, ubuntu-1604, ubuntu-1804, ubuntu-2004, ubuntu-2204,
            windows-10-x64-byol, windows-10-x86-byol, windows-11-x64-byol,
            windows-2008r2, windows-2008r2-byol, windows-2012,
            windows-2012-byol, windows-2012r2, windows-2012r2-byol,
            windows-2016, windows-2016-byol, windows-2019, windows-2019-byol,
            windows-2022, windows-2022-byol, windows-7-x64-byol,
            windows-7-x86-byol, windows-8-x64-byol, windows-8-x86-byol.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute images import

        $ gcloud beta compute images import
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute images import myimage-name \
    --cmd-deprecated \
    --os=centos-7 \
    --source-file=mysourcefile \
    --project=PROJECT_ID

gcloud compute images import myimage-name \
    --cmd-deprecated \
    --data-disk \
    --source-file=mysourcefile \
    --project=PROJECT_ID
```

### gcloud beta compute images import

```text
NAME
    gcloud beta compute images import - import an image into Compute Engine

SYNOPSIS
    gcloud beta compute images import IMAGE_NAME --cmd-deprecated
        (--source-file=SOURCE_FILE | --source-image=SOURCE_IMAGE
          | --aws-access-key-id=AWS_ACCESS_KEY_ID --aws-region=AWS_REGION
          --aws-secret-access-key=AWS_SECRET_ACCESS_KEY
          --aws-session-token=AWS_SESSION_TOKEN
          (--aws-source-ami-file-path=AWS_SOURCE_AMI_FILE_PATH
          | --aws-ami-export-location=AWS_AMI_EXPORT_LOCATION
          --aws-ami-id=AWS_AMI_ID)) [--no-address] [--async]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--description=DESCRIPTION] [--family=FAMILY] [--no-guest-environment]
        [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--log-location=LOG_LOCATION] [--network=NETWORK]
        [--storage-location=STORAGE_LOCATION] [--subnet=SUBNET]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE]
        [--data-disk | --byol --os=OS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images import

```text
NAME
    gcloud alpha compute images import - import an image into Compute Engine

SYNOPSIS
    gcloud alpha compute images import IMAGE_NAME --cmd-deprecated
        (--source-file=SOURCE_FILE | --source-image=SOURCE_IMAGE
          | --aws-access-key-id=AWS_ACCESS_KEY_ID --aws-region=AWS_REGION
          --aws-secret-access-key=AWS_SECRET_ACCESS_KEY
          --aws-session-token=AWS_SESSION_TOKEN
          (--aws-source-ami-file-path=AWS_SOURCE_AMI_FILE_PATH
          | --aws-ami-export-location=AWS_AMI_EXPORT_LOCATION
          --aws-ami-id=AWS_AMI_ID)) [--no-address] [--async]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--description=DESCRIPTION] [--family=FAMILY] [--no-guest-environment]
        [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--log-location=LOG_LOCATION] [--network=NETWORK]
        [--storage-location=STORAGE_LOCATION] [--subnet=SUBNET]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE]
        [--data-disk | --byol --os=OS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute images import` | `IMAGE_NAME` | POSITIONAL ARGUMENTS | Name of the disk image to create. |
| `gcloud compute images import` | `--cmd-deprecated` | REQUIRED FLAGS | The command you're using is deprecated and will be removed by December 31, 2025. |
| `gcloud compute images import` | `--source-file=SOURCE_FILE` | REQUIRED FLAGS | A local file, or the Cloud Storage URI of the virtual disk file to import. |
| `gcloud compute images import` | `--source-image=SOURCE_IMAGE` | REQUIRED FLAGS | An existing Compute Engine image from which to import. |
| `gcloud compute images import` | `--aws-access-key-id=AWS_ACCESS_KEY_ID` | REQUIRED FLAGS | Access key ID for a temporary AWS credential. |
| `gcloud compute images import` | `--aws-region=AWS_REGION` | REQUIRED FLAGS | AWS region of the image that you want to import. |
| `gcloud compute images import` | `--aws-secret-access-key=AWS_SECRET_ACCESS_KEY` | REQUIRED FLAGS | Secret access key for a temporary AWS credential. |
| `gcloud compute images import` | `--aws-session-token=AWS_SESSION_TOKEN` | REQUIRED FLAGS | Session token for a temporary AWS credential. |
| `gcloud compute images import` | `--aws-source-ami-file-path=AWS_SOURCE_AMI_FILE_PATH` | REQUIRED FLAGS | S3 resource path of the exported image file that you want to import. |
| `gcloud compute images import` | `--aws-ami-export-location=AWS_AMI_EXPORT_LOCATION` | REQUIRED FLAGS | An AWS S3 bucket location where the converted image file can be temporarily exported to before the import to Cloud Storage. |
| `gcloud compute images import` | `--aws-ami-id=AWS_AMI_ID` | REQUIRED FLAGS | AWS AMI ID of the image to import. |
| `gcloud compute images import` | `--no-address` | OPTIONAL FLAGS | Temporary VMs are created in your project during image import. |
| `gcloud compute images import` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute images import` | `--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Image import and export tools use Cloud Build to import and export images to and from your project. |
| `gcloud compute images import` | `--compute-service-account=COMPUTE_SERVICE_ACCOUNT` | OPTIONAL FLAGS | A temporary virtual machine instance is created in your project during image import. |
| `gcloud compute images import` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description to set for the imported image. |
| `gcloud compute images import` | `--family=FAMILY` | OPTIONAL FLAGS | Name of the image family to assign to the imported image. |
| `gcloud compute images import` | `--guest-environment` | OPTIONAL FLAGS | Installs the guest environment on the image. |
| `gcloud compute images import` | `--guest-os-features=[GUEST_OS_FEATURE,...]` | OPTIONAL FLAGS | Enables one or more features for VM instances that use the image for their boot disks. |
| `gcloud compute images import` | `--log-location=LOG_LOCATION` | OPTIONAL FLAGS | Directory in Cloud Storage to hold build logs. |
| `gcloud compute images import` | `--network=NETWORK` | OPTIONAL FLAGS | Name of the network in your project to use for the image import. |
| `gcloud compute images import` | `--storage-location=STORAGE_LOCATION` | OPTIONAL FLAGS | Specifies a Cloud Storage location, either regional or multi-regional, where image content is to be stored. |
| `gcloud compute images import` | `--subnet=SUBNET` | OPTIONAL FLAGS | Name of the subnetwork in your project to use for the image import. |
| `gcloud compute images import` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Maximum time an import can last before it fails as "TIMEOUT". Default: "2h". |
| `gcloud compute images import` | `--zone=ZONE` | OPTIONAL FLAGS | Zone to use when importing the image. |
| `gcloud compute images import` | `--data-disk` | OPTIONAL FLAGS | Specifies that the disk has no bootable OS installed on it. |
| `gcloud compute images import` | `--byol` | OPTIONAL FLAGS | Specifies that you want to import an image with an existing license. |
| `gcloud compute images import` | `--os=OS` | OPTIONAL FLAGS | Specifies the OS of the disk image being imported. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute images import`: "This command is being deprecated. Instead, use the gcloud migration vms image-imports command. For more information, see https://cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the help text above differs only where marked Adapted): the `--cloudbuild-service-account` description says "You must specify the --logs-location flag when you set a user-managed service account", but this command has no `--logs-location` flag; the flag in the SYNOPSIS and FLAGS is `--log-location`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples omit `--cmd-deprecated`, which the SYNOPSIS requires (checked with gcloud 593.0.0: "argument --cmd-deprecated: Must be specified."); the runnable form adds it.
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 596.0.1 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta compute images import`: "This command is being deprecated. Instead, use the gcloud migration vms image-imports command. For more information, see https://cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import."; `gcloud alpha compute images import`: "This command is being deprecated. Instead, use the gcloud migration vms image-imports command. For more information, see https://cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
