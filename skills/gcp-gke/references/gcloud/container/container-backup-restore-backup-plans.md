---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/backup-plans
---

# gcloud container backup-restore backup-plans

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container backup-restore backup-plans create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backup-plans create - create a backup
        plan

SYNOPSIS
    gcloud beta container backup-restore backup-plans create
        (BACKUP_PLAN : --location=LOCATION) --cluster=CLUSTER
        (--all-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespace-labels=SELECTED_NAMESPACE_LABELS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]) [--async]
        [--deactivated] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--backup-delete-lock-days=BACKUP_DELETE_LOCK_DAYS
          --backup-retain-days=BACKUP_RETAIN_DAYS --locked]
        [--encryption-key=ENCRYPTION_KEY
          --include-secrets --include-volume-data --permissive-mode]
        [--paused --cron-schedule=CRON_SCHEDULE
          [--target-rpo-minutes=TARGET_RPO_MINUTES
          : --exclusion-windows-file=EXCLUSION_WINDOWS_FILE]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a backup plan my-backup-plan in project PROJECT_ID in location
    us-central1, run:

        $ gcloud beta container backup-restore backup-plans create \
            my-backup-plan --project=PROJECT_ID --location=us-central1 \
            --cluster=projects/PROJECT_ID/locations/us-central1/clusters/CLUSTER_ID --all-namespaces
```

### gcloud beta container backup-restore backup-plans delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backup-plans delete - delete a backup
        plan

SYNOPSIS
    gcloud beta container backup-restore backup-plans delete
        (BACKUP_PLAN : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a backup plan BACKUP_PLAN_ID in project PROJECT_ID in location
    us-central1, run:

        $ gcloud beta container backup-restore backup-plans delete \
            BACKUP_PLAN_ID --project=PROJECT_ID --location=us-central1
```

### gcloud beta container backup-restore backup-plans describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backup-plans describe - describe a
        backup plan

SYNOPSIS
    gcloud beta container backup-restore backup-plans describe
        (BACKUP_PLAN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a backup plan BACKUP_PLAN_ID in project PROJECT_ID in location
    us-central1, run:

        $ gcloud beta container backup-restore backup-plans describe \
            BACKUP_PLAN_ID --project=PROJECT_ID --location=us-central1
```

### gcloud beta container backup-restore backup-plans get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backup-plans get-iam-policy - get the
        IAM policy for a backup plan

SYNOPSIS
    gcloud beta container backup-restore backup-plans get-iam-policy
        (BACKUP_PLAN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To display the IAM policy associated with a backup plan BACKUP_PLAN_ID in
    project PROJECT_ID in location us-central1, run:

        $ gcloud beta container backup-restore backup-plans get-iam-policy \
            BACKUP_PLAN_ID --project=PROJECT_ID --location=us-central1
```

### gcloud beta container backup-restore backup-plans list

```text
NAME
    gcloud beta container backup-restore backup-plans list - list backup plans

SYNOPSIS
    gcloud beta container backup-restore backup-plans list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all backup plans in project my-project in location us-central1,
    run:

        $ gcloud beta container backup-restore backup-plans list \
            --project=my-project --location=us-central1

    To list all backup plans in project my-project across all locations, run:

        $ gcloud beta container backup-restore backup-plans list \
            --project=my-project
```

### gcloud beta container backup-restore backup-plans set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backup-plans set-iam-policy - set the
        IAM policy for a backup plan

SYNOPSIS
    gcloud beta container backup-restore backup-plans set-iam-policy
        (BACKUP_PLAN : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta container backup-restore backup-plans get-iam-policy BACKUP_PLAN_ID \
    --project=PROJECT_ID \
    --location=us-central1
```

### gcloud beta container backup-restore backup-plans update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore backup-plans update - update a backup
        plan

SYNOPSIS
    gcloud beta container backup-restore backup-plans update
        (BACKUP_PLAN : --location=LOCATION) [--async] [--deactivated]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--update-labels=[KEY=VALUE,...]]
        [--all-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespace-labels=SELECTED_NAMESPACE_LABELS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]]
        [--backup-delete-lock-days=BACKUP_DELETE_LOCK_DAYS
          --backup-retain-days=BACKUP_RETAIN_DAYS --locked]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--encryption-key=ENCRYPTION_KEY
          --include-secrets --include-volume-data --permissive-mode]
        [--paused --cron-schedule=CRON_SCHEDULE
          --exclusion-windows-file=EXCLUSION_WINDOWS_FILE
          --target-rpo-minutes=TARGET_RPO_MINUTES] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a backup plan BACKUP_PLAN_ID in project PROJECT_ID in location
    us-central1 to add new description, run:

        $ gcloud beta container backup-restore backup-plans update \
            BACKUP_PLAN_ID --project=PROJECT_ID --location=us-central1 \
            --description="New description"
```

### gcloud alpha container backup-restore backup-plans create

```text
NAME
    gcloud alpha container backup-restore backup-plans create - create a backup
        plan

SYNOPSIS
    gcloud alpha container backup-restore backup-plans create
        (BACKUP_PLAN : --location=LOCATION) --cluster=CLUSTER
        (--all-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespace-labels=SELECTED_NAMESPACE_LABELS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]) [--async]
        [--deactivated] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--backup-delete-lock-days=BACKUP_DELETE_LOCK_DAYS
          --backup-retain-days=BACKUP_RETAIN_DAYS --locked]
        [--encryption-key=ENCRYPTION_KEY
          --include-secrets --include-volume-data --permissive-mode]
        [--paused --cron-schedule=CRON_SCHEDULE
          [--target-rpo-minutes=TARGET_RPO_MINUTES
          : --exclusion-windows-file=EXCLUSION_WINDOWS_FILE]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backup-plans delete

```text
NAME
    gcloud alpha container backup-restore backup-plans delete - delete a backup
        plan

SYNOPSIS
    gcloud alpha container backup-restore backup-plans delete
        (BACKUP_PLAN : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backup-plans describe

```text
NAME
    gcloud alpha container backup-restore backup-plans describe - describe a
        backup plan

SYNOPSIS
    gcloud alpha container backup-restore backup-plans describe
        (BACKUP_PLAN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backup-plans get-iam-policy

```text
NAME
    gcloud alpha container backup-restore backup-plans get-iam-policy - get the
        IAM policy for a backup plan

SYNOPSIS
    gcloud alpha container backup-restore backup-plans get-iam-policy
        (BACKUP_PLAN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backup-plans list

```text
NAME
    gcloud alpha container backup-restore backup-plans list - list backup plans

SYNOPSIS
    gcloud alpha container backup-restore backup-plans list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backup-plans set-iam-policy

```text
NAME
    gcloud alpha container backup-restore backup-plans set-iam-policy - set the
        IAM policy for a backup plan

SYNOPSIS
    gcloud alpha container backup-restore backup-plans set-iam-policy
        (BACKUP_PLAN : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore backup-plans update

```text
NAME
    gcloud alpha container backup-restore backup-plans update - update a backup
        plan

SYNOPSIS
    gcloud alpha container backup-restore backup-plans update
        (BACKUP_PLAN : --location=LOCATION) [--async] [--deactivated]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--update-labels=[KEY=VALUE,...]]
        [--all-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespace-labels=SELECTED_NAMESPACE_LABELS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]]
        [--backup-delete-lock-days=BACKUP_DELETE_LOCK_DAYS
          --backup-retain-days=BACKUP_RETAIN_DAYS --locked]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--encryption-key=ENCRYPTION_KEY
          --include-secrets --include-volume-data --permissive-mode]
        [--paused --cron-schedule=CRON_SCHEDULE
          --exclusion-windows-file=EXCLUSION_WINDOWS_FILE
          --target-rpo-minutes=TARGET_RPO_MINUTES] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container backup-restore backup-plans create` | `BACKUP_PLAN` | POSITIONAL ARGUMENTS | ID of the backup plan or fully qualified identifier for the backup plan. |
| `gcloud beta container backup-restore backup-plans create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backup-plans create` | `--cluster=CLUSTER` | REQUIRED FLAGS | Name of the cluster from which backups will be produced. |
| `gcloud beta container backup-restore backup-plans create` | `--all-namespaces` | REQUIRED FLAGS | Scope of the backup includes resources from all namespaces. |
| `gcloud beta container backup-restore backup-plans create` | `--selected-applications=SELECTED_APPLICATIONS` | REQUIRED FLAGS | List of ProtectedApplication instances whose resources are included in the backup. |
| `gcloud beta container backup-restore backup-plans create` | `--selected-namespace-labels=SELECTED_NAMESPACE_LABELS` | REQUIRED FLAGS | List of Namespace labels whose resources are included in the backup. |
| `gcloud beta container backup-restore backup-plans create` | `--selected-namespaces=[SELECTED_NAMESPACES,...]` | REQUIRED FLAGS | List of namespaces whose resources are included in the backup. |
| `gcloud beta container backup-restore backup-plans create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore backup-plans create` | `--deactivated` | OPTIONAL FLAGS | If set, no further changes may be made to this backup plan and no further backups may be created for this plan. |
| `gcloud beta container backup-restore backup-plans create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Optional text description for the backup plan. |
| `gcloud beta container backup-restore backup-plans create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta container backup-restore backup-plans create` | `--backup-delete-lock-days=BACKUP_DELETE_LOCK_DAYS` | OPTIONAL FLAGS | Number of days a backup produced via this plan cannot be deleted. |
| `gcloud beta container backup-restore backup-plans create` | `--backup-retain-days=BACKUP_RETAIN_DAYS` | OPTIONAL FLAGS | Number of days after which a backup produced via this plan is automatically deleted. |
| `gcloud beta container backup-restore backup-plans create` | `--locked` | OPTIONAL FLAGS | If set, subsequent updates are not allowed to the backup plan's retention policy and this value cannot be changed. |
| `gcloud beta container backup-restore backup-plans create` | `--encryption-key=ENCRYPTION_KEY` | OPTIONAL FLAGS | Encryption key used for encrypting the backup. |
| `gcloud beta container backup-restore backup-plans create` | `--include-secrets` | OPTIONAL FLAGS | If true, secret resources are included in the backup if they fall within the scope. |
| `gcloud beta container backup-restore backup-plans create` | `--include-volume-data` | OPTIONAL FLAGS | If true, snapshots are created for PD volumes corresponding to PersistentVolumeClaims that fall within the scope. |
| `gcloud beta container backup-restore backup-plans create` | `--permissive-mode` | OPTIONAL FLAGS | If true, backups won't fail when Backup for GKE detects Kubernetes configuration that is known to cause restore failures. |
| `gcloud beta container backup-restore backup-plans create` | `--paused` | OPTIONAL FLAGS | If set, automatic backup creation is suppressed. |
| `gcloud beta container backup-restore backup-plans create` | `--cron-schedule=CRON_SCHEDULE` | OPTIONAL FLAGS | Schedule on which backups will be automatically created. |
| `gcloud beta container backup-restore backup-plans create` | `--target-rpo-minutes=TARGET_RPO_MINUTES` | OPTIONAL FLAGS | Schedule backups based on target RPO minutes instead of fixed cron schedules. |
| `gcloud beta container backup-restore backup-plans create` | `--exclusion-windows-file=EXCLUSION_WINDOWS_FILE` | OPTIONAL FLAGS | If provided, defines an array of exclusion windows for RPO based schedules from the given config file in yaml. |
| `gcloud beta container backup-restore backup-plans delete` | `BACKUP_PLAN` | POSITIONAL ARGUMENTS | ID of the backup plan or fully qualified identifier for the backup plan. |
| `gcloud beta container backup-restore backup-plans delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backup-plans delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore backup-plans delete` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore backup-plans describe` | `BACKUP_PLAN` | POSITIONAL ARGUMENTS | ID of the backup plan or fully qualified identifier for the backup plan. |
| `gcloud beta container backup-restore backup-plans describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backup-plans get-iam-policy` | `BACKUP_PLAN` | POSITIONAL ARGUMENTS | ID of the backup plan or fully qualified identifier for the backup plan. |
| `gcloud beta container backup-restore backup-plans get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backup-plans get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore backup-plans get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore backup-plans get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore backup-plans get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore backup-plans list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta container backup-restore backup-plans list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore backup-plans list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore backup-plans list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore backup-plans list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore backup-plans list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta container backup-restore backup-plans set-iam-policy` | `BACKUP_PLAN` | POSITIONAL ARGUMENTS | ID of the backup plan or fully qualified identifier for the backup plan. |
| `gcloud beta container backup-restore backup-plans set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backup-plans set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta container backup-restore backup-plans update` | `BACKUP_PLAN` | POSITIONAL ARGUMENTS | ID of the backup plan or fully qualified identifier for the backup plan. |
| `gcloud beta container backup-restore backup-plans update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore backup-plans update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore backup-plans update` | `--deactivated` | FLAGS | If set, no further changes may be made to this backup plan and no further backups may be created for this plan. |
| `gcloud beta container backup-restore backup-plans update` | `--description=DESCRIPTION` | FLAGS | Optional text description for the backup plan. |
| `gcloud beta container backup-restore backup-plans update` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore backup-plans update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta container backup-restore backup-plans update` | `--all-namespaces` | FLAGS | Scope of the backup includes resources from all namespaces. |
| `gcloud beta container backup-restore backup-plans update` | `--selected-applications=SELECTED_APPLICATIONS` | FLAGS | List of ProtectedApplication instances whose resources are included in the backup. |
| `gcloud beta container backup-restore backup-plans update` | `--selected-namespace-labels=SELECTED_NAMESPACE_LABELS` | FLAGS | List of Namespace labels whose resources are included in the backup. |
| `gcloud beta container backup-restore backup-plans update` | `--selected-namespaces=[SELECTED_NAMESPACES,...]` | FLAGS | List of namespaces whose resources are included in the backup. |
| `gcloud beta container backup-restore backup-plans update` | `--backup-delete-lock-days=BACKUP_DELETE_LOCK_DAYS` | FLAGS | Number of days a backup produced via this plan cannot be deleted. |
| `gcloud beta container backup-restore backup-plans update` | `--backup-retain-days=BACKUP_RETAIN_DAYS` | FLAGS | Number of days after which a backup produced via this plan is automatically deleted. |
| `gcloud beta container backup-restore backup-plans update` | `--locked` | FLAGS | If set, subsequent updates are not allowed to the backup plan's retention policy and this value cannot be changed. |
| `gcloud beta container backup-restore backup-plans update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta container backup-restore backup-plans update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud beta container backup-restore backup-plans update` | `--encryption-key=ENCRYPTION_KEY` | FLAGS | Encryption key used for encrypting the backup. |
| `gcloud beta container backup-restore backup-plans update` | `--include-secrets` | FLAGS | If true, secret resources are included in the backup if they fall within the scope. |
| `gcloud beta container backup-restore backup-plans update` | `--include-volume-data` | FLAGS | If true, snapshots are created for PD volumes corresponding to PersistentVolumeClaims that fall within the scope. |
| `gcloud beta container backup-restore backup-plans update` | `--permissive-mode` | FLAGS | If true, backups won't fail when Backup for GKE detects Kubernetes configuration that is known to cause restore failures. |
| `gcloud beta container backup-restore backup-plans update` | `--paused` | FLAGS | If set, automatic backup creation is suppressed. |
| `gcloud beta container backup-restore backup-plans update` | `--cron-schedule=CRON_SCHEDULE` | FLAGS | Schedule on which backups will be automatically created. |
| `gcloud beta container backup-restore backup-plans update` | `--exclusion-windows-file=EXCLUSION_WINDOWS_FILE` | FLAGS | If provided, defines an array of exclusion windows for RPO based schedules from the given config file in yaml. |
| `gcloud beta container backup-restore backup-plans update` | `--target-rpo-minutes=TARGET_RPO_MINUTES` | FLAGS | Schedule backups based on target RPO minutes instead of fixed cron schedules. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_PLAN_ID`, `CLUSTER_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/backup-plans (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
