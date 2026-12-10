---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-approval/requests
---

# gcloud access-approval requests

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-approval requests approve

```text
NAME
    gcloud access-approval requests approve - approve an Access Approval
        request

SYNOPSIS
    gcloud access-approval requests approve NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Approve an Access Approval request. This will raise an error if the request
    does not exist or is not in a pending state.

EXAMPLES
    To approve an approval request using its name (e.g.
    projects/12345/approvalRequests/abc123), run:

        $ gcloud access-approval requests approve \
            projects/12345/approvalRequests/abc123

POSITIONAL ARGUMENTS
     NAME
        Name of the Access Approval request to invalidate

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-approval requests approve

        $ gcloud beta access-approval requests approve
```

### gcloud access-approval requests dismiss

```text
NAME
    gcloud access-approval requests dismiss - dismiss an Access Approval
        request

SYNOPSIS
    gcloud access-approval requests dismiss NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Dismiss an Access Approval request. Note: this does not deny access to the
    resource if another request has been made and approved for the same
    resource. This will raise an error if the request does not exist.

EXAMPLES
    To dismiss an approval request using its name (e.g.
    projects/12345/approvalRequests/abc123), run:

        $ gcloud access-approval requests dismiss \
            projects/12345/approvalRequests/abc123

POSITIONAL ARGUMENTS
     NAME
        Name of the Access Approval request to invalidate

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-approval requests dismiss

        $ gcloud beta access-approval requests dismiss
```

### gcloud access-approval requests get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-approval requests get - get an Access Approval request

SYNOPSIS
    gcloud access-approval requests get NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get an Access Approval Request. Raise error if the request does not exist.

EXAMPLES
    To get an approval request using its name (e.g.
    projects/PROJECT_ID/approvalRequests/abc123), run:

        $ gcloud access-approval requests get \
            projects/PROJECT_ID/approvalRequests/abc123

POSITIONAL ARGUMENTS
     NAME
        Name of the Access Approval request to invalidate

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-approval requests get

        $ gcloud beta access-approval requests get
```

### gcloud access-approval requests invalidate

```text
NAME
    gcloud access-approval requests invalidate - invalidate an Access Approval
        request

SYNOPSIS
    gcloud access-approval requests invalidate NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Invalidate an Access Approval request. This will raise an error if the
    request does not exist or is not in an approved state.

EXAMPLES
    To invalidate an approval request using its name (e.g.
    projects/12345/approvalRequests/abc123), run:

        $ gcloud access-approval requests invalidate \
            projects/12345/approvalRequests/abc123

POSITIONAL ARGUMENTS
     NAME
        Name of the Access Approval request to invalidate

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-approval requests invalidate

        $ gcloud beta access-approval requests invalidate
```

### gcloud access-approval requests list

```text
NAME
    gcloud access-approval requests list - list Access Approval requests

SYNOPSIS
    gcloud access-approval requests list [--state=STATE; default="pending"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Access Approval requests by parent (project/folder/organization).

EXAMPLES
    To list all approval requests owned by project my-project-123, run:

        $ gcloud access-approval requests list --project=my-project-123 \
            --state=all

    To list pending approval requests owned by organization 999, run:

        $ gcloud access-approval requests list --organization=999

    or

        $ gcloud access-approval requests list --organization=999 \
            --state=pending

    Note that the user needs to have permission accessapproval.requests.list on
    the project/folder/organization

FLAGS
     --state=STATE; default="pending"
        filter for request state

     At most one of these can be specified:

       --folder=FOLDER
          Folder number. Only one of --project, --folder, or --organization can
          be provided. If none are provided then it uses config property
          [core/project].

       --organization=ORGANIZATION
          Organization number. Either --project, --folder, or --organization
          must be provided. If none are provided then it uses config property
          [core/project].

       --project=PROJECT
          Project number or id. Only one of --project, --folder, or
          --organization can be provided. If none are provided then it uses
          config property [core/project].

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

        $ gcloud alpha access-approval requests list

        $ gcloud beta access-approval requests list
```

### gcloud beta access-approval requests approve

```text
NAME
    gcloud beta access-approval requests approve - approve an Access Approval
        request

SYNOPSIS
    gcloud beta access-approval requests approve NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-approval requests dismiss

```text
NAME
    gcloud beta access-approval requests dismiss - dismiss an Access Approval
        request

SYNOPSIS
    gcloud beta access-approval requests dismiss NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-approval requests get

```text
NAME
    gcloud beta access-approval requests get - get an Access Approval request

SYNOPSIS
    gcloud beta access-approval requests get NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-approval requests invalidate

```text
NAME
    gcloud beta access-approval requests invalidate - invalidate an Access
        Approval request

SYNOPSIS
    gcloud beta access-approval requests invalidate NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-approval requests list

```text
NAME
    gcloud beta access-approval requests list - list Access Approval requests

SYNOPSIS
    gcloud beta access-approval requests list
        [--state=STATE; default="pending"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval requests approve

```text
NAME
    gcloud alpha access-approval requests approve - approve an Access Approval
        request

SYNOPSIS
    gcloud alpha access-approval requests approve NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval requests dismiss

```text
NAME
    gcloud alpha access-approval requests dismiss - dismiss an Access Approval
        request

SYNOPSIS
    gcloud alpha access-approval requests dismiss NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval requests get

```text
NAME
    gcloud alpha access-approval requests get - get an Access Approval request

SYNOPSIS
    gcloud alpha access-approval requests get NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval requests invalidate

```text
NAME
    gcloud alpha access-approval requests invalidate - invalidate an Access
        Approval request

SYNOPSIS
    gcloud alpha access-approval requests invalidate NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval requests list

```text
NAME
    gcloud alpha access-approval requests list - list Access Approval requests

SYNOPSIS
    gcloud alpha access-approval requests list
        [--state=STATE; default="pending"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-approval requests approve` | `NAME` | POSITIONAL ARGUMENTS | Name of the Access Approval request to invalidate |
| `gcloud access-approval requests dismiss` | `NAME` | POSITIONAL ARGUMENTS | Name of the Access Approval request to invalidate |
| `gcloud access-approval requests get` | `NAME` | POSITIONAL ARGUMENTS | Name of the Access Approval request to invalidate |
| `gcloud access-approval requests invalidate` | `NAME` | POSITIONAL ARGUMENTS | Name of the Access Approval request to invalidate |
| `gcloud access-approval requests list` | `--state=STATE` | FLAGS | filter for request state. Default: "pending". |
| `gcloud access-approval requests list` | `--folder=FOLDER` | FLAGS | Folder number. |
| `gcloud access-approval requests list` | `--organization=ORGANIZATION` | FLAGS | Organization number. |
| `gcloud access-approval requests list` | `--project=PROJECT` | FLAGS | Project number or id. |
| `gcloud access-approval requests list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud access-approval requests list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud access-approval requests list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud access-approval requests list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `get` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `get` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-approval/requests (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
