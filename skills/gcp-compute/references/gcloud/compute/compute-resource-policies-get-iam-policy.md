---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/resource-policies/get-iam-policy
---

# gcloud compute resource-policies get-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute resource-policies get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESOURCE_POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute resource-policies get-iam-policy - get the IAM policy for a
        Compute Engine resource policy

SYNOPSIS
    gcloud compute resource-policies get-iam-policy
        (RESOURCE_POLICY : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute resource-policies get-iam-policy displays the IAM policy
    associated with a Compute Engine resource policy in a project. If formatted
    as JSON, the output can be edited and used as a policy file for
    set-iam-policy. The output includes an "etag" field identifying the version
    emitted and allowing detection of concurrent policy updates; see $ {parent}
    set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for a given resource policy, run:

        $ gcloud compute resource-policies get-iam-policy RESOURCE_POLICY_ID \
            --region=REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Resource policy resource - The resource policy to display the IAM policy
     for. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument resource_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESOURCE_POLICY
          ID of the resource policy or fully qualified identifier for the
          resource policy.

          To set the resource_policy attribute:
          + provide the argument resource_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument resource_policy on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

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

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute resource-policies get-iam-policy

        $ gcloud beta compute resource-policies get-iam-policy
```

### gcloud beta compute resource-policies get-iam-policy

```text
NAME
    gcloud beta compute resource-policies get-iam-policy - get the IAM policy
        for a Compute Engine resource policy

SYNOPSIS
    gcloud beta compute resource-policies get-iam-policy
        (RESOURCE_POLICY : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute resource-policies get-iam-policy

```text
NAME
    gcloud alpha compute resource-policies get-iam-policy - get the IAM policy
        for a Compute Engine resource policy

SYNOPSIS
    gcloud alpha compute resource-policies get-iam-policy
        (RESOURCE_POLICY : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute resource-policies get-iam-policy` | `RESOURCE_POLICY` | POSITIONAL ARGUMENTS | ID of the resource policy or fully qualified identifier for the resource policy. |
| `gcloud compute resource-policies get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute resource-policies get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute resource-policies get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute resource-policies get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute resource-policies get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/resource-policies/get-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
