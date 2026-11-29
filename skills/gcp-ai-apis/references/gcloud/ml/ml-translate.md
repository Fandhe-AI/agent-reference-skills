---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/translate
---

# gcloud ml translate

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ml translate batch-translate-text

Adapted (not in the official docs): in this help text, the `batch-translate-text` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml translate batch-translate-text - translates a large volume
        of text in asynchronous batch mode

SYNOPSIS
    gcloud beta ml translate batch-translate-text --destination=DESTINATION
        --source=[FILE_PATH[=FILE_TYPE],...] --source-language=SOURCE_LANGUAGE
        --target-language-codes=[TARGET_LANGUAGE_CODES,...]
        [--glossaries=[KEY=VALUE,...]] [--models=[KEY=VALUE,...]]
        [--zone=ZONE; default="global"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command translates 'input.txt' file into French and Spanish:

        $ gcloud beta ml translate batch-translate-text \
            --source=gs://input.txt=text/plain --zone=us-central1 \
            --target-language-codes=fr-CA,es-ES --source-language=en-US \
            --models=fr-CA=TRL321456,es-ES=general/base \
            --destination=gs://output \
            --project=PROJECT_ID
```

### gcloud beta ml translate detect-language

Adapted (not in the official docs): in this help text, the `detect-language` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml translate detect-language - use the Google Cloud Translation
        API to detect languages

SYNOPSIS
    gcloud beta ml translate detect-language
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--mime-type=MIME_TYPE] [--model=MODEL] [--zone=ZONE; default="global"]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command detects the language of 'What beautiful weather!'

        $ gcloud beta ml translate detect-language \
            --content='What beautiful weather!' --zone=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta ml translate get-supported-languages

```text
NAME
    gcloud beta ml translate get-supported-languages - returns a list of
        supported languages for translation

SYNOPSIS
    gcloud beta ml translate get-supported-languages
        [--display-language-code=DISPLAY_LANGUAGE_CODE] [--model=MODEL]
        [--zone=ZONE; default="global"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists supported languages.

        $ gcloud beta ml translate get-supported-languages --zone=global
```

### gcloud beta ml translate translate-text

Adapted (not in the official docs): in this help text, the `translate-text` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml translate translate-text - use the Google Cloud Translation
        API to translate between languages

SYNOPSIS
    gcloud beta ml translate translate-text --target-language=TARGET_LANGUAGE
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--glossary-config=GLOSSARY_CONFIG] [--mime-type=MIME_TYPE]
        [--model=MODEL] [--source-language=SOURCE_LANGUAGE]
        [--zone=ZONE; default="global"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command translates 'What beautiful weather!' into French.

        $ gcloud beta ml translate translate-text \
            --content='What beautiful weather!' --zone=us-central1 \
            --target-language=fr-CA \
            --project=PROJECT_ID
```

### gcloud alpha ml translate batch-translate-text

```text
NAME
    gcloud alpha ml translate batch-translate-text - translates a large volume
        of text in asynchronous batch mode

SYNOPSIS
    gcloud alpha ml translate batch-translate-text --destination=DESTINATION
        --source=[FILE_PATH[=FILE_TYPE],...] --source-language=SOURCE_LANGUAGE
        --target-language-codes=[TARGET_LANGUAGE_CODES,...]
        [--glossaries=[KEY=VALUE,...]] [--models=[KEY=VALUE,...]]
        [--zone=ZONE; default="global"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml translate detect-language

```text
NAME
    gcloud alpha ml translate detect-language - use the Google Cloud
        Translation API to detect languages

SYNOPSIS
    gcloud alpha ml translate detect-language
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--mime-type=MIME_TYPE] [--model=MODEL] [--zone=ZONE; default="global"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml translate get-supported-languages

```text
NAME
    gcloud alpha ml translate get-supported-languages - returns a list of
        supported languages for translation

SYNOPSIS
    gcloud alpha ml translate get-supported-languages
        [--display-language-code=DISPLAY_LANGUAGE_CODE] [--model=MODEL]
        [--zone=ZONE; default="global"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml translate translate-text

```text
NAME
    gcloud alpha ml translate translate-text - use the Google Cloud Translation
        API to translate between languages

SYNOPSIS
    gcloud alpha ml translate translate-text --target-language=TARGET_LANGUAGE
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--glossary-config=GLOSSARY_CONFIG] [--mime-type=MIME_TYPE]
        [--model=MODEL] [--source-language=SOURCE_LANGUAGE]
        [--zone=ZONE; default="global"] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ml translate batch-translate-text` | `--destination=DESTINATION` | REQUIRED FLAGS | Location to which the results should be written. |
| `gcloud beta ml translate batch-translate-text` | `--source=[FILE_PATH[=FILE_TYPE],...]` | REQUIRED FLAGS | Comma-separated list of entries of the form FILE\_PATH\[=FILE\_TYPE\] specifying source files and files types for the translation. |
| `gcloud beta ml translate batch-translate-text` | `--source-language=SOURCE_LANGUAGE` | REQUIRED FLAGS | Source language code of the text. |
| `gcloud beta ml translate batch-translate-text` | `--target-language-codes=[TARGET_LANGUAGE_CODES,...]` | REQUIRED FLAGS | The languages to which the text is to be translated. |
| `gcloud beta ml translate batch-translate-text` | `--glossaries=[KEY=VALUE,...]` | OPTIONAL FLAGS | Glossaries to be applied for translation. |
| `gcloud beta ml translate batch-translate-text` | `--models=[KEY=VALUE,...]` | OPTIONAL FLAGS | Models to use for translation. |
| `gcloud beta ml translate batch-translate-text` | `--zone=ZONE` | OPTIONAL FLAGS | Location to make calls. Default: "global". |
| `gcloud beta ml translate detect-language` | `--content=CONTENT` | REQUIRED FLAGS | Content of the input in string format. |
| `gcloud beta ml translate detect-language` | `--content-file=CONTENT_FILE` | REQUIRED FLAGS | Specify a local file path with content. |
| `gcloud beta ml translate detect-language` | `--mime-type=MIME_TYPE` | OPTIONAL FLAGS | Format of the source text, for example, 'text/html', 'text/plain'. |
| `gcloud beta ml translate detect-language` | `--model=MODEL` | OPTIONAL FLAGS | Language detection model to be used. |
| `gcloud beta ml translate detect-language` | `--zone=ZONE` | OPTIONAL FLAGS | Location to make calls. Default: "global". |
| `gcloud beta ml translate get-supported-languages` | `--display-language-code=DISPLAY_LANGUAGE_CODE` | FLAGS | The language to use to return localized, human-readable name of supported languages. |
| `gcloud beta ml translate get-supported-languages` | `--model=MODEL` | FLAGS | Get supported languages of specified model. |
| `gcloud beta ml translate get-supported-languages` | `--zone=ZONE` | FLAGS | Location to make calls. Default: "global". |
| `gcloud beta ml translate translate-text` | `--target-language=TARGET_LANGUAGE` | REQUIRED FLAGS | The BCP-47 language code to use for translation of the input text. |
| `gcloud beta ml translate translate-text` | `--content=CONTENT` | REQUIRED FLAGS | The content of the input in string format. |
| `gcloud beta ml translate translate-text` | `--content-file=CONTENT_FILE` | REQUIRED FLAGS | Specify a local file path containing the text to be translated. |
| `gcloud beta ml translate translate-text` | `--glossary-config=GLOSSARY_CONFIG` | OPTIONAL FLAGS | Glossary to be applied. |
| `gcloud beta ml translate translate-text` | `--mime-type=MIME_TYPE` | OPTIONAL FLAGS | The format of the source text, for example, 'text/html', 'text/plain'. |
| `gcloud beta ml translate translate-text` | `--model=MODEL` | OPTIONAL FLAGS | The model type requested for this translation. |
| `gcloud beta ml translate translate-text` | `--source-language=SOURCE_LANGUAGE` | OPTIONAL FLAGS | The BCP-47 language code of the input text if known, for example, 'en-US' or 'sr-Latn'. |
| `gcloud beta ml translate translate-text` | `--zone=ZONE` | OPTIONAL FLAGS | Location to make calls. Default: "global". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `batch-translate-text` / `detect-language` / `translate-text` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/translate (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
