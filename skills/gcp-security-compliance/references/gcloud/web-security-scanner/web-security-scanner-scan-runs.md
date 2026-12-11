---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/web-security-scanner/scan-runs
---

# gcloud web-security-scanner scan-runs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha web-security-scanner scan-runs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--scan-config=SCAN_CONFIG`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-runs describe - describe a scan run

SYNOPSIS
    gcloud alpha web-security-scanner scan-runs describe
        (SCAN_RUN : --scan-config=SCAN_CONFIG) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command describes the given scan run:

        $ gcloud alpha web-security-scanner scan-runs describe SCAN_RUN \
            --scan-config=SCAN_CONFIG \
            --project=PROJECT_ID
```

### gcloud alpha web-security-scanner scan-runs findings list

Adapted (not in the official docs): in this help text, the `list` example adds `--scan-config=SCAN_CONFIG`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-runs findings list - list all the
        findings for a given scan run

SYNOPSIS
    gcloud alpha web-security-scanner scan-runs findings list
        (SCAN_RUN : --scan-config=SCAN_CONFIG) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all the findings for a given scan run, run:

        $ gcloud alpha web-security-scanner scan-runs findings list SCAN_RUN \
            --scan-config=SCAN_CONFIG
```

### gcloud alpha web-security-scanner scan-runs list

```text
NAME
    gcloud alpha web-security-scanner scan-runs list - list scan runs for a
        scan config

SYNOPSIS
    gcloud alpha web-security-scanner scan-runs list --scan-config=SCAN_CONFIG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists scan runs for the given scan config:

        $ gcloud alpha web-security-scanner scan-runs list \
            --scan-config SCAN_CONFIG
```

### gcloud alpha web-security-scanner scan-runs list-crawled-urls

Adapted (not in the official docs): in this help text, the `list-crawled-urls` example adds `--scan-config=SCAN_CONFIG`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it), and its lead-in sentence says "list the crawled URLs of the specified scan run" in place of the help's "delete the specified scan config", a copy-paste error for this read-only command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-runs list-crawled-urls - list
        crawled URLs for a scan run

SYNOPSIS
    gcloud alpha web-security-scanner scan-runs list-crawled-urls
        (--scan-run=SCAN_RUN : --scan-config=SCAN_CONFIG) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following commands list the crawled URLs of the specified scan run:

        $ gcloud alpha web-security-scanner scan-runs list-crawled-urls \
            --scan-run=SCAN_RUN \
            --scan-config=SCAN_CONFIG

        $ gcloud alpha web-security-scanner scan-runs list-crawled-urls \
            --scan-run=SCAN_RUN_ID --scan-config=SCAN_CONFIG_ID \
            --project=testProject --limit=5
```

### gcloud alpha web-security-scanner scan-runs start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-runs start - start a scan run for a
        scan config

SYNOPSIS
    gcloud alpha web-security-scanner scan-runs start SCAN_CONFIG
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command starts a scan run for the given scan config:

        $ gcloud alpha web-security-scanner scan-runs start SCAN_CONFIG \
            --project=PROJECT_ID
```

### gcloud alpha web-security-scanner scan-runs stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder, and adds `--scan-config=SCAN_CONFIG`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-runs stop - stop a scan run

SYNOPSIS
    gcloud alpha web-security-scanner scan-runs stop
        (SCAN_RUN : --scan-config=SCAN_CONFIG) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command stops the given scan run:

        $ gcloud alpha web-security-scanner scan-runs stop SCAN_RUN \
            --project=PROJECT_ID \
            --scan-config=SCAN_CONFIG
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha web-security-scanner scan-runs describe` | `SCAN_RUN` | POSITIONAL ARGUMENTS | ID of the scan run or fully qualified identifier for the scan run. |
| `gcloud alpha web-security-scanner scan-runs describe` | `--scan-config=SCAN_CONFIG` | POSITIONAL ARGUMENTS | The ID of a Scan Config. |
| `gcloud alpha web-security-scanner scan-runs findings list` | `SCAN_RUN` | POSITIONAL ARGUMENTS | ID of the scan\_run or fully qualified identifier for the scan\_run. |
| `gcloud alpha web-security-scanner scan-runs findings list` | `--scan-config=SCAN_CONFIG` | POSITIONAL ARGUMENTS | The ID of a Scan Config. |
| `gcloud alpha web-security-scanner scan-runs findings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha web-security-scanner scan-runs findings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha web-security-scanner scan-runs findings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha web-security-scanner scan-runs findings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha web-security-scanner scan-runs findings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha web-security-scanner scan-runs list` | `--scan-config=SCAN_CONFIG` | REQUIRED FLAGS | ID of the scan config or fully qualified identifier for the scan config. |
| `gcloud alpha web-security-scanner scan-runs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha web-security-scanner scan-runs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha web-security-scanner scan-runs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha web-security-scanner scan-runs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha web-security-scanner scan-runs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha web-security-scanner scan-runs list-crawled-urls` | `--scan-run=SCAN_RUN` | REQUIRED FLAGS | ID of the scan run or fully qualified identifier for the scan run. |
| `gcloud alpha web-security-scanner scan-runs list-crawled-urls` | `--scan-config=SCAN_CONFIG` | REQUIRED FLAGS | The ID of a Scan Config. |
| `gcloud alpha web-security-scanner scan-runs list-crawled-urls` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha web-security-scanner scan-runs list-crawled-urls` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha web-security-scanner scan-runs list-crawled-urls` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha web-security-scanner scan-runs list-crawled-urls` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha web-security-scanner scan-runs start` | `SCAN_CONFIG` | POSITIONAL ARGUMENTS | ID of the scan config or fully qualified identifier for the scan config. |
| `gcloud alpha web-security-scanner scan-runs stop` | `SCAN_RUN` | POSITIONAL ARGUMENTS | ID of the scan run or fully qualified identifier for the scan run. |
| `gcloud alpha web-security-scanner scan-runs stop` | `--scan-config=SCAN_CONFIG` | POSITIONAL ARGUMENTS | The ID of a Scan Config. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `start` / `stop` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--scan-config` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--scan-config=SCAN_CONFIG`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--scan-config` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--scan-config=SCAN_CONFIG`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--scan-config`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--scan-config=SCAN_CONFIG` and leave the project as the help gives it. The `list-crawled-urls` help text introduces its examples with "The following commands delete the specified scan config:" although the command only lists URLs; the lead-in here says it lists the crawled URLs of the specified scan run, and the `describe` example that differed from the other only in flag order is shown once.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/web-security-scanner/scan-runs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
