---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/autoscaling-policies
---

# gcloud dataproc autoscaling-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc autoscaling-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc autoscaling-policies delete - delete an autoscaling policy

SYNOPSIS
    gcloud dataproc autoscaling-policies delete
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes the autoscaling policy
    example-autoscaling-policy:

        $ gcloud dataproc autoscaling-policies delete \
            example-autoscaling-policy \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Autoscaling policy resource - The autoscaling policy to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autoscaling_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTOSCALING_POLICY
          ID of the autoscaling policy or fully qualified identifier for the
          autoscaling policy.

          To set the autoscaling_policy attribute:
          + provide the argument autoscaling_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the autoscaling policy. Each Dataproc region
          constitutes an independent resource namespace constrained to
          deploying instances into Compute Engine zones inside the region.
          Overrides the default dataproc/region property value for this command
          invocation.

          To set the region attribute:
          + provide the argument autoscaling_policy on the command line with
            a fully specified name;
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

        $ gcloud alpha dataproc autoscaling-policies delete

        $ gcloud beta dataproc autoscaling-policies delete
```

### gcloud dataproc autoscaling-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc autoscaling-policies describe - describe an autoscaling
        policy

SYNOPSIS
    gcloud dataproc autoscaling-policies describe
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command prints out the autoscaling policy
    example-autoscaling-policy:

        $ gcloud dataproc autoscaling-policies describe \
            example-autoscaling-policy \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Autoscaling policy resource - The autoscaling policy to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autoscaling_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTOSCALING_POLICY
          ID of the autoscaling policy or fully qualified identifier for the
          autoscaling policy.

          To set the autoscaling_policy attribute:
          + provide the argument autoscaling_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the autoscaling policy. Each Dataproc region
          constitutes an independent resource namespace constrained to
          deploying instances into Compute Engine zones inside the region.
          Overrides the default dataproc/region property value for this command
          invocation.

          To set the region attribute:
          + provide the argument autoscaling_policy on the command line with
            a fully specified name;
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

        $ gcloud alpha dataproc autoscaling-policies describe

        $ gcloud beta dataproc autoscaling-policies describe
```

### gcloud dataproc autoscaling-policies export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc autoscaling-policies export - export an autoscaling policy

