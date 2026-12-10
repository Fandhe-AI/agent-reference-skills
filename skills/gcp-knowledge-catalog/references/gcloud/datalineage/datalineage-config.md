---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datalineage/config
---

# gcloud datalineage config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datalineage config describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage config describe - describe Data Lineage configuration

SYNOPSIS
    gcloud datalineage config describe
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the configuration for the current project, run:

        $ gcloud datalineage config describe \
            --project=PROJECT_ID

    To describe the configuration for the project PROJECT_ID, run:

        $ gcloud datalineage config describe --project=PROJECT_ID

    To describe the configuration for the folder FOLDER_ID, run:

        $ gcloud datalineage config describe --folder=FOLDER_ID \
            --project=PROJECT_ID

    To describe the configuration for the organization ORGANIZATION_ID, run:

        $ gcloud datalineage config describe --organization=ORGANIZATION_ID \
            --project=PROJECT_ID

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder ID.

       --organization=ORGANIZATION
          Organization ID.

       --project=PROJECT
          Project ID or number. If none of --project, --folder, or
          --organization are provided, the current project will be used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha datalineage config describe

        $ gcloud beta datalineage config describe
```

### gcloud datalineage config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage config update - update Data Lineage configuration

SYNOPSIS
    gcloud datalineage config update --config=CONFIG
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the configuration for the current project using a JSON file
    ``my_config.json``, run:

        $ gcloud datalineage config update --config=my_config.json \
            --project=PROJECT_ID

    To update the configuration for the project ``my-project`` using an inline
    JSON string, run:

        $ gcloud datalineage config update --project=PROJECT_ID \
        --config='{"ingestion": {"rules":
        [{"integrationSelector": {"integration": "BIGQUERY"},
        "lineageEnablement": {"enabled": true}}]}}'

REQUIRED FLAGS
     --config=CONFIG
        Inline JSON/YAML config or path to a file containing it.

OPTIONAL FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder ID.

       --organization=ORGANIZATION
          Organization ID.

       --project=PROJECT
          Project ID or number. If none of --project, --folder, or
          --organization are provided, the current project will be used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha datalineage config update

        $ gcloud beta datalineage config update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud datalineage config update \
    --project=PROJECT_ID \
    --config='{"ingestion": {"rules": [{"integrationSelector": {"integration": "BIGQUERY"}, "lineageEnablement": {"enabled": true}}]}}'
```

### gcloud beta datalineage config describe

```text
NAME
    gcloud beta datalineage config describe - describe Data Lineage
        configuration

SYNOPSIS
    gcloud beta datalineage config describe
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage config update

```text
NAME
    gcloud beta datalineage config update - update Data Lineage configuration

SYNOPSIS
    gcloud beta datalineage config update --config=CONFIG
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage config describe

```text
NAME
    gcloud alpha datalineage config describe - describe Data Lineage
        configuration

SYNOPSIS
    gcloud alpha datalineage config describe
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage config update

```text
NAME
    gcloud alpha datalineage config update - update Data Lineage configuration

SYNOPSIS
    gcloud alpha datalineage config update --config=CONFIG
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datalineage config describe` | `--folder=FOLDER` | FLAGS | Folder ID. |
| `gcloud datalineage config describe` | `--organization=ORGANIZATION` | FLAGS | Organization ID. |
| `gcloud datalineage config describe` | `--project=PROJECT` | FLAGS | Project ID or number. |
| `gcloud datalineage config update` | `--config=CONFIG` | REQUIRED FLAGS | Inline JSON/YAML config or path to a file containing it. |
| `gcloud datalineage config update` | `--folder=FOLDER` | OPTIONAL FLAGS | Folder ID. |
| `gcloud datalineage config update` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization ID. |
| `gcloud datalineage config update` | `--project=PROJECT` | OPTIONAL FLAGS | Project ID or number. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datalineage/config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
