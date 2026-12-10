---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/backups
---

# gcloud container backup-restore backups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container backup-restore backups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing parent resource with a placeholder (`BACKUP_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backups create - creates a backup

SYNOPSIS
    gcloud beta container backup-restore backups create
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [--delete-lock-days=DELETE_LOCK_DAYS] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--retain-days=RETAIN_DAYS]
        [--async | --wait-for-completion] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a backup my-backup in project PROJECT_ID in location us-central1
    under backup plan BACKUP_PLAN_ID, run:

        $ gcloud beta container backup-restore backups create my-backup \
            --project=PROJECT_ID --location=us-central1 \
            --backup-plan=BACKUP_PLAN_ID

    To create a backup my-backup in project PROJECT_ID in location us-central1
    under backup plan BACKUP_PLAN_ID and not wait for the resulting operation
    to finish, run:

        $ gcloud beta container backup-restore backups create my-backup \
            --project=PROJECT_ID --location=us-central1 \
            --backup-plan=BACKUP_PLAN_ID --async

    To create a backup my-backup in project PROJECT_ID in location us-central1
    under backup plan BACKUP_PLAN_ID and wait for the Backup        to complete, run:

        $ gcloud beta container backup-restore backups create my-backup \
            --project=PROJECT_ID --location=us-central1 \
            --backup-plan=BACKUP_PLAN_ID --wait-for-completion
```

### gcloud beta container backup-restore backups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`, `BACKUP_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backups delete - delete a backup

SYNOPSIS
    gcloud beta container backup-restore backups delete
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a backup BACKUP_ID in project PROJECT_ID in location us-central1
    under backup plan BACKUP_PLAN_ID, run:

        $ gcloud beta container backup-restore backups delete BACKUP_ID \
            --backup-plan=BACKUP_PLAN_ID --project=PROJECT_ID \
            --location=us-central1
```

### gcloud beta container backup-restore backups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`, `BACKUP_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backups describe - describe a backup

SYNOPSIS
    gcloud beta container backup-restore backups describe
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a backup BACKUP_ID in project PROJECT_ID in location
    us-central1 under backup plan BACKUP_PLAN_ID, run:

        $ gcloud beta container backup-restore backups describe BACKUP_ID \
            --backup-plan=BACKUP_PLAN_ID --project=PROJECT_ID \
            --location=us-central1
```

### gcloud beta container backup-restore backups get-backup-index-download-url

```text
NAME
    gcloud beta container backup-restore backups get-backup-index-download-url
        - get a backup index download URL

SYNOPSIS
    gcloud beta container backup-restore backups get-backup-index-download-url
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the backup index associated with a backup my-backup in backup plan
    my-backup-plan in project my-project in location us-central1, run:

        $ gcloud beta container backup-restore backups \
            get-backup-index-download-url my-backup --project=my-project \
            --location=us-central1 --backup-plan=my-backup-plan
```

### gcloud beta container backup-restore backups get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`, `BACKUP_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backups get-iam-policy - get the IAM
        policy for a backup

SYNOPSIS
    gcloud beta container backup-restore backups get-iam-policy
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To display the IAM policy associated with a backup BACKUP_ID in backup plan
    BACKUP_PLAN_ID in project PROJECT_ID in location us-central1, run:

        $ gcloud beta container backup-restore backups get-iam-policy \
            BACKUP_ID --project=PROJECT_ID --location=us-central1 \
            --backup-plan=BACKUP_PLAN_ID
```

### gcloud beta container backup-restore backups list

```text
NAME
    gcloud beta container backup-restore backups list - list backups

SYNOPSIS
    gcloud beta container backup-restore backups list
        [--backup-plan=BACKUP_PLAN --location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all backups in project my-project in location us-central1 under
    backup plan my-backup-plan, run:

        $ gcloud beta container backup-restore backups list \
            --backup-plan=my-backup-plan --project=my-project \
            --location=us-central1

    To list all backups in project my-project across all locations under all
    backup plans, run:

        $ gcloud beta container backup-restore backups list \
            --project=my-project
```

### gcloud beta container backup-restore backups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backups set-iam-policy - set the IAM
        policy for a backup

SYNOPSIS
    gcloud beta container backup-restore backups set-iam-policy
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta container backup-restore backups get-iam-policy BACKUP_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --backup-plan=BACKUP_PLAN_ID
```

### gcloud beta container backup-restore backups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`, `BACKUP_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backups update - update a backup

SYNOPSIS
    gcloud beta container backup-restore backups update
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION) [--async]
        [--delete-lock-days=DELETE_LOCK_DAYS] [--description=DESCRIPTION]
        [--etag=ETAG] [--retain-days=RETAIN_DAYS]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a backup BACKUP_ID in project PROJECT_ID in location us-central1
    under backup plan BACKUP_PLAN_ID to add new description, run:

        $ gcloud beta container backup-restore backups update 'BACKUP_ID' \
            --backup-plan=BACKUP_PLAN_ID --project=PROJECT_ID \
            --location=us-central1 --description="New description"
```