SYNOPSIS
    gcloud dataproc autoscaling-policies export
        (AUTOSCALING_POLICY : --region=REGION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exporting an autoscaling policy is similar to describing one, except that
    export omits output only fields, such as the policy id and resource name.
    This is to allow piping the output of export directly into import, which
    requires that output only fields are omitted.

EXAMPLES
    The following command saves the contents of autoscaling policy
    example-autoscaling-policy to a file so that it can be imported later:

        $ gcloud dataproc autoscaling-policies export \
            example-autoscaling-policy --destination=saved-policy.yaml \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Autoscaling policy resource - The autoscaling policy to export. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autoscaling_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTOSCALING_POLICY
          ID of the autoscaling policy or fully qualified identifier for the
          autoscaling policy.

          To set the autoscaling_policy attribute:
          + provide the argument autoscaling_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the autoscaling policy. Each Dataproc region
          constitutes an independent resource namespace constrained to
          deploying instances into Compute Engine zones inside the region.
          Overrides the default dataproc/region property value for this command
          invocation.

          To set the region attribute:
          + provide the argument autoscaling_policy on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported.
        Alternatively, you may omit this flag to write to standard output.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc autoscaling-policies export

        $ gcloud beta dataproc autoscaling-policies export
```

### gcloud dataproc autoscaling-policies get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--region=REGION`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc autoscaling-policies get-iam-policy - get IAM policy for an
        autoscaling policy

SYNOPSIS
    gcloud dataproc autoscaling-policies get-iam-policy
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for an autoscaling policy, given an autoscaling policy
    ID.

EXAMPLES
    The following command prints the IAM policy for an autoscaling policy with
    the ID example-autoscaling-policy:

        $ gcloud dataproc autoscaling-policies get-iam-policy \
            example-autoscaling-policy \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Autoscaling policy resource - The autoscaling policy to retrieve the IAM
     policy for. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument autoscaling_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTOSCALING_POLICY
          ID of the autoscaling policy or fully qualified identifier for the
          autoscaling policy.

          To set the autoscaling_policy attribute:
          + provide the argument autoscaling_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the autoscaling policy. Each Dataproc region
          constitutes an independent resource namespace constrained to
          deploying instances into Compute Engine zones inside the region.
          Overrides the default dataproc/region property value for this command
          invocation.

          To set the region attribute:
          + provide the argument autoscaling_policy on the command line with
            a fully specified name;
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

        $ gcloud alpha dataproc autoscaling-policies get-iam-policy

        $ gcloud beta dataproc autoscaling-policies get-iam-policy
```

### gcloud dataproc autoscaling-policies import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc autoscaling-policies import - import an autoscaling policy

SYNOPSIS
    gcloud dataproc autoscaling-policies import
        (AUTOSCALING_POLICY : --region=REGION) [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the specified autoscaling policy already exists, it will be overwritten.
    Otherwise, a new autoscaling policy will be created. To edit an existing
    autoscaling policy, you can export the autoscaling policy to a file, edit
    its configuration, and then import the new configuration.

    This command does not allow output only fields, such as policy id and
    resource name. It populates the id field based on the resource name
    specified as the first command line argument.

EXAMPLES
    The following command creates or updates the contents of autoscaling policy
    example-autoscaling-policy based on a yaml file:

        $ gcloud dataproc autoscaling-policies import \
            example-autoscaling-policy --source=saved-policy.yaml \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Autoscaling policy resource - The autoscaling policy to import. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autoscaling_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTOSCALING_POLICY
          ID of the autoscaling policy or fully qualified identifier for the
          autoscaling policy.

          To set the autoscaling_policy attribute:
          + provide the argument autoscaling_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the autoscaling policy. Each Dataproc region
          constitutes an independent resource namespace constrained to
          deploying instances into Compute Engine zones inside the region.
          Overrides the default dataproc/region property value for this command
          invocation.

          To set the region attribute:
          + provide the argument autoscaling_policy on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

FLAGS
     --source=SOURCE
        Path to a YAML file containing configuration export data.
        Alternatively, you may omit this flag to read from standard input.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc autoscaling-policies import

        $ gcloud beta dataproc autoscaling-policies import
```

### gcloud dataproc autoscaling-policies list

```text
NAME
    gcloud dataproc autoscaling-policies list - list autoscaling policies

SYNOPSIS
    gcloud dataproc autoscaling-policies list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists all autoscaling policies in Dataproc's
    'us-central1' region:

        $ gcloud dataproc autoscaling-policies list --region=us-central1

FLAGS
     --region=REGION
        Dataproc region to use. Each Dataproc region constitutes an independent
        resource namespace constrained to deploying instances into Compute
        Engine zones inside the region. Overrides the default dataproc/region
        property value for this command invocation.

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

        $ gcloud alpha dataproc autoscaling-policies list

        $ gcloud beta dataproc autoscaling-policies list
```

### gcloud dataproc autoscaling-policies set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc autoscaling-policies set-iam-policy - set IAM policy for an
        autoscaling policy

SYNOPSIS
    gcloud dataproc autoscaling-policies set-iam-policy
        (AUTOSCALING_POLICY : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for an autoscaling policy, given an autoscaling policy
    ID and the IAM policy.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Autoscaling policy resource - The autoscaling policy to retrieve the IAM
     policy for. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument autoscaling_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTOSCALING_POLICY
          ID of the autoscaling policy or fully qualified identifier for the
          autoscaling policy.

          To set the autoscaling_policy attribute:
          + provide the argument autoscaling_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the autoscaling policy. Each Dataproc region
          constitutes an independent resource namespace constrained to
          deploying instances into Compute Engine zones inside the region.
          Overrides the default dataproc/region property value for this command
          invocation.

          To set the region attribute:
          + provide the argument autoscaling_policy on the command line with
            a fully specified name;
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

        $ gcloud alpha dataproc autoscaling-policies set-iam-policy

        $ gcloud beta dataproc autoscaling-policies set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud dataproc autoscaling-policies get-iam-policy example-autoscaling-policy \
    --project=PROJECT_ID \
    --region=REGION
```

### gcloud beta dataproc autoscaling-policies delete

```text
NAME
    gcloud beta dataproc autoscaling-policies delete - delete an autoscaling
        policy

SYNOPSIS
    gcloud beta dataproc autoscaling-policies delete
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc autoscaling-policies describe

```text
NAME
    gcloud beta dataproc autoscaling-policies describe - describe an
        autoscaling policy

SYNOPSIS
    gcloud beta dataproc autoscaling-policies describe
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc autoscaling-policies export

```text
NAME
    gcloud beta dataproc autoscaling-policies export - export an autoscaling
        policy

SYNOPSIS
    gcloud beta dataproc autoscaling-policies export
        (AUTOSCALING_POLICY : --region=REGION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc autoscaling-policies get-iam-policy

```text
NAME
    gcloud beta dataproc autoscaling-policies get-iam-policy - get IAM policy
        for an autoscaling policy

SYNOPSIS
    gcloud beta dataproc autoscaling-policies get-iam-policy
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc autoscaling-policies import

```text
NAME
    gcloud beta dataproc autoscaling-policies import - import an autoscaling
        policy

SYNOPSIS
    gcloud beta dataproc autoscaling-policies import
        (AUTOSCALING_POLICY : --region=REGION) [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc autoscaling-policies list

```text
NAME
    gcloud beta dataproc autoscaling-policies list - list autoscaling policies

SYNOPSIS
    gcloud beta dataproc autoscaling-policies list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc autoscaling-policies set-iam-policy

```text
NAME
    gcloud beta dataproc autoscaling-policies set-iam-policy - set IAM policy
        for an autoscaling policy

SYNOPSIS
    gcloud beta dataproc autoscaling-policies set-iam-policy
        (AUTOSCALING_POLICY : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc autoscaling-policies delete

```text
NAME
    gcloud alpha dataproc autoscaling-policies delete - delete an autoscaling
        policy

SYNOPSIS
    gcloud alpha dataproc autoscaling-policies delete
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc autoscaling-policies describe

```text
NAME
    gcloud alpha dataproc autoscaling-policies describe - describe an
        autoscaling policy

SYNOPSIS
    gcloud alpha dataproc autoscaling-policies describe
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc autoscaling-policies export

```text
NAME
    gcloud alpha dataproc autoscaling-policies export - export an autoscaling
        policy

SYNOPSIS
    gcloud alpha dataproc autoscaling-policies export
        (AUTOSCALING_POLICY : --region=REGION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc autoscaling-policies get-iam-policy

```text
NAME
    gcloud alpha dataproc autoscaling-policies get-iam-policy - get IAM policy
        for an autoscaling policy

SYNOPSIS
    gcloud alpha dataproc autoscaling-policies get-iam-policy
        (AUTOSCALING_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc autoscaling-policies import

```text
NAME
    gcloud alpha dataproc autoscaling-policies import - import an autoscaling
        policy

SYNOPSIS
    gcloud alpha dataproc autoscaling-policies import
        (AUTOSCALING_POLICY : --region=REGION) [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc autoscaling-policies list

```text
NAME
    gcloud alpha dataproc autoscaling-policies list - list autoscaling policies

SYNOPSIS
    gcloud alpha dataproc autoscaling-policies list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc autoscaling-policies set-iam-policy

```text
NAME
    gcloud alpha dataproc autoscaling-policies set-iam-policy - set IAM policy
        for an autoscaling policy

SYNOPSIS
    gcloud alpha dataproc autoscaling-policies set-iam-policy
        (AUTOSCALING_POLICY : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc autoscaling-policies delete` | `AUTOSCALING_POLICY` | POSITIONAL ARGUMENTS | ID of the autoscaling policy or fully qualified identifier for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies describe` | `AUTOSCALING_POLICY` | POSITIONAL ARGUMENTS | ID of the autoscaling policy or fully qualified identifier for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies export` | `AUTOSCALING_POLICY` | POSITIONAL ARGUMENTS | ID of the autoscaling policy or fully qualified identifier for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies export` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud dataproc autoscaling-policies get-iam-policy` | `AUTOSCALING_POLICY` | POSITIONAL ARGUMENTS | ID of the autoscaling policy or fully qualified identifier for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies import` | `AUTOSCALING_POLICY` | POSITIONAL ARGUMENTS | ID of the autoscaling policy or fully qualified identifier for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies import` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing configuration export data. |
| `gcloud dataproc autoscaling-policies list` | `--region=REGION` | FLAGS | Dataproc region to use. |
| `gcloud dataproc autoscaling-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataproc autoscaling-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataproc autoscaling-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud dataproc autoscaling-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataproc autoscaling-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dataproc autoscaling-policies set-iam-policy` | `AUTOSCALING_POLICY` | POSITIONAL ARGUMENTS | ID of the autoscaling policy or fully qualified identifier for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the autoscaling policy. |
| `gcloud dataproc autoscaling-policies set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource. It passes only the positional arguments that the SYNOPSIS takes (the last ones before the policy file); the help example repeats other words before them, which are not part of the command.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--region` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (IAM policy examples): IAM policy examples that name the resource by a short ID omit `--region`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); the examples here, including the read-only example in place of the removed `set-iam-policy` example, add `--region=REGION` (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/autoscaling-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
