---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/diagnose
---

# gcloud storage diagnose

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage diagnose

Adapted (not in the official docs): in this help text, the `diagnose` example names the target project with the `PROJECT_ID` placeholder and the bucket with `BUCKET_NAME`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage diagnose - diagnose Google Cloud Storage

SYNOPSIS
    gcloud storage diagnose URL [--test-type=[TEST_TYPES,...]]
        [--download-type=DOWNLOAD_TYPE; default=<DownloadType.FILE: 'FILE'>]
        [--logs-path=LOGS_PATH]
        [--upload-type=UPLOAD_TYPE; default=<UploadType.FILE: 'FILE'>]
        [--process-count=PROCESS_COUNT] [--thread-count=THREAD_COUNT]
        [--object-count=OBJECT_COUNT (--object-size=OBJECT_SIZE
          | --object-sizes=[OBJECT_SIZES,...])]
        [--export : --destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The diagnose command runs a series of diagnostic tests for common gcloud
    storage issues.

    The URL argument must name an exisiting bucket for which the user already
    has write permissions. Standard billing also applies. Several test
    files/objects will be uploaded and downloaded to this bucket to gauge out
    the performance metrics. All the temporary files will be deleted on
    successfull completion of the command.

    By default, the command executes DOWNLOAD_THROUGHPUT, UPLOAD_THROUGHPUT and
    LATENCY tests. Tests to execute can be overriden by using the --test-type
    flag. Each test uses the command defaults or gcloud CLI configurations for
    performing the operations. This command also provides a way to override
    these values via means of different flags like --process-count,
    --thread-count, --download-type, etc.

    The command outputs a diagnostic report with sytem information like free
    memory, available CPU, average CPU load per test, disk counter deltas and
    diagnostic information specific to individual tests on successful
    completion.

EXAMPLES
    The following command runs the default diagnostic tests on BUCKET_NAME
    bucket:

        $ gcloud storage diagnose gs://BUCKET_NAME \
            --project=PROJECT_ID

    The following command runs only UPLOAD_THROUGHPUT and DOWNLOAD_THROUGHPUT
    diagnostic tests:

        $ gcloud storage diagnose gs://BUCKET_NAME \
            --test-type=UPLOAD_THROUGHPUT,DOWNLOAD_THROUGHPUT \
            --project=PROJECT_ID

    The following command runs the diagnostic tests using 10 objects of 1MiB
    size each with 10 threads and 10 processes at max:

        $ gcloud storage diagnose gs://BUCKET_NAME --no-of-objects=10 \
            --object-size=1MiB --process-count=10 --thread-count=10 \
            --project=PROJECT_ID

    The following command can be used to bundle and export the diagnostic
    information to a user defined PATH destination:

        $ gcloud storage diagnose gs://BUCKET_NAME --export \
            --destination=<PATH> \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL
        Bucket URL to use for the diagnostic tests.

FLAGS
     --test-type=[TEST_TYPES,...]
        Tests to run as part of this diagnosis. Following tests are supported:

        DIRECT_CONNECTIVITY: Run a test upload over the Direct Connectivity
        network path and run other diagnostics if the upload fails.

        DOWNLOAD_THROUGHPUT: Upload objects to the specified bucket and record
        the number of bytes transferred per second.

        UPLOAD_THROUGHPUT: Download objects from the specified bucket and
        record the number of bytes transferred per second.

        LATENCY: Write the objects, retrieve their metadata, read the objects,
        and record latency of each operation.

        TEST_TYPES must be one of: DIRECT_CONNECTIVITY, DOWNLOAD_THROUGHPUT,
        LATENCY, UPLOAD_THROUGHPUT.

     --download-type=DOWNLOAD_TYPE; default=<DownloadType.FILE: 'FILE'>
        Download strategy to use for the DOWNLOAD_THROUGHPUT diagnostic test.

        STREAMING: Downloads the file in memory, does not use parallelism.
        --process-count and --thread-count flag values will be ignored if
        provided.

        SLICED: Performs a sliced download
        (https://cloud.google.com/storage/docs/sliced-object-downloads) of
        objects to a directory. Parallelism can be controlled via
        --process-count and --thread-count flags.

        FILE: Download objects as files. Parallelism can be controlled via
        --process-count and --thread-count flags.

        DOWNLOAD_TYPE must be one of: FILE, SLICED, STREAMING.

     --logs-path=LOGS_PATH
        If the diagnostic supports writing logs, write the logs to this file
        location.

     --upload-type=UPLOAD_TYPE; default=<UploadType.FILE: 'FILE'>
        Upload strategy to use for the UPLOAD_THROUGHPUT diagnostic test.

        FILE: Uploads files to a bucket. Parallelism can be controlled via
        --process-count and --thread-count flags.

        PARALLEL_COMPOSITE: Uploads files using a parallel composite strategy
        (https://cloud.google.com/storage/docs/parallel-composite-uploads).
        Parallelism can be controlled via --process-count and --thread-count
        flags.

        STREAMING: Streams the data to the bucket, does not use parallelism.
        --process-count and --thread-count flag values will be ignored if
        provided.

        UPLOAD_TYPE must be one of: FILE, PARALLEL_COMPOSITE, STREAMING.

     --process-count=PROCESS_COUNT
        Number of processes at max to use for each diagnostic test.

     --thread-count=THREAD_COUNT
        Number of threads at max to use for each diagnostic test.

     Object properties:

     --object-count=OBJECT_COUNT
        Number of objects to use for each diagnostic test.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     Object size properties:

     Exactly one of these must be specified:

       --object-size=OBJECT_SIZE
          Object size to use for the diagnostic tests.

       --object-sizes=[OBJECT_SIZES,...]
          List of object sizes to use for the tests. Sizes should be provided
          for each object specified using --object-count flag.

     Export diagnostic bundle.

     --export
        Generate and export a diagnostic bundle. The following information will
        be bundled and exported into a gzipped tarball (.tar.gz):

        * Latest gcloud CLI logs.
        * Output of running the gcloud storage diagnose command.
        * Output of running the gcloud info --anonymize command.

        Note: This command generates a bundle containing system information
        like disk counter detlas, CPU information and system configurations.
        Please exercise caution while sharing.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --destination=DESTINATION
        Destination file path where the diagnostic bundle will be exported.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage diagnose
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud storage diagnose gs://BUCKET_NAME \
    --object-count=10 \
    --object-size=1MiB \
    --process-count=10 \
    --thread-count=10 \
    --project=PROJECT_ID

gcloud storage diagnose gs://BUCKET_NAME \
    --export \
    --destination=DESTINATION_DIR \
    --project=PROJECT_ID
```

### gcloud alpha storage diagnose

```text
NAME
    gcloud alpha storage diagnose - diagnose Google Cloud Storage

SYNOPSIS
    gcloud alpha storage diagnose URL [--test-type=[TEST_TYPES,...]]
        [--download-type=DOWNLOAD_TYPE; default=<DownloadType.FILE: 'FILE'>]
        [--logs-path=LOGS_PATH]
        [--upload-type=UPLOAD_TYPE; default=<UploadType.FILE: 'FILE'>]
        [--process-count=PROCESS_COUNT] [--thread-count=THREAD_COUNT]
        [--object-count=OBJECT_COUNT (--object-size=OBJECT_SIZE
          | --object-sizes=[OBJECT_SIZES,...])]
        [--export : --destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage diagnose` | `URL` | POSITIONAL ARGUMENTS | Bucket URL to use for the diagnostic tests. |
| `gcloud storage diagnose` | `--test-type=[TEST_TYPES,...]` | FLAGS | Tests to run as part of this diagnosis. |
| `gcloud storage diagnose` | `--download-type=DOWNLOAD_TYPE` | FLAGS | Download strategy to use for the DOWNLOAD\_THROUGHPUT diagnostic test. Default: \<DownloadType.FILE: 'FILE'\>. |
| `gcloud storage diagnose` | `--logs-path=LOGS_PATH` | FLAGS | If the diagnostic supports writing logs, write the logs to this file location. |
| `gcloud storage diagnose` | `--upload-type=UPLOAD_TYPE` | FLAGS | Upload strategy to use for the UPLOAD\_THROUGHPUT diagnostic test. Default: \<UploadType.FILE: 'FILE'\>. |
| `gcloud storage diagnose` | `--process-count=PROCESS_COUNT` | FLAGS | Number of processes at max to use for each diagnostic test. |
| `gcloud storage diagnose` | `--thread-count=THREAD_COUNT` | FLAGS | Number of threads at max to use for each diagnostic test. |
| `gcloud storage diagnose` | `--object-count=OBJECT_COUNT` | FLAGS | Number of objects to use for each diagnostic test. |
| `gcloud storage diagnose` | `--object-size=OBJECT_SIZE` | FLAGS | Object size to use for the diagnostic tests. |
| `gcloud storage diagnose` | `--object-sizes=[OBJECT_SIZES,...]` | FLAGS | List of object sizes to use for the tests. |
| `gcloud storage diagnose` | `--export` | FLAGS | Generate and export a diagnostic bundle. |
| `gcloud storage diagnose` | `--destination=DESTINATION` | FLAGS | Destination file path where the diagnostic bundle will be exported. (In gcloud 593.0.0 the value must be an existing directory; a file path fails with "Invalid destination path".) |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `diagnose` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. `--project` does not limit which bucket a `gs://` URL refers to (bucket names are global, so the same name in another project is not excluded): check the bucket URL and the project that owns the bucket before you run a command that copies, deletes or changes objects or folders, and use your own bucket name for the `BUCKET_NAME` placeholder.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the help text above differs only where marked Adapted): the `--test-type` description swaps the two throughput tests: it says `DOWNLOAD_THROUGHPUT` uploads objects and `UPLOAD_THROUGHPUT` downloads objects; in gcloud 593.0.0 `DOWNLOAD_THROUGHPUT` runs the download throughput diagnostic (configured with `--download-type`) and `UPLOAD_THROUGHPUT` the upload throughput diagnostic (configured with `--upload-type`), as the flag descriptions on this page say.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes `--no-of-objects=10`, which is not a flag (gcloud 593.0.0 rejects it as an unrecognized argument); the SYNOPSIS flag is `--object-count`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the export example passes `--destination=<PATH>`, a shell redirection when pasted; the runnable form uses `--destination=DESTINATION_DIR`, which must be an existing directory although the flag description says "Destination file path" (gcloud 593.0.0 checks that the path is a directory and otherwise fails with "Invalid destination path").
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/diagnose (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
