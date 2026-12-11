---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/operations
---

# gcloud dataproc operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc operations cancel - cancel an active operation

SYNOPSIS
    gcloud dataproc operations cancel (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel an active operation.

EXAMPLES
    To cancel an operation, run:

        $ gcloud dataproc operations cancel operation_id \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to cancel. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the operation. Each Dataproc region constitutes
          an independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc operations cancel

        $ gcloud beta dataproc operations cancel
```

### gcloud dataproc operations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc operations delete - delete the record of an inactive
        operation

SYNOPSIS
    gcloud dataproc operations delete (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the record of an inactive operation.

EXAMPLES
    To delete the record of an operation, run:

        $ gcloud dataproc operations delete operation_id \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the operation. Each Dataproc region constitutes
          an independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc operations delete

        $ gcloud beta dataproc operations delete
```

### gcloud dataproc operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc operations describe - view the details of an operation

SYNOPSIS
    gcloud dataproc operations describe (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    View the details of an operation.

EXAMPLES
    To view the details of an operation, run:

        $ gcloud dataproc operations describe operation_id \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the operation. Each Dataproc region constitutes
          an independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc operations describe

        $ gcloud beta dataproc operations describe
```

### gcloud dataproc operations get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--region=REGION`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc operations get-iam-policy - get IAM policy for an operation

SYNOPSIS
    gcloud dataproc operations get-iam-policy (OPERATION : --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for an operation, given an operation ID.

EXAMPLES
    The following command prints the IAM policy for an operation with the ID
    example-operation:

        $ gcloud dataproc operations get-iam-policy example-operation \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to retrieve the policy for.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the operation. Each Dataproc region constitutes
          an independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc operations get-iam-policy

        $ gcloud beta dataproc operations get-iam-policy
```

### gcloud dataproc operations list

```text
NAME
    gcloud dataproc operations list - view the list of all operations

SYNOPSIS
    gcloud dataproc operations list [--cluster=CLUSTER] [--region=REGION]
        [--state-filter=STATE_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    View a list of operations in a project. An optional filter can be used to
    constrain the operations returned. Filters are case-sensitive and have the
    following syntax:

        field = value [AND [field = value]] ...

    where field is either of status.state or labels.[KEY], where [KEY] is a
    label key. value can be * to match all values. status.state is one of:
    PENDING, ACTIVE, DONE. Only the logical AND operator is supported;
    space-separated items are treated as having an implicit AND operator.

EXAMPLES
    To see the list of all operations in Dataproc's 'us-central1' region, run:

        $ gcloud dataproc operations list --region='us-central1'

    To see the list of all create cluster operations in Dataproc's 'global'
    region, run:

        $ gcloud dataproc operations list --region='global' \
            --filter='operationType = CREATE'

    To see the list of all active operations in a cluster named 'mycluster'
    located in Dataproc's 'global' region, run:

        $ gcloud dataproc operations list --region='global' \
            --filter='status.state = RUNNING AND
          clusterName = mycluster'

    To see a list of all pending operations with the label env=staging on
    cluster mycluster located in Dataproc's 'us-central1' region, run:

        $ gcloud dataproc operations list --region='us-central1' \
            --filter='status.state = PENDING
          AND labels.env = staging AND clusterName = mycluster'

FLAGS
     --cluster=CLUSTER
        Restrict to the operations of this Dataproc cluster. This flag is
        ignored when --filter is specified. The equivalent term in a --filter
        expression is: clusterName = myclustername

     --region=REGION
        Dataproc region to use. Each Dataproc region constitutes an independent
        resource namespace constrained to deploying instances into Compute
        Engine zones inside the region. Overrides the default dataproc/region
        property value for this command invocation.

     --state-filter=STATE_FILTER
        Filter by cluster state. This flag is ignored when --filter is
        specified. The equivalent term in a --filter expression is:
        status.state = ACTIVE. STATE_FILTER must be one of: active, inactive.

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

     --page-size=PAGE_SIZE; default=100
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 100.
        Paging may be applied before or after --filter and --limit depending on
        the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc operations list

        $ gcloud beta dataproc operations list
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud dataproc operations list \
    --region='global' \
    --filter='status.state = RUNNING AND clusterName = mycluster'

gcloud dataproc operations list \
    --region='us-central1' \
    --filter='status.state = PENDING AND labels.env = staging AND clusterName = mycluster'
```

### gcloud dataproc operations set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc operations set-iam-policy - set IAM policy for an operation

SYNOPSIS
    gcloud dataproc operations set-iam-policy (OPERATION : --region=REGION)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for an operation, given an operation ID and the policy.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to set the policy on. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the operation. Each Dataproc region constitutes
          an independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc operations set-iam-policy

        $ gcloud beta dataproc operations set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud dataproc operations get-iam-policy example-operation \
    --project=PROJECT_ID \
    --region=REGION
```

### gcloud beta dataproc operations cancel

```text
NAME
    gcloud beta dataproc operations cancel - cancel an active operation

SYNOPSIS
    gcloud beta dataproc operations cancel (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc operations delete

```text
NAME
    gcloud beta dataproc operations delete - delete the record of an inactive
        operation

SYNOPSIS
    gcloud beta dataproc operations delete (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc operations describe

```text
NAME
    gcloud beta dataproc operations describe - view the details of an operation

SYNOPSIS
    gcloud beta dataproc operations describe (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc operations get-iam-policy

```text
NAME
    gcloud beta dataproc operations get-iam-policy - get IAM policy for an
        operation

SYNOPSIS
    gcloud beta dataproc operations get-iam-policy
        (OPERATION : --region=REGION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc operations list

```text
NAME
    gcloud beta dataproc operations list - view the list of all operations

SYNOPSIS
    gcloud beta dataproc operations list [--cluster=CLUSTER] [--region=REGION]
        [--state-filter=STATE_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc operations set-iam-policy

```text
NAME
    gcloud beta dataproc operations set-iam-policy - set IAM policy for an
        operation

SYNOPSIS
    gcloud beta dataproc operations set-iam-policy
        (OPERATION : --region=REGION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc operations cancel

```text
NAME
    gcloud alpha dataproc operations cancel - cancel an active operation

SYNOPSIS
    gcloud alpha dataproc operations cancel (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc operations delete

```text
NAME
    gcloud alpha dataproc operations delete - delete the record of an inactive
        operation

SYNOPSIS
    gcloud alpha dataproc operations delete (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc operations describe

```text
NAME
    gcloud alpha dataproc operations describe - view the details of an
        operation

SYNOPSIS
    gcloud alpha dataproc operations describe (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc operations get-iam-policy

```text
NAME
    gcloud alpha dataproc operations get-iam-policy - get IAM policy for an
        operation

SYNOPSIS
    gcloud alpha dataproc operations get-iam-policy
        (OPERATION : --region=REGION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc operations list

```text
NAME
    gcloud alpha dataproc operations list - view the list of all operations

SYNOPSIS
    gcloud alpha dataproc operations list [--cluster=CLUSTER] [--region=REGION]
        [--state-filter=STATE_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc operations set-iam-policy

```text
NAME
    gcloud alpha dataproc operations set-iam-policy - set IAM policy for an
        operation

SYNOPSIS
    gcloud alpha dataproc operations set-iam-policy
        (OPERATION : --region=REGION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud dataproc operations cancel` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the operation. |
| `gcloud dataproc operations delete` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud dataproc operations delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the operation. |
| `gcloud dataproc operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud dataproc operations describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the operation. |
| `gcloud dataproc operations get-iam-policy` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud dataproc operations get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the operation. |
| `gcloud dataproc operations get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataproc operations get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataproc operations get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataproc operations get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataproc operations list` | `--cluster=CLUSTER` | FLAGS | Restrict to the operations of this Dataproc cluster. |
| `gcloud dataproc operations list` | `--region=REGION` | FLAGS | Dataproc region to use. |
| `gcloud dataproc operations list` | `--state-filter=STATE_FILTER` | FLAGS | Filter by cluster state. |
| `gcloud dataproc operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataproc operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataproc operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud dataproc operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataproc operations set-iam-policy` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud dataproc operations set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the operation. |
| `gcloud dataproc operations set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--region` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (IAM policy examples): the `gcloud dataproc operations get-iam-policy` example names the resource by a short ID and omits `--region`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); the example here adds `--region=REGION` (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
