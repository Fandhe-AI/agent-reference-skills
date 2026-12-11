---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/recoverable-snapshots
---

# gcloud compute recoverable-snapshots

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute recoverable-snapshots delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute recoverable-snapshots delete - delete Compute Engine
        recoverable snapshots

SYNOPSIS
    gcloud beta compute recoverable-snapshots delete RECOVERABLE_SNAPSHOT_NAME
        [RECOVERABLE_SNAPSHOT_NAME ...] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete Compute Engine recoverable snapshots with the names
    'recoverable-snapshot-1' and 'recoverable-snapshot-2', run:

        $ gcloud beta compute recoverable-snapshots delete \
            recoverable-snapshot-1 recoverable-snapshot-2 \
            --project=PROJECT_ID

    To list all recoverable snapshots that were created before a specific date,
    use the --filter flag with the gcloud beta compute recoverable-snapshots
    list command.

        $ gcloud beta compute recoverable-snapshots list \
            --filter="creationTimestamp<'2017-01-01'" \
            --project=PROJECT_ID

    For more information on how to use --filter with the list command, run $
    gcloud topic filters.
```

### gcloud beta compute recoverable-snapshots describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RECOVERABLE_SNAPSHOT_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute recoverable-snapshots describe - describe a Compute
        Engine recoverable snapshot

SYNOPSIS
    gcloud beta compute recoverable-snapshots describe
        RECOVERABLE_SNAPSHOT_NAME [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a global recoverable snapshot, run:

        $ gcloud beta compute recoverable-snapshots describe \
            RECOVERABLE_SNAPSHOT_NAME_ID \
            --project=PROJECT_ID
```

### gcloud beta compute recoverable-snapshots list

```text
NAME
    gcloud beta compute recoverable-snapshots list - list Google Compute Engine
        recoverable snapshots

SYNOPSIS
    gcloud beta compute recoverable-snapshots list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all recoverable snapshots in a project in table form, run:

        $ gcloud beta compute recoverable-snapshots list

    To list the URIs of all recoverable snapshots in a project, run:

        $ gcloud beta compute recoverable-snapshots list --uri
```

### gcloud beta compute recoverable-snapshots recover

Adapted (not in the official docs): in this help text, the `recover` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); the example sentences and commands are separated onto their own lines (the alternatives are separated by a line `OR`, and no prose stays on a command line); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute recoverable-snapshots recover - recovers a Compute
        Engine recoverable snapshot

