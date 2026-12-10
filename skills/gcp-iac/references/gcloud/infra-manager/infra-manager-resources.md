---
source: https://docs.cloud.google.com/sdk/gcloud/reference/infra-manager/resources
---

# gcloud infra-manager resources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud infra-manager resources describe

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager resources describe - describe resources

SYNOPSIS
    gcloud infra-manager resources describe
        (RESOURCE
          : --deployment=DEPLOYMENT --location=LOCATION --revision=REVISION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a resource

EXAMPLES
    To describe a resource compute-resource under revision
    projects/p1/locations/us-central1/deployments/example-deployment/revisions/r-0,
    run:

        $ gcloud infra-manager resources describe \
            projects/p1/locations/us-central1/deployments/example-deployment/revisions/r-0/resources/compute-resource

POSITIONAL ARGUMENTS
     Resource resource - The resource to describe The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument resource on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESOURCE
          ID of the resource or fully qualified identifier for the resource.

          To set the resource attribute:
          + provide the argument resource on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --deployment=DEPLOYMENT
          deployments TBD

          To set the deployment attribute:
          + provide the argument resource on the command line with a fully
            specified name;
          + provide the argument --deployment on the command line.

       --location=LOCATION
          locations TBD

          To set the location attribute:
          + provide the argument resource on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

       --revision=REVISION
          revisions TBD

          To set the revision attribute:
          + provide the argument resource on the command line with a fully
            specified name;
          + provide the argument --revision on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

### gcloud infra-manager resources list

```text
NAME
    gcloud infra-manager resources list - list resources

SYNOPSIS
    gcloud infra-manager resources list
        (--revision=REVISION : --deployment=DEPLOYMENT --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List resources for a deployment revision

EXAMPLES
    To list all resources for a deployment revision,
    projects/p1/locations/l1/deployments/d1/revisions/r-0, run:

        $ gcloud infra-manager resources list \
            --revision=projects/p1/locations/l1/deployments/d1/revisions/r-0

REQUIRED FLAGS
     Revision resource - The deployment revision for which we want to list all
     resources. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --revision=REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument --revision on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --deployment=DEPLOYMENT
          deployments TBD

          To set the deployment attribute:
          + provide the argument --revision on the command line with a fully
            specified name;
          + provide the argument --deployment on the command line.

       --location=LOCATION
          locations TBD

          To set the location attribute:
          + provide the argument --revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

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

API REFERENCE
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud infra-manager resources describe` | `RESOURCE` | POSITIONAL ARGUMENTS | ID of the resource or fully qualified identifier for the resource. |
| `gcloud infra-manager resources describe` | `--deployment=DEPLOYMENT` | POSITIONAL ARGUMENTS | deployments TBD |
| `gcloud infra-manager resources describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | locations TBD |
| `gcloud infra-manager resources describe` | `--revision=REVISION` | POSITIONAL ARGUMENTS | revisions TBD |
| `gcloud infra-manager resources list` | `--revision=REVISION` | REQUIRED FLAGS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud infra-manager resources list` | `--deployment=DEPLOYMENT` | REQUIRED FLAGS | deployments TBD |
| `gcloud infra-manager resources list` | `--location=LOCATION` | REQUIRED FLAGS | locations TBD |
| `gcloud infra-manager resources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud infra-manager resources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud infra-manager resources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud infra-manager resources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud infra-manager resources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/infra-manager/resources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
