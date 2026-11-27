---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/operations
---

# gcloud data-fusion operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta data-fusion operations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OPERATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta data-fusion operations delete - delete a completed Data Fusion
        operation

SYNOPSIS
    gcloud beta data-fusion operations delete (OPERATION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete operation OPERATION_ID in project PROJECT_ID and location
    my-location, run:

        $ gcloud beta data-fusion operations delete OPERATION_ID \
            --project=PROJECT_ID --location=my-location
```

### gcloud beta data-fusion operations list

```text
NAME
    gcloud beta data-fusion operations list - lists instance operations

SYNOPSIS
    gcloud beta data-fusion operations list [--endpoint-mode=ENDPOINT_MODE]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list operations in project my-project and location my-location, run:

        $ gcloud beta data-fusion operations list --project=my-project \
            --location=my-location
```

### gcloud beta data-fusion operations wait

```text
NAME
    gcloud beta data-fusion operations wait - wait for asynchronous operation
        to complete

SYNOPSIS
    gcloud beta data-fusion operations wait (OPERATION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To wait for operation my-operation in project my-project and location
    my-location, run:

        $ gcloud beta data-fusion operations wait my-operation \
            --project=my-project --location=my-location
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta data-fusion operations delete` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta data-fusion operations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the operation. |
| `gcloud beta data-fusion operations delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion operations list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion operations list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta data-fusion operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta data-fusion operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta data-fusion operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta data-fusion operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta data-fusion operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta data-fusion operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud beta data-fusion operations wait` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the operation. |
| `gcloud beta data-fusion operations wait` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`OPERATION_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
