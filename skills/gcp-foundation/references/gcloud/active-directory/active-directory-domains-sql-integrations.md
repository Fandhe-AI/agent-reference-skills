---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/active-directory/domains/sql-integrations
---

# gcloud active-directory domains sql-integrations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta active-directory domains sql-integrations describe

```text
NAME
    gcloud beta active-directory domains sql-integrations describe - describe a
        Cloud SQL integration against a Managed Microsoft AD domain

SYNOPSIS
    gcloud beta active-directory domains sql-integrations describe
        (SQL_INTEGRATION : --domain=DOMAIN) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Cloud SQL integration with the ID my-integration under the
    managed AD domain my-domain, run:

        $ gcloud beta active-directory domains sql-integrations describe \
            my-integration --domain=my-domain --project=my-project
```

### gcloud beta active-directory domains sql-integrations list

```text
NAME
    gcloud beta active-directory domains sql-integrations list - list Cloud SQL
        Integrations for a Managed Microsoft AD domain

SYNOPSIS
    gcloud beta active-directory domains sql-integrations list --domain=DOMAIN
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists all Cloud SQL integrations in the my-domain.com
    domain created        in the `my-project` project.

        $ gcloud beta active-directory domains sql-integrations list \
          --project=my-project --domain=my-domain.com
```

### gcloud alpha active-directory domains sql-integrations describe

```text
NAME
    gcloud alpha active-directory domains sql-integrations describe - describe
        a Cloud SQL integration against a Managed Microsoft AD domain

SYNOPSIS
    gcloud alpha active-directory domains sql-integrations describe
        (SQL_INTEGRATION : --domain=DOMAIN) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory domains sql-integrations list

```text
NAME
    gcloud alpha active-directory domains sql-integrations list - list Cloud
        SQL Integrations for a Managed Microsoft AD domain

SYNOPSIS
    gcloud alpha active-directory domains sql-integrations list --domain=DOMAIN
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta active-directory domains sql-integrations describe` | `SQL_INTEGRATION` | POSITIONAL ARGUMENTS | ID of the SQL integration or fully qualified identifier for the SQL integration. |
| `gcloud beta active-directory domains sql-integrations describe` | `--domain=DOMAIN` | POSITIONAL ARGUMENTS | The fully-qualified domain name of the Microsoft Active Directory domain. |
| `gcloud beta active-directory domains sql-integrations list` | `--domain=DOMAIN` | REQUIRED FLAGS | ID of the domain or fully qualified identifier for the domain. |
| `gcloud beta active-directory domains sql-integrations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta active-directory domains sql-integrations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta active-directory domains sql-integrations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta active-directory domains sql-integrations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta active-directory domains sql-integrations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/active-directory/domains/sql-integrations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
