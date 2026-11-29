---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/vision/detect-text-tiff
---

# gcloud ml vision detect-text-tiff

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ml vision detect-text-tiff

Adapted (not in the official docs): in this help text, the `detect-text-tiff` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml vision detect-text-tiff - detect and transcribe text from TIFF
        files stored in Google Cloud Storage

SYNOPSIS
    gcloud ml vision detect-text-tiff INPUT_FILE OUTPUT_PATH
        [--batch-size=BATCH_SIZE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Detect and transcribe text from TIFF files stored in Google Cloud Storage.

    The Vision API accepts TIFF files up to 2000 pages. Larger files will
    return an error.

EXAMPLES
    To detect text for input TIFF file gs://my_bucket/input_file and store
    output in gs://my_bucket/out_put_prefix:

        $ gcloud ml vision detect-text-tiff gs://my_bucket/input_file \
            gs://my_bucket/out_put_prefix \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INPUT_FILE
        Google Cloud Storage location to read the input from. It must be in
        Google Cloud Storage format (gs://bucket/object)

     OUTPUT_PATH
        Google Cloud Storage location to store the output file. It must be in
        Google Cloud Storage format (gs://bucket/object)

FLAGS
     --batch-size=BATCH_SIZE
        Maximum number of response protos to put into each output JSON file on
        Google Cloud Storage. The valid range is [1, 100]. If not specified,
        the default value is 20.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vision/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/vision/

NOTES
    These variants are also available:

        $ gcloud alpha ml vision detect-text-tiff

        $ gcloud beta ml vision detect-text-tiff
```

### gcloud beta ml vision detect-text-tiff

```text
NAME
    gcloud beta ml vision detect-text-tiff - detect and transcribe text from
        TIFF files stored in Google Cloud Storage

SYNOPSIS
    gcloud beta ml vision detect-text-tiff INPUT_FILE OUTPUT_PATH
        [--batch-size=BATCH_SIZE]
        [--model-version=MODEL_VERSION; default="builtin/stable"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision detect-text-tiff

```text
NAME
    gcloud alpha ml vision detect-text-tiff - detect and transcribe text from
        TIFF files stored in Google Cloud Storage

SYNOPSIS
    gcloud alpha ml vision detect-text-tiff INPUT_FILE OUTPUT_PATH
        [--batch-size=BATCH_SIZE]
        [--model-version=MODEL_VERSION; default="builtin/stable"]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ml vision detect-text-tiff` | `INPUT_FILE` | POSITIONAL ARGUMENTS | Google Cloud Storage location to read the input from. |
| `gcloud ml vision detect-text-tiff` | `OUTPUT_PATH` | POSITIONAL ARGUMENTS | Google Cloud Storage location to store the output file. |
| `gcloud ml vision detect-text-tiff` | `--batch-size=BATCH_SIZE` | FLAGS | Maximum number of response protos to put into each output JSON file on Google Cloud Storage. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `detect-text-tiff` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/vision/detect-text-tiff (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
