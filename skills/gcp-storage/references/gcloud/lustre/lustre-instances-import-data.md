---
source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/import-data
---

# gcloud lustre instances import-data

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud lustre instances import-data

Adapted (not in the official docs): in this help text, the `import-data` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud lustre instances import-data - imports data from Cloud Storage to a
        Managed Lustre instance

SYNOPSIS
    gcloud lustre instances import-data (INSTANCE : --location=LOCATION)
        --gcs-path-uri=GCS_PATH_URI [--async] [--lustre-path=LUSTRE_PATH]
        [--request-id=REQUEST_ID] [--service-account=SERVICE_ACCOUNT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Imports data from Cloud Storage to a Managed Lustre instance.

EXAMPLES
    To import data from Cloud Storage bucket gs://my-bucket/ to instance
    INSTANCE_ID in location us-central1-a, run:

        $ gcloud lustre instances import-data INSTANCE_ID \
            --location=us-central1-a --gcs-path-uri=gs://my-bucket/ \
            --lustre-path='/path/to/lustre/dir' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The name of the Managed Lustre instance in the format
     projects/{project}/locations/{location}/instances/{instance}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --gcs-path-uri=GCS_PATH_URI
        The URI to a Cloud Storage bucket, or a path within a bucket, using the
        format gs://<bucket_name>/<optional_path_inside_bucket>/. If a path
        inside the bucket is specified, it must end with a forward slash (/).

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --lustre-path=LUSTRE_PATH
        The root directory path to the Managed Lustre file system. Must start
        with /. Default is /. If you're importing data into Managed Lustre, any
        path other than the default must already exist on the file system.

     --request-id=REQUEST_ID
        UUID to identify requests.

     ServiceAccount resource - User-specified service account used to perform
     the transfer. If unspecified, the default Managed Lustre service agent
     will be used.

     Use one of the following formats:

      * {EMAIL_ADDRESS_OR_UNIQUE_ID}
      * projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS_OR_UNIQUE_ID}
      * projects/-/serviceAccounts/{EMAIL_ADDRESS_OR_UNIQUE_ID} This
        represents a Cloud resource. (NOTE) Some attributes are not given
        arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --service-account on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --service-account=SERVICE_ACCOUNT
        ID of the serviceAccount or fully qualified identifier for the
        serviceAccount.

        To set the service-account attribute:
        * provide the argument --service-account on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the lustre/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/managed-lustre/docs

NOTES
    This variant is also available:

        $ gcloud alpha lustre instances import-data
```

### gcloud alpha lustre instances import-data

```text
NAME
    gcloud alpha lustre instances import-data - imports data from Cloud Storage
        to a Managed Lustre instance

SYNOPSIS
    gcloud alpha lustre instances import-data (INSTANCE : --location=LOCATION)
        --gcs-path-uri=GCS_PATH_URI [--async] [--lustre-path=LUSTRE_PATH]
        [--request-id=REQUEST_ID] [--service-account=SERVICE_ACCOUNT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud lustre instances import-data` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud lustre instances import-data` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud lustre instances import-data` | `--gcs-path-uri=GCS_PATH_URI` | REQUIRED FLAGS | The URI to a Cloud Storage bucket, or a path within a bucket, using the format gs://\<bucket\_name\>/\<optional\_path\_inside\_bucket\>/. |
| `gcloud lustre instances import-data` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud lustre instances import-data` | `--lustre-path=LUSTRE_PATH` | OPTIONAL FLAGS | The root directory path to the Managed Lustre file system. |
| `gcloud lustre instances import-data` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | UUID to identify requests. |
| `gcloud lustre instances import-data` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | ID of the serviceAccount or fully qualified identifier for the serviceAccount. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import-data` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/import-data (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
