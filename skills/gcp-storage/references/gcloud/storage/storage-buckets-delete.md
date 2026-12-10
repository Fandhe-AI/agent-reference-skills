---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/delete
---

# gcloud storage buckets delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage buckets delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets delete - deletes Cloud Storage buckets

SYNOPSIS
    gcloud storage buckets delete URLS [URLS ...]
        [--additional-headers=HEADER=VALUE] [--continue-on-error, -c]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes one or more Cloud Storage buckets.

EXAMPLES
    Delete a Google Cloud Storage bucket named "my-bucket":

        $ gcloud storage buckets delete gs://my-bucket \
            --project=PROJECT_ID

    Delete two buckets:

        $ gcloud storage buckets delete gs://my-bucket gs://my-other-bucket \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URLS [URLS ...]
        Specifies the URLs of the buckets to delete.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --continue-on-error, -c
        If any operations are unsuccessful, the command will exit with a
        non-zero exit status after completing the remaining operations. This
        flag takes effect only in sequential execution mode (i.e. processor and
        thread count are set to 1). Parallelism is default.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets delete
```

### gcloud alpha storage buckets delete

```text
NAME
    gcloud alpha storage buckets delete - deletes Cloud Storage buckets

SYNOPSIS
    gcloud alpha storage buckets delete URLS [URLS ...]
        [--additional-headers=HEADER=VALUE] [--continue-on-error, -c]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage buckets delete` | `URLS [URLS ...]` | POSITIONAL ARGUMENTS | Specifies the URLs of the buckets to delete. |
| `gcloud storage buckets delete` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage buckets delete` | `--continue-on-error, -c` | FLAGS | If any operations are unsuccessful, the command will exit with a non-zero exit status after completing the remaining operations. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a resource you did not intend; the examples here use `--project=PROJECT_ID`, which sets the project that the command runs against (quota and billing) but does not limit which existing bucket a `gs://BUCKET` URL refers to, because bucket names are global across projects. Replace it and the bucket names in the example with your values, and confirm the bucket name and the project that owns it (for example with `gcloud storage buckets describe gs://BUCKET`) before the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
