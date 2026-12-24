---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/create
---

# gcloud compute images create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SOURCE_DISK_PROJECT`, `SOURCE_IMAGE`, `SOURCE_IMAGE_FAMILY`, `SOURCE_IMAGE_PROJECT`, `SOURCE_SNAPSHOT`), also in its description; the example in the `--licenses` description names the project and the existing resources with placeholders (`PROJECT_ID`, `SOURCE_DISK`, `CUSTOM_LICENSE`), adds `--project=PROJECT_ID`, and its wrapped resource path is joined on one line; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute images create - create Compute Engine images

SYNOPSIS
    gcloud compute images create IMAGE_NAME
        (--source-disk=SOURCE_DISK | --source-image=SOURCE_IMAGE
          | --source-image-family=SOURCE_IMAGE_FAMILY
          | --source-snapshot=SOURCE_SNAPSHOT | --source-uri=SOURCE_URI)
        [--architecture=ARCHITECTURE] [--csek-key-file=FILE]
        [--description=DESCRIPTION] [--family=FAMILY]
        [--forbidden-database-file=[DBX_VALUE,...]] [--force]
        [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--key-exchange-key-file=[KEK_VALUE,...]] [--labels=[KEY=VALUE,...]]
        [--licenses=[LICENSES,...]] [--platform-key-file=PLATFORM_KEY_FILE]
        [--no-require-csek-key-create]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--signature-database-file=[DB_VALUE,...]]
        [--source-disk-project=SOURCE_DISK_PROJECT]
        [--source-disk-zone=SOURCE_DISK_ZONE]
        [--source-image-project=SOURCE_IMAGE_PROJECT]
        [--storage-location=LOCATION]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute images create is used to create custom disk images. The
    resulting image can be provided during instance or disk creation so that
    the instance attached to the resulting disks has access to a known set of
    software or files from the image.

    Images can be created from gzipped compressed tarball containing raw disk
    data, existing disks in any zone, existing images, and existing snapshots
    inside the same project.

    Images are global resources, so they can be used across zones and projects.

    To learn more about creating image tarballs, visit
    https://cloud.google.com/compute/docs/creating-custom-image.

EXAMPLES
    To create an image 'my-image' from a disk 'my-disk' in zone 'us-east1-a',
    run:

        $ gcloud compute images create my-image --source-disk=my-disk \
          --source-disk-zone=us-east1-a \
          --project=PROJECT_ID

    To create an image 'my-image' from a disk 'my-disk' in zone 'us-east1-a'
    with source disk project 'SOURCE_DISK_PROJECT' run:

        $ gcloud compute images create my-image --source-disk=my-disk \
          --source-disk-zone=us-east1-a \
          --source-disk-project=SOURCE_DISK_PROJECT \
          --project=PROJECT_ID

    To create an image 'my-image' from another image 'SOURCE_IMAGE' with source
    image project 'SOURCE_IMAGE_PROJECT', run:

        $ gcloud compute images create my-image \
          --source-image=SOURCE_IMAGE \
          --source-image-project=SOURCE_IMAGE_PROJECT \
          --project=PROJECT_ID

    To create an image 'my-image' from the latest non-deprecated image in the
    family 'SOURCE_IMAGE_FAMILY' with source image project
    'SOURCE_IMAGE_PROJECT', run:

        $ gcloud compute images create my-image \
          --source-image-family=SOURCE_IMAGE_FAMILY \
          --source-image-project=SOURCE_IMAGE_PROJECT \
          --project=PROJECT_ID

    To create an image 'my-image' from a snapshot 'SOURCE_SNAPSHOT', run:

        $ gcloud compute images create my-image \
          --source-snapshot=SOURCE_SNAPSHOT \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE_NAME
        Name of the disk image to create.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --source-disk=SOURCE_DISK
          A source disk to create the image from. The value for this option can
          be the name of a disk with the zone specified via --source-disk-zone
          flag.

       --source-image=SOURCE_IMAGE
          The name of an image to clone. May be used with
          --source-image-project to clone an image in a different project.

       --source-image-family=SOURCE_IMAGE_FAMILY
          The family of the source image. This will cause the latest non-
          deprecated image in the family to be used as the source image. May be
          used with --source-image-project to refer to an image family in a
          different project.

       --source-snapshot=SOURCE_SNAPSHOT
          A source snapshot to create the image from. The value for this option
          can be the name of a snapshot within the same project as the
          destination image.

       --source-uri=SOURCE_URI
          The full Cloud Storage URI or Artifact Registry path where the raw
          disk image archive is stored. This file must be a gzip-compressed
          tarball whose name ends in .tar.gz or a valid Artifact Registry
          generic repository path. For more information about Cloud Storage
          URIs, see
          https://cloud.google.com/storage/docs/request-endpoints#json-api. If
          an Artifact Registry path is provided, it must be a valid Artifact
          Registry generic repository path in the format:
          projects/<project>/locations/<locations>/repositories/<repo>/packages/<package>/versions/<version_id>
          or
          projects/<project>/locations/<locations>/repositories/<repo>/packages/<package>/versions/<version_id>@dirsum_sha256:<hex_value>

