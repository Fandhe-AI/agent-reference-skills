---
source: https://docs.cloud.google.com/sdk/gcloud/reference/deployment-manager/types
---

# gcloud deployment-manager types

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud deployment-manager types list

```text
NAME
    gcloud deployment-manager types list - list types in a project

SYNOPSIS
    gcloud deployment-manager types list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Prints a list of the available resource types.

EXAMPLES
    To print out a list of all available type names, run:

        $ gcloud deployment-manager types list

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha deployment-manager types list

        $ gcloud beta deployment-manager types list
```

### gcloud beta deployment-manager types create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the name of the resource it creates with a placeholder (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager types create - create a type

SYNOPSIS
    gcloud beta deployment-manager types create NAME --template=TEMPLATE
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--status=STATUS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a new composite type, run:

        $ gcloud beta deployment-manager types create NAME_ID \
            --template=my-template.jinja --status=EXPERIMENTAL \
            --description="My type." \
            --project=PROJECT_ID
```

### gcloud beta deployment-manager types delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager types delete - delete a composite type

SYNOPSIS
    gcloud beta deployment-manager types delete NAME [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a composite type, run:

        $ gcloud beta deployment-manager types delete NAME_ID \
            --project=PROJECT_ID
```

### gcloud beta deployment-manager types describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager types describe - describe a type

SYNOPSIS
    gcloud beta deployment-manager types describe NAME --provider=PROVIDER
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To display information about a type provider type

        $ gcloud beta deployment-manager types describe NAME \
            --provider=PROVIDER \
            --project=PROJECT_ID

    If you want to see information for a composite type you can use

        $ gcloud beta deployment-manager types describe NAME \
            --provider=composite \
            --format="yaml[json-decode] (composite_type)" \
            --project=PROJECT_ID
```

### gcloud beta deployment-manager types list

```text
NAME
    gcloud beta deployment-manager types list - describe a type provider type

SYNOPSIS
    gcloud beta deployment-manager types list [--provider=PROVIDER]
        [--provider-project=PROVIDER_PROJECT] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deployment-manager types update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager types update - update a composite type

SYNOPSIS
    gcloud beta deployment-manager types update NAME [--async]
        [--description=DESCRIPTION] [--remove-labels=[KEY,...]]
        [--status=STATUS] [--update-labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a composite type, run:

        $ gcloud beta deployment-manager types update NAME_ID \
            --status=EXPERIMENTAL --description="My type." \
            --project=PROJECT_ID
```

### gcloud alpha deployment-manager types create

```text
NAME
    gcloud alpha deployment-manager types create - create a type

SYNOPSIS
    gcloud alpha deployment-manager types create NAME --template=TEMPLATE
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--status=STATUS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager types delete

```text
NAME
    gcloud alpha deployment-manager types delete - delete a composite type

SYNOPSIS
    gcloud alpha deployment-manager types delete NAME [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager types describe

```text
NAME
    gcloud alpha deployment-manager types describe - describe a type

SYNOPSIS
    gcloud alpha deployment-manager types describe NAME --provider=PROVIDER
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager types list

```text
NAME
    gcloud alpha deployment-manager types list - describe a type provider type

SYNOPSIS
    gcloud alpha deployment-manager types list [--provider=PROVIDER]
        [--provider-project=PROVIDER_PROJECT] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager types update

```text
NAME
    gcloud alpha deployment-manager types update - update a composite type

SYNOPSIS
    gcloud alpha deployment-manager types update NAME [--async]
        [--description=DESCRIPTION] [--remove-labels=[KEY,...]]
        [--status=STATUS] [--update-labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud deployment-manager types list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud deployment-manager types list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud deployment-manager types list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta deployment-manager types create` | `NAME` | POSITIONAL ARGUMENTS | Composite type name. |
| `gcloud beta deployment-manager types create` | `--template=TEMPLATE` | REQUIRED FLAGS | Path to a python or jinja file (local or via URL) that defines the composite type. |
| `gcloud beta deployment-manager types create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta deployment-manager types create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Optional description of the composite type. |
| `gcloud beta deployment-manager types create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta deployment-manager types create` | `--status=STATUS` | OPTIONAL FLAGS | Optional status for a composite type. |
| `gcloud beta deployment-manager types delete` | `NAME` | POSITIONAL ARGUMENTS | Composite type name. |
| `gcloud beta deployment-manager types delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta deployment-manager types describe` | `NAME` | POSITIONAL ARGUMENTS | Type name. |
| `gcloud beta deployment-manager types describe` | `--provider=PROVIDER` | REQUIRED FLAGS | Type provider name or its self-link. |
| `gcloud beta deployment-manager types update` | `NAME` | POSITIONAL ARGUMENTS | Composite type name. |
| `gcloud beta deployment-manager types update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta deployment-manager types update` | `--description=DESCRIPTION` | FLAGS | Optional description of the composite type. |
| `gcloud beta deployment-manager types update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud beta deployment-manager types update` | `--status=STATUS` | FLAGS | Optional status for a composite type. |
| `gcloud beta deployment-manager types update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`) are written as placeholders (`NAME_ID`), also in their descriptions. The name of the resource that the `create` example creates is also written as a placeholder (`NAME_ID`).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated: the Deployment Manager documentation says "Support for Google Cloud Deployment Manager was discontinued on April 1, 2026.", "After June 30, 2027, you won't be able to use the Deployment Manager service, and it will be turned down. All related APIs and functions will no longer be supported." and "As of June 30, 2026, new users are blocked from enabling Google Cloud Deployment Manager V2 API or creating their first deployment."; it recommends Infrastructure Manager (https://docs.cloud.google.com/deployment-manager/docs/deprecations, retrieved 2026-11-19).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/deployment-manager/types (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
