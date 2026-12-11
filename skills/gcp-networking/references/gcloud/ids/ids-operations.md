---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ids/operations
---

# gcloud ids operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha ids operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OPERATION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the fully qualified example uses `operations/OPERATION_ID` in place of `endpoints/OPERATION_ID` (see Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha ids operations cancel - cancel a Cloud IDS operation

SYNOPSIS
    gcloud alpha ids operations cancel (OPERATION : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel an operation called OPERATION_ID in project PROJECT_ID and zone
    us-central1-a, run:

        $ gcloud alpha ids operations cancel OPERATION_ID \
            --project=PROJECT_ID --zone=us-central1-a

    OR

        $ gcloud alpha ids operations cancel \
            projects/PROJECT_ID/locations/us-central1-a/operations/OPERATION_ID
```

### gcloud alpha ids operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OPERATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha ids operations describe - describe a Cloud IDS operation

SYNOPSIS
    gcloud alpha ids operations describe (OPERATION : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a description of an operation called OPERATION_ID in project
    PROJECT_ID and zone us-central1-a, run:

        $ gcloud alpha ids operations describe OPERATION_ID \
            --project=PROJECT_ID --zone=us-central1-a

    OR

        $ gcloud alpha ids operations describe \
            projects/PROJECT_ID/locations/us-central1-a/operations/OPERATION_ID
```

### gcloud alpha ids operations list

```text
NAME
    gcloud alpha ids operations list - list Cloud IDS operations

SYNOPSIS
    gcloud alpha ids operations list [--project=PROJECT_ID]
        [--zone=ZONE; default="-"] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
        $ gcloud alpha ids operations list --project=my-project

    The project is automatically read from the core/project property if it is
    defined.
```

### gcloud alpha ids operations wait

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha ids operations wait - wait for a Cloud IDS operation to
        complete

SYNOPSIS
    gcloud alpha ids operations wait (OPERATION : --zone=ZONE)
        [--max-wait=MAX_WAIT; default="60m"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a description of an operation called my-operation in project
    my-project and zone us-central1-a, run:

        $ gcloud alpha ids operations wait my-operation \
            --project=my-project --zone=us-central1-a

    OR

        $ gcloud alpha ids operations wait \
            projects/myproject/locations/us-central1-a/operations/my-operation
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha ids operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha ids operations cancel` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the operation. |
| `gcloud alpha ids operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha ids operations describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the operation. |
| `gcloud alpha ids operations list` | `--project=PROJECT_ID` | COMMONLY USED FLAGS | The Google Cloud project ID to use for this invocation. |
| `gcloud alpha ids operations list` | `--zone=ZONE` | FLAGS | The zone of an operation. Default: "-". |
| `gcloud alpha ids operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha ids operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha ids operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha ids operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha ids operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha ids operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha ids operations wait` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the operation. |
| `gcloud alpha ids operations wait` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "60m". |

## Notes

- Corrected from the official docs: the fully qualified `gcloud alpha ids operations cancel` example in `gcloud help` (alpha, retrieved 2026-12-01) names the resource `projects/PROJECT_ID/locations/us-central1-a/endpoints/OPERATION_ID`; an operation is `.../operations/OPERATION_ID`, as in the `describe` and `wait` examples on this page, so the example here uses `operations`.
- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`OPERATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ids/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
