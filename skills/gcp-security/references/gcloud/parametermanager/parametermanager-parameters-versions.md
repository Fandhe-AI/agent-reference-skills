---
source: https://docs.cloud.google.com/sdk/gcloud/reference/parametermanager/parameters/versions
---

# gcloud parametermanager parameters versions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud parametermanager parameters versions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud parametermanager parameters versions create - creates an Parameter
        Manager parameter version

SYNOPSIS
    gcloud parametermanager parameters versions create
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        ((--payload-data=PAYLOAD_DATA | --payload-data-from-file=PATH_TO_FILE))
        [--disabled] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new parameter version using the provided parameter data.

EXAMPLES
    To create a parameter version PARAMETER_VERSION_ID of parameter
    PARAMETER_ID in location global run:

        $ gcloud parametermanager parameters versions create \
            PARAMETER_VERSION_ID --parameter=PARAMETER_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ParameterVersion resource - Identifier. [Output only] The resource name of
     the ParameterVersion in the format
     projects/*/locations/*/parameters/*/versions/*. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument parameter_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PARAMETER_VERSION
          ID of the parameterVersion or fully qualified identifier for the
          parameterVersion.

          To set the parameter_version attribute:
          + provide the argument parameter_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the parameterVersion resource.

          To set the location attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --parameter=PARAMETER
          The parameter id of the parameterVersion resource.

          To set the parameter attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --parameter on the command line.

REQUIRED FLAGS
     Message for storing a ParameterVersion resource's payload data

     This must be specified.

       Exactly one of these must be specified:

         --payload-data=PAYLOAD_DATA
            bytes data for storing payload.

         --payload-data-from-file=PATH_TO_FILE
            bytes data for storing payload. Use a full or relative path to a
            local file containing the value of payload_data.

OPTIONAL FLAGS
     --disabled
        Disabled boolean to determine if a ParameterVersion acts as a metadata
        only resource (payload is never returned if disabled is true). If true
        any calls will always default to BASIC view even if the user explicitly
        passes FULL view as part of the request. A render call on a disabled
        resource fails with an error. Default value is False.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the parametermanager/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/secret-manager/parameter-manager/docs/overview

NOTES
    This variant is also available:

        $ gcloud beta parametermanager parameters versions create
```

### gcloud parametermanager parameters versions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud parametermanager parameters versions delete - deletes a single
        Parameter Manager parameter version

SYNOPSIS
    gcloud parametermanager parameters versions delete
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a single parameter version along with its metadata. This action is
    irreversible.

EXAMPLES
    To delete a parameter version PARAMETER_VERSION_ID of parameter
    PARAMETER_ID in location global run:

        $ gcloud parametermanager parameters versions delete \
            PARAMETER_VERSION_ID --parameter=PARAMETER_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ParameterVersion resource - Name of the resource in the format
     projects/*/locations/*/parameters/*/versions/*. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument parameter_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PARAMETER_VERSION
          ID of the parameterVersion or fully qualified identifier for the
          parameterVersion.

          To set the parameter_version attribute:
          + provide the argument parameter_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the parameterVersion resource.

          To set the location attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --parameter=PARAMETER
          The parameter id of the parameterVersion resource.

          To set the parameter attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --parameter on the command line.

FLAGS
     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the parametermanager/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/secret-manager/parameter-manager/docs/overview

NOTES
    This variant is also available:

        $ gcloud beta parametermanager parameters versions delete
```

### gcloud parametermanager parameters versions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud parametermanager parameters versions describe - gets a single
        Parameter Manager parameter version

SYNOPSIS
    gcloud parametermanager parameters versions describe
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets a single parameter version, along with payload supplied by the user at
    the time of creation. If the payload contains any references to secrets,
    these will not be rendered in the output.

EXAMPLES
    To get a single parameter version PARAMETER_VERSION_ID of parameter
    PARAMETER_ID in location global run:

        $ gcloud parametermanager parameters versions describe \
            PARAMETER_VERSION_ID --parameter=PARAMETER_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ParameterVersion resource - Name of the resource in the format
     projects/*/locations/*/parameters/*/versions/*. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument parameter_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PARAMETER_VERSION
          ID of the parameterVersion or fully qualified identifier for the
          parameterVersion.

          To set the parameter_version attribute:
          + provide the argument parameter_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the parameterVersion resource.

          To set the location attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --parameter=PARAMETER
          The parameter id of the parameterVersion resource.

          To set the parameter attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --parameter on the command line.

FLAGS
     --view=VIEW
        View of the ParameterVersion. In the default FULL view, all metadata &
        payload associated with the ParameterVersion will be returned. VIEW
        must be one of:

         basic
            Include only the metadata for the resource.
         full
            Include metadata & other relevant payload data as well. This is the
            default view.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the parametermanager/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/secret-manager/parameter-manager/docs/overview

NOTES
    This variant is also available:

        $ gcloud beta parametermanager parameters versions describe
```

### gcloud parametermanager parameters versions list

```text
NAME
    gcloud parametermanager parameters versions list - list Parameter Manager
        parameter versions

SYNOPSIS
    gcloud parametermanager parameters versions list
        (--parameter=PARAMETER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all parameter versions belonging to a parameter and their status.

EXAMPLES
    To list all parameter versions of a parameter my-parameter in location
    global run:

        $ gcloud parametermanager parameters versions list \
            --parameter=my-parameter --location=global

REQUIRED FLAGS
     Parameter resource - Parent value for ListParameterVersionsRequest in the
     format projects/*/locations/*/parameters/*. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --parameter on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --parameter=PARAMETER
          ID of the parameter or fully qualified identifier for the parameter.

          To set the parameter attribute:
          + provide the argument --parameter on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the parameter resource.

          To set the location attribute:
          + provide the argument --parameter on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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
    This command uses the parametermanager/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/secret-manager/parameter-manager/docs/overview

NOTES
    This variant is also available:

        $ gcloud beta parametermanager parameters versions list
```

### gcloud parametermanager parameters versions render

Adapted (not in the official docs): in this help text, the `render` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud parametermanager parameters versions render - gets a single
        Parameter Manager parameter version render

SYNOPSIS
    gcloud parametermanager parameters versions render
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets a single parameter version render resource.

EXAMPLES
    To get a single parameter version render PARAMETER_VERSION_ID of a
    parameter PARAMETER_ID in location global run:

        $ gcloud parametermanager parameters versions render \
            PARAMETER_VERSION_ID --parameter=PARAMETER_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ParameterVersion resource - Name of the resource The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument parameter_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PARAMETER_VERSION
          ID of the parameterVersion or fully qualified identifier for the
          parameterVersion.

          To set the parameter_version attribute:
          + provide the argument parameter_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the parameterVersion resource.

          To set the location attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --parameter=PARAMETER
          The parameter id of the parameterVersion resource.

          To set the parameter attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --parameter on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the parametermanager/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/secret-manager/parameter-manager/docs/overview

NOTES
    This variant is also available:

        $ gcloud beta parametermanager parameters versions render
```

### gcloud parametermanager parameters versions update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud parametermanager parameters versions update - updates the properties
        of a single Parameter Manager parameter version

SYNOPSIS
    gcloud parametermanager parameters versions update
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [--[no-]disabled] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates the properties of a single parameter version, including status of
    the parameter version (enabled/disabled).

EXAMPLES
    To update a parameter version PARAMETER_VERSION_ID of parameter
    PARAMETER_ID in location global run:

        $ gcloud parametermanager parameters versions update \
            PARAMETER_VERSION_ID --parameter=PARAMETER_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ParameterVersion resource - Identifier. [Output only] The resource name of
     the ParameterVersion in the format
     projects/*/locations/*/parameters/*/versions/*. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument parameter_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PARAMETER_VERSION
          ID of the parameterVersion or fully qualified identifier for the
          parameterVersion.

          To set the parameter_version attribute:
          + provide the argument parameter_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the parameterVersion resource.

          To set the location attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --parameter=PARAMETER
          The parameter id of the parameterVersion resource.

          To set the parameter attribute:
          + provide the argument parameter_version on the command line with a
            fully specified name;
          + provide the argument --parameter on the command line.

FLAGS
     --[no-]disabled
        Disabled boolean to determine if a ParameterVersion acts as a metadata
        only resource (payload is never returned if disabled is true). If true
        any calls will always default to BASIC view even if the user explicitly
        passes FULL view as part of the request. A render call on a disabled
        resource fails with an error. Default value is False. Use --disabled to
        enable and --no-disabled to disable.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the parametermanager/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/secret-manager/parameter-manager/docs/overview

NOTES
    This variant is also available:

        $ gcloud beta parametermanager parameters versions update
```

### gcloud beta parametermanager parameters versions create

```text
NAME
    gcloud beta parametermanager parameters versions create - creates an
        Parameter Manager parameter version

SYNOPSIS
    gcloud beta parametermanager parameters versions create
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        ((--payload-data=PAYLOAD_DATA | --payload-data-from-file=PATH_TO_FILE))
        [--disabled] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta parametermanager parameters versions delete

```text
NAME
    gcloud beta parametermanager parameters versions delete - deletes a single
        Parameter Manager parameter version

SYNOPSIS
    gcloud beta parametermanager parameters versions delete
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta parametermanager parameters versions describe

```text
NAME
    gcloud beta parametermanager parameters versions describe - gets a single
        Parameter Manager parameter version

SYNOPSIS
    gcloud beta parametermanager parameters versions describe
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta parametermanager parameters versions list

```text
NAME
    gcloud beta parametermanager parameters versions list - list Parameter
        Manager parameter versions

SYNOPSIS
    gcloud beta parametermanager parameters versions list
        (--parameter=PARAMETER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta parametermanager parameters versions render

```text
NAME
    gcloud beta parametermanager parameters versions render - gets a single
        Parameter Manager parameter version render

SYNOPSIS
    gcloud beta parametermanager parameters versions render
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta parametermanager parameters versions update

```text
NAME
    gcloud beta parametermanager parameters versions update - updates the
        properties of a single Parameter Manager parameter version

SYNOPSIS
    gcloud beta parametermanager parameters versions update
        (PARAMETER_VERSION : --location=LOCATION --parameter=PARAMETER)
        [--[no-]disabled] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud parametermanager parameters versions create` | `PARAMETER_VERSION` | POSITIONAL ARGUMENTS | ID of the parameterVersion or fully qualified identifier for the parameterVersion. |
| `gcloud parametermanager parameters versions create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions create` | `--parameter=PARAMETER` | POSITIONAL ARGUMENTS | The parameter id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions create` | `--payload-data=PAYLOAD_DATA` | REQUIRED FLAGS | bytes data for storing payload. |
| `gcloud parametermanager parameters versions create` | `--payload-data-from-file=PATH_TO_FILE` | REQUIRED FLAGS | bytes data for storing payload. |
| `gcloud parametermanager parameters versions create` | `--disabled` | OPTIONAL FLAGS | Disabled boolean to determine if a ParameterVersion acts as a metadata only resource (payload is never returned if disabled is true). |
| `gcloud parametermanager parameters versions create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud parametermanager parameters versions delete` | `PARAMETER_VERSION` | POSITIONAL ARGUMENTS | ID of the parameterVersion or fully qualified identifier for the parameterVersion. |
| `gcloud parametermanager parameters versions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions delete` | `--parameter=PARAMETER` | POSITIONAL ARGUMENTS | The parameter id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud parametermanager parameters versions describe` | `PARAMETER_VERSION` | POSITIONAL ARGUMENTS | ID of the parameterVersion or fully qualified identifier for the parameterVersion. |
| `gcloud parametermanager parameters versions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions describe` | `--parameter=PARAMETER` | POSITIONAL ARGUMENTS | The parameter id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions describe` | `--view=VIEW` | FLAGS | View of the ParameterVersion. |
| `gcloud parametermanager parameters versions list` | `--parameter=PARAMETER` | REQUIRED FLAGS | ID of the parameter or fully qualified identifier for the parameter. |
| `gcloud parametermanager parameters versions list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the parameter resource. |
| `gcloud parametermanager parameters versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud parametermanager parameters versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud parametermanager parameters versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud parametermanager parameters versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud parametermanager parameters versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud parametermanager parameters versions render` | `PARAMETER_VERSION` | POSITIONAL ARGUMENTS | ID of the parameterVersion or fully qualified identifier for the parameterVersion. |
| `gcloud parametermanager parameters versions render` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions render` | `--parameter=PARAMETER` | POSITIONAL ARGUMENTS | The parameter id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions update` | `PARAMETER_VERSION` | POSITIONAL ARGUMENTS | ID of the parameterVersion or fully qualified identifier for the parameterVersion. |
| `gcloud parametermanager parameters versions update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions update` | `--parameter=PARAMETER` | POSITIONAL ARGUMENTS | The parameter id of the parameterVersion resource. |
| `gcloud parametermanager parameters versions update` | `--[no-]disabled` | FLAGS | Disabled boolean to determine if a ParameterVersion acts as a metadata only resource (payload is never returned if disabled is true). |
| `gcloud parametermanager parameters versions update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `render` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Incomplete example: the `gcloud parametermanager parameters versions create` example omits `--payload-data` and `--payload-data-from-file`, one of which the SYNOPSIS requires (gcloud 593.0.0: "Exactly one of (--payload-data | --payload-data-from-file) must be specified."). Add one of them (see FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/parametermanager/parameters/versions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
