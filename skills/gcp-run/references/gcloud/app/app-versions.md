---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/versions
---

# gcloud app versions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app versions browse

Adapted (not in the official docs): in this help text, the `browse` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app versions browse - open the specified versions in a browser

SYNOPSIS
    gcloud app versions browse VERSIONS [VERSIONS ...] [--no-launch-browser]
        [--service=SERVICE, -s SERVICE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Open the specified versions in a browser.

EXAMPLES
    To show version v1 for the default service in the browser, run:

        $ gcloud app versions browse v1 \
            --project=PROJECT_ID

    To show version v1 of a specific service in the browser, run:

        $ gcloud app versions browse v1 --service="myService" \
            --project=PROJECT_ID

    To show multiple versions side-by-side, run:

        $ gcloud app versions browse v1 v2 --service="myService" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSIONS [VERSIONS ...]
        The versions to open (optionally filtered by the --service flag).

FLAGS
     --launch-browser
        Launch a browser if possible. When disabled, only displays the URL.
        Enabled by default, use --no-launch-browser to disable.

     --service=SERVICE, -s SERVICE
        If specified, only open versions from the given service. If not
        specified, use the default service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app versions browse
```

### gcloud app versions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app versions delete - delete a specified version

SYNOPSIS
    gcloud app versions delete VERSIONS [VERSIONS ...]
        [--service=SERVICE, -s SERVICE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    You cannot delete a version of a service that is currently receiving
    traffic.

EXAMPLES
    To delete a specific version of a specific service, run:

        $ gcloud app versions delete --service=myService v1 \
            --project=PROJECT_ID

    To delete a named version across all services, run:

        $ gcloud app versions delete v1 \
            --project=PROJECT_ID

    To delete multiple versions of a specific service, run:

        $ gcloud app versions delete --service=myService v1 v2 \
            --project=PROJECT_ID

    To delete multiple named versions across all services, run:

        $ gcloud app versions delete v1 v2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSIONS [VERSIONS ...]
        The versions to delete (optionally filtered by the --service flag).

FLAGS
     --service=SERVICE, -s SERVICE
        If specified, only delete versions from the given service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app versions delete
```

### gcloud app versions describe

```text
NAME
    gcloud app versions describe - display all data about an existing version

SYNOPSIS
    gcloud app versions describe VERSION --service=SERVICE, -s SERVICE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display all data about an existing version.

POSITIONAL ARGUMENTS
     VERSION
        The ID of the version to show.

REQUIRED FLAGS
     --service=SERVICE, -s SERVICE
        The service corresponding to the version to show.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app versions describe
```

### gcloud app versions list

```text
NAME
    gcloud app versions list - list your existing versions

SYNOPSIS
    gcloud app versions list [--hide-no-traffic]
        [--service=SERVICE, -s SERVICE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists all the versions of all services that are currently
    deployed to the App Engine server.

EXAMPLES
    To list all services and versions, run:

        $ gcloud app versions list

    To list all versions for a specific service, run:

        $ gcloud app versions list --service=service1

    To list only versions that are receiving traffic, run:

        $ gcloud app versions list --hide-no-traffic

    To list all version information in JSON, run:

        $ gcloud app versions list --format="json"

    To list versions created after a specific date, run:

        $ gcloud app versions list \
            --filter="version.createTime.date('%Y-%m-%d', Z)>'2017-11-03'"

FLAGS
     --hide-no-traffic
        Only show versions that are receiving traffic.

     --service=SERVICE, -s SERVICE
        Only show versions from this service.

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

        $ gcloud beta app versions list
```

### gcloud app versions migrate

Adapted (not in the official docs): in this help text, the `migrate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app versions migrate - migrate traffic from one version to another
        for a set of services

SYNOPSIS
    gcloud app versions migrate VERSION [--service=SERVICE, -s SERVICE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Migrate traffic from one version to another for a set of services.

EXAMPLES
    This only works for automatically scaled Standard versions. To migrate from
    one version to another for all services where there is a version v2 and
    shut down the previous version, run:

        $ gcloud app versions migrate v2 \
            --project=PROJECT_ID

    To migrate from one version to another for a specific service, run:

        $ gcloud app versions migrate v2 --service="s1" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        The version to migrate to.

FLAGS
     --service=SERVICE, -s SERVICE
        If specified, only migrate versions from the given service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app versions migrate
```

### gcloud app versions start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app versions start - start serving specified versions

SYNOPSIS
    gcloud app versions start VERSIONS [VERSIONS ...]
        [--service=SERVICE, -s SERVICE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command starts serving the specified versions. It may only be used if
    the scaling module for your service has been set to manual.

EXAMPLES
    To start a specific version across all services, run:

        $ gcloud app versions start v1 \
            --project=PROJECT_ID

    To start multiple named versions across all services, run:

        $ gcloud app versions start v1 v2 \
            --project=PROJECT_ID

    To start a single version on a single service, run:

        $ gcloud app versions start --service=servicename v1 \
            --project=PROJECT_ID

    To start multiple versions in a single service, run:

        $ gcloud app versions start --service=servicename v1 v2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSIONS [VERSIONS ...]
        The versions to start. (optionally filtered by the --service flag).

FLAGS
     --service=SERVICE, -s SERVICE
        If specified, only start versions from the given service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app versions start
```

### gcloud app versions stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app versions stop - stop serving specified versions

SYNOPSIS
    gcloud app versions stop VERSIONS [VERSIONS ...]
        [--service=SERVICE, -s SERVICE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command stops serving the specified versions. It may only be used if
    the scaling module for your service has been set to manual.

EXAMPLES
    To stop a specific version across all services, run:

        $ gcloud app versions stop v1 \
            --project=PROJECT_ID

    To stop multiple named versions across all services, run:

        $ gcloud app versions stop v1 v2 \
            --project=PROJECT_ID

    To stop a single version on a single service, run:

        $ gcloud app versions stop --service=servicename v1 \
            --project=PROJECT_ID

    To stop multiple versions in a single service, run:

        $ gcloud app versions stop --service=servicename v1 v2 \
            --project=PROJECT_ID

    Note that that last example may be more simply written using the services
    stop command (see its documentation for details).

POSITIONAL ARGUMENTS
     VERSIONS [VERSIONS ...]
        The versions to stop (optionally filtered by the --service flag).

FLAGS
     --service=SERVICE, -s SERVICE
        If specified, only stop versions from the given service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app versions stop
```

### gcloud beta app versions browse

```text
NAME
    gcloud beta app versions browse - open the specified versions in a browser

SYNOPSIS
    gcloud beta app versions browse VERSIONS [VERSIONS ...]
        [--no-launch-browser] [--service=SERVICE, -s SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app versions delete

```text
NAME
    gcloud beta app versions delete - delete a specified version

SYNOPSIS
    gcloud beta app versions delete VERSIONS [VERSIONS ...]
        [--service=SERVICE, -s SERVICE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app versions describe

```text
NAME
    gcloud beta app versions describe - display all data about an existing
        version

SYNOPSIS
    gcloud beta app versions describe VERSION --service=SERVICE, -s SERVICE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app versions list

```text
NAME
    gcloud beta app versions list - list your existing versions

SYNOPSIS
    gcloud beta app versions list [--hide-no-traffic]
        [--service=SERVICE, -s SERVICE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app versions migrate

```text
NAME
    gcloud beta app versions migrate - migrate traffic from one version to
        another for a set of services

SYNOPSIS
    gcloud beta app versions migrate VERSION [--service=SERVICE, -s SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app versions start

```text
NAME
    gcloud beta app versions start - start serving specified versions

SYNOPSIS
    gcloud beta app versions start VERSIONS [VERSIONS ...]
        [--service=SERVICE, -s SERVICE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app versions stop

```text
NAME
    gcloud beta app versions stop - stop serving specified versions

SYNOPSIS
    gcloud beta app versions stop VERSIONS [VERSIONS ...]
        [--service=SERVICE, -s SERVICE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app versions browse` | `VERSIONS [VERSIONS ...]` | POSITIONAL ARGUMENTS | The versions to open (optionally filtered by the --service flag). |
| `gcloud app versions browse` | `--launch-browser` | FLAGS | Launch a browser if possible. |
| `gcloud app versions browse` | `--service=SERVICE, -s SERVICE` | FLAGS | If specified, only open versions from the given service. |
| `gcloud app versions delete` | `VERSIONS [VERSIONS ...]` | POSITIONAL ARGUMENTS | The versions to delete (optionally filtered by the --service flag). |
| `gcloud app versions delete` | `--service=SERVICE, -s SERVICE` | FLAGS | If specified, only delete versions from the given service. |
| `gcloud app versions describe` | `VERSION` | POSITIONAL ARGUMENTS | The ID of the version to show. |
| `gcloud app versions describe` | `--service=SERVICE, -s SERVICE` | REQUIRED FLAGS | The service corresponding to the version to show. |
| `gcloud app versions list` | `--hide-no-traffic` | FLAGS | Only show versions that are receiving traffic. |
| `gcloud app versions list` | `--service=SERVICE, -s SERVICE` | FLAGS | Only show versions from this service. |
| `gcloud app versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app versions migrate` | `VERSION` | POSITIONAL ARGUMENTS | The version to migrate to. |
| `gcloud app versions migrate` | `--service=SERVICE, -s SERVICE` | FLAGS | If specified, only migrate versions from the given service. |
| `gcloud app versions start` | `VERSIONS [VERSIONS ...]` | POSITIONAL ARGUMENTS | The versions to start. |
| `gcloud app versions start` | `--service=SERVICE, -s SERVICE` | FLAGS | If specified, only start versions from the given service. |
| `gcloud app versions stop` | `VERSIONS [VERSIONS ...]` | POSITIONAL ARGUMENTS | The versions to stop (optionally filtered by the --service flag). |
| `gcloud app versions stop` | `--service=SERVICE, -s SERVICE` | FLAGS | If specified, only stop versions from the given service. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `browse` / `delete` / `migrate` / `start` / `stop` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/versions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
