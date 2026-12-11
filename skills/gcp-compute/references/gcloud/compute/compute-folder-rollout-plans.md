---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/folder-rollout-plans
---

# gcloud compute folder-rollout-plans

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute folder-rollout-plans create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`FOLDER_ID`, `NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute folder-rollout-plans create - create a folder rollout
        plan

SYNOPSIS
    gcloud alpha compute folder-rollout-plans create (NAME : --folder=FOLDER)
        --waves-from-file=WAVES_FROM_FILE [--description=DESCRIPTION]
        [--location-scope=LOCATION_SCOPE; default="ZONAL"]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a folder rollout plan named NAME_ID from a wave
    definition file named waves.json under folder FOLDER_ID, run:

        $ gcloud alpha compute folder-rollout-plans create \
            NAME_ID --folder=FOLDER_ID \
            --waves-from-file=waves.json
```

### gcloud alpha compute folder-rollout-plans delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`FOLDER_ID`, `NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute folder-rollout-plans delete - delete a folder rollout
        plan

SYNOPSIS
    gcloud alpha compute folder-rollout-plans delete (NAME : --folder=FOLDER)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a folder rollout plan named 'NAME_ID' in folder
    'FOLDER_ID', run:

        $ gcloud alpha compute folder-rollout-plans delete \
            NAME_ID --folder=FOLDER_ID
```

### gcloud alpha compute folder-rollout-plans describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`FOLDER_ID`, `NAME_ID`), for checking a resource before a change (give it the same folder and name as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute folder-rollout-plans describe - describe a folder
        rollout plan

SYNOPSIS
    gcloud alpha compute folder-rollout-plans describe (NAME : --folder=FOLDER)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a folder rollout plan named 'NAME_ID' in folder
    'FOLDER_ID', run:

        $ gcloud alpha compute folder-rollout-plans describe \
            NAME_ID --folder=FOLDER_ID
```

### gcloud alpha compute folder-rollout-plans list

```text
NAME
    gcloud alpha compute folder-rollout-plans list - list Google Compute Engine
        Folder Rollout Plans

SYNOPSIS
    gcloud alpha compute folder-rollout-plans list --folder=FOLDER
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all folder rollout plans in folder '123456789', run:

        $ gcloud alpha compute folder-rollout-plans list --folder=123456789
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute folder-rollout-plans create` | `NAME` | POSITIONAL ARGUMENTS | ID of the folder rollout plan or fully qualified identifier for the folder rollout plan. |
| `gcloud alpha compute folder-rollout-plans create` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollout-plans create` | `--waves-from-file=WAVES_FROM_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file containing the wave definitions for the folder rollout plan. |
| `gcloud alpha compute folder-rollout-plans create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of this folder rollout plan. |
| `gcloud alpha compute folder-rollout-plans create` | `--location-scope=LOCATION_SCOPE` | OPTIONAL FLAGS | The location scope of the folder rollout plan. Default: "ZONAL". |
| `gcloud alpha compute folder-rollout-plans delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the folder rollout plan or fully qualified identifier for the folder rollout plan. |
| `gcloud alpha compute folder-rollout-plans delete` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollout-plans describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the folder rollout plan or fully qualified identifier for the folder rollout plan. |
| `gcloud alpha compute folder-rollout-plans describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollout-plans list` | `--folder=FOLDER` | REQUIRED FLAGS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollout-plans list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute folder-rollout-plans list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute folder-rollout-plans list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute folder-rollout-plans list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute folder-rollout-plans list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a folder and a rollout with fixed IDs or names, so a copied command could act on a resource with the same ID or name that you can access; the examples here write them as placeholders (`FOLDER_ID`, `NAME_ID`), also in their descriptions. Folder rollout resources are addressed by name and `--folder`, not by project, so these examples do not use `--project`. Replace the placeholders with your values, and check the target first with the `describe` command of the same group.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` example here uses placeholders for resource IDs, for checking a resource before a change. The example in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same folder and name as the change. Other read-only examples keep the values as the help gives them.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/folder-rollout-plans (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
