---
source: https://docs.cloud.google.com/sdk/gcloud/reference/service-directory/endpoints
---

# gcloud service-directory endpoints

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud service-directory endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`), and the network with the `PROJECT_NUMBER` placeholder (the `--network` value takes the project number, not the ID); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory endpoints create - creates an endpoint

SYNOPSIS
    gcloud service-directory endpoints create
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [--address=ADDRESS] [--annotations=[KEY=VALUE,...]] [--network=NETWORK]
        [--port=PORT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates an endpoint.

EXAMPLES
    To create a Service Directory endpoint, run:

        $ gcloud service-directory endpoints create my-endpoint \
            --service=SERVICE_ID --namespace=NAMESPACE_ID \
            --location=us-east1 --address=1.2.3.4 --port=5 \
            --annotations=a=b,c=d \
            --network=projects/PROJECT_NUMBER/locations/global/networks/default \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - The Service Directory endpoint to create. The endpoint
     id must be 1-63 characters long and match the regular expression
     [a-z](?:[-a-z0-9]{0,61}[a-z0-9])? which means the first character must be
     a lowercase letter, and all following characters must be a dash, lowercase
     letter, or digit, except the last character, which cannot be a dash. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the endpoint.

          To set the location attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the endpoint.

          To set the namespace attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

       --service=SERVICE
          The name of the service for the endpoint.

          To set the service attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

FLAGS
     --address=ADDRESS
        IPv4 or IPv6 address of the endpoint. The default is empty string.

     --annotations=[KEY=VALUE,...]
        Annotations for the endpoint.

        Annotations take the form of key/value string pairs. Keys are composed
        of an optional prefix and a name segment, separated by a slash(/).
        Prefixes and names must be composed of alphanumeric characters, dashes,
        and dots. Names may also use underscores. There are no character
        restrictions on what may go into the value of an annotation. The entire
        dictionary is limited to 512 characters, spread across all key-value
        pairs.

     --network=NETWORK
        Specifies the Google Compute Engine Network (VPC) of the Endpoint.
        Network and Project existence is not checked. Example:
        projects/<PROJECT_NUM>/locations/global/networks/<NETWORK_NAME> The
        default is empty string.

     --port=PORT
        Port that the endpoint is running on, must be in the range of [0,
        65535]. The default is 0.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory endpoints create

        $ gcloud beta service-directory endpoints create
```

### gcloud service-directory endpoints delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`, `NAMESPACE_ID`, `SERVICE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory endpoints delete - deletes an endpoint

SYNOPSIS
    gcloud service-directory endpoints delete
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes an endpoint.

EXAMPLES
    To delete a Service Directory endpoint, run:

        $ gcloud service-directory endpoints delete ENDPOINT_ID \
            --service=SERVICE_ID --namespace=NAMESPACE_ID \
            --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - The Service Directory endpoint to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the endpoint.

          To set the location attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the endpoint.

          To set the namespace attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

       --service=SERVICE
          The name of the service for the endpoint.

          To set the service attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory endpoints delete

        $ gcloud beta service-directory endpoints delete
```

### gcloud service-directory endpoints describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`, `NAMESPACE_ID`, `SERVICE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory endpoints describe - describes an endpoint

SYNOPSIS
    gcloud service-directory endpoints describe
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes an endpoint.

EXAMPLES
    To describe a Service Directory endpoint, run:

        $ gcloud service-directory endpoints describe ENDPOINT_ID \
            --service=SERVICE_ID --namespace=NAMESPACE_ID \
            --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - The Service Directory endpoint to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the endpoint.

          To set the location attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the endpoint.

          To set the namespace attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

       --service=SERVICE
          The name of the service for the endpoint.

          To set the service attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory endpoints describe

        $ gcloud beta service-directory endpoints describe
```

### gcloud service-directory endpoints list

```text
NAME
    gcloud service-directory endpoints list - lists endpoints

SYNOPSIS
    gcloud service-directory endpoints list
        (--service=SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--filter=EXPRESSION] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists endpoints.

EXAMPLES
    To list Service Directory endpoints, run:

        $ gcloud service-directory endpoints list --service=my-service \
            --namespace=my-namespace --location=us-east1

REQUIRED FLAGS
     Service resource - The Service Directory service to list The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --service=SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument --service on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument --service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument --service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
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

        $ gcloud alpha service-directory endpoints list

        $ gcloud beta service-directory endpoints list
```

### gcloud service-directory endpoints update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`, `NAMESPACE_ID`, `SERVICE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory endpoints update - updates an endpoint

