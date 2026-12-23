---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/http-health-checks
---

# gcloud compute http-health-checks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute http-health-checks create

```text
NAME
    gcloud compute http-health-checks create - create a legacy HTTP health
        check

SYNOPSIS
    gcloud compute http-health-checks create NAME
        [--check-interval=CHECK_INTERVAL; default="5s"]
        [--description=DESCRIPTION]
        [--healthy-threshold=HEALTHY_THRESHOLD; default=2] [--host=HOST]
        [--port=PORT; default=80] [--request-path=REQUEST_PATH; default="/"]
        [--timeout=TIMEOUT; default="5s"]
        [--unhealthy-threshold=UNHEALTHY_THRESHOLD; default=2]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Legacy HTTP health checks are required if you want to implement health
    checking for a target pool backend of an external passthrough Network Load
    Balancer. Though you can use legacy HTTP health checks in certain other
    Google Cloud Platform load balancing configurations and for managed
    instance group autohealing, you should consider a non-legacy HTTP health
    check created with health-checks create http instead.

    For more information about the differences between legacy and non-legacy
    health checks see:
    https://cloud.google.com/load-balancing/docs/health-check-concepts#category_and_protocol

    For information about what type of health check to use for a particular
    load balancer, see:
    https://cloud.google.com/load-balancing/docs/health-check-concepts#lb_guide

POSITIONAL ARGUMENTS
     NAME
        Name of the HTTP health check to create.

FLAGS
     --check-interval=CHECK_INTERVAL; default="5s"
        How often to perform a health check for an instance. For example,
        specifying 10s will run the check every 10 seconds. The default value
        is 5s. See $ gcloud topic datetimes for information on duration
        formats.

     --description=DESCRIPTION
        An optional, textual description for the HTTP health check.

     --healthy-threshold=HEALTHY_THRESHOLD; default=2
        The number of consecutive successful health checks before an unhealthy
        instance is marked as healthy. The default is 2.

     --host=HOST
        The value of the host header used in this HTTP health check request. By
        default, this is empty and Compute Engine automatically sets the host
        header in health requests to the same external IP address as the
        forwarding rule associated with the target pool.

     --port=PORT; default=80
        The TCP port number that this health check monitors. The default value
        is 80.

     --request-path=REQUEST_PATH; default="/"
        The request path that this health check monitors. For example,
        /healthcheck. The default value is ``/''.

     --timeout=TIMEOUT; default="5s"
        If Compute Engine doesn't receive an HTTP 200 response from the
        instance by the time specified by the value of this flag, the health
        check request is considered a failure. For example, specifying 10s will
        cause the check to wait for 10 seconds before considering the request a
        failure. The default value is 5s. See $ gcloud topic datetimes for
        information on duration formats.

     --unhealthy-threshold=UNHEALTHY_THRESHOLD; default=2
        The number of consecutive health check failures before a healthy
        instance is marked as unhealthy. The default is 2.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute http-health-checks create

        $ gcloud beta compute http-health-checks create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute http-health-checks create NAME_ID
```

### gcloud compute http-health-checks delete

```text
NAME
    gcloud compute http-health-checks delete - delete HTTP health checks

SYNOPSIS
    gcloud compute http-health-checks delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute http-health-checks delete deletes one or more Compute Engine
    HTTP health checks.

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the HTTP health checks to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute http-health-checks delete

        $ gcloud beta compute http-health-checks delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute http-health-checks delete NAME_ID
```

### gcloud compute http-health-checks describe

```text
NAME
    gcloud compute http-health-checks describe - display detailed information
        about an HTTP health check

SYNOPSIS
    gcloud compute http-health-checks describe NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute http-health-checks describe displays all data associated
    with a Google Compute Engine HTTP health check in a project.

POSITIONAL ARGUMENTS
     NAME
        Name of the HTTP health check to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute http-health-checks describe

        $ gcloud beta compute http-health-checks describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute http-health-checks describe NAME_ID
```

### gcloud compute http-health-checks list

