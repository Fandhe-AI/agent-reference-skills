---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/org-rollouts
---

# gcloud compute org-rollouts

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute org-rollouts cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the existing resources with placeholders (`NAME_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute org-rollouts cancel - cancel an organization rollout

SYNOPSIS
    gcloud beta compute org-rollouts cancel
        (NAME : --organization=ORGANIZATION) [--rollback]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel an organization rollout named 'NAME_ID' in organization
    'ORGANIZATION_ID', run:

        $ gcloud beta compute org-rollouts cancel NAME_ID \
            --organization=ORGANIZATION_ID
```

### gcloud beta compute org-rollouts delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`NAME_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute org-rollouts delete - delete an organization rollout

SYNOPSIS
    gcloud beta compute org-rollouts delete
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an organization rollout named 'NAME_ID' in organization
    'ORGANIZATION_ID', run:

        $ gcloud beta compute org-rollouts delete NAME_ID \
            --organization=ORGANIZATION_ID
```

### gcloud beta compute org-rollouts describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`NAME_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same organization and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute org-rollouts describe - describe an organization
        rollout

SYNOPSIS
    gcloud beta compute org-rollouts describe
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an organization rollout named 'NAME_ID' in organization
    'ORGANIZATION_ID', run:

        $ gcloud beta compute org-rollouts describe NAME_ID \
            --organization=ORGANIZATION_ID
```

### gcloud beta compute org-rollouts list

```text
NAME
    gcloud beta compute org-rollouts list - list Google Compute Engine
        Organization Rollouts

SYNOPSIS
    gcloud beta compute org-rollouts list --organization=ORGANIZATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all organization rollouts in organization '123456789', run:

        $ gcloud beta compute org-rollouts list --organization=123456789
```

### gcloud alpha compute org-rollouts advance

Adapted (not in the official docs): in this help text, the `advance` example names the existing resources with placeholders (`NAME_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute org-rollouts advance - advance an organization rollout

SYNOPSIS
    gcloud alpha compute org-rollouts advance
        (NAME : --organization=ORGANIZATION)
        --current-wave-number=CURRENT_WAVE_NUMBER [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To advance an organization rollout named 'NAME_ID' in organization
    'ORGANIZATION_ID' from wave 2 to the next wave, run:

        $ gcloud alpha compute org-rollouts advance NAME_ID \
            --organization=ORGANIZATION_ID --current-wave-number=2
```

### gcloud alpha compute org-rollouts cancel

```text
NAME
    gcloud alpha compute org-rollouts cancel - cancel an organization rollout

SYNOPSIS
    gcloud alpha compute org-rollouts cancel
        (NAME : --organization=ORGANIZATION) [--rollback]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-rollouts delete

```text
NAME
    gcloud alpha compute org-rollouts delete - delete an organization rollout

SYNOPSIS
    gcloud alpha compute org-rollouts delete
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-rollouts describe

```text
NAME
    gcloud alpha compute org-rollouts describe - describe an organization
        rollout

SYNOPSIS
    gcloud alpha compute org-rollouts describe
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-rollouts list

```text
NAME
    gcloud alpha compute org-rollouts list - list Google Compute Engine
        Organization Rollouts

SYNOPSIS
    gcloud alpha compute org-rollouts list --organization=ORGANIZATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute org-rollouts cancel` | `NAME` | POSITIONAL ARGUMENTS | ID of the organization rollout or fully qualified identifier for the organization rollout. |
| `gcloud beta compute org-rollouts cancel` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollouts cancel` | `--rollback` | FLAGS | If true, then the ongoing organization rollout must be rolled back. |
| `gcloud beta compute org-rollouts delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the organization rollout or fully qualified identifier for the organization rollout. |
| `gcloud beta compute org-rollouts delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollouts describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the organization rollout or fully qualified identifier for the organization rollout. |
| `gcloud beta compute org-rollouts describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollouts list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollouts list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta compute org-rollouts list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta compute org-rollouts list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta compute org-rollouts list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta compute org-rollouts list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha compute org-rollouts advance` | `NAME` | POSITIONAL ARGUMENTS | ID of the organization rollout or fully qualified identifier for the organization rollout. |
| `gcloud alpha compute org-rollouts advance` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud alpha compute org-rollouts advance` | `--current-wave-number=CURRENT_WAVE_NUMBER` | REQUIRED FLAGS | Wave number of the current wave to be used for advancing the rollout. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that name resources): the `advance` / `cancel` / `delete` / `describe` examples in `gcloud help` name an organization and a resource with valid-looking IDs (such as `123456789` or a real-looking name), so a copied command could act on a same-named resource in an organization you can access; the examples here use the placeholders `NAME_ID` and `ORGANIZATION_ID` (also in the descriptions). Organization-scoped commands take `--organization`, so no `--project` is added. For checking a resource before a change, give the `describe` example the same organization and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/org-rollouts (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
