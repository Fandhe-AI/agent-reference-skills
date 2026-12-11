---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/export
---

# gcloud compute images export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute images export - export a Compute Engine image

SYNOPSIS
    gcloud compute images export --destination-uri=DESTINATION_URI
        (--image=IMAGE | --image-family=IMAGE_FAMILY) [--async]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--export-format=EXPORT_FORMAT] [--image-project=IMAGE_PROJECT]
        [--log-location=LOG_LOCATION] [--network=NETWORK] [--subnet=SUBNET]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute images export exports virtual disk images from Compute
    Engine.

    By default, images are exported in the Compute Engine format, which is a
    disk.raw file that is tarred and gzipped.

    The --export-format flag exports the image to a format supported by QEMU
    using qemu-img. Valid formats include vmdk, vhdx, vpc, vdi, and qcow2.

    Before exporting an image, set up access to Cloud Storage and grant
    required roles to the user accounts and service accounts. For more
    information, see
    https://cloud.google.com/compute/docs/import/requirements-export-import-images.

EXAMPLES
    To export a VMDK file my-image from a project PROJECT_ID to a Cloud Storage
    bucket my-bucket, run:

        $ gcloud compute images export --image=my-image \
            --destination-uri=gs://my-bucket/my-image.vmdk \
            --export-format=vmdk --project=PROJECT_ID

REQUIRED FLAGS
     --destination-uri=DESTINATION_URI
        The Cloud Storage URI destination for the exported virtual disk file.

     Exactly one of these must be specified:

       --image=IMAGE
          The name of the disk image to export.

       --image-family=IMAGE_FAMILY
          The family of the disk image to be exported. When a family is used
          instead of an image, the latest non-deprecated image associated with
          that family is used.

OPTIONAL FLAGS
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
        image export. Image export tooling on this temporary instance must be
        authenticated.

        A Compute Engine service account is an identity attached to an
        instance. Its access tokens can be accessed through the instance
        metadata server and can be used to authenticate image export tooling on
        the instance.

        To set this option, specify the email address corresponding to the
        required Compute Engine service account. If not provided, the image
        export on the temporary instance uses the project's default Compute
        Engine service account.

        At a minimum, you need to grant the following roles to the specified
        Cloud Build service account:

        * roles/compute.storageAdmin
        * roles/storage.objectAdmin

     --export-format=EXPORT_FORMAT
        Specify the format to export to, such as vmdk, vhdx, vpc, or qcow2.

     --image-project=IMAGE_PROJECT
        The Google Cloud project against which all image and image family
        references will be resolved. It is best practice to define
        image-project. A full list of available projects can be generated by
        running gcloud projects list.
        * If specifying one of our public images, image-project must be
          provided.
        * If there are several of the same image-family value in multiple
          projects, image-project must be specified to clarify the image to be
          used.
        * If not specified and either image or image-family is provided, the
          current default project is used.

     --log-location=LOG_LOCATION
        Directory in Cloud Storage to hold build logs. If not set,
        gs://<project num>.cloudbuild-logs.googleusercontent.com/ is created
        and used.

     --network=NETWORK
        The name of the network in your project to use for the image export.
        When you export an image, the export tool creates and uses temporary
        VMs in your project for the export process. Use this flag to specify
        the network to use for these temporary VMs.

     --subnet=SUBNET
        Name of the subnetwork in your project to use for the image export.
        When you export an image, the export tool creates and uses temporary
        VMs in your project for the export process. Use this flag to specify
        the subnetwork to use for these temporary VMs.
        * If the network resource is in legacy mode, do not provide this
          property.
        * If the network is in auto subnet mode, specifying the subnetwork is
          optional.
        * If the network is in custom subnet mode, then this field must be
          specified.

     --timeout=TIMEOUT; default="2h"
        Maximum time an export can last before it fails as "TIMEOUT". For
        example, if you specify 2h, the process fails after 2 hours. See $
        gcloud topic datetimes for information about duration formats.

        This timeout option has a maximum value of 24 hours.

        If you are exporting a large image that takes longer than 24 hours to
        export, either use the RAW disk format to reduce the time needed for
        converting the image, or split the data into several smaller images.

     --zone=ZONE
        The zone to use when exporting the image. When you export an image, the
        export tool creates and uses temporary VMs in your project for the
        export process. Use this flag to specify the zone to use for these
        temporary VMs. Overrides the default compute/zone property value for
        this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute images export

        $ gcloud beta compute images export
```

### gcloud beta compute images export

```text
NAME
    gcloud beta compute images export - export a Compute Engine image

SYNOPSIS
    gcloud beta compute images export --destination-uri=DESTINATION_URI
        (--image=IMAGE | --image-family=IMAGE_FAMILY) [--async]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--export-format=EXPORT_FORMAT] [--image-project=IMAGE_PROJECT]
        [--log-location=LOG_LOCATION] [--network=NETWORK] [--subnet=SUBNET]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images export

```text
NAME
    gcloud alpha compute images export - export a Compute Engine image

SYNOPSIS
    gcloud alpha compute images export --destination-uri=DESTINATION_URI
        (--image=IMAGE | --image-family=IMAGE_FAMILY) [--async]
        [--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT]
        [--compute-service-account=COMPUTE_SERVICE_ACCOUNT]
        [--export-format=EXPORT_FORMAT] [--image-project=IMAGE_PROJECT]
        [--log-location=LOG_LOCATION] [--network=NETWORK] [--subnet=SUBNET]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute images export` | `--destination-uri=DESTINATION_URI` | REQUIRED FLAGS | The Cloud Storage URI destination for the exported virtual disk file. |
| `gcloud compute images export` | `--image=IMAGE` | REQUIRED FLAGS | The name of the disk image to export. |
| `gcloud compute images export` | `--image-family=IMAGE_FAMILY` | REQUIRED FLAGS | The family of the disk image to be exported. |
| `gcloud compute images export` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute images export` | `--cloudbuild-service-account=CLOUDBUILD_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Image import and export tools use Cloud Build to import and export images to and from your project. |
| `gcloud compute images export` | `--compute-service-account=COMPUTE_SERVICE_ACCOUNT` | OPTIONAL FLAGS | A temporary virtual machine instance is created in your project during image export. |
| `gcloud compute images export` | `--export-format=EXPORT_FORMAT` | OPTIONAL FLAGS | Specify the format to export to, such as vmdk, vhdx, vpc, or qcow2. |
| `gcloud compute images export` | `--image-project=IMAGE_PROJECT` | OPTIONAL FLAGS | The Google Cloud project against which all image and image family references will be resolved. |
| `gcloud compute images export` | `--log-location=LOG_LOCATION` | OPTIONAL FLAGS | Directory in Cloud Storage to hold build logs. |
| `gcloud compute images export` | `--network=NETWORK` | OPTIONAL FLAGS | The name of the network in your project to use for the image export. |
| `gcloud compute images export` | `--subnet=SUBNET` | OPTIONAL FLAGS | Name of the subnetwork in your project to use for the image export. |
| `gcloud compute images export` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Maximum time an export can last before it fails as "TIMEOUT". Default: "2h". |
| `gcloud compute images export` | `--zone=ZONE` | OPTIONAL FLAGS | The zone to use when exporting the image. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above is verbatim): the `--cloudbuild-service-account` description says "You must specify the --logs-location flag when you set a user-managed service account", but this command has no `--logs-location` flag; the flag in the SYNOPSIS and FLAGS is `--log-location`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
