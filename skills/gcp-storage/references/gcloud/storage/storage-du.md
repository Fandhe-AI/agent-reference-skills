---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/du
---

# gcloud storage du

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage du

Adapted (not in the official docs): in this help text, the `du` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage du - displays the amount of space in bytes used by storage
        resources

SYNOPSIS
    gcloud storage du [URL ...] [--additional-headers=HEADER=VALUE]
        [--all-versions, -a]
        [--exclude-name-pattern=EXCLUDE_NAME_PATTERN, -e EXCLUDE_NAME_PATTERN]
        [--exclude-name-pattern-file=EXCLUDE_NAME_PATTERN_FILE,
          -X EXCLUDE_NAME_PATTERN_FILE] [--metadata-filter=METADATA_FILTER]
        [--readable-sizes, -r] [--summarize, -s] [--total, -c]
        [--zero-terminator, -0] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays the amount of space in bytes used by the objects in a bucket,
    subdirectory, or project. This command calculates the current space usage
    by making a series of object listing requests, which can take a long time
    for large buckets. If your bucket contains hundreds of thousands of
    objects, or if you want to monitor your bucket size over time, use
    Monitoring instead, as described in Get bucket size
    (https://cloud.google.com/storage/docs/getting-bucket-size)

EXAMPLES
    To list the size of each object in a bucket:

        $ gcloud storage du gs://bucketname \
            --project=PROJECT_ID

    To list the size of each object in the prefix subdirectory:

        $ gcloud storage du gs://bucketname/prefix/* \
            --project=PROJECT_ID

    To print the total number of bytes in a bucket in human-readable form:

        $ gcloud storage du -c gs://bucketname \
            --project=PROJECT_ID

    To see a summary of the total number of bytes in two given buckets:

        $ gcloud storage du -s gs://bucket1 gs://bucket2 \
            --project=PROJECT_ID

    To list the size of each object in a bucket with Object Versioning enabled,
    including noncurrent objects:

        $ gcloud storage du -a gs://bucketname \
            --project=PROJECT_ID

    To list the size of each object in a bucket, except objects that end in
    ".bak", with each object printed ending in a null byte:

        $ gcloud storage du -e "*.bak" -0 gs://bucketname \
            --project=PROJECT_ID

    To list the size of each bucket in a project and the total size of the
    project:

        $ gcloud storage du --summarize --readable-sizes --total \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [URL ...]
        The url of objects to list.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --all-versions, -a
        Includes noncurrent object versions for a bucket with Object Versioning
        enabled. Also prints the generation and metageneration number for each
        listed object.

     --exclude-name-pattern=EXCLUDE_NAME_PATTERN, -e EXCLUDE_NAME_PATTERN
        Exclude a pattern from the report. Example: -e "*.o" excludes any
        object that ends in ".o". Can be specified multiple times.

     --exclude-name-pattern-file=EXCLUDE_NAME_PATTERN_FILE, -X EXCLUDE_NAME_PATTERN_FILE
        Similar to -e, but excludes patterns from the given file. The patterns
        to exclude should be listed one per line.

     --metadata-filter=METADATA_FILTER
        Server side filtering for objects. Works only for Google Cloud Storage
        URLs. The filter only works for objects, and not directories or
        buckets, which means commands like storage ls and storage du will still
        list directories or buckets even if they do not contain any objects
        matching the filter. See
        https://cloud.google.com/storage/docs/listing-objects#filter-by-object-contexts-syntax
        for more details.

     --readable-sizes, -r
        Prints object sizes in human-readable format. For example, 1 KiB, 234
        MiB, or 2GiB.

     --summarize, -s
        Displays only the summary for each argument.

     --total, -c
        Includes a total size of all input sources.

     --zero-terminator, -0
        Ends each output line with a 0 byte rather than a newline. You can use
        this to make the output machine-readable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage du
```

### gcloud alpha storage du

```text
NAME
    gcloud alpha storage du - displays the amount of space in bytes used by
        storage resources

SYNOPSIS
    gcloud alpha storage du [URL ...] [--additional-headers=HEADER=VALUE]
        [--all-versions, -a]
        [--exclude-name-pattern=EXCLUDE_NAME_PATTERN, -e EXCLUDE_NAME_PATTERN]
        [--exclude-name-pattern-file=EXCLUDE_NAME_PATTERN_FILE,
          -X EXCLUDE_NAME_PATTERN_FILE] [--metadata-filter=METADATA_FILTER]
        [--readable-sizes, -r] [--summarize, -s] [--total, -c]
        [--zero-terminator, -0] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage du` | `[URL ...]` | POSITIONAL ARGUMENTS | The url of objects to list. |
| `gcloud storage du` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage du` | `--all-versions, -a` | FLAGS | Includes noncurrent object versions for a bucket with Object Versioning enabled. |
| `gcloud storage du` | `--exclude-name-pattern=EXCLUDE_NAME_PATTERN, -e EXCLUDE_NAME_PATTERN` | FLAGS | Exclude a pattern from the report. |
| `gcloud storage du` | `--exclude-name-pattern-file=EXCLUDE_NAME_PATTERN_FILE, -X EXCLUDE_NAME_PATTERN_FILE` | FLAGS | Similar to -e, but excludes patterns from the given file. |
| `gcloud storage du` | `--metadata-filter=METADATA_FILTER` | FLAGS | Server side filtering for objects. |
| `gcloud storage du` | `--readable-sizes, -r` | FLAGS | Prints object sizes in human-readable format. |
| `gcloud storage du` | `--summarize, -s` | FLAGS | Displays only the summary for each argument. |
| `gcloud storage du` | `--total, -c` | FLAGS | Includes a total size of all input sources. |
| `gcloud storage du` | `--zero-terminator, -0` | FLAGS | Ends each output line with a 0 byte rather than a newline. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `du` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. `--project` does not limit which bucket a `gs://` URL refers to (bucket names are global, so the same name in another project is not excluded): check the bucket URL and the project that owns the bucket before you run a command that copies, deletes or changes objects or folders, and use your own bucket name for the `BUCKET_NAME` placeholder.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/du (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
