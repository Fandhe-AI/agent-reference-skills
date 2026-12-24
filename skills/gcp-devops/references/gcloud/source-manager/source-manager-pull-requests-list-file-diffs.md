---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/pull-requests/list-file-diffs
---

# gcloud source-manager pull-requests list-file-diffs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source-manager pull-requests list-file-diffs

```text
NAME
    gcloud source-manager pull-requests list-file-diffs - list Secure Source
        Manager pull request file diffs

SYNOPSIS
    gcloud source-manager pull-requests list-file-diffs
        (PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List file diffs for a Secure Source Manager pull request.

EXAMPLES
    To list file diffs for pull request 1 of repository my-repo and location
    us-central1, run the following command:

        $ gcloud source-manager pull-requests list-file-diffs 1 \
            --repository=my-repo --region=us-central1

POSITIONAL ARGUMENTS
     Pull request resource - The Secure Source Manager pull request to list
     file diffs of. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument pull_request on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PULL_REQUEST
          ID of the pull_request or fully qualified identifier for the
          pull_request.

          To set the pull_request attribute:
          + provide the argument pull_request on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument pull_request on the command line with a
            fully specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument pull_request on the command line with a
            fully specified name;
          + provide the argument --repository on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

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
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager pull-requests list-file-diffs

        $ gcloud beta source-manager pull-requests list-file-diffs
```

### gcloud beta source-manager pull-requests list-file-diffs

```text
NAME
    gcloud beta source-manager pull-requests list-file-diffs - list Secure
        Source Manager pull request file diffs

SYNOPSIS
    gcloud beta source-manager pull-requests list-file-diffs
        (PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests list-file-diffs

```text
NAME
    gcloud alpha source-manager pull-requests list-file-diffs - list Secure
        Source Manager pull request file diffs

SYNOPSIS
    gcloud alpha source-manager pull-requests list-file-diffs
        (PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source-manager pull-requests list-file-diffs` | `PULL_REQUEST` | POSITIONAL ARGUMENTS | ID of the pull\_request or fully qualified identifier for the pull\_request. |
| `gcloud source-manager pull-requests list-file-diffs` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager pull-requests list-file-diffs` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager pull-requests list-file-diffs` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager pull-requests list-file-diffs` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud source-manager pull-requests list-file-diffs` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud source-manager pull-requests list-file-diffs` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud source-manager pull-requests list-file-diffs` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/pull-requests/list-file-diffs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
