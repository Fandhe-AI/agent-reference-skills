---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/deployments
---

# gcloud apigee deployments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apigee deployments describe

```text
NAME
    gcloud apigee deployments describe - describe an Apigee API proxy
        deployment

SYNOPSIS
    gcloud apigee deployments describe
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Apigee API proxy deployment.

    gcloud apigee deployments describe retrieves the status of a specific API
    proxy's deployment to a specific environment.

EXAMPLES
    To get the status of a deployment in the active Cloud Platform project,
    which deploys my-proxy into the prod environment, run:

        $ gcloud apigee deployments describe --api=my-proxy \
          --environment=prod

    To get the status of that deployment as a JSON object, run:

        $ gcloud apigee deployments describe --api=my-proxy \
          --environment=prod --format=json

    To get the status of a deployment in an organization called my-org, which
    deploys version 3 of the proxy my-proxy into the test environment, run:

        $ gcloud apigee deployments describe 3 --organization=my-org \
          --environment=test --api=my-proxy

POSITIONAL ARGUMENTS
     Revision resource - API proxy revision and environment of the deployment
     to be described.

     To get a list of deployed proxies and their environments, run:

         $ gcloud apigee deployments list

     REVISION can either be a positive revision number, or the special value
     auto, which will choose whichever revision of API is currently deployed in
     ENVIRONMENT, or return an error if more than one revision is deployed.

    If REVISION is unspecified, the default is auto.

        The arguments in this group can be used to specify the attributes of this resource.

     [REVISION]
        ID of the revision or fully qualified identifier for the revision.

        To set the revision attribute:
        * provide the argument REVISION on the command line;
        * leave the argument unspecified for it to be chosen automatically.

     --api=API
        Deployed API proxy.

        To set the api attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --api on the command line.

     --environment=ENVIRONMENT
        Environment in which the proxy was deployed.

        To set the environment attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --environment on the command line.

     --organization=ORGANIZATION
        Apigee Organization of the proxy and environment. If unspecified, the
        Cloud Platform project's associated organization will be used.

        To set the organization attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --organization on the command line;
        * set the property [project] or provide the argument [--project] on
          the command line, using a Cloud Platform project with an associated
          Apigee organization.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee deployments describe

        $ gcloud beta apigee deployments describe
```

### gcloud apigee deployments list

```text
NAME
    gcloud apigee deployments list - list Apigee API proxy deployments

SYNOPSIS
    gcloud apigee deployments list
        [--api=API --environment=ENVIRONMENT
          --organization=ORGANIZATION --revision=REVISION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Apigee API proxy deployments.

    gcloud apigee deployments list lists deployments of API proxies, optionally
    filtered by environment, proxy name, proxy revision, or a combination of
    these.

EXAMPLES
    To list all deployments for the active Cloud Platform project, run:

        $ gcloud apigee deployments list

    To list all deployments in an Apigee organization called my-org, run:

        $ gcloud apigee deployments list --organization=my-org

    To list all deployments of an API proxy called my-proxy in the active Cloud
    Platform project, run:

        $ gcloud apigee deployments list --api=my-proxy

    To list all deployments to the test environment of the active Cloud
    Platform project, formatted as a JSON array, run:

        $ gcloud apigee deployments list --environment=test --format=json

    To list all deployments of my-proxy to the test environment in an Apigee
    organization called my-org, run:

        $ gcloud apigee deployments list --organization=my-org \
          --api=my-proxy --environment=test

FLAGS
     Revision resource - API proxy revision and environment whose deployments
     should be listed. Providing a REVISION is only valid if API is also
     specified. If no REVISION is provided, all deployed revisions that match
     the other arguments will be included. The arguments in this group can be
     used to specify the attributes of this resource.

     --api=API
        The API proxy whose deployments should be listed. If not provided, all
        proxies will be listed. To get a list of existing API proxies, run
        gcloud apigee apis list.

        To set the api attribute:
        * provide the argument --revision on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --api on the command line;
        * leave the argument unspecified for it to be chosen automatically.

     --environment=ENVIRONMENT
        The environment whose deployments should be listed. If not provided,
        all environments will be listed. To get a list of available
        environments, run gcloud apigee environments list.

        To set the environment attribute:
        * provide the argument --revision on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --environment on the command line;
        * leave the argument unspecified for it to be chosen automatically.

     --organization=ORGANIZATION
        The organization whose deployments should be listed.If unspecified, the
        Cloud Platform project's associated organization will be used.

        To set the organization attribute:
        * provide the argument --revision on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --organization on the command line;
        * set the property [project] or provide the argument [--project] on
          the command line, using a Cloud Platform project with an associated
          Apigee organization.

     --revision=REVISION
        ID of the revision or fully qualified identifier for the revision.

        To set the revision attribute:
        * provide the argument --revision on the command line;
        * leave the argument unspecified for it to be chosen automatically.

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

        $ gcloud alpha apigee deployments list

        $ gcloud beta apigee deployments list
```

### gcloud beta apigee deployments describe

```text
NAME
    gcloud beta apigee deployments describe - describe an Apigee API proxy
        deployment

SYNOPSIS
    gcloud beta apigee deployments describe
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee deployments list

```text
NAME
    gcloud beta apigee deployments list - list Apigee API proxy deployments

SYNOPSIS
    gcloud beta apigee deployments list
        [--api=API --environment=ENVIRONMENT
          --organization=ORGANIZATION --revision=REVISION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee deployments describe

```text
NAME
    gcloud alpha apigee deployments describe - describe an Apigee API proxy
        deployment

SYNOPSIS
    gcloud alpha apigee deployments describe
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee deployments list

```text
NAME
    gcloud alpha apigee deployments list - list Apigee API proxy deployments

SYNOPSIS
    gcloud alpha apigee deployments list
        [--api=API --environment=ENVIRONMENT
          --organization=ORGANIZATION --revision=REVISION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apigee deployments describe` | `[REVISION]` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud apigee deployments describe` | `--api=API` | POSITIONAL ARGUMENTS | Deployed API proxy. |
| `gcloud apigee deployments describe` | `--environment=ENVIRONMENT` | POSITIONAL ARGUMENTS | Environment in which the proxy was deployed. |
| `gcloud apigee deployments describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee Organization of the proxy and environment. |
| `gcloud apigee deployments list` | `--api=API` | FLAGS | The API proxy whose deployments should be listed. |
| `gcloud apigee deployments list` | `--environment=ENVIRONMENT` | FLAGS | The environment whose deployments should be listed. |
| `gcloud apigee deployments list` | `--organization=ORGANIZATION` | FLAGS | The organization whose deployments should be listed.If unspecified, the Cloud Platform project's associated organization will be used. |
| `gcloud apigee deployments list` | `--revision=REVISION` | FLAGS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud apigee deployments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apigee deployments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apigee deployments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apigee deployments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apigee deployments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
