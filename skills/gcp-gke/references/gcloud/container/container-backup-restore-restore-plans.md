---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/restore-plans
---

# gcloud container backup-restore restore-plans

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container backup-restore restore-plans create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_PLAN_ID`, `CLUSTER_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-plans create - create a
        restore plan

SYNOPSIS
    gcloud beta container backup-restore restore-plans create
        (RESTORE_PLAN : --location=LOCATION) --backup-plan=BACKUP_PLAN
        --cluster=CLUSTER
        (--all-namespaces | --excluded-namespaces=[EXCLUDED_NAMESPACES,...]
          | --no-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]) [--async]
        [--cluster-resource-conflict-policy=CLUSTER_RESOURCE_CONFLICT_POLICY]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--namespaced-resource-restore-mode=NAMESPACED_RESOURCE_RESTORE_MODE]
        [--restore-order-file=RESTORE_ORDER_FILE]
        [--volume-data-restore-policy=VOLUME_DATA_RESTORE_POLICY;
          default="no-volume-data-restoration"]
        [--volume-data-restore-policy-bindings=[VOLUME_TYPE=POLICY,...]]
        [--cluster-resource-scope-all-group-kinds
          | --cluster-resource-scope-excluded-group-kinds=[CLUSTER_RESOURCE_SCOPE_EXCLUDED_GROUP_KINDS,
          ...] | --cluster-resource-scope-no-group-kinds
          | --cluster-resource-scope-selected-group-kinds=[CLUSTER_RESOURCE_SCOPE_SELECTED_GROUP_KINDS,
          ...]]
        [--substitution-rules-file=SUBSTITUTION_RULES_FILE
          | --transformation-rules-file=TRANSFORMATION_RULES_FILE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a restore plan my-restore-plan in project PROJECT_ID in location
    us-central1, run:

        $ gcloud beta container backup-restore restore-plans create \
            my-restore-plan --project=PROJECT_ID --location=us-central1 \
            --cluster=projects/PROJECT_ID/locations/us-central1/clusters/CLUSTER_ID \
            --backup-plan=projects/PROJECT_ID/locations/us-central1/backupPlans/BACKUP_PLAN_ID --all-namespaces \
            --namespaced-resource-restore-mode=merge-skip-on-conflict
```

### gcloud beta container backup-restore restore-plans delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-plans delete - delete a
        restore plan

SYNOPSIS
    gcloud beta container backup-restore restore-plans delete
        (RESTORE_PLAN : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a restore plan RESTORE_PLAN_ID in project PROJECT_ID in location
    us-central1, run:

        $ gcloud beta container backup-restore restore-plans delete \
            RESTORE_PLAN_ID --project=PROJECT_ID --location=us-central1
```

### gcloud beta container backup-restore restore-plans describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-plans describe - describe a
        restore plan

SYNOPSIS
    gcloud beta container backup-restore restore-plans describe
        (RESTORE_PLAN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a restore plan RESTORE_PLAN_ID in project PROJECT_ID in
    location us-central1, run:

        $ gcloud beta container backup-restore restore-plans describe \
            RESTORE_PLAN_ID --project=PROJECT_ID --location=us-central1
```

### gcloud beta container backup-restore restore-plans get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-plans get-iam-policy - get the
        IAM policy for a restore plan

SYNOPSIS
    gcloud beta container backup-restore restore-plans get-iam-policy
        (RESTORE_PLAN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To display the IAM policy associated with a restore plan RESTORE_PLAN_ID in
    project PROJECT_ID in location us-central1, run:

        $ gcloud beta container backup-restore restore-plans \
            get-iam-policy RESTORE_PLAN_ID --project=PROJECT_ID \
            --location=us-central1
```

### gcloud beta container backup-restore restore-plans list

```text
NAME
    gcloud beta container backup-restore restore-plans list - list restore
        plans

SYNOPSIS
    gcloud beta container backup-restore restore-plans list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all restore plans in project my-project in location us-central1,
    run:

        $ gcloud beta container backup-restore restore-plans list \
            --project=my-project --location=us-central1

    To list all restore plans in project my-project across all locations, run:

        $ gcloud beta container backup-restore restore-plans list \
            --project=my-project
```

### gcloud beta container backup-restore restore-plans set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-plans set-iam-policy - set the
        IAM policy for a restore plan

SYNOPSIS
    gcloud beta container backup-restore restore-plans set-iam-policy
        (RESTORE_PLAN : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta container backup-restore restore-plans get-iam-policy RESTORE_PLAN_ID \
    --project=PROJECT_ID \
    --location=us-central1
```

### gcloud beta container backup-restore restore-plans update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_PLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-plans update - update a
        restore plan

SYNOPSIS
    gcloud beta container backup-restore restore-plans update
        (RESTORE_PLAN : --location=LOCATION) [--async]
        [--cluster-resource-conflict-policy=CLUSTER_RESOURCE_CONFLICT_POLICY]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--namespaced-resource-restore-mode=NAMESPACED_RESOURCE_RESTORE_MODE]
        [--restore-order-file=RESTORE_ORDER_FILE]
        [--update-labels=[KEY=VALUE,...]]
        [--volume-data-restore-policy=VOLUME_DATA_RESTORE_POLICY;
          default="no-volume-data-restoration"]
        [--volume-data-restore-policy-bindings=[VOLUME_TYPE=POLICY,...]]
        [--all-namespaces | --excluded-namespaces=[EXCLUDED_NAMESPACES,...]
          | --no-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--cluster-resource-scope-all-group-kinds
          | --cluster-resource-scope-excluded-group-kinds=[CLUSTER_RESOURCE_SCOPE_EXCLUDED_GROUP_KINDS,
          ...] | --cluster-resource-scope-no-group-kinds
          | --cluster-resource-scope-selected-group-kinds=[CLUSTER_RESOURCE_SCOPE_SELECTED_GROUP_KINDS,
          ...]]
        [--substitution-rules-file=SUBSTITUTION_RULES_FILE
          | --transformation-rules-file=TRANSFORMATION_RULES_FILE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a restore plan RESTORE_PLAN_ID in project PROJECT_ID in location
    us-central1 to add new description, run:

        $ gcloud beta container backup-restore restore-plans update \
            RESTORE_PLAN_ID --project=PROJECT_ID --location=us-central1 \
            --description="New description"
```

### gcloud alpha container backup-restore restore-plans create

```text
NAME
    gcloud alpha container backup-restore restore-plans create - create a
        restore plan

SYNOPSIS
    gcloud alpha container backup-restore restore-plans create
        (RESTORE_PLAN : --location=LOCATION) --backup-plan=BACKUP_PLAN
        --cluster=CLUSTER
        (--all-namespaces | --excluded-namespaces=[EXCLUDED_NAMESPACES,...]
          | --no-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]) [--async]
        [--cluster-resource-conflict-policy=CLUSTER_RESOURCE_CONFLICT_POLICY]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--namespaced-resource-restore-mode=NAMESPACED_RESOURCE_RESTORE_MODE]
        [--restore-order-file=RESTORE_ORDER_FILE]
        [--volume-data-restore-policy=VOLUME_DATA_RESTORE_POLICY;
          default="no-volume-data-restoration"]
        [--volume-data-restore-policy-bindings=[VOLUME_TYPE=POLICY,...]]
        [--cluster-resource-scope-all-group-kinds
          | --cluster-resource-scope-excluded-group-kinds=[CLUSTER_RESOURCE_SCOPE_EXCLUDED_GROUP_KINDS,
          ...] | --cluster-resource-scope-no-group-kinds
          | --cluster-resource-scope-selected-group-kinds=[CLUSTER_RESOURCE_SCOPE_SELECTED_GROUP_KINDS,
          ...]]
        [--substitution-rules-file=SUBSTITUTION_RULES_FILE
          | --transformation-rules-file=TRANSFORMATION_RULES_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-plans delete

```text
NAME
    gcloud alpha container backup-restore restore-plans delete - delete a
        restore plan

SYNOPSIS
    gcloud alpha container backup-restore restore-plans delete
        (RESTORE_PLAN : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-plans describe

```text
NAME
    gcloud alpha container backup-restore restore-plans describe - describe a
        restore plan

SYNOPSIS
    gcloud alpha container backup-restore restore-plans describe
        (RESTORE_PLAN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-plans get-iam-policy

```text
NAME
    gcloud alpha container backup-restore restore-plans get-iam-policy - get
        the IAM policy for a restore plan

SYNOPSIS
    gcloud alpha container backup-restore restore-plans get-iam-policy
        (RESTORE_PLAN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-plans list

```text
NAME
    gcloud alpha container backup-restore restore-plans list - list restore
        plans

SYNOPSIS
    gcloud alpha container backup-restore restore-plans list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-plans set-iam-policy

```text
NAME
    gcloud alpha container backup-restore restore-plans set-iam-policy - set
        the IAM policy for a restore plan

SYNOPSIS
    gcloud alpha container backup-restore restore-plans set-iam-policy
        (RESTORE_PLAN : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-plans update

```text
NAME
    gcloud alpha container backup-restore restore-plans update - update a
        restore plan

SYNOPSIS
    gcloud alpha container backup-restore restore-plans update
        (RESTORE_PLAN : --location=LOCATION) [--async]
        [--cluster-resource-conflict-policy=CLUSTER_RESOURCE_CONFLICT_POLICY]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--namespaced-resource-restore-mode=NAMESPACED_RESOURCE_RESTORE_MODE]
        [--restore-order-file=RESTORE_ORDER_FILE]
        [--update-labels=[KEY=VALUE,...]]
        [--volume-data-restore-policy=VOLUME_DATA_RESTORE_POLICY;
          default="no-volume-data-restoration"]
        [--volume-data-restore-policy-bindings=[VOLUME_TYPE=POLICY,...]]
        [--all-namespaces | --excluded-namespaces=[EXCLUDED_NAMESPACES,...]
          | --no-namespaces | --selected-applications=SELECTED_APPLICATIONS
          | --selected-namespaces=[SELECTED_NAMESPACES,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--cluster-resource-scope-all-group-kinds
          | --cluster-resource-scope-excluded-group-kinds=[CLUSTER_RESOURCE_SCOPE_EXCLUDED_GROUP_KINDS,
          ...] | --cluster-resource-scope-no-group-kinds
          | --cluster-resource-scope-selected-group-kinds=[CLUSTER_RESOURCE_SCOPE_SELECTED_GROUP_KINDS,
          ...]]
        [--substitution-rules-file=SUBSTITUTION_RULES_FILE
          | --transformation-rules-file=TRANSFORMATION_RULES_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container backup-restore restore-plans create` | `RESTORE_PLAN` | POSITIONAL ARGUMENTS | ID of the restore plan or fully qualified identifier for the restore plan. |
| `gcloud beta container backup-restore restore-plans create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-plans create` | `--backup-plan=BACKUP_PLAN` | REQUIRED FLAGS | The BackupPlan from which Backups may be used as the source for Restores created via this RestorePlan. |
| `gcloud beta container backup-restore restore-plans create` | `--cluster=CLUSTER` | REQUIRED FLAGS | The target cluster into which Restores created via this RestorePlan will restore data. |
| `gcloud beta container backup-restore restore-plans create` | `--all-namespaces` | REQUIRED FLAGS | If true, restore all namespaced resources in the backup. |
| `gcloud beta container backup-restore restore-plans create` | `--excluded-namespaces=[EXCLUDED_NAMESPACES,...]` | REQUIRED FLAGS | List of selected namespaces to skip. |
| `gcloud beta container backup-restore restore-plans create` | `--no-namespaces` | REQUIRED FLAGS | If true, do not restore any namespaced resources in the backup. |
| `gcloud beta container backup-restore restore-plans create` | `--selected-applications=SELECTED_APPLICATIONS` | REQUIRED FLAGS | List of selected applications to restore. |
| `gcloud beta container backup-restore restore-plans create` | `--selected-namespaces=[SELECTED_NAMESPACES,...]` | REQUIRED FLAGS | List of selected namespaces to restore. |
| `gcloud beta container backup-restore restore-plans create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restore-plans create` | `--cluster-resource-conflict-policy=CLUSTER_RESOURCE_CONFLICT_POLICY` | OPTIONAL FLAGS | Define how to handle restore-time conflicts for cluster-scoped resources. |
| `gcloud beta container backup-restore restore-plans create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the restore plan. |
| `gcloud beta container backup-restore restore-plans create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta container backup-restore restore-plans create` | `--namespaced-resource-restore-mode=NAMESPACED_RESOURCE_RESTORE_MODE` | OPTIONAL FLAGS | Define how to handle restore-time conflicts for namespaced resources. |
| `gcloud beta container backup-restore restore-plans create` | `--restore-order-file=RESTORE_ORDER_FILE` | OPTIONAL FLAGS | If provided, defines a custom order that can be used in a restore, which includes dependencies between two group kinds that must be honored during a restore, a satisfying group kind and a requiring group kind. |
| `gcloud beta container backup-restore restore-plans create` | `--volume-data-restore-policy=VOLUME_DATA_RESTORE_POLICY` | OPTIONAL FLAGS | Define how data is populated for restored volumes. Default: "no-volume-data-restoration". |
| `gcloud beta container backup-restore restore-plans create` | `--volume-data-restore-policy-bindings=[VOLUME_TYPE=POLICY,...]` | OPTIONAL FLAGS | Dict that binds a supported volume type to a volume data restore policy. e.g. gce-persistent-disk=restore-volume-data-from-backup for a binding that results in Persistent Disk volumes being restored using the "restore volume data from backup" policy. |
| `gcloud beta container backup-restore restore-plans create` | `--cluster-resource-scope-all-group-kinds` | OPTIONAL FLAGS | If true, all valid cluster-scoped resources will be restored. |
| `gcloud beta container backup-restore restore-plans create` | `--cluster-resource-scope-excluded-group-kinds=[CLUSTER_RESOURCE_SCOPE_EXCLUDED_GROUP_KINDS,...]` | OPTIONAL FLAGS | List of cluster-scoped resource group kinds to NOT restore from the backup. |
| `gcloud beta container backup-restore restore-plans create` | `--cluster-resource-scope-no-group-kinds` | OPTIONAL FLAGS | If true, no cluster-scoped resources will be restored. |
| `gcloud beta container backup-restore restore-plans create` | `--cluster-resource-scope-selected-group-kinds=[CLUSTER_RESOURCE_SCOPE_SELECTED_GROUP_KINDS,...]` | OPTIONAL FLAGS | List of cluster-scoped resource group kinds to restore from the backup. |
| `gcloud beta container backup-restore restore-plans create` | `--substitution-rules-file=SUBSTITUTION_RULES_FILE` | OPTIONAL FLAGS | (DEPRECATED) If provided, defines a set of resource transformations that will be applied to resources from the source backup before they are created in the target cluster. |
| `gcloud beta container backup-restore restore-plans create` | `--transformation-rules-file=TRANSFORMATION_RULES_FILE` | OPTIONAL FLAGS | If provided, defines a set of resource transformations that will be applied to resources from the source backup before they are created in the target cluster. |
| `gcloud beta container backup-restore restore-plans delete` | `RESTORE_PLAN` | POSITIONAL ARGUMENTS | ID of the restore plan or fully qualified identifier for the restore plan. |
| `gcloud beta container backup-restore restore-plans delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-plans delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restore-plans delete` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore restore-plans describe` | `RESTORE_PLAN` | POSITIONAL ARGUMENTS | ID of the restore plan or fully qualified identifier for the restore plan. |
| `gcloud beta container backup-restore restore-plans describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-plans get-iam-policy` | `RESTORE_PLAN` | POSITIONAL ARGUMENTS | ID of the restore plan or fully qualified identifier for the restore plan. |
| `gcloud beta container backup-restore restore-plans get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-plans get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore restore-plans get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore restore-plans get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore restore-plans get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore restore-plans list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta container backup-restore restore-plans list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore restore-plans list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore restore-plans list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore restore-plans list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore restore-plans list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta container backup-restore restore-plans set-iam-policy` | `RESTORE_PLAN` | POSITIONAL ARGUMENTS | ID of the restore plan or fully qualified identifier for the restore plan. |
| `gcloud beta container backup-restore restore-plans set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-plans set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta container backup-restore restore-plans update` | `RESTORE_PLAN` | POSITIONAL ARGUMENTS | ID of the restore plan or fully qualified identifier for the restore plan. |
| `gcloud beta container backup-restore restore-plans update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-plans update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restore-plans update` | `--cluster-resource-conflict-policy=CLUSTER_RESOURCE_CONFLICT_POLICY` | FLAGS | Define how to handle restore-time conflicts for cluster-scoped resources. |
| `gcloud beta container backup-restore restore-plans update` | `--description=DESCRIPTION` | FLAGS | The description of the restore plan. |
| `gcloud beta container backup-restore restore-plans update` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore restore-plans update` | `--namespaced-resource-restore-mode=NAMESPACED_RESOURCE_RESTORE_MODE` | FLAGS | Define how to handle restore-time conflicts for namespaced resources. |
| `gcloud beta container backup-restore restore-plans update` | `--restore-order-file=RESTORE_ORDER_FILE` | FLAGS | If provided, defines a custom order that can be used in a restore, which includes dependencies between two group kinds that must be honored during a restore, a satisfying group kind and a requiring group kind. |
| `gcloud beta container backup-restore restore-plans update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta container backup-restore restore-plans update` | `--volume-data-restore-policy=VOLUME_DATA_RESTORE_POLICY` | FLAGS | Define how data is populated for restored volumes. Default: "no-volume-data-restoration". |
| `gcloud beta container backup-restore restore-plans update` | `--volume-data-restore-policy-bindings=[VOLUME_TYPE=POLICY,...]` | FLAGS | Dict that binds a supported volume type to a volume data restore policy. e.g. gce-persistent-disk=restore-volume-data-from-backup for a binding that results in Persistent Disk volumes being restored using the "restore volume data from backup" policy. |
| `gcloud beta container backup-restore restore-plans update` | `--all-namespaces` | FLAGS | If true, restore all namespaced resources in the backup. |
| `gcloud beta container backup-restore restore-plans update` | `--excluded-namespaces=[EXCLUDED_NAMESPACES,...]` | FLAGS | List of selected namespaces to skip. |
| `gcloud beta container backup-restore restore-plans update` | `--no-namespaces` | FLAGS | If true, do not restore any namespaced resources in the backup. |
| `gcloud beta container backup-restore restore-plans update` | `--selected-applications=SELECTED_APPLICATIONS` | FLAGS | List of selected applications to restore. |
| `gcloud beta container backup-restore restore-plans update` | `--selected-namespaces=[SELECTED_NAMESPACES,...]` | FLAGS | List of selected namespaces to restore. |
| `gcloud beta container backup-restore restore-plans update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta container backup-restore restore-plans update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud beta container backup-restore restore-plans update` | `--cluster-resource-scope-all-group-kinds` | FLAGS | If true, all valid cluster-scoped resources will be restored. |
| `gcloud beta container backup-restore restore-plans update` | `--cluster-resource-scope-excluded-group-kinds=[CLUSTER_RESOURCE_SCOPE_EXCLUDED_GROUP_KINDS,...]` | FLAGS | List of cluster-scoped resource group kinds to NOT restore from the backup. |
| `gcloud beta container backup-restore restore-plans update` | `--cluster-resource-scope-no-group-kinds` | FLAGS | If true, no cluster-scoped resources will be restored. |
| `gcloud beta container backup-restore restore-plans update` | `--cluster-resource-scope-selected-group-kinds=[CLUSTER_RESOURCE_SCOPE_SELECTED_GROUP_KINDS,...]` | FLAGS | List of cluster-scoped resource group kinds to restore from the backup. |
| `gcloud beta container backup-restore restore-plans update` | `--substitution-rules-file=SUBSTITUTION_RULES_FILE` | FLAGS | (DEPRECATED) If provided, defines a set of resource transformations that will be applied to resources from the source backup before they are created in the target cluster. |
| `gcloud beta container backup-restore restore-plans update` | `--transformation-rules-file=TRANSFORMATION_RULES_FILE` | FLAGS | If provided, defines a set of resource transformations that will be applied to resources from the source backup before they are created in the target cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_PLAN_ID`, `CLUSTER_ID`, `RESTORE_PLAN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/restore-plans (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
