---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/boundary-configs
---

# gcloud resource-manager boundary-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager boundary-configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same resource ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager boundary-configs describe - describe a boundary
        configuration

SYNOPSIS
    gcloud resource-manager boundary-configs describe
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud resource-manager boundary-configs describe describes the boundary
    configuration under the specified organization or folder.

EXAMPLES
    To describe the boundary configuration in an organization with ID
    ORGANIZATION_ID, run:

        $ gcloud resource-manager boundary-configs describe \
            --organization=ORGANIZATION_ID

    To describe the boundary configuration in a folder with ID FOLDER_ID,
    run:

        $ gcloud resource-manager boundary-configs describe \
            --folder=FOLDER_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager boundary-configs describe

        $ gcloud beta resource-manager boundary-configs describe
```

### gcloud resource-manager boundary-configs update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources and the tag key's organization with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`, including `--tag-key=ORGANIZATION_ID/env` in place of the fixed ID `123456789012/env`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager boundary-configs update - update a boundary
        configuration

SYNOPSIS
    gcloud resource-manager boundary-configs update
        (--clear-tag-key | --tag-key=TAG_KEY)
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud resource-manager boundary-configs update updates the boundary
    configuration under the specified organization or folder.

EXAMPLES
    To update the tag key of the boundary configuration in an organization with
    ID ORGANIZATION_ID, run:

        $ gcloud resource-manager boundary-configs update \
            --organization=ORGANIZATION_ID --tag-key=ORGANIZATION_ID/env

    To update the tag key of the boundary configuration in a folder with ID
    FOLDER_ID, run:

        $ gcloud resource-manager boundary-configs update \
            --folder=FOLDER_ID --tag-key=ORGANIZATION_ID/env

    To clear the tag key of the boundary configuration in a folder with ID
    FOLDER_ID, run:

        $ gcloud resource-manager boundary-configs update \
            --folder=FOLDER_ID --clear-tag-key

REQUIRED FLAGS
     Exactly one of these must be specified:

       --clear-tag-key
          Clear the tag key from the boundary config.

       --tag-key=TAG_KEY
          The namespaced name of the tag key (e.g. 123456789012/env).

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        The etag of the boundary config.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager boundary-configs update

        $ gcloud beta resource-manager boundary-configs update
```

### gcloud beta resource-manager boundary-configs describe

```text
NAME
    gcloud beta resource-manager boundary-configs describe - describe a
        boundary configuration

SYNOPSIS
    gcloud beta resource-manager boundary-configs describe
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager boundary-configs update

```text
NAME
    gcloud beta resource-manager boundary-configs update - update a boundary
        configuration

SYNOPSIS
    gcloud beta resource-manager boundary-configs update
        (--clear-tag-key | --tag-key=TAG_KEY)
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager boundary-configs describe

```text
NAME
    gcloud alpha resource-manager boundary-configs describe - describe a
        boundary configuration

SYNOPSIS
    gcloud alpha resource-manager boundary-configs describe
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager boundary-configs update

```text
NAME
    gcloud alpha resource-manager boundary-configs update - update a boundary
        configuration

SYNOPSIS
    gcloud alpha resource-manager boundary-configs update
        (--clear-tag-key | --tag-key=TAG_KEY)
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager boundary-configs describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager boundary-configs describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager boundary-configs update` | `--clear-tag-key` | REQUIRED FLAGS | Clear the tag key from the boundary config. |
| `gcloud resource-manager boundary-configs update` | `--tag-key=TAG_KEY` | REQUIRED FLAGS | The namespaced name of the tag key (e.g. 123456789012/env). |
| `gcloud resource-manager boundary-configs update` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager boundary-configs update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager boundary-configs update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager boundary-configs update` | `--etag=ETAG` | OPTIONAL FLAGS | The etag of the boundary config. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use placeholders for resource IDs, for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same resource ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (update examples): the `update` examples in `gcloud help` name a fixed organization ID (`123456789012`) in `--tag-key`, so a copied command could act on a same-numbered organization you can access; the examples here use the `FOLDER_ID` / `ORGANIZATION_ID` placeholders for the target and `ORGANIZATION_ID/env` for the tag key's namespaced name. Replace them with your values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/boundary-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