SYNOPSIS
    gcloud beta compute recoverable-snapshots recover RECOVERABLE_SNAPSHOT_NAME
        [--snapshot-name=SNAPSHOT_NAME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To recover a recoverable snapshot named recoverable-snapshot-1 with the
    original name, run:

        $ gcloud beta compute recoverable-snapshots recover \
            recoverable-snapshot-1 \
            --project=PROJECT_ID

    To recover a recoverable snapshot named
    `recoverable-snapshot-1` with a new name `new-snapshot-name`,
    run:

        $ gcloud beta compute recoverable-snapshots recover \
            recoverable-snapshot-1 --snapshot-name=new-snapshot-name \
            --project=PROJECT_ID
```

### gcloud beta compute recoverable-snapshots set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute recoverable-snapshots set-iam-policy - set the IAM
        policy binding for a Compute Engine recoverable snapshot

SYNOPSIS
    gcloud beta compute recoverable-snapshots set-iam-policy
        RECOVERABLE_SNAPSHOT_NAME POLICY_FILE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta compute recoverable-snapshots get-iam-policy RECOVERABLE_SNAPSHOT_NAME_ID \
    --project=PROJECT_ID
```

### gcloud beta compute recoverable-snapshots test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute recoverable-snapshots test-iam-permissions - test the
        IAM permissions for a Compute Engine recoverable snapshot

SYNOPSIS
    gcloud beta compute recoverable-snapshots test-iam-permissions
        RECOVERABLE_SNAPSHOT_NAME --permissions=[PERMISSION,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has compute.recoverableSnapshots.list permission on
    the recoverable snapshot 'my-recoverable-snapshot', run:

        $ gcloud beta compute recoverable-snapshots test-iam-permissions \
          my-recoverable-snapshot \
          --permissions=compute.recoverableSnapshots.list \
          --project=PROJECT_ID
```

### gcloud alpha compute recoverable-snapshots delete

```text
NAME
    gcloud alpha compute recoverable-snapshots delete - delete Compute Engine
        recoverable snapshots

SYNOPSIS
    gcloud alpha compute recoverable-snapshots delete RECOVERABLE_SNAPSHOT_NAME
        [RECOVERABLE_SNAPSHOT_NAME ...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute recoverable-snapshots describe

```text
NAME
    gcloud alpha compute recoverable-snapshots describe - describe a Compute
        Engine recoverable snapshot

SYNOPSIS
    gcloud alpha compute recoverable-snapshots describe
        RECOVERABLE_SNAPSHOT_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute recoverable-snapshots list

```text
NAME
    gcloud alpha compute recoverable-snapshots list - list Google Compute
        Engine recoverable snapshots

SYNOPSIS
    gcloud alpha compute recoverable-snapshots list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute recoverable-snapshots recover

```text
NAME
    gcloud alpha compute recoverable-snapshots recover - recovers a Compute
        Engine recoverable snapshot

SYNOPSIS
    gcloud alpha compute recoverable-snapshots recover
        RECOVERABLE_SNAPSHOT_NAME [--snapshot-name=SNAPSHOT_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute recoverable-snapshots set-iam-policy

```text
NAME
    gcloud alpha compute recoverable-snapshots set-iam-policy - set the IAM
        policy binding for a Compute Engine recoverable snapshot

SYNOPSIS
    gcloud alpha compute recoverable-snapshots set-iam-policy
        RECOVERABLE_SNAPSHOT_NAME POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute recoverable-snapshots test-iam-permissions

```text
NAME
    gcloud alpha compute recoverable-snapshots test-iam-permissions - test the
        IAM permissions for a Compute Engine recoverable snapshot

SYNOPSIS
    gcloud alpha compute recoverable-snapshots test-iam-permissions
        RECOVERABLE_SNAPSHOT_NAME --permissions=[PERMISSION,...]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute recoverable-snapshots delete` | `RECOVERABLE_SNAPSHOT_NAME [RECOVERABLE_SNAPSHOT_NAME ...]` | POSITIONAL ARGUMENTS | Names of the recoverable-snapshots to delete. |
| `gcloud beta compute recoverable-snapshots describe` | `RECOVERABLE_SNAPSHOT_NAME` | POSITIONAL ARGUMENTS | Name of the recoverable-snapshot to describe. |
| `gcloud beta compute recoverable-snapshots list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta compute recoverable-snapshots list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta compute recoverable-snapshots list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta compute recoverable-snapshots list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta compute recoverable-snapshots list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta compute recoverable-snapshots recover` | `RECOVERABLE_SNAPSHOT_NAME` | POSITIONAL ARGUMENTS | Name of the recoverable-snapshot to recover. |
| `gcloud beta compute recoverable-snapshots recover` | `--snapshot-name=SNAPSHOT_NAME` | FLAGS | Name of the snapshot after the recovery. |
| `gcloud beta compute recoverable-snapshots set-iam-policy` | `RECOVERABLE_SNAPSHOT_NAME` | POSITIONAL ARGUMENTS | Name of the recoverable-snapshot to set the IAM policy on. |
| `gcloud beta compute recoverable-snapshots set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta compute recoverable-snapshots test-iam-permissions` | `RECOVERABLE_SNAPSHOT_NAME` | POSITIONAL ARGUMENTS | Name of the recoverable-snapshot to test IAM permissions for. |
| `gcloud beta compute recoverable-snapshots test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | The set of permissions to check for the resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `recover` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud beta compute recoverable-snapshots describe` example on the same line as the sentence before it ("... run:        $ gcloud beta compute recoverable-snapshots describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud beta compute recoverable-snapshots recover` example on the same line as the sentence before it ("... run:        $ gcloud beta compute recoverable-snapshots recover ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help of the `gcloud beta compute recoverable-snapshots recover` command puts an example command on the same line as the sentence before it, or joins the alternatives with a prose `OR` (or a sentence such as "To list ...") on a command line; this page puts the sentences, the `OR` separators and each command on separate lines, so a copied command does not carry prose as extra arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/recoverable-snapshots (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
