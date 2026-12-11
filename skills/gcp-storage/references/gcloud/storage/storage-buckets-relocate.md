---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/relocate
---

# gcloud storage buckets relocate

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage buckets relocate

Adapted (not in the official docs): in this help text, the `relocate` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets relocate - relocates bucket between different
        locations

SYNOPSIS
    gcloud storage buckets relocate
        ([URL --location=LOCATION : --placement=[REGION,...]
          --destination-kms-key-name=DESTINATION_KMS_KEY_NAME
          --dry-run] [--operation=OPERATION --finalize : --ttl=TTL])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Relocates a bucket between different locations.

EXAMPLES
    To move a bucket (gs://my-bucket) to the us-central1 location, use the
    following command:

        $ gcloud storage buckets relocate gs://my-bucket \
          --location=us-central1 \
          --project=PROJECT_ID

    To move a bucket to a custom dual-region, use the following command:

        $ gcloud storage buckets relocate gs://my-bucket --location=us \
          --placement=us-central1,us-east1 \
          --project=PROJECT_ID

    To validate the operation without actually moving the bucket, use the
    following command:

        $ gcloud storage buckets relocate gs://my-bucket \
          --location=us-central1 --dry-run \
          --project=PROJECT_ID

    To schedule a write lock for the move, with ttl for reverting the write
    lock after 7h, if the relocation has not succeeded, use the following
    command:

        $ gcloud storage buckets relocate \
          --operation=projects/_/buckets/BUCKET_ID/operations/C894F35J \
          --finalize --ttl=7h \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Exactly one of these must be specified:

       Arguments for initiating the bucket relocate operation.

       URL
          The URL of the bucket to relocate.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The final location (https://cloud.google.com/storage/docs/locations)
          where the bucket will be relocated to. If no location is provided,
          Cloud Storage will use the default location, which is us.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --placement=[REGION,...]
          A comma-separated list of regions that form the custom dual-region
          (https://cloud.google.com/storage/docs/locations#location-dr). Only
          regions within the same continent are or will ever be valid. Invalid
          location pairs (such as mixed-continent, or with unsupported regions)
          will return an error.

       --destination-kms-key-name=DESTINATION_KMS_KEY_NAME
          This is only required when relocating a bucket that uses
          Customer-Managed Encryption Keys (CMEK). The full resource name of
          the Cloud KMS key to use for encrypting objects in the destination
          bucket. This key will be set as the default bucket encryption key.
          The key must exist in the destination location. Format:
          projects/PROJECT/locations/LOCATION/keyRings/RING/cryptoKeys/KEY

       --dry-run
          Prints the operations that the relocate command would perform without
          actually performing relocation. This is helpful to identify any
          issues that need to be detected asynchronously.

       Arguments for advancing the relocation operation.

       --operation=OPERATION
          Specify the relocation operation name to advance the relocation
          operation.The relocation operation name must include the Cloud
          Storage bucket and operation ID.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --finalize
          Schedules the write lock to occur. Once activated, no further writes
          will be allowed to the associated bucket. This helps minimize
          disruption to bucket usage. For certain types of moves(between Multi
          Region and Custom Dual Regions), finalize is not required.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --ttl=TTL
          Time to live for the relocation operation. Defaults to 12h if not
          provided.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets relocate
```

### gcloud alpha storage buckets relocate

```text
NAME
    gcloud alpha storage buckets relocate - relocates bucket between different
        locations

SYNOPSIS
    gcloud alpha storage buckets relocate
        ([URL --location=LOCATION : --placement=[REGION,...]
          --destination-kms-key-name=DESTINATION_KMS_KEY_NAME
          --dry-run] [--operation=OPERATION --finalize : --ttl=TTL])
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage buckets relocate` | `URL` | POSITIONAL ARGUMENTS | The URL of the bucket to relocate. |
| `gcloud storage buckets relocate` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The final location (https://cloud.google.com/storage/docs/locations) where the bucket will be relocated to. |
| `gcloud storage buckets relocate` | `--placement=[REGION,...]` | POSITIONAL ARGUMENTS | A comma-separated list of regions that form the custom dual-region (https://cloud.google.com/storage/docs/locations#location-dr). |
| `gcloud storage buckets relocate` | `--destination-kms-key-name=DESTINATION_KMS_KEY_NAME` | POSITIONAL ARGUMENTS | This is only required when relocating a bucket that uses Customer-Managed Encryption Keys (CMEK). |
| `gcloud storage buckets relocate` | `--dry-run` | POSITIONAL ARGUMENTS | Prints the operations that the relocate command would perform without actually performing relocation. |
| `gcloud storage buckets relocate` | `--operation=OPERATION` | POSITIONAL ARGUMENTS | Specify the relocation operation name to advance the relocation operation.The relocation operation name must include the Cloud Storage bucket and operation ID. |
| `gcloud storage buckets relocate` | `--finalize` | POSITIONAL ARGUMENTS | Schedules the write lock to occur. |
| `gcloud storage buckets relocate` | `--ttl=TTL` | POSITIONAL ARGUMENTS | Time to live for the relocation operation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `relocate` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a resource you did not intend; the examples here use `--project=PROJECT_ID`, which sets the project that the command runs against (quota and billing) but does not limit which existing bucket a `gs://BUCKET` URL refers to, because bucket names are global across projects. Replace it and the bucket names in the example with your values, and confirm the bucket name and the project that owns it (for example with `gcloud storage buckets describe gs://BUCKET`) before the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BUCKET_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/relocate (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
