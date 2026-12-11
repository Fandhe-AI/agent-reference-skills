---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/policies
---

# gcloud iam policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam policies create - create a policy on the given attachment point
        with the given name

SYNOPSIS
    gcloud iam policies create POLICY_ID --attachment-point=ATTACHMENT_POINT
        --kind=KIND --policy-file=POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a policy on the given attachment point with the given name.

EXAMPLES
    The following command creates the IAM policy defined at the resource
    project PROJECT_ID of kind denypolicies and id my-deny-policy from the file
    policy.json:

        $ gcloud iam policies create my-deny-policy \
            --attachment-point=cloudresourcemanager.googleapis.com/projects/PROJECT_ID --kind=denypolicies --policy-file=policy.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     POLICY_ID
        Policy ID that is unique for the resource to which the policy is
        attached.

REQUIRED FLAGS
     --attachment-point=ATTACHMENT_POINT
        Resource to which the policy is attached. For valid formats, see
        https://cloud.google.com/iam/help/deny/attachment-point.

     --kind=KIND
        Policy type. Use denypolicies for deny policies.

     --policy-file=POLICY_FILE
        Path to the file that contains the policy, in JSON or YAML format. For
        valid syntax, see https://cloud.google.com/iam/help/deny/policy-syntax.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam policies create

        $ gcloud beta iam policies create
```

### gcloud iam policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam policies delete - delete a policy on the given attachment point
        with the given name

SYNOPSIS
    gcloud iam policies delete POLICY_ID --attachment-point=ATTACHMENT_POINT
        --kind=KIND [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a policy on the given attachment point with the given name.

EXAMPLES
    The following command deletes the IAM policy defined at the resource
    project PROJECT_ID of kind denypolicies and id POLICY_ID, with etag abc:

        $ gcloud iam policies delete POLICY_ID \
            --attachment-point=cloudresourcemanager.googleapis.com/projects/PROJECT_ID --kind=denypolicies --etag=abc \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     POLICY_ID
        Policy ID that is unique for the resource to which the policy is
        attached.

REQUIRED FLAGS
     --attachment-point=ATTACHMENT_POINT
        Resource to which the policy is attached. For valid formats, see
        https://cloud.google.com/iam/help/deny/attachment-point.

     --kind=KIND
        Policy type. Use denypolicies for deny policies.

OPTIONAL FLAGS
     --etag=ETAG
        Etag that identifies the version of the existing policy. It can be
        obtained by running gcloud iam policies get. When deleting a policy, if
        the etag is omitted, the policy is deleted regardless of its current
        etag. When updating a policy, if the etag is omitted, the update uses
        the etag provided in the policy file.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam policies delete

        $ gcloud beta iam policies delete
```

### gcloud iam policies get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam policies get - get a policy on the given attachment point with
        the given name

