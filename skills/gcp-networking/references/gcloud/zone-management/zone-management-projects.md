---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/zone-management/projects
---

# gcloud zone-management projects

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha zone-management projects describe

```text
NAME
    gcloud alpha zone-management projects describe - describe zonal project

SYNOPSIS
    gcloud alpha zone-management projects describe
        (ZONAL_PROJECT
          : --location=LOCATION --organization=ORGANIZATION --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a zonal project test-zonal-project in zone test-zone in
    organization test-org and location us-central1, run:

        $ gcloud alpha zone-management projects describe \
            test-zonal-project --location=us-central1 --zone=test-zone \
            --organization=test-org
```

### gcloud alpha zone-management projects enable

```text
NAME
    gcloud alpha zone-management projects enable - enable zonal project

SYNOPSIS
    gcloud alpha zone-management projects enable ZONAL_PROJECT [--async]
        [--location=LOCATION] [--organization=ORGANIZATION] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enable a project called test-project in zone test-zone in organization
    test-org and location us-central1, run:

        $ gcloud alpha zone-management projects enable test-project \
            --location=us-central1 --zone=test-zone --organization=test-org
```

### gcloud alpha zone-management projects list

```text
NAME
    gcloud alpha zone-management projects list - list Zonal Projects

SYNOPSIS
    gcloud alpha zone-management projects list
        (--zone=ZONE : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list zonal projects in zone test-zone in organization test-org and
    location us-central1, run:

        $ gcloud alpha zone-management projects list \
            --location=us-central1 --zone=test-zone --organization=test-org
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha zone-management projects describe` | `ZONAL_PROJECT` | POSITIONAL ARGUMENTS | ID of the Zonal Project or fully qualified identifier for the Zonal Project. |
| `gcloud alpha zone-management projects describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud alpha zone-management projects describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization name. |
| `gcloud alpha zone-management projects describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Distributed Cloud Edge zone. |
| `gcloud alpha zone-management projects enable` | `ZONAL_PROJECT` | POSITIONAL ARGUMENTS | ID of the Zonal Project or fully qualified identifier for the Zonal Project. |
| `gcloud alpha zone-management projects enable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha zone-management projects enable` | `--location=LOCATION` | FLAGS | For resources \[location, zonal\_project, zone\], provides fallback value for resource location attribute. |
| `gcloud alpha zone-management projects enable` | `--organization=ORGANIZATION` | FLAGS | For resources \[location, organization, zonal\_project, zone\], provides fallback value for resource organization attribute. |
| `gcloud alpha zone-management projects enable` | `--zone=ZONE` | FLAGS | For resources \[zonal\_project, zone\], provides fallback value for resource zone attribute. |
| `gcloud alpha zone-management projects list` | `--zone=ZONE` | REQUIRED FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud alpha zone-management projects list` | `--location=LOCATION` | REQUIRED FLAGS | The location name. |
| `gcloud alpha zone-management projects list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization name. |
| `gcloud alpha zone-management projects list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha zone-management projects list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha zone-management projects list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha zone-management projects list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha zone-management projects list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/zone-management/projects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
