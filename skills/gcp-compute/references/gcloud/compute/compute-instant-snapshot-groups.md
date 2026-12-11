---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instant-snapshot-groups
---

# gcloud compute instant-snapshot-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instant-snapshot-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instant-snapshot-groups create - create a Compute Engine
        consistency group of instant snapshots

SYNOPSIS
    gcloud compute instant-snapshot-groups create INSTANT_SNAPSHOT_GROUP_NAME
        --source-consistency-group=SOURCE_CONSISTENCY_GROUP
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instant-snapshot-groups create creates an instant snapshot
    group of the consistency group. An Instant Snapshot Group is a Point In
    Time view of the constituent disks of a Consistency Group, they are stored
    in-place as Instant Snapshots on the corresponding disks.

EXAMPLES
    To create an instant snapshot group 'my-instant-snapshot-group' in zone
    'us-east1-a' from a consistency group 'my-consistency-group' in region
    'us-east1', run:

        $ gcloud compute instant-snapshot-groups create \
          my-instant-snapshot-group --zone us-east1-a \
          --source-consistency-group=regions/us-east1/resourcePolicies/policy1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANT_SNAPSHOT_GROUP_NAME
        Name of the instant snapshot group to create.

REQUIRED FLAGS
     --source-consistency-group=SOURCE_CONSISTENCY_GROUP
        Specifies the source consistency group resource policy. The value
        should be the relative name of the resource policy, in the format
        ``regions/REGION/resourcePolicies/POLICY_NAME``. The resource policy is
        always in the same region as the source disks.

