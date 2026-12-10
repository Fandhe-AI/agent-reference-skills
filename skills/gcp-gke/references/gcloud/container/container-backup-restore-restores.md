---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/restores
---

# gcloud container backup-restore restores

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container backup-restore restores create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`, `BACKUP_PLAN_ID`, `RESTORE_PLAN_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restores create - creates a restore

SYNOPSIS
    gcloud beta container backup-restore restores create
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN)
        --backup=BACKUP [--description=DESCRIPTION] [--filter-file=FILTER_FILE]
        [--labels=[KEY=VALUE,...]]
        [--volume-data-restore-policy-overrides-file=VOLUME_DATA_RESTORE_POLICY_OVERRIDES_FILE]
        [--async | --wait-for-completion] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a restore my-restore in location us-central1 under restore plan
    RESTORE_PLAN_ID, run:

        $ gcloud beta container backup-restore restores create my-restore \
            --project=PROJECT_ID --location=us-central1 \
            --restore-plan=RESTORE_PLAN_ID \
            --backup=projects/PROJECT_ID/locations/us-east1/backupPlans/BACKUP_PLAN_ID/backups/BACKUP_ID
```

### gcloud beta container backup-restore restores delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_ID`, `RESTORE_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restores delete - delete a restore

SYNOPSIS
    gcloud beta container backup-restore restores delete
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a restore 'RESTORE_ID' in project 'PROJECT_ID' in location
    'us-central1' under restore plan RESTORE_PLAN_ID, run:

        $ gcloud beta container backup-restore restores delete RESTORE_ID \
            --project=PROJECT_ID --location=us-central1 \
            --restore-plan=RESTORE_PLAN_ID
```

### gcloud beta container backup-restore restores describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_ID`, `RESTORE_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restores describe - describe a restore

SYNOPSIS
    gcloud beta container backup-restore restores describe
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a restore 'RESTORE_ID' in project 'PROJECT_ID' in location
    'us-central1' under restore plan RESTORE_PLAN_ID, run:

        $ gcloud beta container backup-restore restores describe \
            RESTORE_ID --project=PROJECT_ID --location=us-central1 \
            --restore-plan=RESTORE_PLAN_ID
```

### gcloud beta container backup-restore restores get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_ID`, `RESTORE_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restores get-iam-policy - get the IAM
        policy for a restore

SYNOPSIS
    gcloud beta container backup-restore restores get-iam-policy
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To display the IAM policy associated with a restore RESTORE_ID in project
    PROJECT_ID in location us-central1 under restore plan RESTORE_PLAN_ID, run:

        $ gcloud beta container backup-restore restores get-iam-policy \
            RESTORE_ID --project=PROJECT_ID --location=us-central1 \
            --restore-plan=RESTORE_PLAN_ID
```

### gcloud beta container backup-restore restores list

```text
NAME
    gcloud beta container backup-restore restores list - list restores

SYNOPSIS
    gcloud beta container backup-restore restores list
        [--location=LOCATION --restore-plan=RESTORE_PLAN] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all restores in project 'my-project' in location 'us-central1',
    run:

        $ gcloud beta container backup-restore restores list \
            --project=my-project --location=us-central1

    To list all restores in project 'my-project' across all locations, run:

        $ gcloud beta container backup-restore restores list \
            --project=my-project
```

### gcloud beta container backup-restore restores set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restores set-iam-policy - set the IAM
        policy for a restore

SYNOPSIS
    gcloud beta container backup-restore restores set-iam-policy
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta container backup-restore restores get-iam-policy RESTORE_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --restore-plan=RESTORE_PLAN_ID
```

### gcloud beta container backup-restore restores update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_ID`, `RESTORE_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restores update - update a restore

SYNOPSIS
    gcloud beta container backup-restore restores update
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN) [--async]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a restore RESTORE_ID in project PROJECT_ID in location
    us-central1 under restore plan RESTORE_PLAN_ID to add new description, run:

        $ gcloud beta container backup-restore restores update RESTORE_ID \
            --project=PROJECT_ID --location=us-central1 \
            --restore-plan=RESTORE_PLAN_ID --description="New description"
```

### gcloud alpha container backup-restore restores create

```text
NAME
    gcloud alpha container backup-restore restores create - creates a restore

SYNOPSIS
    gcloud alpha container backup-restore restores create
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN)
        --backup=BACKUP [--description=DESCRIPTION] [--filter-file=FILTER_FILE]
        [--labels=[KEY=VALUE,...]]
        [--volume-data-restore-policy-overrides-file=VOLUME_DATA_RESTORE_POLICY_OVERRIDES_FILE]
        [--async | --wait-for-completion] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restores delete

```text
NAME
    gcloud alpha container backup-restore restores delete - delete a restore

SYNOPSIS
    gcloud alpha container backup-restore restores delete
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restores describe

