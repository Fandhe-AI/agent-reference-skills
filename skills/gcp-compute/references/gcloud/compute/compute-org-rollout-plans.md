---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/org-rollout-plans
---

# gcloud compute org-rollout-plans

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute org-rollout-plans create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`NAME_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute org-rollout-plans create - create an organization
        rollout plan

SYNOPSIS
    gcloud beta compute org-rollout-plans create
        (NAME : --organization=ORGANIZATION) --waves-from-file=WAVES_FROM_FILE
        [--description=DESCRIPTION]
        [--location-scope=LOCATION_SCOPE; default="ZONAL"]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an organization rollout plan named NAME_ID from a
    wave definition file named waves.json under organization ORGANIZATION_ID, run:

        $ gcloud beta compute org-rollout-plans create NAME_ID \
            --organization=ORGANIZATION_ID --waves-from-file=waves.json
```

### gcloud beta compute org-rollout-plans delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`NAME_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute org-rollout-plans delete - delete an organization
        rollout plan

SYNOPSIS
    gcloud beta compute org-rollout-plans delete
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an organization rollout plan named 'NAME_ID' in
    organization 'ORGANIZATION_ID', run:

        $ gcloud beta compute org-rollout-plans delete NAME_ID \
            --organization=ORGANIZATION_ID
```

### gcloud beta compute org-rollout-plans describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`NAME_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same organization and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute org-rollout-plans describe - describe an organization
        rollout plan

SYNOPSIS
    gcloud beta compute org-rollout-plans describe
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an organization rollout plan named 'NAME_ID' in
    organization 'ORGANIZATION_ID', run:

        $ gcloud beta compute org-rollout-plans describe \
            NAME_ID --organization=ORGANIZATION_ID
```

### gcloud beta compute org-rollout-plans list

```text
NAME
    gcloud beta compute org-rollout-plans list - list Google Compute Engine
        Organization Rollout Plans

SYNOPSIS
    gcloud beta compute org-rollout-plans list --organization=ORGANIZATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all organization rollout plans in organization '123456789', run:

        $ gcloud beta compute org-rollout-plans list --organization=123456789
```

### gcloud alpha compute org-rollout-plans create

```text
NAME
    gcloud alpha compute org-rollout-plans create - create an organization
        rollout plan

SYNOPSIS
    gcloud alpha compute org-rollout-plans create
        (NAME : --organization=ORGANIZATION) --waves-from-file=WAVES_FROM_FILE
        [--description=DESCRIPTION]
        [--location-scope=LOCATION_SCOPE; default="ZONAL"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-rollout-plans delete

```text
NAME
    gcloud alpha compute org-rollout-plans delete - delete an organization
        rollout plan

SYNOPSIS
    gcloud alpha compute org-rollout-plans delete
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-rollout-plans describe

```text
NAME
    gcloud alpha compute org-rollout-plans describe - describe an organization
        rollout plan

SYNOPSIS
    gcloud alpha compute org-rollout-plans describe
        (NAME : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-rollout-plans list

```text
NAME
    gcloud alpha compute org-rollout-plans list - list Google Compute Engine
        Organization Rollout Plans

SYNOPSIS
    gcloud alpha compute org-rollout-plans list --organization=ORGANIZATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute org-rollout-plans create` | `NAME` | POSITIONAL ARGUMENTS | ID of the organization rollout plan or fully qualified identifier for the organization rollout plan. |
| `gcloud beta compute org-rollout-plans create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollout-plans create` | `--waves-from-file=WAVES_FROM_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file containing the wave definitions for the organization rollout plan. |
| `gcloud beta compute org-rollout-plans create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of this organization rollout plan. |
| `gcloud beta compute org-rollout-plans create` | `--location-scope=LOCATION_SCOPE` | OPTIONAL FLAGS | The location scope of the organization rollout plan. Default: "ZONAL". |
| `gcloud beta compute org-rollout-plans delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the organization rollout plan or fully qualified identifier for the organization rollout plan. |
| `gcloud beta compute org-rollout-plans delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollout-plans describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the organization rollout plan or fully qualified identifier for the organization rollout plan. |
| `gcloud beta compute org-rollout-plans describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollout-plans list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The Google Cloud organization ID. |
| `gcloud beta compute org-rollout-plans list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta compute org-rollout-plans list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta compute org-rollout-plans list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta compute org-rollout-plans list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta compute org-rollout-plans list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that name resources): the `create` / `delete` / `describe` examples in `gcloud help` name an organization and a resource with valid-looking IDs (such as `123456789` or a real-looking name), so a copied command could act on a same-named resource in an organization you can access; the examples here use the placeholders `NAME_ID` and `ORGANIZATION_ID` (also in the descriptions). Organization-scoped commands take `--organization`, so no `--project` is added. For checking a resource before a change, give the `describe` example the same organization and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/org-rollout-plans (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
