---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/vision/detect-document
---

# gcloud ml vision detect-document

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ml vision detect-document

Adapted (not in the official docs): in this help text, the `detect-document` example names the target project with the `PROJECT_ID` placeholder; the language hints example passes the required `IMAGE_PATH` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml vision detect-document - detect dense text in an image

SYNOPSIS
    gcloud ml vision detect-document IMAGE_PATH
        [--language-hints=[LANGUAGE_HINTS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Detect dense text in an image, such as books and research reports.

    Google Cloud Vision uses OCR (Optical Character Recognition) to analyze
    text. This is a premium feature for dense text such as books, research
    reports, and PDFs. To detect small amounts of text such as on signs, use
    detect-text instead. For more information on this feature, see the Google
    Cloud Vision documentation at https://cloud.google.com/vision/docs/.

    Language hints can be provided to Google Cloud Vision API. In most cases,
    an empty value yields the best results since it enables automatic language
    detection. For languages based on the Latin alphabet, setting
    language_hints is not needed. Text detection returns an error if one or
    more of the specified languages is not one of the supported languages. (See
    https://cloud.google.com/vision/docs/languages.) To provide language hints
    run:

        $ gcloud ml vision detect-document IMAGE_PATH --language-hints ja,ko

EXAMPLES
    To detect dense text in image 'gs://my_bucket/input_file':

        $ gcloud ml vision detect-document gs://my_bucket/input_file \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE_PATH
        Path to the image to be analyzed. This can be either a local path or a
        URL. If you provide a local file, the contents will be sent directly to
        Google Cloud Vision. If you provide a URL, it must be in Google Cloud
        Storage format (gs://bucket/object) or an HTTP URL (http://... or
        https://...)

FLAGS
     --language-hints=[LANGUAGE_HINTS,...]
        List of languages to use for text detection.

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

        $ gcloud alpha ml vision detect-document

        $ gcloud beta ml vision detect-document
```

### gcloud beta ml vision detect-document

```text
NAME
    gcloud beta ml vision detect-document - detect dense text in an image

SYNOPSIS
    gcloud beta ml vision detect-document IMAGE_PATH
        [--language-hints=[LANGUAGE_HINTS,...]]
        [--model-version=MODEL_VERSION; default="builtin/stable"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision detect-document

```text
NAME
    gcloud alpha ml vision detect-document - detect dense text in an image

SYNOPSIS
    gcloud alpha ml vision detect-document IMAGE_PATH
        [--language-hints=[LANGUAGE_HINTS,...]]
        [--model-version=MODEL_VERSION; default="builtin/stable"]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ml vision detect-document` | `IMAGE_PATH` | POSITIONAL ARGUMENTS | Path to the image to be analyzed. |
| `gcloud ml vision detect-document` | `--language-hints=[LANGUAGE_HINTS,...]` | FLAGS | List of languages to use for text detection. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `detect-document` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above is verbatim except the added argument): the language hints example (`gcloud ml vision detect-document --language-hints ja,ko`) passes no image, although the SYNOPSIS requires the positional `IMAGE_PATH`; the example adds `IMAGE_PATH`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/vision/detect-document (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
