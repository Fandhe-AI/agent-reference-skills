---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/groups
---

# gcloud services groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta services groups list-expanded-members

```text
NAME
    gcloud beta services groups list-expanded-members - list expanded members
        of a specific service and group

SYNOPSIS
    gcloud beta services groups list-expanded-members SERVICE GROUP
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=50] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    List expanded members of service my-service and group my-group:

        $ gcloud beta services groups list-expanded-members my-service \
            my-group

    List expanded members of service my-service and group my-group for a
    specific project '12345678':

        $ gcloud beta services groups list-expanded-members my-service \
             my-group --project=12345678
```

### gcloud beta services groups list-members

```text
NAME
    gcloud beta services groups list-members - list members of a specific
        service group

SYNOPSIS
    gcloud beta services groups list-members SERVICE GROUP
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=50] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    List members of service my-service and group my-group:

        $ gcloud beta services groups list-members my-service my-group

    List members of service my-service and group my-group for a specific
    project '12345678':

        $ gcloud beta services groups list-members my-service my-group \
             --project=12345678
```

### gcloud alpha services groups list-expanded-members

```text
NAME
    gcloud alpha services groups list-expanded-members - list expanded members
        of a specific service and group

SYNOPSIS
    gcloud alpha services groups list-expanded-members SERVICE GROUP
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=50] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services groups list-members

```text
NAME
    gcloud alpha services groups list-members - list members of a specific
        service group

SYNOPSIS
    gcloud alpha services groups list-members SERVICE GROUP
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=50] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta services groups list-expanded-members` | `SERVICE` | POSITIONAL ARGUMENTS | Name of the service. |
| `gcloud beta services groups list-expanded-members` | `GROUP` | POSITIONAL ARGUMENTS | Service group name, for example "dependencies". |
| `gcloud beta services groups list-expanded-members` | `--folder=FOLDER_ID` | FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud beta services groups list-expanded-members` | `--organization=ORGANIZATION_ID` | FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud beta services groups list-expanded-members` | `--project=PROJECT_ID` | FLAGS | The Google Cloud project ID to use for this invocation. |
| `gcloud beta services groups list-expanded-members` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta services groups list-expanded-members` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta services groups list-expanded-members` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 50. |
| `gcloud beta services groups list-expanded-members` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta services groups list-members` | `SERVICE` | POSITIONAL ARGUMENTS | Name of the service. |
| `gcloud beta services groups list-members` | `GROUP` | POSITIONAL ARGUMENTS | Service group name, for example "dependencies". |
| `gcloud beta services groups list-members` | `--folder=FOLDER_ID` | FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud beta services groups list-members` | `--organization=ORGANIZATION_ID` | FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud beta services groups list-members` | `--project=PROJECT_ID` | FLAGS | The Google Cloud project ID to use for this invocation. |
| `gcloud beta services groups list-members` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta services groups list-members` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta services groups list-members` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 50. |
| `gcloud beta services groups list-members` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
