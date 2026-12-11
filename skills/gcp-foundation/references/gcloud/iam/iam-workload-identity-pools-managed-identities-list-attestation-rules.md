---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/managed-identities/list-attestation-rules
---

# gcloud iam workload-identity-pools managed-identities list-attestation-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workload-identity-pools managed-identities list-attestation-rules

```text
NAME
    gcloud iam workload-identity-pools managed-identities
        list-attestation-rules - list the attestation rules on a workload
        identity pool managed identity

SYNOPSIS
    gcloud iam workload-identity-pools managed-identities
        list-attestation-rules
        (MANAGED_IDENTITY : --location=LOCATION --namespace=NAMESPACE
          --workload-identity-pool=WORKLOAD_IDENTITY_POOL)
        [--container-id-filter=CONTAINER_ID_FILTER] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the attestation rules on a workload identity pool managed identity.

EXAMPLES
    The following command lists the attestation rules on a workload identity
    pool managed identity my-managed-identity with a container id filter.

        $ gcloud iam workload-identity-pools managed-identities \
            list-attestation-rules my-managed-identity \
            --namespace="my-namespace" \
            --workload-identity-pool="my-workload-identity-pool" \
            --location="global" \
            --container-id-filter="projects/123,projects/456"

POSITIONAL ARGUMENTS
     Workload identity pool managed identity resource - The managed identity to
     list attestation rules. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument managed_identity on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MANAGED_IDENTITY
          ID of the workload identity pool managed identity or fully qualified
          identifier for the workload identity pool managed identity.

          To set the managed_identity attribute:
          + provide the argument managed_identity on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument managed_identity on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The ID to use for the namespace. This value must be 2-63 characters,
          and may contain the characters [a-z0-9-]. The prefix gcp- is reserved
          for use by Google, and may not be specified.

          To set the namespace attribute:
          + provide the argument managed_identity on the command line with a
            fully specified name;
          + provide the argument --namespace on the command line.

       --workload-identity-pool=WORKLOAD_IDENTITY_POOL
          The ID to use for the pool, which becomes the final component of the
          resource name. This value should be 4-32 characters, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the workload-identity-pool attribute:
          + provide the argument managed_identity on the command line with a
            fully specified name;
          + provide the argument --workload-identity-pool on the command
            line.

FLAGS
     --container-id-filter=CONTAINER_ID_FILTER
        Apply a filter on the container ids of the attestation rules being
        listed. Expects a comma-delimited string of project numbers in the
        format projects/<project-number>,....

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
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `MANAGED_IDENTITY` | POSITIONAL ARGUMENTS | ID of the workload identity pool managed identity or fully qualified identifier for the workload identity pool managed identity. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The ID to use for the namespace. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--workload-identity-pool=WORKLOAD_IDENTITY_POOL` | POSITIONAL ARGUMENTS | The ID to use for the pool, which becomes the final component of the resource name. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--container-id-filter=CONTAINER_ID_FILTER` | FLAGS | Apply a filter on the container ids of the attestation rules being listed. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam workload-identity-pools managed-identities list-attestation-rules` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/managed-identities/list-attestation-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