OPTIONAL FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the instant snapshot group to create. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

       --zone=ZONE
          Zone of the instant snapshot group to create. If not specified and
          the compute/zone property isn't set, you might be prompted to select
          a zone (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/zone property:

              $ gcloud config set compute/zone ZONE

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          To unset the property, run:

              $ gcloud config unset compute/zone

          Alternatively, the zone can be stored in the environment variable
          CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instant-snapshot-groups create

        $ gcloud beta compute instant-snapshot-groups create
```

### gcloud compute instant-snapshot-groups delete

```text
NAME
    gcloud compute instant-snapshot-groups delete - delete a Compute Engine
        consistency group of instant snapshots

SYNOPSIS
    gcloud compute instant-snapshot-groups delete INSTANT_SNAPSHOT_GROUP_NAME
        [INSTANT_SNAPSHOT_GROUP_NAME ...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Compute Engine consistency group of instant snapshots.

POSITIONAL ARGUMENTS
     INSTANT_SNAPSHOT_GROUP_NAME [INSTANT_SNAPSHOT_GROUP_NAME ...]
        Names of the instant snapshot groups to delete.

FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the instant snapshot groups to delete. If not specified,
          you might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

       --zone=ZONE
          Zone of the instant snapshot groups to delete. If not specified and
          the compute/zone property isn't set, you might be prompted to select
          a zone (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/zone property:

              $ gcloud config set compute/zone ZONE

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          To unset the property, run:

              $ gcloud config unset compute/zone

          Alternatively, the zone can be stored in the environment variable
          CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instant-snapshot-groups delete

        $ gcloud beta compute instant-snapshot-groups delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute instant-snapshot-groups delete INSTANT_SNAPSHOT_GROUP_NAME_ID
```

### gcloud compute instant-snapshot-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instant-snapshot-groups describe - describe a Compute Engine
        consistency group of instant snapshots

SYNOPSIS
    gcloud compute instant-snapshot-groups describe INSTANT_SNAPSHOT_GROUP_NAME
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instant-snapshot-groups describe displays all data
    associated with a Compute Engine consistency group of instant snapshots in
    a project.

EXAMPLES
    To describe the consistency group of instant snapshots
    'instant-snapshot-group-1' in zone 'us-east1-a', run:

        $ gcloud compute instant-snapshot-groups describe \
          instant-snapshot-group-1 --zone=us-east1-a \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANT_SNAPSHOT_GROUP_NAME
        Name of the instant snapshot group to describe.

FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the instant snapshot group to describe. If not specified,
          you might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

       --zone=ZONE
          Zone of the instant snapshot group to describe. If not specified and
          the compute/zone property isn't set, you might be prompted to select
          a zone (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/zone property:

              $ gcloud config set compute/zone ZONE

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          To unset the property, run:

              $ gcloud config unset compute/zone

          Alternatively, the zone can be stored in the environment variable
          CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instant-snapshot-groups describe

        $ gcloud beta compute instant-snapshot-groups describe
```

### gcloud compute instant-snapshot-groups list

```text
NAME
    gcloud compute instant-snapshot-groups list - list Google Compute Engine
        instant snapshot groups

SYNOPSIS
    gcloud compute instant-snapshot-groups list
        [--regions=[REGION,...] | --zones=[ZONE,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instant-snapshot-groups list displays all Google Compute
    Engine instant snapshot groups in a project.

    By default, instant snapshot groups from all regions and instant snapshot
    groups from all zones are listed. The results can be narrowed down by
    providing the --regions or --zones flag.

EXAMPLES
    To list all instant snapshot groups in a project in table form, run:

        $ gcloud compute instant-snapshot-groups list

    To list the URIs of all instant snapshot groups in a project, run:

        $ gcloud compute instant-snapshot-groups list --uri

    To list all instant snapshot groups in the us-central1 and europe-west1
    regions, given they are regional resources, run:

        $ gcloud compute instant-snapshot-groups list \
            --filter="region:( europe-west1 us-central1 )"

    To list all instant snapshot groups in zones us-central1-b and
    europe-west1-d, given they are zonal resources, run:

        $ gcloud compute instant-snapshot-groups list \
            --filter="zone:( europe-west1-d us-central1-b )"

FLAGS
     At most one of these can be specified:

       --regions=[REGION,...]
          If provided, only regional resources are shown. If arguments are
          provided, only resources from the given regions are shown.

       --zones=[ZONE,...]
          If provided, only zonal resources are shown. If arguments are
          provided, only resources from the given zones are shown.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instant-snapshot-groups list

        $ gcloud beta compute instant-snapshot-groups list
```

### gcloud compute instant-snapshot-groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instant-snapshot-groups set-iam-policy - set the IAM policy
        binding for a Compute Engine instant snapshot group

SYNOPSIS
    gcloud compute instant-snapshot-groups set-iam-policy
        INSTANT_SNAPSHOT_GROUP_NAME POLICY_FILE [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instant-snapshot-groups set-iam-policy sets the IAM policy
    for a Compute Engine instant snapshot group as defined in a JSON or YAML
    file.

POSITIONAL ARGUMENTS
     INSTANT_SNAPSHOT_GROUP_NAME
        Name of the instant snapshot group to set IAM policy.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the instant snapshot group to set IAM policy. If not
          specified, you might be prompted to select a region (interactive mode
          only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

       --zone=ZONE
          Zone of the instant snapshot group to set IAM policy. If not
          specified and the compute/zone property isn't set, you might be
          prompted to select a zone (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/zone property:

              $ gcloud config set compute/zone ZONE

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          To unset the property, run:

              $ gcloud config unset compute/zone

          Alternatively, the zone can be stored in the environment variable
          CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instant-snapshot-groups set-iam-policy

        $ gcloud beta compute instant-snapshot-groups set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud compute instant-snapshot-groups get-iam-policy instant-snapshot-group-1 \
    --zone=us-east1-a \
    --project=PROJECT_ID
```

### gcloud compute instant-snapshot-groups test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instant-snapshot-groups test-iam-permissions - test IAM
        permissions for a Compute Engine instant snapshot group

SYNOPSIS
    gcloud compute instant-snapshot-groups test-iam-permissions
        INSTANT_SNAPSHOT_GROUP_NAME --permissions=[PERMISSION,...]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instant-snapshot-groups test-iam-permissions tests the IAM
    permissions that a caller has on a Compute Engine instant snapshot group.

EXAMPLES
    To test if the caller has the 'compute.instantSnapshotGroups.get'
    permission on the instant snapshot group 'instant-snapshot-group-1' in zone
    'us-east1-a', run:

        $ gcloud compute instant-snapshot-groups test-iam-permissions \
          instant-snapshot-group-1 --zone=us-east1-a \
          --permissions=compute.instantSnapshotGroups.get \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANT_SNAPSHOT_GROUP_NAME
        Name of the instant snapshot group to test IAM permissions.

REQUIRED FLAGS
     --permissions=[PERMISSION,...]
        Set of permissions to check for the resource.

OPTIONAL FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the instant snapshot group to test IAM permissions. If not
          specified, you might be prompted to select a region (interactive mode
          only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

       --zone=ZONE
          Zone of the instant snapshot group to test IAM permissions. If not
          specified and the compute/zone property isn't set, you might be
          prompted to select a zone (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/zone property:

              $ gcloud config set compute/zone ZONE

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          To unset the property, run:

              $ gcloud config unset compute/zone

          Alternatively, the zone can be stored in the environment variable
          CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instant-snapshot-groups test-iam-permissions

        $ gcloud beta compute instant-snapshot-groups test-iam-permissions
```

### gcloud beta compute instant-snapshot-groups create

```text
NAME
    gcloud beta compute instant-snapshot-groups create - create a Compute
        Engine consistency group of instant snapshots

SYNOPSIS
    gcloud beta compute instant-snapshot-groups create
        INSTANT_SNAPSHOT_GROUP_NAME
        --source-consistency-group=SOURCE_CONSISTENCY_GROUP
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instant-snapshot-groups delete

```text
NAME
    gcloud beta compute instant-snapshot-groups delete - delete a Compute
        Engine consistency group of instant snapshots

SYNOPSIS
    gcloud beta compute instant-snapshot-groups delete
        INSTANT_SNAPSHOT_GROUP_NAME [INSTANT_SNAPSHOT_GROUP_NAME ...]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instant-snapshot-groups describe

```text
NAME
    gcloud beta compute instant-snapshot-groups describe - describe a Compute
        Engine consistency group of instant snapshots

SYNOPSIS
    gcloud beta compute instant-snapshot-groups describe
        INSTANT_SNAPSHOT_GROUP_NAME [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instant-snapshot-groups list

```text
NAME
    gcloud beta compute instant-snapshot-groups list - list Google Compute
        Engine instant snapshot groups

SYNOPSIS
    gcloud beta compute instant-snapshot-groups list
        [--regions=[REGION,...] | --zones=[ZONE,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instant-snapshot-groups set-iam-policy

```text
NAME
    gcloud beta compute instant-snapshot-groups set-iam-policy - set the IAM
        policy binding for a Compute Engine instant snapshot group

SYNOPSIS
    gcloud beta compute instant-snapshot-groups set-iam-policy
        INSTANT_SNAPSHOT_GROUP_NAME POLICY_FILE [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instant-snapshot-groups test-iam-permissions

```text
NAME
    gcloud beta compute instant-snapshot-groups test-iam-permissions - test IAM
        permissions for a Compute Engine instant snapshot group

SYNOPSIS
    gcloud beta compute instant-snapshot-groups test-iam-permissions
        INSTANT_SNAPSHOT_GROUP_NAME --permissions=[PERMISSION,...]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instant-snapshot-groups create

```text
NAME
    gcloud alpha compute instant-snapshot-groups create - create a Compute
        Engine consistency group of instant snapshots

SYNOPSIS
    gcloud alpha compute instant-snapshot-groups create
        INSTANT_SNAPSHOT_GROUP_NAME
        --source-consistency-group=SOURCE_CONSISTENCY_GROUP
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instant-snapshot-groups delete

```text
NAME
    gcloud alpha compute instant-snapshot-groups delete - delete a Compute
        Engine consistency group of instant snapshots

SYNOPSIS
    gcloud alpha compute instant-snapshot-groups delete
        INSTANT_SNAPSHOT_GROUP_NAME [INSTANT_SNAPSHOT_GROUP_NAME ...]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instant-snapshot-groups describe

```text
NAME
    gcloud alpha compute instant-snapshot-groups describe - describe a Compute
        Engine consistency group of instant snapshots

SYNOPSIS
    gcloud alpha compute instant-snapshot-groups describe
        INSTANT_SNAPSHOT_GROUP_NAME [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instant-snapshot-groups list

```text
NAME
    gcloud alpha compute instant-snapshot-groups list - list Google Compute
        Engine instant snapshot groups

SYNOPSIS
    gcloud alpha compute instant-snapshot-groups list
        [--regions=[REGION,...] | --zones=[ZONE,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instant-snapshot-groups set-iam-policy

```text
NAME
    gcloud alpha compute instant-snapshot-groups set-iam-policy - set the IAM
        policy binding for a Compute Engine instant snapshot group

SYNOPSIS
    gcloud alpha compute instant-snapshot-groups set-iam-policy
        INSTANT_SNAPSHOT_GROUP_NAME POLICY_FILE [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instant-snapshot-groups test-iam-permissions

```text
NAME
    gcloud alpha compute instant-snapshot-groups test-iam-permissions - test
        IAM permissions for a Compute Engine instant snapshot group

SYNOPSIS
    gcloud alpha compute instant-snapshot-groups test-iam-permissions
        INSTANT_SNAPSHOT_GROUP_NAME --permissions=[PERMISSION,...]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instant-snapshot-groups create` | `INSTANT_SNAPSHOT_GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the instant snapshot group to create. |
| `gcloud compute instant-snapshot-groups create` | `--source-consistency-group=SOURCE_CONSISTENCY_GROUP` | REQUIRED FLAGS | Specifies the source consistency group resource policy. |
| `gcloud compute instant-snapshot-groups create` | `--region=REGION` | OPTIONAL FLAGS | Region of the instant snapshot group to create. |
| `gcloud compute instant-snapshot-groups create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instant snapshot group to create. |
| `gcloud compute instant-snapshot-groups delete` | `INSTANT_SNAPSHOT_GROUP_NAME [INSTANT_SNAPSHOT_GROUP_NAME ...]` | POSITIONAL ARGUMENTS | Names of the instant snapshot groups to delete. |
| `gcloud compute instant-snapshot-groups delete` | `--region=REGION` | FLAGS | Region of the instant snapshot groups to delete. |
| `gcloud compute instant-snapshot-groups delete` | `--zone=ZONE` | FLAGS | Zone of the instant snapshot groups to delete. |
| `gcloud compute instant-snapshot-groups describe` | `INSTANT_SNAPSHOT_GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the instant snapshot group to describe. |
| `gcloud compute instant-snapshot-groups describe` | `--region=REGION` | FLAGS | Region of the instant snapshot group to describe. |
| `gcloud compute instant-snapshot-groups describe` | `--zone=ZONE` | FLAGS | Zone of the instant snapshot group to describe. |
| `gcloud compute instant-snapshot-groups list` | `--regions=[REGION,...]` | FLAGS | If provided, only regional resources are shown. |
| `gcloud compute instant-snapshot-groups list` | `--zones=[ZONE,...]` | FLAGS | If provided, only zonal resources are shown. |
| `gcloud compute instant-snapshot-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute instant-snapshot-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute instant-snapshot-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute instant-snapshot-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute instant-snapshot-groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute instant-snapshot-groups set-iam-policy` | `INSTANT_SNAPSHOT_GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the instant snapshot group to set IAM policy. |
| `gcloud compute instant-snapshot-groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute instant-snapshot-groups set-iam-policy` | `--region=REGION` | FLAGS | Region of the instant snapshot group to set IAM policy. |
| `gcloud compute instant-snapshot-groups set-iam-policy` | `--zone=ZONE` | FLAGS | Zone of the instant snapshot group to set IAM policy. |
| `gcloud compute instant-snapshot-groups test-iam-permissions` | `INSTANT_SNAPSHOT_GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the instant snapshot group to test IAM permissions. |
| `gcloud compute instant-snapshot-groups test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | Set of permissions to check for the resource. |
| `gcloud compute instant-snapshot-groups test-iam-permissions` | `--region=REGION` | OPTIONAL FLAGS | Region of the instant snapshot group to test IAM permissions. |
| `gcloud compute instant-snapshot-groups test-iam-permissions` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instant snapshot group to test IAM permissions. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute instant-snapshot-groups delete` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute instant-snapshot-groups delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud compute instant-snapshot-groups create` example on the same line as the sentence before it ("... run:        $ gcloud compute instant-snapshot-groups create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instant-snapshot-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
