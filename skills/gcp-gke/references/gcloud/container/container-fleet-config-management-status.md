---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/fleet/config-management/status
---

# gcloud container fleet config-management status

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container fleet config-management status

Adapted (not in the official docs): in this help text, the `status` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container fleet config-management status - print the status of
        all clusters with Config Management enabled

SYNOPSIS
    gcloud beta container fleet config-management status [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Print the status of the Config Management feature:

        $ gcloud beta container fleet config-management status \
            --project=PROJECT_ID

      Name               Status  Last_Synced_Token  Sync_Branch  Last_Synced_Time               Policy_Controller  Hierarchy_Controller  Version  Upgrades  Synced_To_Fleet_Default
        managed-cluster  SYNCED  2945500b7f         acme         2020-03-23 11:12:31 -0700 PDT  NA                 NA                    1.18.3   auto      FLEET_DEFAULT_NOT_CONFIGURED

    View the status for the cluster named managed-cluster-a:

        $ gcloud beta container fleet config-management status \
            --flatten=acm_status \
            --filter="acm_status.name:managed-cluster-a" \
            --project=PROJECT_ID

    Use a regular expression to list status for multiple clusters:

        $ gcloud beta container fleet config-management status \
            --flatten=acm_status \
            --filter="acm_status.name ~ managed-cluster.*" \
            --project=PROJECT_ID

    List all clusters where current Config Sync Status is SYNCED:

        $ gcloud beta container fleet config-management status \
            --flatten=acm_status --filter="acm_status.config_sync:SYNCED" \
            --project=PROJECT_ID

    List all the clusters where sync_branch is v1 and current Config Sync
    Status is not SYNCED:

        $ gcloud beta container fleet config-management status \
            --flatten=acm_status \
            --filter="acm_status.sync_branch:v1 AND \
        -acm_status.config_sync:SYNCED" \
        --project=PROJECT_ID
```

### gcloud alpha container fleet config-management status

```text
NAME
    gcloud alpha container fleet config-management status - print the status of
        all clusters with Config Management enabled

SYNOPSIS
    gcloud alpha container fleet config-management status [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container fleet config-management status` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container fleet config-management status` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container fleet config-management status` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container fleet config-management status` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container fleet config-management status` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `status` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/fleet/config-management/status (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
