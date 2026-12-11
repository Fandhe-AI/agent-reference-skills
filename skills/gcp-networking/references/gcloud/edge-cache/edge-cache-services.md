---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cache/services
---

# gcloud edge-cache services

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cache services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache services delete - delete an EdgeCacheService resource

SYNOPSIS
    gcloud edge-cache services delete (SERVICE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an EdgeCacheService resource.

EXAMPLES
    To delete an EdgeCacheService resource named 'SERVICE_ID', run:

        $ gcloud edge-cache services delete SERVICE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Service resource - The EdgeCacheService resource to delete. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud alpha edge-cache services delete
```

### gcloud edge-cache services describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache services describe - show details about an
        EdgeCacheService resource

SYNOPSIS
    gcloud edge-cache services describe (SERVICE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about an EdgeCacheService resource.

EXAMPLES
    To show details about an EdgeCacheService resource named 'SERVICE_ID', run:

        $ gcloud edge-cache services describe SERVICE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Service resource - The EdgeCacheService resource you want to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud alpha edge-cache services describe
```

### gcloud edge-cache services export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache services export - export an EdgeCacheService resource

SYNOPSIS
    gcloud edge-cache services export (SERVICE : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export an EdgeCacheService resource to YAML.

EXAMPLES
    To export an existing EdgeCacheService resource named 'SERVICE_ID', run:

        $ gcloud edge-cache services export SERVICE_ID \
            --destination=my-service.yaml \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Service resource - The EdgeCacheService resource you want to export. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported. The
        exported data will not contain any output-only fields. Alternatively,
        you may omit this flag to write to standard output. For a schema
        describing the export/import format, see
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud alpha edge-cache services export
```

### gcloud edge-cache services import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache services import - import an EdgeCacheService resource

SYNOPSIS
    gcloud edge-cache services import (SERVICE : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import an EdgeCacheService resource. If the named EdgeCacheService resource
    already exists, the resource will be updated to match the imported resource
    configuration.

    If the named EdgeCacheService resource does not already exist, a new
    EdgeCacheService resource will be created with that name.

EXAMPLES
    To import an EdgeCacheService resource named 'my-service' from a YAML file,
    run:

        $ gcloud edge-cache services import my-service \
            --source=my-service.yaml \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Service resource - The EdgeCacheService resource you want to import. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source=SOURCE
        Path to a YAML file containing the configuration export data. The YAML
        file must not contain any output-only fields. Alternatively, you may
        omit this flag to read from standard input. For a schema describing the
        export/import format, see: $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

        $CLOUDSDKROOT is can be obtained with the following command:

            $ gcloud info --format='value(installation.sdk_root)'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud alpha edge-cache services import
```

### gcloud edge-cache services invalidate-cache

Adapted (not in the official docs): in this help text, the `invalidate-cache` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache services invalidate-cache - invalidate the cache for an
        EdgeCacheService resource

SYNOPSIS
    gcloud edge-cache services invalidate-cache (SERVICE : --location=LOCATION)
        (--host=HOST --path=PATH --tags=[TAGS,...]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Invalidate the cache entries associated with an EdgeCacheService resource.

EXAMPLES
    To invalidate content via a tag, or tags for a given host for an
    EdgeCacheService named 'SERVICE_ID':

        $ gcloud edge-cache services invalidate-cache SERVICE_ID \
            --tags="status=404" --host="media.example.com" \
            --project=PROJECT_ID \
            --location=LOCATION

    To invalidate all content under a specific path, specify an exact path, or
    a prefix. Prefixes are denoted with a trailing * character.

        $ gcloud edge-cache services invalidate-cache SERVICE_ID \
            --path="/static/*" \
            --project=PROJECT_ID \
            --location=LOCATION

    You can optionally combine this with a status code. For example, to
    invalidate all cached HTTP 404s:

        $ gcloud edge-cache services invalidate-cache SERVICE_ID \
            --tags="status=404" --path="/static/*" \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Service resource - The EdgeCacheService resource you want to invalidate
     the cache for. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

REQUIRED FLAGS
     At least one of these must be specified:

       --host=HOST
          The hostname to invalidate against. You can specify an exact or
          wildcard host - e.g. "video.example.com" or ".example.com" - based on
          host component.

       --path=PATH
          The path to invalidate against. You can specify an exact or wildcard
          host - e.g. "/videos/hls/139123.mp4" or "/manifests/" - based on path
          component.

       --tags=[TAGS,...]
          A list of cache tags used to identify cached objects.

          + Cache tags are specified when the response is first cached, by
            setting the "Cache-Tag" response header at the origin.
          + By default, all objects have a cache tag representing the HTTP
            status code of the response, the MIME content-type, and the origin.
          + Multiple cache tags in the same revalidation request are treated
            as boolean OR - e.g. tag1 OR tag2 OR tag3.
          + If a host and/or path are also specified, these are treated as
            boolean AND with any tags.

          Up to 10 tags may be specified in a single invalidation request.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud alpha edge-cache services invalidate-cache
```

### gcloud edge-cache services list

```text
NAME
    gcloud edge-cache services list - list all EdgeCacheService resources in a
        project

SYNOPSIS
    gcloud edge-cache services list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List EdgeCacheService resources.

EXAMPLES
    To list existing EdgeCacheService resources, run:

        $ gcloud edge-cache services list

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
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud alpha edge-cache services list
```

### gcloud edge-cache services update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache services update - update an EdgeCacheService resource

SYNOPSIS
    gcloud edge-cache services update (SERVICE : --location=LOCATION) [--async]
        [--description=DESCRIPTION]
        [--edge-security-policy=EDGE_SECURITY_POLICY]
        [--edge-ssl-certificate=[EDGE_SSL_CERTIFICATE,...]] [--enable-logging]
        [--labels=[KEY=VALUE,...]] [--logging-sample-rate=LOGGING_SAMPLE_RATE]
        [--require-tls] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing EdgeCacheService resource.

EXAMPLES
    To update an EdgeCacheService resource called 'SERVICE_ID' run:

        $ gcloud edge-cache services update SERVICE_ID \
            --description="new description" \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Service resource - The name of the EdgeCacheService resource to create.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Human-readable description of the resource.

     --edge-security-policy=EDGE_SECURITY_POLICY
        Resource URL that points at the Cloud Armor edge security policy that
        is applied on each request against the EdgeCacheService.

        Security Policies should be specified as relative resource URLs - for
        example projects/my-project/locations/global/securityPolicies/my-policy

        Note that only security policies with a type of EDGE can be attached to
        an EdgeCacheService.

     --edge-ssl-certificate=[EDGE_SSL_CERTIFICATE,...]
        URLs to sslCertificate resources that are used to authenticate
        connections between users and the EdgeCacheService.

        Certificates should be specified as relative resource URLs - for
        example projects/my-project/locations/global/certificates/my-cert

        Note that only "global" certificates with a "scope" of EDGE_CACHE can
        be attached to an EdgeCacheService.

        You may specify up to 5 SSL certificates per Service.

     --enable-logging
        Specifies whether to enable logging for traffic served by this service.

        Defaults to false.

     --labels=[KEY=VALUE,...]
        List of KEY=VALUE labels to attach to this resource.

     --logging-sample-rate=LOGGING_SAMPLE_RATE
        Configures the sampling rate of requests, where 1.0 means all logged
        requests are reported and 0.0 means no logged requests are reported.
        The default value is 1.0, and the value of the field must be in [0, 1].

        This field can only be specified if logging is enabled for this
        service.

     --require-tls
        Require TLS (HTTPS) for all clients connecting to this service.

        Clients who connect over HTTP (port 80) will receive a HTTP 301 to the
        same URL over HTTPS (port 443). You must have at least one (1)
        edgeSslCertificate specified to enable this.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud alpha edge-cache services update
```

### gcloud alpha edge-cache services delete

```text
NAME
    gcloud alpha edge-cache services delete - delete an EdgeCacheService
        resource

SYNOPSIS
    gcloud alpha edge-cache services delete (SERVICE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache services describe

```text
NAME
    gcloud alpha edge-cache services describe - show details about an
        EdgeCacheService resource

SYNOPSIS
    gcloud alpha edge-cache services describe (SERVICE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache services export

```text
NAME
    gcloud alpha edge-cache services export - export an EdgeCacheService
        resource

SYNOPSIS
    gcloud alpha edge-cache services export (SERVICE : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache services import

```text
NAME
    gcloud alpha edge-cache services import - import an EdgeCacheService
        resource

SYNOPSIS
    gcloud alpha edge-cache services import (SERVICE : --location=LOCATION)
        [--async] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache services invalidate-cache

```text
NAME
    gcloud alpha edge-cache services invalidate-cache - invalidate the cache
        for an EdgeCacheService resource

SYNOPSIS
    gcloud alpha edge-cache services invalidate-cache
        (SERVICE : --location=LOCATION)
        (--host=HOST --path=PATH --tags=[TAGS,...]) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache services list

```text
NAME
    gcloud alpha edge-cache services list - list all EdgeCacheService resources
        in a project

SYNOPSIS
    gcloud alpha edge-cache services list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache services update

```text
NAME
    gcloud alpha edge-cache services update - update an EdgeCacheService
        resource

SYNOPSIS
    gcloud alpha edge-cache services update (SERVICE : --location=LOCATION)
        [--async] [--description=DESCRIPTION]
        [--edge-security-policy=EDGE_SECURITY_POLICY]
        [--edge-ssl-certificate=[EDGE_SSL_CERTIFICATE,...]] [--enable-logging]
        [--labels=[KEY=VALUE,...]] [--logging-sample-rate=LOGGING_SAMPLE_RATE]
        [--require-tls] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cache services delete` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud edge-cache services delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache services delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cache services describe` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud edge-cache services describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache services export` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud edge-cache services export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache services export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud edge-cache services import` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud edge-cache services import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache services import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cache services import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud edge-cache services invalidate-cache` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud edge-cache services invalidate-cache` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache services invalidate-cache` | `--host=HOST` | REQUIRED FLAGS | The hostname to invalidate against. |
| `gcloud edge-cache services invalidate-cache` | `--path=PATH` | REQUIRED FLAGS | The path to invalidate against. |
| `gcloud edge-cache services invalidate-cache` | `--tags=[TAGS,...]` | REQUIRED FLAGS | A list of cache tags used to identify cached objects. |
| `gcloud edge-cache services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cache services list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cache services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cache services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cache services list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud edge-cache services update` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud edge-cache services update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache services update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cache services update` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the resource. |
| `gcloud edge-cache services update` | `--edge-security-policy=EDGE_SECURITY_POLICY` | FLAGS | Resource URL that points at the Cloud Armor edge security policy that is applied on each request against the EdgeCacheService. |
| `gcloud edge-cache services update` | `--edge-ssl-certificate=[EDGE_SSL_CERTIFICATE,...]` | FLAGS | URLs to sslCertificate resources that are used to authenticate connections between users and the EdgeCacheService. |
| `gcloud edge-cache services update` | `--enable-logging` | FLAGS | Specifies whether to enable logging for traffic served by this service. |
| `gcloud edge-cache services update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of KEY=VALUE labels to attach to this resource. |
| `gcloud edge-cache services update` | `--logging-sample-rate=LOGGING_SAMPLE_RATE` | FLAGS | Configures the sampling rate of requests, where 1.0 means all logged requests are reported and 0.0 means no logged requests are reported. |
| `gcloud edge-cache services update` | `--require-tls` | FLAGS | Require TLS (HTTPS) for all clients connecting to this service. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` / `import` / `invalidate-cache` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cache/services (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