```text
NAME
    gcloud compute http-health-checks list - list Google Compute Engine health
        checks

SYNOPSIS
    gcloud compute http-health-checks list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute http-health-checks list displays all Google Compute Engine
    health checks in a project.

EXAMPLES
    To list all health checks in a project in table form, run:

        $ gcloud compute http-health-checks list

    To list the URIs of all health checks in a project, run:

        $ gcloud compute http-health-checks list --uri

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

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

        $ gcloud alpha compute http-health-checks list

        $ gcloud beta compute http-health-checks list
```

### gcloud compute http-health-checks test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute http-health-checks test-iam-permissions - test IAM
        permissions for a Compute Engine HTTP health check

SYNOPSIS
    gcloud compute http-health-checks test-iam-permissions HTTP_HEALTH_CHECK
        --permissions=[PERMISSIONS,...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified HTTP health check.

EXAMPLES
    To test whether the caller has the 'compute.httpHealthChecks.list'
    permission on an HTTP health check, run:

        $ gcloud compute http-health-checks test-iam-permissions \
            my-http-health-check --permissions=compute.httpHealthChecks.list \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Http health check resource - The name of the HTTP health check to test
     permissions for. This represents a Cloud resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument http_health_check on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HTTP_HEALTH_CHECK
          ID of the http health check or fully qualified identifier for the
          http health check.

          To set the http_health_check attribute:
          + provide the argument http_health_check on the command line.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        Permissions to be tested.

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

        $ gcloud alpha compute http-health-checks test-iam-permissions

        $ gcloud beta compute http-health-checks test-iam-permissions
```

### gcloud compute http-health-checks update

```text
NAME
    gcloud compute http-health-checks update - update a legacy HTTP health
        check

SYNOPSIS
    gcloud compute http-health-checks update NAME
        [--check-interval=CHECK_INTERVAL] [--description=DESCRIPTION]
        [--healthy-threshold=HEALTHY_THRESHOLD] [--host=HOST] [--port=PORT]
        [--request-path=REQUEST_PATH] [--timeout=TIMEOUT]
        [--unhealthy-threshold=UNHEALTHY_THRESHOLD] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute http-health-checks update is used to update an existing
    legacy HTTP health check. Only arguments passed in will be updated on the
    health check. Other attributes will remain unaffected.

POSITIONAL ARGUMENTS
     NAME
        Name of the HTTP health check to update.

FLAGS
     --check-interval=CHECK_INTERVAL
        How often to perform a health check for an instance. For example,
        specifying 10s will run the check every 10 seconds. See $ gcloud topic
        datetimes for information on duration formats.

     --description=DESCRIPTION
        A textual description for the HTTP health check. Pass in an empty
        string to unset.

     --healthy-threshold=HEALTHY_THRESHOLD
        The number of consecutive successful health checks before an unhealthy
        instance is marked as healthy.

     --host=HOST
        The value of the host header used in this HTTP health check request. By
        default, this is empty and Compute Engine automatically sets the host
        header in health requests to the same external IP address as the
        forwarding rule associated with the target pool. Setting this to an
        empty string will clear any existing host value.

     --port=PORT
        The TCP port number that this health check monitors.

     --request-path=REQUEST_PATH
        The request path that this health check monitors. For example,
        /healthcheck.

     --timeout=TIMEOUT
        If Compute Engine doesn't receive an HTTP 200 response from the
        instance by the time specified by the value of this flag, the health
        check request is considered a failure. For example, specifying 10s will
        cause the check to wait for 10 seconds before considering the request a
        failure. Valid units for this flag are ``s'' for seconds and ``m'' for
        minutes.

     --unhealthy-threshold=UNHEALTHY_THRESHOLD
        The number of consecutive health check failures before a healthy
        instance is marked as unhealthy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute http-health-checks update

        $ gcloud beta compute http-health-checks update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; the SYNOPSIS marks every update flag as optional, so add the flag for the field you want to change before running it, since the command needs at least one; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute http-health-checks update NAME_ID
```

### gcloud beta compute http-health-checks create

```text
NAME
    gcloud beta compute http-health-checks create - create a legacy HTTP health
        check

SYNOPSIS
    gcloud beta compute http-health-checks create NAME
        [--check-interval=CHECK_INTERVAL; default="5s"]
        [--description=DESCRIPTION]
        [--healthy-threshold=HEALTHY_THRESHOLD; default=2] [--host=HOST]
        [--port=PORT; default=80] [--request-path=REQUEST_PATH; default="/"]
        [--timeout=TIMEOUT; default="5s"]
        [--unhealthy-threshold=UNHEALTHY_THRESHOLD; default=2]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute http-health-checks delete

```text
NAME
    gcloud beta compute http-health-checks delete - delete HTTP health checks

SYNOPSIS
    gcloud beta compute http-health-checks delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute http-health-checks describe

```text
NAME
    gcloud beta compute http-health-checks describe - display detailed
        information about an HTTP health check

SYNOPSIS
    gcloud beta compute http-health-checks describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute http-health-checks list

```text
NAME
    gcloud beta compute http-health-checks list - list Google Compute Engine
        health checks

SYNOPSIS
    gcloud beta compute http-health-checks list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute http-health-checks test-iam-permissions

```text
NAME
    gcloud beta compute http-health-checks test-iam-permissions - test IAM
        permissions for a Compute Engine HTTP health check

SYNOPSIS
    gcloud beta compute http-health-checks test-iam-permissions
        HTTP_HEALTH_CHECK --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute http-health-checks update

```text
NAME
    gcloud beta compute http-health-checks update - update a legacy HTTP health
        check

SYNOPSIS
    gcloud beta compute http-health-checks update NAME
        [--check-interval=CHECK_INTERVAL] [--description=DESCRIPTION]
        [--healthy-threshold=HEALTHY_THRESHOLD] [--host=HOST] [--port=PORT]
        [--request-path=REQUEST_PATH] [--timeout=TIMEOUT]
        [--unhealthy-threshold=UNHEALTHY_THRESHOLD] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute http-health-checks create

```text
NAME
    gcloud alpha compute http-health-checks create - create a legacy HTTP
        health check

SYNOPSIS
    gcloud alpha compute http-health-checks create NAME
        [--check-interval=CHECK_INTERVAL; default="5s"]
        [--description=DESCRIPTION]
        [--healthy-threshold=HEALTHY_THRESHOLD; default=2] [--host=HOST]
        [--port=PORT; default=80] [--request-path=REQUEST_PATH; default="/"]
        [--timeout=TIMEOUT; default="5s"]
        [--unhealthy-threshold=UNHEALTHY_THRESHOLD; default=2]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute http-health-checks delete

```text
NAME
    gcloud alpha compute http-health-checks delete - delete HTTP health checks

SYNOPSIS
    gcloud alpha compute http-health-checks delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute http-health-checks describe

```text
NAME
    gcloud alpha compute http-health-checks describe - display detailed
        information about an HTTP health check

SYNOPSIS
    gcloud alpha compute http-health-checks describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute http-health-checks list

```text
NAME
    gcloud alpha compute http-health-checks list - list Google Compute Engine
        health checks

SYNOPSIS
    gcloud alpha compute http-health-checks list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute http-health-checks test-iam-permissions

```text
NAME
    gcloud alpha compute http-health-checks test-iam-permissions - test IAM
        permissions for a Compute Engine HTTP health check

SYNOPSIS
    gcloud alpha compute http-health-checks test-iam-permissions
        HTTP_HEALTH_CHECK --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute http-health-checks update

```text
NAME
    gcloud alpha compute http-health-checks update - update a legacy HTTP
        health check

SYNOPSIS
    gcloud alpha compute http-health-checks update NAME
        [--check-interval=CHECK_INTERVAL] [--description=DESCRIPTION]
        [--healthy-threshold=HEALTHY_THRESHOLD] [--host=HOST] [--port=PORT]
        [--request-path=REQUEST_PATH] [--timeout=TIMEOUT]
        [--unhealthy-threshold=UNHEALTHY_THRESHOLD] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute http-health-checks create` | `NAME` | POSITIONAL ARGUMENTS | Name of the HTTP health check to create. |
| `gcloud compute http-health-checks create` | `--check-interval=CHECK_INTERVAL` | FLAGS | How often to perform a health check for an instance. Default: "5s". |
| `gcloud compute http-health-checks create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the HTTP health check. |
| `gcloud compute http-health-checks create` | `--healthy-threshold=HEALTHY_THRESHOLD` | FLAGS | The number of consecutive successful health checks before an unhealthy instance is marked as healthy. Default: 2. |
| `gcloud compute http-health-checks create` | `--host=HOST` | FLAGS | The value of the host header used in this HTTP health check request. |
| `gcloud compute http-health-checks create` | `--port=PORT` | FLAGS | The TCP port number that this health check monitors. Default: 80. |
| `gcloud compute http-health-checks create` | `--request-path=REQUEST_PATH` | FLAGS | The request path that this health check monitors. Default: "/". |
| `gcloud compute http-health-checks create` | `--timeout=TIMEOUT` | FLAGS | If Compute Engine doesn't receive an HTTP 200 response from the instance by the time specified by the value of this flag, the health check request is considered a failure. Default: "5s". |
| `gcloud compute http-health-checks create` | `--unhealthy-threshold=UNHEALTHY_THRESHOLD` | FLAGS | The number of consecutive health check failures before a healthy instance is marked as unhealthy. Default: 2. |
| `gcloud compute http-health-checks delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the HTTP health checks to delete. |
| `gcloud compute http-health-checks describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the HTTP health check to describe. |
| `gcloud compute http-health-checks list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute http-health-checks list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute http-health-checks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute http-health-checks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute http-health-checks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute http-health-checks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute http-health-checks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute http-health-checks test-iam-permissions` | `HTTP_HEALTH_CHECK` | POSITIONAL ARGUMENTS | ID of the http health check or fully qualified identifier for the http health check. |
| `gcloud compute http-health-checks test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |
| `gcloud compute http-health-checks update` | `NAME` | POSITIONAL ARGUMENTS | Name of the HTTP health check to update. |
| `gcloud compute http-health-checks update` | `--check-interval=CHECK_INTERVAL` | FLAGS | How often to perform a health check for an instance. |
| `gcloud compute http-health-checks update` | `--description=DESCRIPTION` | FLAGS | A textual description for the HTTP health check. |
| `gcloud compute http-health-checks update` | `--healthy-threshold=HEALTHY_THRESHOLD` | FLAGS | The number of consecutive successful health checks before an unhealthy instance is marked as healthy. |
| `gcloud compute http-health-checks update` | `--host=HOST` | FLAGS | The value of the host header used in this HTTP health check request. |
| `gcloud compute http-health-checks update` | `--port=PORT` | FLAGS | The TCP port number that this health check monitors. |
| `gcloud compute http-health-checks update` | `--request-path=REQUEST_PATH` | FLAGS | The request path that this health check monitors. |
| `gcloud compute http-health-checks update` | `--timeout=TIMEOUT` | FLAGS | If Compute Engine doesn't receive an HTTP 200 response from the instance by the time specified by the value of this flag, the health check request is considered a failure. |
| `gcloud compute http-health-checks update` | `--unhealthy-threshold=UNHEALTHY_THRESHOLD` | FLAGS | The number of consecutive health check failures before a healthy instance is marked as unhealthy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute http-health-checks create` / `gcloud compute http-health-checks delete` / `gcloud compute http-health-checks describe` / `gcloud compute http-health-checks update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute http-health-checks create` / `gcloud compute http-health-checks delete` / `gcloud compute http-health-checks update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud compute http-health-checks update` has no update flag, because the SYNOPSIS marks every update flag as optional: add the flag for the field to change (see the update flags on this page) before running it; without one, the command stops with "At least one property must be modified." (read in the source of Google Cloud CLI 596.0.1, `lib/surface/compute/http_health_checks/update.py`; not run).
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute http-health-checks list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute http-health-checks list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/http-health-checks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
