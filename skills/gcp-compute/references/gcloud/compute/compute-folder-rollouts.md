---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/folder-rollouts
---

# gcloud compute folder-rollouts

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute folder-rollouts cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the existing resources with placeholders (`FOLDER_ID`, `NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute folder-rollouts cancel - cancel a folder rollout

SYNOPSIS
    gcloud alpha compute folder-rollouts cancel (NAME : --folder=FOLDER)
        [--rollback] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel a folder rollout named 'NAME_ID' in folder 'FOLDER_ID',
    run:

        $ gcloud alpha compute folder-rollouts cancel NAME_ID \
            --folder=FOLDER_ID
```

### gcloud alpha compute folder-rollouts delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`FOLDER_ID`, `NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute folder-rollouts delete - delete a folder rollout

SYNOPSIS
    gcloud alpha compute folder-rollouts delete (NAME : --folder=FOLDER)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a folder rollout named 'NAME_ID' in folder 'FOLDER_ID',
    run:

        $ gcloud alpha compute folder-rollouts delete NAME_ID \
            --folder=FOLDER_ID
```

### gcloud alpha compute folder-rollouts describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`FOLDER_ID`, `NAME_ID`), for checking a resource before a change (give it the same folder and name as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute folder-rollouts describe - describe a folder rollout

SYNOPSIS
    gcloud alpha compute folder-rollouts describe (NAME : --folder=FOLDER)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a folder rollout named 'NAME_ID' in folder
    'FOLDER_ID', run:

        $ gcloud alpha compute folder-rollouts describe NAME_ID \
            --folder=FOLDER_ID
```

### gcloud alpha compute folder-rollouts list

```text
NAME
    gcloud alpha compute folder-rollouts list - list Google Compute Engine
        Folder Rollouts

SYNOPSIS
    gcloud alpha compute folder-rollouts list --folder=FOLDER
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all folder rollouts in folder '123456789', run:

        $ gcloud alpha compute folder-rollouts list --folder=123456789
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute folder-rollouts cancel` | `NAME` | POSITIONAL ARGUMENTS | ID of the folder rollout or fully qualified identifier for the folder rollout. |
| `gcloud alpha compute folder-rollouts cancel` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollouts cancel` | `--rollback` | FLAGS | If true, then the ongoing folder rollout must be rolled back. |
| `gcloud alpha compute folder-rollouts delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the folder rollout or fully qualified identifier for the folder rollout. |
| `gcloud alpha compute folder-rollouts delete` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollouts describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the folder rollout or fully qualified identifier for the folder rollout. |
| `gcloud alpha compute folder-rollouts describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollouts list` | `--folder=FOLDER` | REQUIRED FLAGS | The Google Cloud folder ID. |
| `gcloud alpha compute folder-rollouts list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute folder-rollouts list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute folder-rollouts list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute folder-rollouts list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute folder-rollouts list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `delete` examples in `gcloud help` name a folder and a rollout with fixed IDs or names, so a copied command could act on a resource with the same ID or name that you can access; the examples here write them as placeholders (`FOLDER_ID`, `NAME_ID`), also in their descriptions. Folder rollout resources are addressed by name and `--folder`, not by project, so these examples do not use `--project`. Replace the placeholders with your values, and check the target first with the `describe` command of the same group.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` example here uses placeholders for resource IDs, for checking a resource before a change. The example in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same folder and name as the change. Other read-only examples keep the values as the help gives them.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/folder-rollouts (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
