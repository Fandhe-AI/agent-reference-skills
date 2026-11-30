---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/apigee/operations
---

# gcloud apigee operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta apigee operations describe

```text
NAME
    gcloud beta apigee operations describe - describe an Apigee long running
        operation

SYNOPSIS
    gcloud beta apigee operations describe
        (OPERATION : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an operation with UUID e267d2c8-04f4-0000-b890-a241de823b0e
    given that its matching Cloud Platform project has been set in gcloud
    settings, run:

        $ gcloud beta apigee operations describe \
          e267d2c8-04f4-0000-b890-a241de823b0e

    To describe an operation with UUID e267d2c8-04f4-0000-b890-a241de823b0e
    within an organization named my-org, formatted as JSON, run:

        $ gcloud beta apigee operations describe \
          e267d2c8-04f4-0000-b890-a241de823b0e --organization=my-org \
          --format=json
```

### gcloud beta apigee operations list

```text
NAME
    gcloud beta apigee operations list - list Apigee long running operations

SYNOPSIS
    gcloud beta apigee operations list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all operations for the active Cloud Platform project, run:

        $ gcloud beta apigee operations list

    To list all in-progress operations in an Apigee organization called my-org,
    formatted as a JSON array, run:

        $ gcloud beta apigee operations list --organization=my-org \
          --filter="metadata.state=IN_PROGRESS" --format=json
```

### gcloud alpha apigee operations describe

```text
NAME
    gcloud alpha apigee operations describe - describe an Apigee long running
        operation

SYNOPSIS
    gcloud alpha apigee operations describe
        (OPERATION : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee operations list

```text
NAME
    gcloud alpha apigee operations list - list Apigee long running operations

SYNOPSIS
    gcloud alpha apigee operations list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta apigee operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta apigee operations describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the operation. |
| `gcloud beta apigee operations list` | `--organization=ORGANIZATION` | FLAGS | ID of the organization or fully qualified identifier for the organization. |
| `gcloud beta apigee operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta apigee operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta apigee operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta apigee operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta apigee operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/apigee/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