```text
NAME
    gcloud alpha container backup-restore restores describe - describe a
        restore

SYNOPSIS
    gcloud alpha container backup-restore restores describe
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restores get-iam-policy

```text
NAME
    gcloud alpha container backup-restore restores get-iam-policy - get the IAM
        policy for a restore

SYNOPSIS
    gcloud alpha container backup-restore restores get-iam-policy
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restores list

```text
NAME
    gcloud alpha container backup-restore restores list - list restores

SYNOPSIS
    gcloud alpha container backup-restore restores list
        [--location=LOCATION --restore-plan=RESTORE_PLAN] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restores set-iam-policy

```text
NAME
    gcloud alpha container backup-restore restores set-iam-policy - set the IAM
        policy for a restore

SYNOPSIS
    gcloud alpha container backup-restore restores set-iam-policy
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restores update

```text
NAME
    gcloud alpha container backup-restore restores update - update a restore

SYNOPSIS
    gcloud alpha container backup-restore restores update
        (RESTORE : --location=LOCATION --restore-plan=RESTORE_PLAN) [--async]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container backup-restore restores create` | `RESTORE` | POSITIONAL ARGUMENTS | ID of the restore or fully qualified identifier for the restore. |
| `gcloud beta container backup-restore restores create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restores create` | `--restore-plan=RESTORE_PLAN` | POSITIONAL ARGUMENTS | Restore Plan name. |
| `gcloud beta container backup-restore restores create` | `--backup=BACKUP` | REQUIRED FLAGS | Name of the backup from which to restore under the backup plan specified in restore plan. |
| `gcloud beta container backup-restore restores create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Optional text description for the restore. |
| `gcloud beta container backup-restore restores create` | `--filter-file=FILTER_FILE` | OPTIONAL FLAGS | JSON/YAML file containing the configuration of the fine-grained restore filter which can be used to further refine the resource selection of the Restore beyond the coarse-grained scope defined in the RestorePlan. |
| `gcloud beta container backup-restore restores create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta container backup-restore restores create` | `--volume-data-restore-policy-overrides-file=VOLUME_DATA_RESTORE_POLICY_OVERRIDES_FILE` | OPTIONAL FLAGS | If provided, defines an array of volume data restore policy overrides from the given config file in yaml. |
| `gcloud beta container backup-restore restores create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restores create` | `--wait-for-completion` | OPTIONAL FLAGS | Wait for the created restore to complete. |
| `gcloud beta container backup-restore restores delete` | `RESTORE` | POSITIONAL ARGUMENTS | ID of the restore or fully qualified identifier for the restore. |
| `gcloud beta container backup-restore restores delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restores delete` | `--restore-plan=RESTORE_PLAN` | POSITIONAL ARGUMENTS | Restore Plan name. |
| `gcloud beta container backup-restore restores delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restores delete` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore restores describe` | `RESTORE` | POSITIONAL ARGUMENTS | ID of the restore or fully qualified identifier for the restore. |
| `gcloud beta container backup-restore restores describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restores describe` | `--restore-plan=RESTORE_PLAN` | POSITIONAL ARGUMENTS | Restore Plan name. |
| `gcloud beta container backup-restore restores get-iam-policy` | `RESTORE` | POSITIONAL ARGUMENTS | ID of the restore or fully qualified identifier for the restore. |
| `gcloud beta container backup-restore restores get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restores get-iam-policy` | `--restore-plan=RESTORE_PLAN` | POSITIONAL ARGUMENTS | Restore Plan name. |
| `gcloud beta container backup-restore restores get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore restores get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore restores get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore restores get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore restores list` | `--location=LOCATION` | FLAGS | Google Cloud location. |
| `gcloud beta container backup-restore restores list` | `--restore-plan=RESTORE_PLAN` | FLAGS | ID of the restore plan or fully qualified identifier for the restore plan. |
| `gcloud beta container backup-restore restores list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore restores list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore restores list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore restores list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore restores list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta container backup-restore restores set-iam-policy` | `RESTORE` | POSITIONAL ARGUMENTS | ID of the restore or fully qualified identifier for the restore. |
| `gcloud beta container backup-restore restores set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restores set-iam-policy` | `--restore-plan=RESTORE_PLAN` | POSITIONAL ARGUMENTS | Restore Plan name. |
| `gcloud beta container backup-restore restores set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta container backup-restore restores update` | `RESTORE` | POSITIONAL ARGUMENTS | ID of the restore or fully qualified identifier for the restore. |
| `gcloud beta container backup-restore restores update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restores update` | `--restore-plan=RESTORE_PLAN` | POSITIONAL ARGUMENTS | Restore Plan name. |
| `gcloud beta container backup-restore restores update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restores update` | `--description=DESCRIPTION` | FLAGS | Optional text description for the restore. |
| `gcloud beta container backup-restore restores update` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore restores update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta container backup-restore restores update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta container backup-restore restores update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_ID`, `BACKUP_PLAN_ID`, `RESTORE_ID`, `RESTORE_PLAN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/restores (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
