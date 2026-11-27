---
source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-knowledge/documents
---

# gcloud developer-knowledge documents

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud developer-knowledge documents describe

```text
NAME
    gcloud developer-knowledge documents describe - retrieve a single document
        with its full Markdown content

SYNOPSIS
    gcloud developer-knowledge documents describe NAME
        [--view=VIEW; default="content"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve a single document and metadata based on its resource name/URI.

EXAMPLES
    To retrieve the full Markdown content along with the metadata of a
    document, run:

        $ gcloud developer-knowledge documents describe \
            documents/docs.cloud.google.com/storage/docs/creating-buckets

    To retrieve only the basic metadata (like title and data source) of a
    specific document, run:

        $ gcloud developer-knowledge documents describe \
            documents/docs.cloud.google.com/storage/docs/creating-buckets \
            --view=basic

    To retrieve the complete document record, including all available backend
    fields, metadata, and full Markdown content, run:

        $ gcloud developer-knowledge documents describe \
            documents/docs.cloud.google.com/storage/docs/creating-buckets \
            --view=full

POSITIONAL ARGUMENTS
     NAME
        The resource name of the document to retrieve. Format:
        documents/{uri_without_scheme} (e.g.,
        documents/docs.cloud.google.com/storage/docs/creating-buckets).

FLAGS
     --view=VIEW; default="content"
        Specify which fields of the document are included in the response. VIEW
        must be one of:

         basic
            Include basic metadata fields (e.g., URI, data source, title).
         content
            Include basic fields and the Markdown content.
         full
            Include all document fields.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerknowledge/v1 API. The full documentation for
    this API can be found at: https://developers.google.com/knowledge

NOTES
    These variants are also available:

        $ gcloud alpha developer-knowledge documents describe

        $ gcloud beta developer-knowledge documents describe
```

### gcloud developer-knowledge documents search-chunks

```text
NAME
    gcloud developer-knowledge documents search-chunks - search for developer
        knowledge across Google's developer documentation

SYNOPSIS
    gcloud developer-knowledge documents search-chunks --query=QUERY
        [--query-filter=QUERY_FILTER] [--filter=EXPRESSION]
        [--limit=LIMIT; default=5] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search for developer knowledge across Google's developer documentation.
    Return DocumentChunks based on the user's query.

    There may be many chunks from the same Document. To retrieve full
    documents, use gcloud alpha developer-knowledge documents describe with the
    DocumentChunk.parent returned in the search-chunks results.

EXAMPLES
    To search for document chunks answering a query:

        $ gcloud developer-knowledge documents search-chunks \
            --query="How to create a Cloud Storage bucket?"

    To search for document chunks filtered by data source:

        $ gcloud developer-knowledge documents search-chunks \
            --query="Cloud Functions deployment" \
            --query-filter='data_source = "docs.cloud.google.com"'

    To search with custom pagination:

        $ gcloud developer-knowledge documents search-chunks \
            --query="Compute Engine instances" --page-size=10 --limit=20

REQUIRED FLAGS
     --query=QUERY
        Raw query string provided by the user, such as "How to create a Cloud
        Storage bucket?".

FLAGS
     --query-filter=QUERY_FILTER
        Apply a strict filter to the search results. Supported filter fields:
        data_source, update_time, uri. Example: data_source =
        "docs.cloud.google.com".

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT; default=5
        Maximum number of resources to list. The default is 5. This flag
        interacts with other flags that are applied in this order: --flatten,
        --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerknowledge API. The full documentation for
    this API can be found at: https://developers.google.com/knowledge

GUIDANCE
    When searching for information, use search-chunks first to discover
    relevant document chunks, and then use describe on the chunk's parent to
    retrieve the full document if necessary.

NOTES
    These variants are also available:

        $ gcloud alpha developer-knowledge documents search-chunks

        $ gcloud beta developer-knowledge documents search-chunks
```

### gcloud beta developer-knowledge documents describe

```text
NAME
    gcloud beta developer-knowledge documents describe - retrieve a single
        document with its full Markdown content

SYNOPSIS
    gcloud beta developer-knowledge documents describe NAME
        [--view=VIEW; default="content"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta developer-knowledge documents search-chunks

```text
NAME
    gcloud beta developer-knowledge documents search-chunks - search for
        developer knowledge across Google's developer documentation

SYNOPSIS
    gcloud beta developer-knowledge documents search-chunks --query=QUERY
        [--query-filter=QUERY_FILTER] [--filter=EXPRESSION]
        [--limit=LIMIT; default=5] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-knowledge documents describe

```text
NAME
    gcloud alpha developer-knowledge documents describe - retrieve a single
        document with its full Markdown content

SYNOPSIS
    gcloud alpha developer-knowledge documents describe NAME
        [--view=VIEW; default="content"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-knowledge documents search-chunks

```text
NAME
    gcloud alpha developer-knowledge documents search-chunks - search for
        developer knowledge across Google's developer documentation

SYNOPSIS
    gcloud alpha developer-knowledge documents search-chunks --query=QUERY
        [--query-filter=QUERY_FILTER] [--filter=EXPRESSION]
        [--limit=LIMIT; default=5] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud developer-knowledge documents describe` | `NAME` | POSITIONAL ARGUMENTS | The resource name of the document to retrieve. |
| `gcloud developer-knowledge documents describe` | `--view=VIEW` | FLAGS | Specify which fields of the document are included in the response. Default: "content". |
| `gcloud developer-knowledge documents search-chunks` | `--query=QUERY` | REQUIRED FLAGS | Raw query string provided by the user, such as "How to create a Cloud Storage bucket?". |
| `gcloud developer-knowledge documents search-chunks` | `--query-filter=QUERY_FILTER` | FLAGS | Apply a strict filter to the search results. |
| `gcloud developer-knowledge documents search-chunks` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud developer-knowledge documents search-chunks` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. Default: 5. |
| `gcloud developer-knowledge documents search-chunks` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud developer-knowledge documents search-chunks` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-knowledge/documents (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