SYNOPSIS
    gcloud service-directory endpoints update
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [--address=ADDRESS] [--annotations=[KEY=VALUE,...]] [--port=PORT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates an endpoint.

EXAMPLES
    To update a Service Directory endpoint, run:

        $ gcloud service-directory endpoints update ENDPOINT_ID \
            --service=SERVICE_ID --namespace=NAMESPACE_ID \
            --location=us-east1 --address=1.2.3.4 --port=5 \
            --annotations=a=b,c=d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - The Service Directory endpoint to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the endpoint.

          To set the location attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the endpoint.

          To set the namespace attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

       --service=SERVICE
          The name of the service for the endpoint.

          To set the service attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

FLAGS
     --address=ADDRESS
        IPv4 or IPv6 address of the endpoint. The default is empty string.

     --annotations=[KEY=VALUE,...]
        Annotations for the endpoint.

        Annotations take the form of key/value string pairs. Keys are composed
        of an optional prefix and a name segment, separated by a slash(/).
        Prefixes and names must be composed of alphanumeric characters, dashes,
        and dots. Names may also use underscores. There are no character
        restrictions on what may go into the value of an annotation. The entire
        dictionary is limited to 512 characters, spread across all key-value
        pairs.

     --port=PORT
        Port that the endpoint is running on, must be in the range of [0,
        65535]. The default is 0.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory endpoints update

        $ gcloud beta service-directory endpoints update
```

### gcloud beta service-directory endpoints create

```text
NAME
    gcloud beta service-directory endpoints create - creates an endpoint

SYNOPSIS
    gcloud beta service-directory endpoints create
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [--address=ADDRESS] [--metadata=[KEY=VALUE,...]] [--network=NETWORK]
        [--port=PORT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory endpoints delete

```text
NAME
    gcloud beta service-directory endpoints delete - deletes an endpoint

SYNOPSIS
    gcloud beta service-directory endpoints delete
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory endpoints describe

```text
NAME
    gcloud beta service-directory endpoints describe - describes an endpoint

SYNOPSIS
    gcloud beta service-directory endpoints describe
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory endpoints list

```text
NAME
    gcloud beta service-directory endpoints list - lists endpoints

SYNOPSIS
    gcloud beta service-directory endpoints list
        (--service=SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--filter=EXPRESSION] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory endpoints update

```text
NAME
    gcloud beta service-directory endpoints update - updates an endpoint

SYNOPSIS
    gcloud beta service-directory endpoints update
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [--address=ADDRESS] [--metadata=[KEY=VALUE,...]] [--port=PORT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory endpoints create

```text
NAME
    gcloud alpha service-directory endpoints create - creates an endpoint

SYNOPSIS
    gcloud alpha service-directory endpoints create
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [--address=ADDRESS] [--metadata=[KEY=VALUE,...]] [--network=NETWORK]
        [--port=PORT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory endpoints delete

```text
NAME
    gcloud alpha service-directory endpoints delete - deletes an endpoint

SYNOPSIS
    gcloud alpha service-directory endpoints delete
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory endpoints describe

```text
NAME
    gcloud alpha service-directory endpoints describe - describes an endpoint

SYNOPSIS
    gcloud alpha service-directory endpoints describe
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory endpoints list

```text
NAME
    gcloud alpha service-directory endpoints list - lists endpoints

SYNOPSIS
    gcloud alpha service-directory endpoints list
        (--service=SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--filter=EXPRESSION] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory endpoints update

```text
NAME
    gcloud alpha service-directory endpoints update - updates an endpoint

SYNOPSIS
    gcloud alpha service-directory endpoints update
        (ENDPOINT
          : --location=LOCATION --namespace=NAMESPACE --service=SERVICE)
        [--address=ADDRESS] [--metadata=[KEY=VALUE,...]] [--port=PORT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud service-directory endpoints create` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud service-directory endpoints create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the endpoint. |
| `gcloud service-directory endpoints create` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the endpoint. |
| `gcloud service-directory endpoints create` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The name of the service for the endpoint. |
| `gcloud service-directory endpoints create` | `--address=ADDRESS` | FLAGS | IPv4 or IPv6 address of the endpoint. |
| `gcloud service-directory endpoints create` | `--annotations=[KEY=VALUE,...]` | FLAGS | Annotations for the endpoint. |
| `gcloud service-directory endpoints create` | `--network=NETWORK` | FLAGS | Specifies the Google Compute Engine Network (VPC) of the Endpoint. |
| `gcloud service-directory endpoints create` | `--port=PORT` | FLAGS | Port that the endpoint is running on, must be in the range of \[0, 65535\]. |
| `gcloud service-directory endpoints delete` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud service-directory endpoints delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the endpoint. |
| `gcloud service-directory endpoints delete` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the endpoint. |
| `gcloud service-directory endpoints delete` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The name of the service for the endpoint. |
| `gcloud service-directory endpoints describe` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud service-directory endpoints describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the endpoint. |
| `gcloud service-directory endpoints describe` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the endpoint. |
| `gcloud service-directory endpoints describe` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The name of the service for the endpoint. |
| `gcloud service-directory endpoints list` | `--service=SERVICE` | REQUIRED FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory endpoints list` | `--location=LOCATION` | REQUIRED FLAGS | The name of the region for the service. |
| `gcloud service-directory endpoints list` | `--namespace=NAMESPACE` | REQUIRED FLAGS | The name of the namespace for the service. |
| `gcloud service-directory endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud service-directory endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud service-directory endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud service-directory endpoints update` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud service-directory endpoints update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the endpoint. |
| `gcloud service-directory endpoints update` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the endpoint. |
| `gcloud service-directory endpoints update` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The name of the service for the endpoint. |
| `gcloud service-directory endpoints update` | `--address=ADDRESS` | FLAGS | IPv4 or IPv6 address of the endpoint. |
| `gcloud service-directory endpoints update` | `--annotations=[KEY=VALUE,...]` | FLAGS | Annotations for the endpoint. |
| `gcloud service-directory endpoints update` | `--port=PORT` | FLAGS | Port that the endpoint is running on, must be in the range of \[0, 65535\]. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ENDPOINT_ID`, `NAMESPACE_ID`, `SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/service-directory/endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
