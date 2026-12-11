---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/attestations/list
---

# gcloud container binauthz attestations list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container binauthz attestations list

```text
NAME
    gcloud container binauthz attestations list - list Binary Authorization
        attestations

SYNOPSIS
    gcloud container binauthz attestations list [--artifact-url=ARTIFACT_URL]
        [--attestor=ATTESTOR : --attestor-project=ATTESTOR_PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists Binary Authorization attestations for your project.
    Command line flags specify which attestor and artifact to list the
    attestations for. If no attestor is specified, this lists all attestations
    in the project, which requires the containeranalysis.occurrences.get
    permission. If no artifact is specified, then this lists all URLs with
    associated occurrences.

EXAMPLES
    List the Occurrence messages for all attestations bound to the passed
    attestor:

        $ gcloud container binauthz attestations list \
          --attestor=projects/foo/attestor/bar

    List the Occurrence messages for all attestations for the passed
    artifact-url bound to the passed attestor:

        $ gcloud container binauthz attestations list \
          --attestor=projects/foo/attestors/bar \
          --artifact-url='gcr.io/foo/example-image@sha256:abcd'

FLAGS
     --artifact-url=ARTIFACT_URL
        Container URL. May be in the gcr.io/repository/image format, or may
        optionally contain the http or https scheme

     Attestor resource - The Attestor whose Container Analysis Note will be
     queried for attestations. Note that the caller must have the
     containeranalysis.notes.listOccurrences permission on the note being
     queried. The arguments in this group can be used to specify the attributes
     of this resource.

     --attestor=ATTESTOR
        ID of the attestor or fully qualified identifier for the attestor.

        To set the name attribute:
        * provide the argument --attestor on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --attestor-project=ATTESTOR_PROJECT
        Project ID of the Google Cloud project for the attestor.

        To set the project attribute:
        * provide the argument --attestor on the command line with a fully
          specified name;
        * provide the argument --attestor-project on the command line;
        * provide the argument --project on the command line;
        * set the property core/project.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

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

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container binauthz attestations list

        $ gcloud beta container binauthz attestations list
```

### gcloud beta container binauthz attestations list

```text
NAME
    gcloud beta container binauthz attestations list - list Binary
        Authorization attestations

SYNOPSIS
    gcloud beta container binauthz attestations list
        [--artifact-url=ARTIFACT_URL]
        [--attestor=ATTESTOR : --attestor-project=ATTESTOR_PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container binauthz attestations list

```text
NAME
    gcloud alpha container binauthz attestations list - list Binary
        Authorization attestations

SYNOPSIS
    gcloud alpha container binauthz attestations list
        [--artifact-url=ARTIFACT_URL]
        [--attestor=ATTESTOR : --attestor-project=ATTESTOR_PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container binauthz attestations list` | `--artifact-url=ARTIFACT_URL` | FLAGS | Container URL. |
| `gcloud container binauthz attestations list` | `--attestor=ATTESTOR` | FLAGS | ID of the attestor or fully qualified identifier for the attestor. |
| `gcloud container binauthz attestations list` | `--attestor-project=ATTESTOR_PROJECT` | FLAGS | Project ID of the Google Cloud project for the attestor. |
| `gcloud container binauthz attestations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container binauthz attestations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container binauthz attestations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container binauthz attestations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container binauthz attestations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/attestations/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