OPTIONAL FLAGS
     --architecture=ARCHITECTURE
        Specifies the architecture or processor type that this image can
        support. For available processor types on Compute Engine, see
        https://cloud.google.com/compute/docs/cpu-platforms. ARCHITECTURE must
        be one of: ARM64, X86_64.

     --csek-key-file=FILE
        (DEPRECATED) Path to a Customer-Supplied Encryption Key (CSEK) key file
        that maps Compute Engine images to user managed keys to be used when
        creating, mounting, or taking snapshots of disks.

            If you pass `-` as value of the flag, the CSEK is read from stdin.
            See https://cloud.google.com/compute/docs/disks/customer-supplied-encryption for more details.

        The --csek-key-file flag is deprecated.

     --description=DESCRIPTION
        An optional, textual description for the image being created.

     --family=FAMILY
        The family of the image. When creating an instance or disk, specifying
        a family will cause the latest non-deprecated image in the family to be
        used.

     --forbidden-database-file=[DBX_VALUE,...]
        Comma-separated list of file paths that point to revoked X.509
        certificates in DER format or raw binary files. When you create a
        Shielded VM instance from this image, these certificates or files are
        added to the forbidden signature database (dbx).

     --force
        By default, image creation fails when it is created from a disk that is
        attached to a running instance. When this flag is used, image creation
        from disk will proceed even if the disk is in use.

     --guest-os-features=[GUEST_OS_FEATURE,...]
        Enables one or more features for VM instances that use the image for
        their boot disks. See the descriptions of supported features at:
        https://cloud.google.com/compute/docs/images/create-delete-deprecate-private-images#guest-os-features.
        GUEST_OS_FEATURE must be one of: BARE_METAL_LINUX_COMPATIBLE,
        BMSAI_CAPABLE, CCA_CAPABLE, GVNIC, IDPF, MULTI_IP_SUBNET, SEV_CAPABLE,
        SEV_LIVE_MIGRATABLE, SEV_LIVE_MIGRATABLE_V2, SEV_SNP_CAPABLE,
        SNP_SVSM_CAPABLE, SUSPEND_SAFE_FPR, TDX_CAPABLE, UEFI_COMPATIBLE,
        VIRTIO_SCSI_MULTIQUEUE, WINDOWS.

     --key-exchange-key-file=[KEK_VALUE,...]
        Comma-separated list of file paths that point to X.509 certificates in
        DER format or raw binary files. When you create a Shielded VM instance
        from this image, these certificates or files are used as key exchange
        keys (KEK).

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --licenses=[LICENSES,...]
        License resource URIs to associate with the created image. Formatted as
        a comma-separated list, these URIs specify the billing and software
        usage conditions applied to any virtual machine instances launched from
        this image. Valid inputs include fully qualified compute API URIs or
        partial resource paths, allowing the attachment of one or multiple
        custom software licenses.

        Example:

            $ gcloud compute images create my-enterprise-image \
                --source-disk=SOURCE_DISK --source-disk-zone=us-central1-a \
                --licenses=projects/windows-cloud/global/licenses/windows-server-2022-dc,projects/PROJECT_ID/global/licenses/CUSTOM_LICENSE \
                --project=PROJECT_ID

     --platform-key-file=PLATFORM_KEY_FILE
        File path that points to an X.509 certificate in DER format or raw
        binary file. When you create a Shielded VM instance from this image,
        this certificate or raw binary file is used as the platform key (PK).

     --require-csek-key-create
        (DEPRECATED) Refuse to create images not protected by a user managed
        key in the key file when --csek-key-file is given. This behavior is
        enabled by default to prevent incorrect gcloud invocations from
        accidentally creating images with no user managed key. Disabling the
        check allows creation of some images without a matching
        Customer-Supplied Encryption Key in the supplied --csek-key-file. See
        https://cloud.google.com/compute/docs/disks/customer-supplied-encryption
        for more details.

        The --require-csek-key-create flag is deprecated. Enabled by default,
        use --no-require-csek-key-create to disable.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the image.

     --signature-database-file=[DB_VALUE,...]
        Comma-separated list of file paths that point to valid X.509
        certificates in DER format or raw binary files. When you create a
        Shielded VM instance from this image, these certificates or files are
        added to the signature database (db).

     --source-disk-project=SOURCE_DISK_PROJECT
        Project name of the source disk. Must also specify --source-disk when
        using this flag.

     --source-disk-zone=SOURCE_DISK_ZONE
        Zone of the source disk to operate on. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

     --source-image-project=SOURCE_IMAGE_PROJECT
        The project name of the source image. Must also specify either
        --source-image or --source-image-family when using this flag.

     --storage-location=LOCATION
        Specifies a Cloud Storage location, either regional or multi-regional,
        where image content is to be stored. If not specified, the multi-region
        location closest to the source is chosen automatically.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the image. The 'Compute Engine Service Agent' service
     account must hold permission 'Cloud KMS CryptoKey Encrypter/Decrypter'.
     The arguments in this group can be used to specify the attributes of this
     resource.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute images create

        $ gcloud beta compute images create
