---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/routes
---

# gcloud datastream routes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastream routes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CONNECTION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream routes create - create a Datastream private connection
        route

SYNOPSIS
    gcloud datastream routes create
        (ROUTE : --location=LOCATION --private-connection=PRIVATE_CONNECTION)
        --destination-address=DESTINATION_ADDRESS --display-name=DISPLAY_NAME
        [--destination-port=DESTINATION_PORT] [--endpoint-mode=ENDPOINT_MODE]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Datastream private connection route

EXAMPLES
    To create a route called 'my-route', run:

        $ gcloud datastream routes create my-route --location=us-central1 \
          --private-connection=PRIVATE_CONNECTION \
          --display-name=my-display-name \
          --destination-address=addr.path.to.somewhere \
          --destination-port=33665 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Route resource - The route to create. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument route on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROUTE
          ID of the route or fully qualified identifier for the route.

          To set the route attribute:
          + provide the argument route on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the route.

          To set the location attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --private-connection=PRIVATE_CONNECTION
          The private connection of the route.

          To set the private-connection attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --private-connection on the command line.

REQUIRED FLAGS
     --destination-address=DESTINATION_ADDRESS
        Destination address for connection.

     --display-name=DISPLAY_NAME
        Friendly name for the route.

OPTIONAL FLAGS
     --destination-port=DESTINATION_PORT
        Destination port for connection.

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

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream routes create
```

### gcloud datastream routes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--private-connection=PRIVATE_CONNECTION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream routes delete - delete a Datastream private connection
        route

SYNOPSIS
    gcloud datastream routes delete
        (ROUTE : --location=LOCATION --private-connection=PRIVATE_CONNECTION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a Datastream private connection route.

EXAMPLES
    To delete a Datastream private connection route:

        $ gcloud datastream routes delete ROUTE --location=us-central1 \
            --project=PROJECT_ID \
            --private-connection=PRIVATE_CONNECTION

POSITIONAL ARGUMENTS
     Route resource - The Route to delete. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument route on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROUTE
          ID of the route or fully qualified identifier for the route.

          To set the route attribute:
          + provide the argument route on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --private-connection=PRIVATE_CONNECTION
          The private connection name.

          To set the private-connection attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --private-connection on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream routes delete
```

### gcloud datastream routes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROUTE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream routes describe - show details about the route

SYNOPSIS
    gcloud datastream routes describe
        (ROUTE : --location=LOCATION --private-connection=PRIVATE_CONNECTION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about the route.

EXAMPLES
    To show details about a device, run:

        $ gcloud datastream routes describe ROUTE_ID \
            --private-connection=pc --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Route resource - The route you want to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument route on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROUTE
          ID of the route or fully qualified identifier for the route.

          To set the route attribute:
          + provide the argument route on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --private-connection=PRIVATE_CONNECTION
          The private connection name.

          To set the private-connection attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --private-connection on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream routes describe
```

### gcloud datastream routes list

```text
NAME
    gcloud datastream routes list - list Datastream routes

SYNOPSIS
    gcloud datastream routes list
        (--private-connection=PRIVATE_CONNECTION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Datastream routes.

EXAMPLES
    To list the routes, run:

        $ gcloud datastream routes list --private-connection=pc \
            --location=us-central1

REQUIRED FLAGS
     Private connection resource - Parent Datastream location to list all
     contained Datastream routes. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --private-connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --private-connection=PRIVATE_CONNECTION
          ID of the private_connection or fully qualified identifier for the
          private_connection.

          To set the private-connection attribute:
          + provide the argument --private-connection on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument --private-connection on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream routes list
```

### gcloud beta datastream routes create

```text
NAME
    gcloud beta datastream routes create - create a Datastream private
        connection route

SYNOPSIS
    gcloud beta datastream routes create
        (ROUTE : --location=LOCATION --private-connection=PRIVATE_CONNECTION)
        --destination-address=DESTINATION_ADDRESS --display-name=DISPLAY_NAME
        [--destination-port=DESTINATION_PORT] [--endpoint-mode=ENDPOINT_MODE]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream routes delete

```text
NAME
    gcloud beta datastream routes delete - delete a Datastream private
        connection route

SYNOPSIS
    gcloud beta datastream routes delete
        (ROUTE : --location=LOCATION --private-connection=PRIVATE_CONNECTION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream routes describe

```text
NAME
    gcloud beta datastream routes describe - show details about the route

SYNOPSIS
    gcloud beta datastream routes describe
        (ROUTE : --location=LOCATION --private-connection=PRIVATE_CONNECTION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream routes list

```text
NAME
    gcloud beta datastream routes list - list Datastream routes

SYNOPSIS
    gcloud beta datastream routes list
        (--private-connection=PRIVATE_CONNECTION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastream routes create` | `ROUTE` | POSITIONAL ARGUMENTS | ID of the route or fully qualified identifier for the route. |
| `gcloud datastream routes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the route. |
| `gcloud datastream routes create` | `--private-connection=PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | The private connection of the route. |
| `gcloud datastream routes create` | `--destination-address=DESTINATION_ADDRESS` | REQUIRED FLAGS | Destination address for connection. |
| `gcloud datastream routes create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Friendly name for the route. |
| `gcloud datastream routes create` | `--destination-port=DESTINATION_PORT` | OPTIONAL FLAGS | Destination port for connection. |
| `gcloud datastream routes create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream routes create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud datastream routes delete` | `ROUTE` | POSITIONAL ARGUMENTS | ID of the route or fully qualified identifier for the route. |
| `gcloud datastream routes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream routes delete` | `--private-connection=PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | The private connection name. |
| `gcloud datastream routes delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream routes describe` | `ROUTE` | POSITIONAL ARGUMENTS | ID of the route or fully qualified identifier for the route. |
| `gcloud datastream routes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream routes describe` | `--private-connection=PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | The private connection name. |
| `gcloud datastream routes describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream routes list` | `--private-connection=PRIVATE_CONNECTION` | REQUIRED FLAGS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud datastream routes list` | `--location=LOCATION` | REQUIRED FLAGS | The location of the resources. |
| `gcloud datastream routes list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream routes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datastream routes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud datastream routes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud datastream routes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datastream routes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`private-connection`) are written as placeholders (`PRIVATE_CONNECTION`), also in their descriptions. Examples that omit the `--private-connection` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--private-connection=PRIVATE_CONNECTION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta datastream routes create`: "Datastream beta version is deprecated. Please use\`gcloud datastream routes create command instead."; `gcloud beta datastream routes delete`: "This command has been deprecated. Use gcloud datastream routes delete instead."; `gcloud beta datastream routes describe`: "This command has been deprecated. Use gcloud datastream routes describe instead."; `gcloud beta datastream routes list`: "This command has been deprecated. Use gcloud datastream routes list instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/routes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
