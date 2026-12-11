---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/boundary
---

# gcloud apphub boundary

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apphub boundary describe

```text
NAME
    gcloud apphub boundary describe - show metadata for an App Hub boundary

SYNOPSIS
    gcloud apphub boundary describe [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for an App Hub boundary.

FLAGS
     Location resource - Location of the Boundary. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * Boundaries only support global location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * Boundaries only support global location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub boundary describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud apphub boundary describe \
    --project=PROJECT_ID
```

### gcloud apphub boundary update

```text
NAME
    gcloud apphub boundary update - update an App Hub boundary

SYNOPSIS
    gcloud apphub boundary update [--async] [--crm-node=CRM_NODE]
        [--location=LOCATION] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an App Hub boundary.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Update Boundary Options

     --crm-node=CRM_NODE
        The CRM node to associate with the boundary.

     Location resource - Location of the Boundary. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * Boundaries only support global location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * Boundaries only support global location.

     --request-id=REQUEST_ID
        An optional request ID to identify requests.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub boundary update
```

### gcloud alpha apphub boundary describe

```text
NAME
    gcloud alpha apphub boundary describe - show metadata for an App Hub
        boundary

SYNOPSIS
    gcloud alpha apphub boundary describe [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub boundary update

```text
NAME
    gcloud alpha apphub boundary update - update an App Hub boundary

SYNOPSIS
    gcloud alpha apphub boundary update [--async] [--crm-node=CRM_NODE]
        [--location=LOCATION] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apphub boundary describe` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apphub boundary update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apphub boundary update` | `--crm-node=CRM_NODE` | FLAGS | The CRM node to associate with the boundary. |
| `gcloud apphub boundary update` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apphub boundary update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud apphub boundary describe` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out.
- No example (not in the official docs): the help of `gcloud apphub boundary update` has no EXAMPLES in any release track on this page, and its SYNOPSIS has no required argument that names the resource to change (the resource is given with optional flags), so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/boundary (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