```

### gcloud beta compute images create

```text
NAME
    gcloud beta compute images create - create Compute Engine images

SYNOPSIS
    gcloud beta compute images create IMAGE_NAME
        (--source-disk=SOURCE_DISK | --source-image=SOURCE_IMAGE
          | --source-image-family=SOURCE_IMAGE_FAMILY
          | --source-snapshot=SOURCE_SNAPSHOT | --source-uri=SOURCE_URI)
        [--architecture=ARCHITECTURE] [--csek-key-file=FILE]
        [--description=DESCRIPTION] [--family=FAMILY]
        [--forbidden-database-file=[DBX_VALUE,...]] [--force] [--force-create]
        [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--key-exchange-key-file=[KEK_VALUE,...]]
        [--kms-key-service-account=KMS_KEY_SERVICE_ACCOUNT]
        [--labels=[KEY=VALUE,...]] [--licenses=[LICENSES,...]]
        [--platform-key-file=PLATFORM_KEY_FILE] [--no-require-csek-key-create]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--signature-database-file=[DB_VALUE,...]]
        [--source-disk-project=SOURCE_DISK_PROJECT]
        [--source-disk-zone=SOURCE_DISK_ZONE]
        [--source-image-project=SOURCE_IMAGE_PROJECT]
        [--storage-location=LOCATION] [--user-licenses=[LICENSE,...]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images create

```text
NAME
    gcloud alpha compute images create - create Compute Engine images

SYNOPSIS
    gcloud alpha compute images create IMAGE_NAME
        (--source-disk=SOURCE_DISK | --source-image=SOURCE_IMAGE
          | --source-image-family=SOURCE_IMAGE_FAMILY
          | --source-snapshot=SOURCE_SNAPSHOT | --source-uri=SOURCE_URI)
        [--architecture=ARCHITECTURE] [--csek-key-file=FILE]
        [--description=DESCRIPTION] [--family=FAMILY]
        [--forbidden-database-file=[DBX_VALUE,...]] [--force] [--force-create]
        [--guest-os-features=[GUEST_OS_FEATURE,...]]
        [--key-exchange-key-file=[KEK_VALUE,...]]
        [--kms-key-service-account=KMS_KEY_SERVICE_ACCOUNT]
        [--labels=[KEY=VALUE,...]] [--licenses=[LICENSES,...]]
        [--platform-key-file=PLATFORM_KEY_FILE] [--no-require-csek-key-create]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--rollout-override=[default_rollout_time=DEFAULT_ROLLOUT_TIME],
          [location_rollout_policies=LOCATION_ROLLOUT_POLICIES]]
        [--signature-database-file=[DB_VALUE,...]]
        [--source-disk-project=SOURCE_DISK_PROJECT]
        [--source-disk-zone=SOURCE_DISK_ZONE]
        [--source-image-project=SOURCE_IMAGE_PROJECT]
        [--storage-location=LOCATION] [--user-licenses=[LICENSE,...]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute images create` | `IMAGE_NAME` | POSITIONAL ARGUMENTS | Name of the disk image to create. |
| `gcloud compute images create` | `--source-disk=SOURCE_DISK` | REQUIRED FLAGS | A source disk to create the image from. |
| `gcloud compute images create` | `--source-image=SOURCE_IMAGE` | REQUIRED FLAGS | The name of an image to clone. |
| `gcloud compute images create` | `--source-image-family=SOURCE_IMAGE_FAMILY` | REQUIRED FLAGS | The family of the source image. |
| `gcloud compute images create` | `--source-snapshot=SOURCE_SNAPSHOT` | REQUIRED FLAGS | A source snapshot to create the image from. |
| `gcloud compute images create` | `--source-uri=SOURCE_URI` | REQUIRED FLAGS | The full Cloud Storage URI or Artifact Registry path where the raw disk image archive is stored. |
| `gcloud compute images create` | `--architecture=ARCHITECTURE` | OPTIONAL FLAGS | Specifies the architecture or processor type that this image can support. |
| `gcloud compute images create` | `--csek-key-file=FILE` | OPTIONAL FLAGS | (DEPRECATED) Path to a Customer-Supplied Encryption Key (CSEK) key file that maps Compute Engine images to user managed keys to be used when creating, mounting, or taking snapshots of disks. |
| `gcloud compute images create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the image being created. |
| `gcloud compute images create` | `--family=FAMILY` | OPTIONAL FLAGS | The family of the image. |
| `gcloud compute images create` | `--forbidden-database-file=[DBX_VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of file paths that point to revoked X.509 certificates in DER format or raw binary files. |
| `gcloud compute images create` | `--force` | OPTIONAL FLAGS | By default, image creation fails when it is created from a disk that is attached to a running instance. |
| `gcloud compute images create` | `--guest-os-features=[GUEST_OS_FEATURE,...]` | OPTIONAL FLAGS | Enables one or more features for VM instances that use the image for their boot disks. |
| `gcloud compute images create` | `--key-exchange-key-file=[KEK_VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of file paths that point to X.509 certificates in DER format or raw binary files. |
| `gcloud compute images create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud compute images create` | `--licenses=[LICENSES,...]` | OPTIONAL FLAGS | License resource URIs to associate with the created image. |
| `gcloud compute images create` | `--platform-key-file=PLATFORM_KEY_FILE` | OPTIONAL FLAGS | File path that points to an X.509 certificate in DER format or raw binary file. |
| `gcloud compute images create` | `--require-csek-key-create` | OPTIONAL FLAGS | (DEPRECATED) Refuse to create images not protected by a user managed key in the key file when --csek-key-file is given. |
| `gcloud compute images create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the image. |
| `gcloud compute images create` | `--signature-database-file=[DB_VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of file paths that point to valid X.509 certificates in DER format or raw binary files. |
| `gcloud compute images create` | `--source-disk-project=SOURCE_DISK_PROJECT` | OPTIONAL FLAGS | Project name of the source disk. |
| `gcloud compute images create` | `--source-disk-zone=SOURCE_DISK_ZONE` | OPTIONAL FLAGS | Zone of the source disk to operate on. |
| `gcloud compute images create` | `--source-image-project=SOURCE_IMAGE_PROJECT` | OPTIONAL FLAGS | The project name of the source image. |
| `gcloud compute images create` | `--storage-location=LOCATION` | OPTIONAL FLAGS | Specifies a Cloud Storage location, either regional or multi-regional, where image content is to be stored. |
| `gcloud compute images create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud compute images create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud compute images create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud compute images create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`source-disk-project`, `source-image`, `source-image-family`, `source-image-project`, `source-snapshot`) are written as placeholders (`SOURCE_DISK_PROJECT`, `SOURCE_IMAGE`, `SOURCE_IMAGE_FAMILY`, `SOURCE_IMAGE_PROJECT`, `SOURCE_SNAPSHOT`), also in their descriptions.
- Corrected from the official docs: the example command in the `--licenses` flag description names a fixed project (`my-project`) and fixed resources in full resource names; this page writes the placeholders `PROJECT_ID` and `CUSTOM_LICENSE` there (Adapted). Replace them with your values.
- Corrected from the official docs: value examples in the flag descriptions wrap a resource path with a trailing backslash and indentation, which would split the argument; this page joins those lines (Adapted).
- Corrected from the official docs: resource paths in the flag descriptions name the project `my-project`; this page writes `PROJECT_ID` there (Adapted). Replace it with your project ID.
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- The `--licenses` value example names the public image project `windows-cloud`, which provides the Windows Server license; it is kept as it is (do not replace it with your project ID).
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute images create --csek-key-file`: "The --csek-key-file flag is deprecated."; `gcloud compute images create --require-csek-key-create`: "The --require-csek-key-create flag is deprecated. Enabled by default, use --no-require-csek-key-create to disable.".
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
