---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/batch/resource-allowances
---

# gcloud batch resource-allowances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha batch resource-allowances create

Adapted (not in the official docs): in this help text, the `create` example spells the resource collection `resourceAllowances` (the help has the typo `resousrceAllowances`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha batch resource-allowances create - create a Batch resource
        allowance

SYNOPSIS
    gcloud alpha batch resource-allowances create
        [[RESOURCE_ALLOWANCE] --location=LOCATION] --config=PATH_TO_FILE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command submit a resource allowance with config.json sample
    config file projects/foo/locations/us-central1/resourceAllowances/bar:

        $ gcloud alpha batch resource-allowances create \
            projects/foo/locations/us-central1/resourceAllowances/bar \
            --config config.json
```

### gcloud alpha batch resource-allowances delete

```text
NAME
    gcloud alpha batch resource-allowances delete - delete a Batch resource
        allowance

SYNOPSIS
    gcloud alpha batch resource-allowances delete
        (RESOURCE_ALLOWANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the resource allowance with name
    projects/foo/locations/us-central1/resourceAllowances/bar, run:

        $ gcloud alpha batch resource-allowances delete \
            projects/foo/locations/us-central1/resourceAllowances/bar
```

### gcloud alpha batch resource-allowances describe

```text
NAME
    gcloud alpha batch resource-allowances describe - show details of a
        resource allowance

SYNOPSIS
    gcloud alpha batch resource-allowances describe
        (RESOURCE_ALLOWANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print details of the resource allowance with name
    projects/foo/locations/us-central1/resourceAllowances/bar, run:

        $ gcloud alpha batch resource-allowances describe \
            projects/foo/locations/us-central1/resourceAllowances/bar
```

### gcloud alpha batch resource-allowances list

```text
NAME
    gcloud alpha batch resource-allowances list - list resource allowances for
        a specified Batch project/location

SYNOPSIS
    gcloud alpha batch resource-allowances list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print all the resource allowances under all available locations for the
    default project, run:

        $ gcloud alpha batch resource-allowances list

    To print all the resource allowances under projects/location
    projects/foo/locations/us-central1, run:

        $ gcloud alpha batch resource-allowances list --project=foo \
            --location=us-central1
```

### gcloud alpha batch resource-allowances update

Adapted (not in the official docs): in this help text, the `update` example spells the resource collection `resourceAllowances` (the help has the typo `resousrceAllowances`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha batch resource-allowances update - update a Batch resource
        allowance

SYNOPSIS
    gcloud alpha batch resource-allowances update
        (RESOURCE_ALLOWANCE : --location=LOCATION) [--usage-limit=USAGE_LIMIT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command updates a resource allowance limit to 0
    projects/foo/locations/us-central1/resourceAllowances/bar:

        $ gcloud alpha batch resource-allowances update \
            projects/foo/locations/us-central1/resourceAllowances/bar \
            --usage-limit 0
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha batch resource-allowances create` | `[RESOURCE_ALLOWANCE]` | POSITIONAL ARGUMENTS | ID of the resourceAllowance or fully qualified identifier for the resourceAllowance. |
| `gcloud alpha batch resource-allowances create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the resourceAllowance. |
| `gcloud alpha batch resource-allowances create` | `--config=PATH_TO_FILE` | REQUIRED FLAGS | The config file of a resource allowance. |
| `gcloud alpha batch resource-allowances delete` | `RESOURCE_ALLOWANCE` | POSITIONAL ARGUMENTS | ID of the resourceAllowance or fully qualified identifier for the resourceAllowance. |
| `gcloud alpha batch resource-allowances delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the resourceAllowance. |
| `gcloud alpha batch resource-allowances describe` | `RESOURCE_ALLOWANCE` | POSITIONAL ARGUMENTS | ID of the resourceAllowance or fully qualified identifier for the resourceAllowance. |
| `gcloud alpha batch resource-allowances describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the resourceAllowance. |
| `gcloud alpha batch resource-allowances list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha batch resource-allowances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha batch resource-allowances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha batch resource-allowances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha batch resource-allowances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha batch resource-allowances update` | `RESOURCE_ALLOWANCE` | POSITIONAL ARGUMENTS | ID of the resourceAllowance or fully qualified identifier for the resourceAllowance. |
| `gcloud alpha batch resource-allowances update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the resourceAllowance. |
| `gcloud alpha batch resource-allowances update` | `--usage-limit=USAGE_LIMIT` | FLAGS | Limit value of a UsageResourceAllowance within its one duration. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Corrected from the official docs: the `create` and `update` examples in `gcloud help` spell the collection in the resource name `resousrceAllowances`, which does not match the `resourceAllowances` of the other examples on this page and of the Batch resource name (`projects/PROJECT/locations/LOCATION/resourceAllowances/ID`), so a copied command fails to parse; the examples here use `resourceAllowances` (Adapted).
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/batch/resource-allowances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
