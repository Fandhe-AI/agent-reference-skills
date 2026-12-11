---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/list-grantable-roles
---

# gcloud iam list-grantable-roles

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam list-grantable-roles

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam list-grantable-roles - list IAM grantable roles for a resource

SYNOPSIS
    gcloud iam list-grantable-roles RESOURCE [--filter=EXPRESSION]
        [--page-size=PAGE_SIZE; default=300] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command displays the list of grantable roles for a resource. The
    resource can be referenced either via the full resource name or via a URI.
    User can then add IAM policy bindings to grant the roles.

EXAMPLES
    List grantable roles for a project:

        $ gcloud iam list-grantable-roles \
            //cloudresourcemanager.googleapis.com/projects/PROJECT_ID

    List grantable roles for a resource identified via full resource name:

        $ gcloud iam list-grantable-roles \
            //compute.googleapis.com/projects/example-project/zones/us-central1-f/instances/example-instance

    List grantable roles for a resource identified via URI:

        $ gcloud iam list-grantable-roles \
            https://www.googleapis.com/compute/v1/projects/example-project/zones/us-central1-f/instances/example-instance

POSITIONAL ARGUMENTS
     RESOURCE
        The full resource name or URI to get the list of roles for.

        See "Resource Names"
        (https://cloud.google.com/apis/design/resource_names) for details. To
        get a URI from most list commands in gcloud, pass the --uri flag. For
        example:

            $ gcloud compute instances list --project prj --uri \
            https://compute.googleapis.com/compute/v1/projects/prj/zones/us-east1-c/instances/i1 \
            https://compute.googleapis.com/compute/v1/projects/prj/zones/us-east1-d/instances/i2

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE; default=300
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 300.
        Paging may be applied before or after --filter and --limit depending on
        the service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam list-grantable-roles

        $ gcloud beta iam list-grantable-roles
```

### gcloud beta iam list-grantable-roles

```text
NAME
    gcloud beta iam list-grantable-roles - list IAM grantable roles for a
        resource

SYNOPSIS
    gcloud beta iam list-grantable-roles RESOURCE [--filter=EXPRESSION]
        [--page-size=PAGE_SIZE; default=300] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam list-grantable-roles

```text
NAME
    gcloud alpha iam list-grantable-roles - list IAM grantable roles for a
        resource

SYNOPSIS
    gcloud alpha iam list-grantable-roles RESOURCE [--filter=EXPRESSION]
        [--page-size=PAGE_SIZE; default=300] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam list-grantable-roles` | `RESOURCE` | POSITIONAL ARGUMENTS | The full resource name or URI to get the list of roles for. |
| `gcloud iam list-grantable-roles` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam list-grantable-roles` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 300. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/list-grantable-roles (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
