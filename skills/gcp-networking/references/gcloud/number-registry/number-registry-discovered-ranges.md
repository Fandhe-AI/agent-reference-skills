---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/discovered-ranges
---

# gcloud number-registry discovered-ranges

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha number-registry discovered-ranges describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISCOVERED_RANGE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry discovered-ranges describe - gets details of a
        single discovered range resource

SYNOPSIS
    gcloud alpha number-registry discovered-ranges describe
        (DISCOVERED_RANGE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a single discovered range DISCOVERED_RANGE_ID run:

        $ gcloud alpha number-registry discovered-ranges describe \
            DISCOVERED_RANGE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry discovered-ranges find-free-ip-ranges

Adapted (not in the official docs): in this help text, the `find-free-ip-ranges` example names the target project with the `PROJECT_ID` placeholder, and joins the wrapped command line (the help text has a backslash followed by spaces); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry discovered-ranges find-free-ip-ranges - find
        free IP ranges in a discovered range

SYNOPSIS
    gcloud alpha number-registry discovered-ranges find-free-ip-ranges
        (DISCOVERED_RANGE : --location=LOCATION)
        --cidr-prefix-length=CIDR_PREFIX_LENGTH [--range-count=RANGE_COUNT]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To find free IP ranges in a discovered range my-discovered-range run:

    $ gcloud alpha number-registry discovered-ranges find-free-ip-ranges \
        my-discovered-range --location=global \
        --cidr-prefix-length=24 --range-count=1 \
        --project=PROJECT_ID
```

### gcloud alpha number-registry discovered-ranges list

```text
NAME
    gcloud alpha number-registry discovered-ranges list - list discovered range
        resources

SYNOPSIS
    gcloud alpha number-registry discovered-ranges list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all discovered ranges run:

        $ gcloud alpha number-registry discovered-ranges list \
            --location=global
```

### gcloud alpha number-registry discovered-ranges show-utilization

```text
NAME
    gcloud alpha number-registry discovered-ranges show-utilization - show
        utilization of a discovered range

SYNOPSIS
    gcloud alpha number-registry discovered-ranges show-utilization
        (DISCOVERED_RANGE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To show the utilization of a discovered range my-discovered-range run:

        $ gcloud alpha number-registry discovered-ranges show-utilization \
            my-discovered-range --location=global
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha number-registry discovered-ranges describe` | `DISCOVERED_RANGE` | POSITIONAL ARGUMENTS | ID of the discoveredRange or fully qualified identifier for the discoveredRange. |
| `gcloud alpha number-registry discovered-ranges describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the discoveredRange resource. |
| `gcloud alpha number-registry discovered-ranges find-free-ip-ranges` | `DISCOVERED_RANGE` | POSITIONAL ARGUMENTS | ID of the discoveredRange or fully qualified identifier for the discoveredRange. |
| `gcloud alpha number-registry discovered-ranges find-free-ip-ranges` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the discoveredRange resource. |
| `gcloud alpha number-registry discovered-ranges find-free-ip-ranges` | `--cidr-prefix-length=CIDR_PREFIX_LENGTH` | REQUIRED FLAGS | The prefix length of the free IP ranges to find. |
| `gcloud alpha number-registry discovered-ranges find-free-ip-ranges` | `--range-count=RANGE_COUNT` | OPTIONAL FLAGS | The number of free IP ranges to find. |
| `gcloud alpha number-registry discovered-ranges find-free-ip-ranges` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry discovered-ranges list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry discovered-ranges list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha number-registry discovered-ranges list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha number-registry discovered-ranges list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha number-registry discovered-ranges list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha number-registry discovered-ranges list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha number-registry discovered-ranges show-utilization` | `DISCOVERED_RANGE` | POSITIONAL ARGUMENTS | ID of the discoveredRange or fully qualified identifier for the discoveredRange. |
| `gcloud alpha number-registry discovered-ranges show-utilization` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the discoveredRange resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `find-free-ip-ranges` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/discovered-ranges (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
