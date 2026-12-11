---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/snapshot-groups
---

# gcloud compute snapshot-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute snapshot-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute snapshot-groups create - create a Compute Engine
        snapshot group

SYNOPSIS
    gcloud alpha compute snapshot-groups create NAME
        --source-instant-snapshot-group=SOURCE_INSTANT_SNAPSHOT_GROUP [--async]
        [--source-instant-snapshot-group-region=SOURCE_INSTANT_SNAPSHOT_GROUP_REGION | --source-instant-snapshot-group-zone=SOURCE_INSTANT_SNAPSHOT_GROUP_ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a Compute Engine snapshot group named 'NAME_ID' from an
    instant snapshot group 'my-isg' in zone 'us-central1-a', run:

        $ gcloud alpha compute snapshot-groups create NAME_ID \
            --source-instant-snapshot-group=my-isg \
            --source-instant-snapshot-group-zone=us-central1-a \
            --project=PROJECT_ID
```

### gcloud alpha compute snapshot-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute snapshot-groups delete - delete Compute Engine
        snapshot groups

SYNOPSIS
    gcloud alpha compute snapshot-groups delete SNAPSHOT_GROUP_NAME
        [SNAPSHOT_GROUP_NAME ...] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete Compute Engine snapshot groups with the names 'sg-1' and 'sg-2',
    run:

        $ gcloud alpha compute snapshot-groups delete sg-1 sg-2 \
            --project=PROJECT_ID
```

### gcloud alpha compute snapshot-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SNAPSHOT_GROUP_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute snapshot-groups describe - describe a Compute Engine
        snapshot group

SYNOPSIS
    gcloud alpha compute snapshot-groups describe SNAPSHOT_GROUP_NAME
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Compute Engine snapshot group named 'SNAPSHOT_GROUP_NAME_ID', run:

        $ gcloud alpha compute snapshot-groups describe SNAPSHOT_GROUP_NAME_ID \
            --project=PROJECT_ID
```

### gcloud alpha compute snapshot-groups list

```text
NAME
    gcloud alpha compute snapshot-groups list - list Google Compute Engine
        snapshot groups

SYNOPSIS
    gcloud alpha compute snapshot-groups list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all snapshot groups in a project in table form, run:

        $ gcloud alpha compute snapshot-groups list

    To list the URIs of all snapshot groups in a project, run:

        $ gcloud alpha compute snapshot-groups list --uri
```

### gcloud alpha compute snapshot-groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute snapshot-groups set-iam-policy - set the IAM policy
        for a Compute Engine snapshot group

SYNOPSIS
    gcloud alpha compute snapshot-groups set-iam-policy SNAPSHOT_GROUP_NAME
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud alpha compute snapshot-groups get-iam-policy SNAPSHOT_GROUP_NAME_ID \
    --project=PROJECT_ID
```

### gcloud alpha compute snapshot-groups test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute snapshot-groups test-iam-permissions - test IAM
        permissions for a Compute Engine snapshot group

SYNOPSIS
    gcloud alpha compute snapshot-groups test-iam-permissions
        SNAPSHOT_GROUP_NAME --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has compute.snapshotGroups.delete permission on
    my-snapshot-group, run:

        $ gcloud alpha compute snapshot-groups test-iam-permissions \
            my-snapshot-group --permissions=compute.snapshotGroups.delete \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute snapshot-groups create` | `NAME` | POSITIONAL ARGUMENTS | The name of the snapshot group. |
| `gcloud alpha compute snapshot-groups create` | `--source-instant-snapshot-group=SOURCE_INSTANT_SNAPSHOT_GROUP` | REQUIRED FLAGS | The name or URL of the source instant snapshot group. |
| `gcloud alpha compute snapshot-groups create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha compute snapshot-groups create` | `--source-instant-snapshot-group-region=SOURCE_INSTANT_SNAPSHOT_GROUP_REGION` | OPTIONAL FLAGS | Region of the source instant snapshot group to operate on. |
| `gcloud alpha compute snapshot-groups create` | `--source-instant-snapshot-group-zone=SOURCE_INSTANT_SNAPSHOT_GROUP_ZONE` | OPTIONAL FLAGS | Zone of the source instant snapshot group to operate on. |
| `gcloud alpha compute snapshot-groups delete` | `SNAPSHOT_GROUP_NAME [SNAPSHOT_GROUP_NAME ...]` | POSITIONAL ARGUMENTS | Names of the snapshot-groups to delete. |
| `gcloud alpha compute snapshot-groups describe` | `SNAPSHOT_GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the snapshot-group to describe. |
| `gcloud alpha compute snapshot-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute snapshot-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute snapshot-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute snapshot-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute snapshot-groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha compute snapshot-groups set-iam-policy` | `SNAPSHOT_GROUP_NAME` | POSITIONAL ARGUMENTS | ID of the snapshot group or fully qualified identifier for the snapshot group. |
| `gcloud alpha compute snapshot-groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud alpha compute snapshot-groups test-iam-permissions` | `SNAPSHOT_GROUP_NAME` | POSITIONAL ARGUMENTS | ID of the snapshot group or fully qualified identifier for the snapshot group. |
| `gcloud alpha compute snapshot-groups test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | The permissions to test. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/snapshot-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
