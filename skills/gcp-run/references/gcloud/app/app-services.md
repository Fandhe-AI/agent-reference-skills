---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/services
---

# gcloud app services

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app services browse

Adapted (not in the official docs): in this help text, the `browse` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app services browse - open the specified service(s) in a browser

SYNOPSIS
    gcloud app services browse SERVICES [SERVICES ...] [--no-launch-browser]
        [--version=VERSION, -v VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Open the specified service(s) in a browser.

EXAMPLES
    To show the url for the default service in the browser, run:

        $ gcloud app services browse default \
            --project=PROJECT_ID

    To show version v1 of service myService in the browser, run:

        $ gcloud app services browse myService --version="v1" \
            --project=PROJECT_ID

    To show multiple services side-by-side, run:

        $ gcloud app services browse default otherService \
            --project=PROJECT_ID

    To show multiple services side-by-side with a specific version, run:

        $ gcloud app services browse s1 s2 --version=v1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICES [SERVICES ...]
        The services to open (optionally filtered by the --version flag).

FLAGS
     --launch-browser
        Launch a browser if possible. When disabled, only displays the URL.
        Enabled by default, use --no-launch-browser to disable.

     --version=VERSION, -v VERSION
        If specified, open services with a given version. If not specified, use
        a version based on the service's traffic split .

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app services browse
```

### gcloud app services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app services delete - delete services in the current project

SYNOPSIS
    gcloud app services delete SERVICES [SERVICES ...] [--version=VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete services in the current project.

EXAMPLES
    To delete a service (and all of its accompanying versions) in the current
    project, run:

        $ gcloud app services delete service1 \
            --project=PROJECT_ID

    To delete multiple services (and all of their accompanying versions) in the
    current project, run:

        $ gcloud app services delete service1 service2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICES [SERVICES ...]
        The service(s) to delete.

FLAGS
     --version=VERSION
        Delete a specific version of the given service(s).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app services delete
```

### gcloud app services describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app services describe - display all data about an existing service

SYNOPSIS
    gcloud app services describe SERVICE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display all data about an existing service.

EXAMPLES
    To show all the data about service s1, run

        $ gcloud app services describe s1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE
        The service to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app services describe
```

### gcloud app services list

```text
NAME
    gcloud app services list - list your existing services

SYNOPSIS
    gcloud app services list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists all services that are currently deployed to the App
    Engine server.

EXAMPLES
    To list all services in the current project, run:

        $ gcloud app services list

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
    This variant is also available:

        $ gcloud beta app services list
```

### gcloud app services set-traffic

Adapted (not in the official docs): in this help text, the `set-traffic` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app services set-traffic - set traffic splitting settings

SYNOPSIS
    gcloud app services set-traffic [SERVICES ...] --splits=SPLITS,[SPLITS,...]
        [--migrate] [--split-by=SPLIT_BY; default="ip"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command sets the traffic split of versions across a service or a
    project.

EXAMPLES
    To send all traffic to 'v2' of service 's1', run:

        $ gcloud app services set-traffic s1 --splits=v2=1 \
            --project=PROJECT_ID

    To split traffic evenly between 'v1' and 'v2' of service 's1', run:

        $ gcloud app services set-traffic s1 --splits=v2=.5,v1=.5 \
            --project=PROJECT_ID

    To split traffic across all services:

        $ gcloud app services set-traffic --splits=v2=.5,v1=.5 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [SERVICES ...]
        The services to modify.

REQUIRED FLAGS
     --splits=SPLITS,[SPLITS,...]
        Key-value pairs describing what proportion of traffic should go to each
        version. The split values are added together and used as weights. The
        exact values do not matter, only their relation to each other. For
        example, v1=2,v2=2 is equivalent to v1=.5,v2=.5

OPTIONAL FLAGS
     --migrate
        The migrate flag determines whether or not to use traffic migration
        during the operation. Traffic migration will attempt to automatically
        migrate traffic from the previous version to the new version, giving
        the autoscaler time to respond. See the documentation here:
        https://cloud.google.com/appengine/docs/python/console/trafficmigration
        for more information.

     --split-by=SPLIT_BY; default="ip"
        Whether to split traffic based on cookie, IP address or random.
        SPLIT_BY must be one of: cookie, ip, random.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app services set-traffic
```

### gcloud app services update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app services update - update service-level settings

SYNOPSIS
    gcloud app services update [SERVICES ...] --ingress=INGRESS
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update ingress traffic settings for an app.

EXAMPLES
    To update ingress traffic settings for the default service, run:

        $ gcloud app services update default --ingress=internal-only \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [SERVICES ...]
        The services to modify.

REQUIRED FLAGS
     --ingress=INGRESS
        Control what traffic can reach the app. INGRESS must be one of: all,
        internal-only, internal-and-cloud-load-balancing.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app services update
```

### gcloud beta app services browse

```text
NAME
    gcloud beta app services browse - open the specified service(s) in a
        browser

SYNOPSIS
    gcloud beta app services browse SERVICES [SERVICES ...]
        [--no-launch-browser] [--version=VERSION, -v VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app services delete

```text
NAME
    gcloud beta app services delete - delete services in the current project

SYNOPSIS
    gcloud beta app services delete SERVICES [SERVICES ...] [--version=VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app services describe

```text
NAME
    gcloud beta app services describe - display all data about an existing
        service

SYNOPSIS
    gcloud beta app services describe SERVICE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app services list

```text
NAME
    gcloud beta app services list - list your existing services

SYNOPSIS
    gcloud beta app services list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app services set-traffic

```text
NAME
    gcloud beta app services set-traffic - set traffic splitting settings

SYNOPSIS
    gcloud beta app services set-traffic [SERVICES ...]
        --splits=SPLITS,[SPLITS,...] [--migrate]
        [--split-by=SPLIT_BY; default="ip"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app services update

```text
NAME
    gcloud beta app services update - update service-level settings

SYNOPSIS
    gcloud beta app services update [SERVICES ...] --ingress=INGRESS
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app services browse` | `SERVICES [SERVICES ...]` | POSITIONAL ARGUMENTS | The services to open (optionally filtered by the --version flag). |
| `gcloud app services browse` | `--launch-browser` | FLAGS | Launch a browser if possible. |
| `gcloud app services browse` | `--version=VERSION, -v VERSION` | FLAGS | If specified, open services with a given version. |
| `gcloud app services delete` | `SERVICES [SERVICES ...]` | POSITIONAL ARGUMENTS | The service(s) to delete. |
| `gcloud app services delete` | `--version=VERSION` | FLAGS | Delete a specific version of the given service(s). |
| `gcloud app services describe` | `SERVICE` | POSITIONAL ARGUMENTS | The service to describe. |
| `gcloud app services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app services list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app services list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app services set-traffic` | `[SERVICES ...]` | POSITIONAL ARGUMENTS | The services to modify. |
| `gcloud app services set-traffic` | `--splits=SPLITS,[SPLITS,...]` | REQUIRED FLAGS | Key-value pairs describing what proportion of traffic should go to each version. |
| `gcloud app services set-traffic` | `--migrate` | OPTIONAL FLAGS | The migrate flag determines whether or not to use traffic migration during the operation. |
| `gcloud app services set-traffic` | `--split-by=SPLIT_BY` | OPTIONAL FLAGS | Whether to split traffic based on cookie, IP address or random. Default: "ip". |
| `gcloud app services update` | `[SERVICES ...]` | POSITIONAL ARGUMENTS | The services to modify. |
| `gcloud app services update` | `--ingress=INGRESS` | REQUIRED FLAGS | Control what traffic can reach the app. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `browse` / `delete` / `set-traffic` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/services (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
