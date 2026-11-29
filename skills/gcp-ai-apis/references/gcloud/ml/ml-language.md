---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/language
---

# gcloud ml language

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ml language analyze-entities

Adapted (not in the official docs): in this help text, the `analyze-entities` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml language analyze-entities - use Google Cloud Natural Language API
        to identify entities in text

SYNOPSIS
    gcloud ml language analyze-entities
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Entity Analysis inspects the given text for common names or known entities
    (proper nouns such as public figures, landmarks, etc.), and returns
    information about those entities.

    Currently English, Spanish, and Japanese are supported.

EXAMPLES
    To analyze entites in raw content 'puppies':

        $ gcloud ml language analyze-entities --content='puppies' \
            --project=PROJECT_ID

    To analyze entites in file 'myfile.txt':

        $ gcloud ml language analyze-entities --content-file='myfile.txt' \
            --project=PROJECT_ID

    To analyze entites in a remote file 'gs://bucket_name/mycontent.html' for
    Japanese language using UTF-8 encoding:

        $ gcloud ml language analyze-entities \
            --content-file='gs://bucket_name/mycontent.html' \
            --content-type=HTML --encoding-type=utf8 --language=ja-JP \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --content=CONTENT
          Specify input text on the command line. Useful for experiments, or
          for extremely short text.

       --content-file=CONTENT_FILE
          Specify a local file or Google Cloud Storage (format
          gs://bucket/object) file path containing the text to be analyzed.
          More useful for longer text or data output from another system.

OPTIONAL FLAGS
     --content-type=CONTENT_TYPE; default="plain-text"
        Specify the format of the input text. CONTENT_TYPE must be one of:
        html, plain-text.

     --encoding-type=ENCODING_TYPE; default="utf8"
        The encoding type used by the API to calculate offsets. If set to none,
        encoding-dependent offsets will be set at -1. This is an optional flag
        only used for the entity mentions in results, and does not affect how
        the input is read or analyzed. ENCODING_TYPE must be one of: none,
        utf16, utf32, utf8.

     --language=LANGUAGE
        Specify the language of the input text. If omitted, the server will
        attempt to auto-detect. Both ISO (such as en or es) and BCP-47 (such as
        en-US or ja-JP) language codes are accepted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the language/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/natural-language/

NOTES
    These variants are also available:

        $ gcloud alpha ml language analyze-entities

        $ gcloud beta ml language analyze-entities
```

### gcloud ml language analyze-entity-sentiment

Adapted (not in the official docs): in this help text, the `analyze-entity-sentiment` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml language analyze-entity-sentiment - use Google Cloud Natural
        Language API to identify entity-level sentiment

SYNOPSIS
    gcloud ml language analyze-entity-sentiment
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Entity level sentiment combines both entity analysis and sentiment analysis
    and attempts to determine the sentiment (positive or negative) expressed
    about entities within the text.

    Currently only English is supported for this feature.

EXAMPLES
    To analyze entity sentiment in raw content 'puppies':

        $ gcloud ml language analyze-entity-sentiment --content='puppies' \
            --project=PROJECT_ID

    To analyze entity sentiment in file 'myfile.txt':

        $ gcloud ml language analyze-entity-sentiment \
            --content-file='myfile.txt' \
            --project=PROJECT_ID

    To analyze entity sentiment in a remote file
    'gs://bucket_name/mycontent.html' for Japanese language using UTF-8
    encoding:

        $ gcloud ml language analyze-entity-sentiment \
            --content-file='gs://bucket_name/mycontent.html' \
            --content-type=HTML --encoding-type=utf8 --language=ja-JP \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --content=CONTENT
          Specify input text on the command line. Useful for experiments, or
          for extremely short text.

       --content-file=CONTENT_FILE
          Specify a local file or Google Cloud Storage (format
          gs://bucket/object) file path containing the text to be analyzed.
          More useful for longer text or data output from another system.

OPTIONAL FLAGS
     --content-type=CONTENT_TYPE; default="plain-text"
        Specify the format of the input text. CONTENT_TYPE must be one of:
        html, plain-text.

     --encoding-type=ENCODING_TYPE; default="utf8"
        The encoding type used by the API to calculate offsets. If set to none,
        encoding-dependent offsets will be set at -1. This is an optional flag
        only used for the entity mentions in results, and does not affect how
        the input is read or analyzed. ENCODING_TYPE must be one of: none,
        utf16, utf32, utf8.

     --language=LANGUAGE
        Specify the language of the input text. If omitted, the server will
        attempt to auto-detect. Both ISO (such as en or es) and BCP-47 (such as
        en-US or ja-JP) language codes are accepted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the language/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/natural-language/

NOTES
    These variants are also available:

        $ gcloud alpha ml language analyze-entity-sentiment

        $ gcloud beta ml language analyze-entity-sentiment
```

### gcloud ml language analyze-sentiment

Adapted (not in the official docs): in this help text, the `analyze-sentiment` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml language analyze-sentiment - use Google Cloud Natural Language
        API to identify sentiments in a text

SYNOPSIS
    gcloud ml language analyze-sentiment
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sentiment Analysis inspects the given text and identifies the prevailing
    emotional opinion within the text, especially to determine a writer's
    attitude as positive, negative, or neutral.

    Currently English, Spanish, and Japanese are supported.

EXAMPLES
    To analyze sentiment in raw content 'I love puppies.':

        $ gcloud ml language analyze-sentiment --content='I love puppies.' \
            --project=PROJECT_ID

    To analyze sentiment in file 'myfile.txt':

        $ gcloud ml language analyze-sentiment --content-file='myfile.txt' \
            --project=PROJECT_ID

    To analyze sentiment in a remote file 'gs://bucket_name/mycontent.html' for
    Japanese language using UTF-8 encoding:

        $ gcloud ml language analyze-sentiment \
            --content-file='gs://bucket_name/mycontent.html' \
            --content-type=HTML --encoding-type=utf8 --language=ja-JP \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --content=CONTENT
          Specify input text on the command line. Useful for experiments, or
          for extremely short text.

       --content-file=CONTENT_FILE
          Specify a local file or Google Cloud Storage (format
          gs://bucket/object) file path containing the text to be analyzed.
          More useful for longer text or data output from another system.

OPTIONAL FLAGS
     --content-type=CONTENT_TYPE; default="plain-text"
        Specify the format of the input text. CONTENT_TYPE must be one of:
        html, plain-text.

     --encoding-type=ENCODING_TYPE; default="utf8"
        The encoding type used by the API to calculate offsets. If set to none,
        encoding-dependent offsets will be set at -1. This is an optional flag
        only used for the entity mentions in results, and does not affect how
        the input is read or analyzed. ENCODING_TYPE must be one of: none,
        utf16, utf32, utf8.

     --language=LANGUAGE
        Specify the language of the input text. If omitted, the server will
        attempt to auto-detect. Both ISO (such as en or es) and BCP-47 (such as
        en-US or ja-JP) language codes are accepted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the language/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/natural-language/

NOTES
    These variants are also available:

        $ gcloud alpha ml language analyze-sentiment

        $ gcloud beta ml language analyze-sentiment
```

### gcloud ml language analyze-syntax

Adapted (not in the official docs): in this help text, the `analyze-syntax` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml language analyze-syntax - use Google Cloud Natural Language API
        to identify linguistic information

SYNOPSIS
    gcloud ml language analyze-syntax
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Syntactic Analysis extracts linguistic information, breaking up the given
    text into a series of sentences and tokens (generally, word boundaries),
    providing further analysis on those tokens.

    Currently English, Spanish, and Japanese are supported.

EXAMPLES
    To analyze syntax in raw content 'They drink.':

        $ gcloud ml language analyze-syntax --content='They drink' \
            --project=PROJECT_ID

    To analyze syntax in file 'myfile.txt':

        $ gcloud ml language analyze-syntax --content-file='myfile.txt' \
            --project=PROJECT_ID

    To analyze syntax in a remote file 'gs://bucket_name/mycontent.html' for
    Japanese language using UTF-8 encoding:

        $ gcloud ml language analyze-syntax \
            --content-file='gs://bucket_name/mycontent.html' \
            --content-type=HTML --encoding-type=utf8 --language=ja-JP \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --content=CONTENT
          Specify input text on the command line. Useful for experiments, or
          for extremely short text.

       --content-file=CONTENT_FILE
          Specify a local file or Google Cloud Storage (format
          gs://bucket/object) file path containing the text to be analyzed.
          More useful for longer text or data output from another system.

OPTIONAL FLAGS
     --content-type=CONTENT_TYPE; default="plain-text"
        Specify the format of the input text. CONTENT_TYPE must be one of:
        html, plain-text.

     --encoding-type=ENCODING_TYPE; default="utf8"
        The encoding type used by the API to calculate offsets. If set to none,
        encoding-dependent offsets will be set at -1. This is an optional flag
        only used for the entity mentions in results, and does not affect how
        the input is read or analyzed. ENCODING_TYPE must be one of: none,
        utf16, utf32, utf8.

     --language=LANGUAGE
        Specify the language of the input text. If omitted, the server will
        attempt to auto-detect. Both ISO (such as en or es) and BCP-47 (such as
        en-US or ja-JP) language codes are accepted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the language/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/natural-language/

NOTES
    These variants are also available:

        $ gcloud alpha ml language analyze-syntax

        $ gcloud beta ml language analyze-syntax
```

### gcloud ml language classify-text

Adapted (not in the official docs): in this help text, the `classify-text` example names the target project with the `PROJECT_ID` placeholder; the first `classify-text` example passes an English text of at least twenty words instead of `Long Political Text.` (Notes); the third `classify-text` example uses English (`--language=en-US`) instead of Japanese, which the V1 classification model does not support (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml language classify-text - classifies input document into
        categories

SYNOPSIS
    gcloud ml language classify-text
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--language=LANGUAGE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Classifies input document into categories. Returns a list of categories
    representing the document. Only the most relevant categories a document are
    returned e.g. if /Science and /Science/Astronomy both apply to a document,
    then only the /Science/Astronomy category is returned, as it is the more
    specific result.

    Currently only English is supported for this feature.

EXAMPLES
    To classify text in raw content (at least twenty words):

        $ gcloud ml language classify-text --content='Google, headquartered in Mountain View, unveiled the new Android phone at the Consumer Electronic Show. Sundar Pichai said in his keynote that users love their new Android phones.' \
            --project=PROJECT_ID

    To classify text in file 'myfile.txt':

        $ gcloud ml language classify-text --content-file='myfile.txt' \
            --project=PROJECT_ID

    To classify text in a remote file 'gs://bucket_name/mycontent.html' for
    English language:

        $ gcloud ml language classify-text \
            --content-file='gs://bucket_name/mycontent.html' \
            --content-type=HTML --language=en-US \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --content=CONTENT
          Specify input text on the command line. Useful for experiments, or
          for extremely short text.

       --content-file=CONTENT_FILE
          Specify a local file or Google Cloud Storage (format
          gs://bucket/object) file path containing the text to be analyzed.
          More useful for longer text or data output from another system.

OPTIONAL FLAGS
     --content-type=CONTENT_TYPE; default="plain-text"
        Specify the format of the input text. CONTENT_TYPE must be one of:
        html, plain-text.

     --language=LANGUAGE
        Specify the language of the input text. If omitted, the server will
        attempt to auto-detect. Both ISO (such as en or es) and BCP-47 (such as
        en-US or ja-JP) language codes are accepted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the language/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/natural-language/

NOTES
    These variants are also available:

        $ gcloud alpha ml language classify-text

        $ gcloud beta ml language classify-text
```

### gcloud beta ml language analyze-entities

```text
NAME
    gcloud beta ml language analyze-entities - use Google Cloud Natural
        Language API to identify entities in text

SYNOPSIS
    gcloud beta ml language analyze-entities
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml language analyze-entity-sentiment

```text
NAME
    gcloud beta ml language analyze-entity-sentiment - use Google Cloud Natural
        Language API to identify entity-level sentiment

SYNOPSIS
    gcloud beta ml language analyze-entity-sentiment
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml language analyze-sentiment

```text
NAME
    gcloud beta ml language analyze-sentiment - use Google Cloud Natural
        Language API to identify sentiments in a text

SYNOPSIS
    gcloud beta ml language analyze-sentiment
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml language analyze-syntax

```text
NAME
    gcloud beta ml language analyze-syntax - use Google Cloud Natural Language
        API to identify linguistic information

SYNOPSIS
    gcloud beta ml language analyze-syntax
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml language classify-text

```text
NAME
    gcloud beta ml language classify-text - classifies input document into
        categories

SYNOPSIS
    gcloud beta ml language classify-text
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--language=LANGUAGE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml language analyze-entities

```text
NAME
    gcloud alpha ml language analyze-entities - use Google Cloud Natural
        Language API to identify entities in text

SYNOPSIS
    gcloud alpha ml language analyze-entities
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml language analyze-entity-sentiment

```text
NAME
    gcloud alpha ml language analyze-entity-sentiment - use Google Cloud
        Natural Language API to identify entity-level sentiment

SYNOPSIS
    gcloud alpha ml language analyze-entity-sentiment
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml language analyze-sentiment

```text
NAME
    gcloud alpha ml language analyze-sentiment - use Google Cloud Natural
        Language API to identify sentiments in a text

SYNOPSIS
    gcloud alpha ml language analyze-sentiment
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml language analyze-syntax

```text
NAME
    gcloud alpha ml language analyze-syntax - use Google Cloud Natural Language
        API to identify linguistic information

SYNOPSIS
    gcloud alpha ml language analyze-syntax
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--encoding-type=ENCODING_TYPE; default="utf8"] [--language=LANGUAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml language classify-text

```text
NAME
    gcloud alpha ml language classify-text - classifies input document into
        categories

SYNOPSIS
    gcloud alpha ml language classify-text
        (--content=CONTENT | --content-file=CONTENT_FILE)
        [--content-type=CONTENT_TYPE; default="plain-text"]
        [--language=LANGUAGE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ml language analyze-entities` | `--content=CONTENT` | REQUIRED FLAGS | Specify input text on the command line. |
| `gcloud ml language analyze-entities` | `--content-file=CONTENT_FILE` | REQUIRED FLAGS | Specify a local file or Google Cloud Storage (format gs://bucket/object) file path containing the text to be analyzed. |
| `gcloud ml language analyze-entities` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Specify the format of the input text. Default: "plain-text". |
| `gcloud ml language analyze-entities` | `--encoding-type=ENCODING_TYPE` | OPTIONAL FLAGS | The encoding type used by the API to calculate offsets. Default: "utf8". |
| `gcloud ml language analyze-entities` | `--language=LANGUAGE` | OPTIONAL FLAGS | Specify the language of the input text. |
| `gcloud ml language analyze-entity-sentiment` | `--content=CONTENT` | REQUIRED FLAGS | Specify input text on the command line. |
| `gcloud ml language analyze-entity-sentiment` | `--content-file=CONTENT_FILE` | REQUIRED FLAGS | Specify a local file or Google Cloud Storage (format gs://bucket/object) file path containing the text to be analyzed. |
| `gcloud ml language analyze-entity-sentiment` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Specify the format of the input text. Default: "plain-text". |
| `gcloud ml language analyze-entity-sentiment` | `--encoding-type=ENCODING_TYPE` | OPTIONAL FLAGS | The encoding type used by the API to calculate offsets. Default: "utf8". |
| `gcloud ml language analyze-entity-sentiment` | `--language=LANGUAGE` | OPTIONAL FLAGS | Specify the language of the input text. |
| `gcloud ml language analyze-sentiment` | `--content=CONTENT` | REQUIRED FLAGS | Specify input text on the command line. |
| `gcloud ml language analyze-sentiment` | `--content-file=CONTENT_FILE` | REQUIRED FLAGS | Specify a local file or Google Cloud Storage (format gs://bucket/object) file path containing the text to be analyzed. |
| `gcloud ml language analyze-sentiment` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Specify the format of the input text. Default: "plain-text". |
| `gcloud ml language analyze-sentiment` | `--encoding-type=ENCODING_TYPE` | OPTIONAL FLAGS | The encoding type used by the API to calculate offsets. Default: "utf8". |
| `gcloud ml language analyze-sentiment` | `--language=LANGUAGE` | OPTIONAL FLAGS | Specify the language of the input text. |
| `gcloud ml language analyze-syntax` | `--content=CONTENT` | REQUIRED FLAGS | Specify input text on the command line. |
| `gcloud ml language analyze-syntax` | `--content-file=CONTENT_FILE` | REQUIRED FLAGS | Specify a local file or Google Cloud Storage (format gs://bucket/object) file path containing the text to be analyzed. |
| `gcloud ml language analyze-syntax` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Specify the format of the input text. Default: "plain-text". |
| `gcloud ml language analyze-syntax` | `--encoding-type=ENCODING_TYPE` | OPTIONAL FLAGS | The encoding type used by the API to calculate offsets. Default: "utf8". |
| `gcloud ml language analyze-syntax` | `--language=LANGUAGE` | OPTIONAL FLAGS | Specify the language of the input text. |
| `gcloud ml language classify-text` | `--content=CONTENT` | REQUIRED FLAGS | Specify input text on the command line. |
| `gcloud ml language classify-text` | `--content-file=CONTENT_FILE` | REQUIRED FLAGS | Specify a local file or Google Cloud Storage (format gs://bucket/object) file path containing the text to be analyzed. |
| `gcloud ml language classify-text` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Specify the format of the input text. Default: "plain-text". |
| `gcloud ml language classify-text` | `--language=LANGUAGE` | OPTIONAL FLAGS | Specify the language of the input text. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `analyze-entities` / `analyze-entity-sentiment` / `analyze-sentiment` / `analyze-syntax` / `classify-text` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above is verbatim except the corrected example): the first `classify-text` example is `$ gcloud ml language classify-text --content='Long Political Text.'` ("To classify text in raw content 'Long Political Text.':"). That text has three words; the Natural Language classifying content page says "You must supply a text block (document) with at least twenty tokens (words) to the `classifyText` method when using the V1 model" (https://docs.cloud.google.com/natural-language/docs/classifying-text, retrieved 2026-11-28), and `ClassifyTextRequest.classificationModelOptions` in `language.v1.json` says "Defaults to v1 options if not specified." (the GA command calls `language/v1` and sets no model option). The example uses the English text of that page's REST sample.
- Corrected from the official docs (the help text above is verbatim except the corrected example): the third `classify-text` example is "To classify text in a remote file 'gs://bucket_name/mycontent.html' for Japanese language:" with `--language=ja-JP`, although the description says "Currently only English is supported for this feature." The GA command calls `language/v1` `classifyText` without `classificationModelOptions`, which defaults to the V1 model, and the Language Support page lists only English (`en`) for the V1 classification model (Japanese only for the V2 model, which this command does not select). The example uses English (`en-US`); for Japanese, call `documents:classifyText` with `classificationModelOptions.v2Model` (see the classifying content guide of this skill).
- Source inconsistency: the help descriptions list the supported languages as "Currently English, Spanish, and Japanese are supported." (`analyze-entities`, `analyze-sentiment`, `analyze-syntax`) and "Currently only English is supported for this feature." (`analyze-entity-sentiment`, `classify-text`). The Natural Language Language Support page lists `zh`, `zh-Hant`, `en`, `fr`, `de`, `it`, `ja`, `ko`, `pt`, `ru`, `es` for syntactic analysis and entity analysis; `ar`, `zh`, `zh-Hant`, `nl`, `en`, `fr`, `de`, `id`, `it`, `ja`, `ko`, `pt`, `es`, `th`, `tr`, `vi` for sentiment analysis; `en`, `ja`, `es` for entity sentiment analysis; and `en` only for the V1 content classification model that `classify-text` uses (https://docs.cloud.google.com/natural-language/docs/languages, retrieved 2026-11-28). Check that page for the current list.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/language (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
