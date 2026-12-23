---
source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-knowledge/answer-query
---

# gcloud developer-knowledge answer-query

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud developer-knowledge answer-query

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-knowledge answer-query - answer a natural language query
        using grounded generation

SYNOPSIS
    gcloud developer-knowledge answer-query --query=QUERY
        [--query-filter=QUERY_FILTER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Answer a natural language query using grounded generation based on the
    Developer Knowledge corpus.

EXAMPLES
    To answer a question using grounded generation:

        $ gcloud developer-knowledge answer-query \
            --query="What is the difference between a global and regional load balancer?"

    To answer a question with corpus filtering:

        $ gcloud developer-knowledge answer-query \
            --query="How do I deploy a Cloud Run function?" \
            --query-filter='data_source = "docs.cloud.google.com"'

REQUIRED FLAGS
     --query=QUERY
        Query to answer. Maximum length is 2,000 characters.

OPTIONAL FLAGS
     --query-filter=QUERY_FILTER
        Apply a strict filter to the search results used to ground the answer.
        Supported filter fields: content_length_bytes, data_source,
        update_time, uri. Example: data_source = "docs.cloud.google.com".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerknowledge/v1 API. The full documentation for
    this API can be found at: https://developers.google.com/knowledge

GUIDANCE
    Use answer-query to get synthesized natural language answers with source
    citations.

NOTES
    These variants are also available:

        $ gcloud alpha developer-knowledge answer-query

        $ gcloud beta developer-knowledge answer-query
```

### gcloud beta developer-knowledge answer-query

```text
NAME
    gcloud beta developer-knowledge answer-query - answer a natural language
        query using grounded generation

SYNOPSIS
    gcloud beta developer-knowledge answer-query --query=QUERY
        [--query-filter=QUERY_FILTER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-knowledge answer-query

```text
NAME
    gcloud alpha developer-knowledge answer-query - answer a natural language
        query using grounded generation

SYNOPSIS
    gcloud alpha developer-knowledge answer-query --query=QUERY
        [--query-filter=QUERY_FILTER] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud developer-knowledge answer-query` | `--query=QUERY` | REQUIRED FLAGS | Query to answer. |
| `gcloud developer-knowledge answer-query` | `--query-filter=QUERY_FILTER` | OPTIONAL FLAGS | Apply a strict filter to the search results used to ground the answer. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-knowledge/answer-query (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