### gcloud alpha container backup-restore backups create

```text
NAME
    gcloud alpha container backup-restore backups create - creates a backup

SYNOPSIS
    gcloud alpha container backup-restore backups create
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [--delete-lock-days=DELETE_LOCK_DAYS] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--retain-days=RETAIN_DAYS]
        [--async | --wait-for-completion] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backups delete

```text
NAME
    gcloud alpha container backup-restore backups delete - delete a backup

SYNOPSIS
    gcloud alpha container backup-restore backups delete
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backups describe

```text
NAME
    gcloud alpha container backup-restore backups describe - describe a backup

SYNOPSIS
    gcloud alpha container backup-restore backups describe
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backups get-backup-index-download-url

```text
NAME
    gcloud alpha container backup-restore backups get-backup-index-download-url
        - get a backup index download URL

SYNOPSIS
    gcloud alpha container backup-restore backups get-backup-index-download-url
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backups get-iam-policy

```text
NAME
    gcloud alpha container backup-restore backups get-iam-policy - get the IAM
        policy for a backup

SYNOPSIS
    gcloud alpha container backup-restore backups get-iam-policy
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backups list

```text
NAME
    gcloud alpha container backup-restore backups list - list backups

SYNOPSIS
    gcloud alpha container backup-restore backups list
        [--backup-plan=BACKUP_PLAN --location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backups set-iam-policy

```text
NAME
    gcloud alpha container backup-restore backups set-iam-policy - set the IAM
        policy for a backup

SYNOPSIS
    gcloud alpha container backup-restore backups set-iam-policy
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backups update

```text
NAME
    gcloud alpha container backup-restore backups update - update a backup

SYNOPSIS
    gcloud alpha container backup-restore backups update
        (BACKUP : --backup-plan=BACKUP_PLAN --location=LOCATION) [--async]
        [--delete-lock-days=DELETE_LOCK_DAYS] [--description=DESCRIPTION]
        [--etag=ETAG] [--retain-days=RETAIN_DAYS]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container backup-restore backups create` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore backups create` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore backups create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backups create` | `--delete-lock-days=DELETE_LOCK_DAYS` | FLAGS | Delete lock days specifies the number of days from the createTime of this Backup before which deletion will be blocked. |
| `gcloud beta container backup-restore backups create` | `--description=DESCRIPTION` | FLAGS | Optional text description for the backup being created. |
| `gcloud beta container backup-restore backups create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta container backup-restore backups create` | `--retain-days=RETAIN_DAYS` | FLAGS | Retain days specifies the desired number of days from the createTime of this backup after which it will be automatically deleted. |
| `gcloud beta container backup-restore backups create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore backups create` | `--wait-for-completion` | FLAGS | Wait for the created backup to complete. |
| `gcloud beta container backup-restore backups delete` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore backups delete` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore backups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore backups delete` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore backups describe` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore backups describe` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore backups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backups get-backup-index-download-url` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore backups get-backup-index-download-url` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore backups get-backup-index-download-url` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backups get-iam-policy` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore backups get-iam-policy` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore backups get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backups get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore backups get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore backups get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore backups get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore backups list` | `--backup-plan=BACKUP_PLAN` | FLAGS | ID of the backup plan or fully qualified identifier for the backup plan. |
| `gcloud beta container backup-restore backups list` | `--location=LOCATION` | FLAGS | Google Cloud location. |
| `gcloud beta container backup-restore backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta container backup-restore backups set-iam-policy` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore backups set-iam-policy` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore backups set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta container backup-restore backups update` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud beta container backup-restore backups update` | `--backup-plan=BACKUP_PLAN` | POSITIONAL ARGUMENTS | Backup Plan name. |
| `gcloud beta container backup-restore backups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backups update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore backups update` | `--delete-lock-days=DELETE_LOCK_DAYS` | FLAGS | Delete lock days specifies the number of days from the createTime of this Backup before which deletion will be blocked. |
| `gcloud beta container backup-restore backups update` | `--description=DESCRIPTION` | FLAGS | Optional text description for the backup. |
| `gcloud beta container backup-restore backups update` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore backups update` | `--retain-days=RETAIN_DAYS` | FLAGS | Retain days specifies the desired number of days from the createTime of this backup after which it will be automatically deleted. |
| `gcloud beta container backup-restore backups update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta container backup-restore backups update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta container backup-restore backups update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_ID`, `BACKUP_PLAN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/backups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