SYNOPSIS
    gcloud iam policies get POLICY_ID --attachment-point=ATTACHMENT_POINT
        --kind=KIND [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get a policy on the given attachment point with the given name.

EXAMPLES
    The following command gets the IAM policy defined at the resource project
    PROJECT_ID of kind denypolicies and id POLICY_ID:

        $ gcloud iam policies get POLICY_ID \
            --attachment-point=cloudresourcemanager.googleapis.com/projects/PROJECT_ID --kind=denypolicies \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     POLICY_ID
        Policy ID that is unique for the resource to which the policy is
        attached.

REQUIRED FLAGS
     --attachment-point=ATTACHMENT_POINT
        Resource to which the policy is attached. For valid formats, see
        https://cloud.google.com/iam/help/deny/attachment-point.

     --kind=KIND
        Policy type. Use denypolicies for deny policies.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam policies get

        $ gcloud beta iam policies get
```

### gcloud iam policies list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam policies list - list the policies on the given attachment point

SYNOPSIS
    gcloud iam policies list --attachment-point=ATTACHMENT_POINT --kind=KIND
        [--page_token=PAGE_TOKEN] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the policies on the given attachment point.

EXAMPLES
    The following command lists the IAM policy defined at the resource project
    123 of kind denypolicies:

        $ gcloud iam policies list \
            --attachment-point=cloudresourcemanager.googleapis.com/projects/123 --kind=denypolicies

REQUIRED FLAGS
     --attachment-point=ATTACHMENT_POINT
        Resource to which the policy is attached. For valid formats, see
        https://cloud.google.com/iam/help/deny/attachment-point.

     --kind=KIND
        Policy type. Use denypolicies for deny policies.

FLAGS
     --page_token=PAGE_TOKEN
        Page token received from a previous call. Provide this token to
        retrieve the next page.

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

        $ gcloud alpha iam policies list

        $ gcloud beta iam policies list
```

### gcloud iam policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam policies update - update the policy on the given attachment
        point with the given name

SYNOPSIS
    gcloud iam policies update POLICY_ID --attachment-point=ATTACHMENT_POINT
        --kind=KIND --policy-file=POLICY_FILE [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the policy on the given attachment point with the given name.

EXAMPLES
    The following command updates the IAM policy POLICY_ID, which is
    attached to the resource project PROJECT_ID and has the etag abc:

        $ gcloud iam policies update POLICY_ID \
            --attachment-point=cloudresourcemanager.googleapis.com/projects/PROJECT_ID --kind=denypolicies --policy-file=policy.json \
            --etag=abc \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     POLICY_ID
        Policy ID that is unique for the resource to which the policy is
        attached.

REQUIRED FLAGS
     --attachment-point=ATTACHMENT_POINT
        Resource to which the policy is attached. For valid formats, see
        https://cloud.google.com/iam/help/deny/attachment-point.

     --kind=KIND
        Policy type. Use denypolicies for deny policies.

     --policy-file=POLICY_FILE
        Path to the file that contains the policy, in JSON or YAML format. For
        valid syntax, see https://cloud.google.com/iam/help/deny/policy-syntax.

OPTIONAL FLAGS
     --etag=ETAG
        Etag that identifies the version of the existing policy. It can be
        obtained by running gcloud iam policies get. When deleting a policy, if
        the etag is omitted, the policy is deleted regardless of its current
        etag. When updating a policy, if the etag is omitted, the update uses
        the etag provided in the policy file.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam policies update

        $ gcloud beta iam policies update
```

### gcloud beta iam policies create

```text
NAME
    gcloud beta iam policies create - create a policy on the given attachment
        point with the given name

SYNOPSIS
    gcloud beta iam policies create POLICY_ID
        --attachment-point=ATTACHMENT_POINT --kind=KIND
        --policy-file=POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam policies delete

```text
NAME
    gcloud beta iam policies delete - delete a policy on the given attachment
        point with the given name

SYNOPSIS
    gcloud beta iam policies delete POLICY_ID
        --attachment-point=ATTACHMENT_POINT --kind=KIND [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam policies get

```text
NAME
    gcloud beta iam policies get - get a policy on the given attachment point
        with the given name

SYNOPSIS
    gcloud beta iam policies get POLICY_ID --attachment-point=ATTACHMENT_POINT
        --kind=KIND [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam policies list

```text
NAME
    gcloud beta iam policies list - list the policies on the given attachment
        point

SYNOPSIS
    gcloud beta iam policies list --attachment-point=ATTACHMENT_POINT
        --kind=KIND [--page_token=PAGE_TOKEN] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam policies update

```text
NAME
    gcloud beta iam policies update - update the policy on the given attachment
        point with the given name

SYNOPSIS
    gcloud beta iam policies update POLICY_ID
        --attachment-point=ATTACHMENT_POINT --kind=KIND
        --policy-file=POLICY_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam policies create

```text
NAME
    gcloud alpha iam policies create - create a policy on the given attachment
        point with the given name

SYNOPSIS
    gcloud alpha iam policies create POLICY_ID
        --attachment-point=ATTACHMENT_POINT --kind=KIND
        --policy-file=POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam policies delete

```text
NAME
    gcloud alpha iam policies delete - delete a policy on the given attachment
        point with the given name

SYNOPSIS
    gcloud alpha iam policies delete POLICY_ID
        --attachment-point=ATTACHMENT_POINT --kind=KIND [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam policies get

```text
NAME
    gcloud alpha iam policies get - get a policy on the given attachment point
        with the given name

SYNOPSIS
    gcloud alpha iam policies get POLICY_ID --attachment-point=ATTACHMENT_POINT
        --kind=KIND [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam policies lint-condition

Adapted (not in the official docs): in this help text, the `lint-condition` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TITLE`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha iam policies lint-condition - lint an IAM condition

SYNOPSIS
    gcloud alpha iam policies lint-condition
        (--condition-from-file=CONDITION_FROM_FILE
          | [--expression=EXPRESSION --title=TITLE
          : --description=DESCRIPTION]) [--resource-name=RESOURCE_NAME]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To lint an IAM condition of resource
    //cloudresourcemanager.googleapis.com/v1/projects/example-project, and the
    condtion to lint is expression='true', title='title',
    description='description', run:

        $ gcloud alpha iam policies lint-condition \
            --resource-name='//cloudresourcemanager.googleapis.com/v1/projects/example-project' --expression='true' --title=TITLE \
            --description='description' \
            --project=PROJECT_ID

    To lint an IAM condition of resource
    //cloudresourcemanager.googleapis.com/v1/projects/example-project, and the
    condition is read from a local YAML file condition.yaml, run:

        $ gcloud alpha iam policies lint-condition \
            --resource-name='//cloudresourcemanager.googleapis.com/v1/projects/example-project' --condition-from-file='condition.yaml' \
            --project=PROJECT_ID
```

### gcloud alpha iam policies list

```text
NAME
    gcloud alpha iam policies list - list the policies on the given attachment
        point

SYNOPSIS
    gcloud alpha iam policies list --attachment-point=ATTACHMENT_POINT
        --kind=KIND [--page_token=PAGE_TOKEN] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam policies update

```text
NAME
    gcloud alpha iam policies update - update the policy on the given
        attachment point with the given name

SYNOPSIS
    gcloud alpha iam policies update POLICY_ID
        --attachment-point=ATTACHMENT_POINT --kind=KIND
        --policy-file=POLICY_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam policies create` | `POLICY_ID` | POSITIONAL ARGUMENTS | Policy ID that is unique for the resource to which the policy is attached. |
| `gcloud iam policies create` | `--attachment-point=ATTACHMENT_POINT` | REQUIRED FLAGS | Resource to which the policy is attached. |
| `gcloud iam policies create` | `--kind=KIND` | REQUIRED FLAGS | Policy type. |
| `gcloud iam policies create` | `--policy-file=POLICY_FILE` | REQUIRED FLAGS | Path to the file that contains the policy, in JSON or YAML format. |
| `gcloud iam policies delete` | `POLICY_ID` | POSITIONAL ARGUMENTS | Policy ID that is unique for the resource to which the policy is attached. |
| `gcloud iam policies delete` | `--attachment-point=ATTACHMENT_POINT` | REQUIRED FLAGS | Resource to which the policy is attached. |
| `gcloud iam policies delete` | `--kind=KIND` | REQUIRED FLAGS | Policy type. |
| `gcloud iam policies delete` | `--etag=ETAG` | OPTIONAL FLAGS | Etag that identifies the version of the existing policy. |
| `gcloud iam policies get` | `POLICY_ID` | POSITIONAL ARGUMENTS | Policy ID that is unique for the resource to which the policy is attached. |
| `gcloud iam policies get` | `--attachment-point=ATTACHMENT_POINT` | REQUIRED FLAGS | Resource to which the policy is attached. |
| `gcloud iam policies get` | `--kind=KIND` | REQUIRED FLAGS | Policy type. |
| `gcloud iam policies list` | `--attachment-point=ATTACHMENT_POINT` | REQUIRED FLAGS | Resource to which the policy is attached. |
| `gcloud iam policies list` | `--kind=KIND` | REQUIRED FLAGS | Policy type. |
| `gcloud iam policies list` | `--page_token=PAGE_TOKEN` | FLAGS | Page token received from a previous call. |
| `gcloud iam policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam policies update` | `POLICY_ID` | POSITIONAL ARGUMENTS | Policy ID that is unique for the resource to which the policy is attached. |
| `gcloud iam policies update` | `--attachment-point=ATTACHMENT_POINT` | REQUIRED FLAGS | Resource to which the policy is attached. |
| `gcloud iam policies update` | `--kind=KIND` | REQUIRED FLAGS | Policy type. |
| `gcloud iam policies update` | `--policy-file=POLICY_FILE` | REQUIRED FLAGS | Path to the file that contains the policy, in JSON or YAML format. |
| `gcloud iam policies update` | `--etag=ETAG` | OPTIONAL FLAGS | Etag that identifies the version of the existing policy. |
| `gcloud alpha iam policies lint-condition` | `--condition-from-file=CONDITION_FROM_FILE` | REQUIRED FLAGS | The path to a JSON or YAML file containing the condition. |
| `gcloud alpha iam policies lint-condition` | `--expression=EXPRESSION` | REQUIRED FLAGS | The expression of the condition which evaluates to True or False. |
| `gcloud alpha iam policies lint-condition` | `--title=TITLE` | REQUIRED FLAGS | A title for the expression, i.e. a short string describing its purpose. |
| `gcloud alpha iam policies lint-condition` | `--description=DESCRIPTION` | REQUIRED FLAGS | A description of the expression. |
| `gcloud alpha iam policies lint-condition` | `--resource-name=RESOURCE_NAME` | OPTIONAL FLAGS | The full resource name of the policy containing the condition to lint. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `get` / `lint-condition` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`), fixed names (such as `my-policy`; a name that the example creates is left as it is) or generic names (`title`) are written as placeholders (`POLICY_ID`, `PROJECT_ID`, `TITLE`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
