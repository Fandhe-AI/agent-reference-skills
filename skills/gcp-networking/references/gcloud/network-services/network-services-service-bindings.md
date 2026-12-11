---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/service-bindings
---

# gcloud network-services service-bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-services service-bindings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services service-bindings create - create a service binding

SYNOPSIS
    gcloud network-services service-bindings create
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new service binding with the given name.

EXAMPLES
    Create a service binding with the name 'my-service-binding' and location
    'global'.

        $ gcloud network-services service-bindings create \
            my-service-binding --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service binding resource - Name of the service binding to be created. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_BINDING
          ID of the service binding or fully qualified identifier for the
          service binding.

          To set the service_binding attribute:
          + provide the argument service_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description for the service binding.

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
    These variants are also available:

        $ gcloud alpha network-services service-bindings create

        $ gcloud beta network-services service-bindings create
```

### gcloud network-services service-bindings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_BINDING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services service-bindings delete - delete service binding

SYNOPSIS
    gcloud network-services service-bindings delete
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified service binding.

EXAMPLES
    To delete a service binding called 'SERVICE_BINDING_ID', run:

        $ gcloud network-services service-bindings delete \
            SERVICE_BINDING_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service binding resource - Name of the service binding you want to delete.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_BINDING
          ID of the service binding or fully qualified identifier for the
          service binding.

          To set the service_binding attribute:
          + provide the argument service_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    These variants are also available:

        $ gcloud alpha network-services service-bindings delete

        $ gcloud beta network-services service-bindings delete
```

### gcloud network-services service-bindings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_BINDING_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services service-bindings describe - describe a service
        binding

SYNOPSIS
    gcloud network-services service-bindings describe
        (SERVICE_BINDING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a service binding.

EXAMPLES
    Show details about a service binding named 'SERVICE_BINDING_ID'.

        $ gcloud network-services service-bindings describe \
            SERVICE_BINDING_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service binding resource - Name of the service binding to be described.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_BINDING
          ID of the service binding or fully qualified identifier for the
          service binding.

          To set the service_binding attribute:
          + provide the argument service_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    These variants are also available:

        $ gcloud alpha network-services service-bindings describe

        $ gcloud beta network-services service-bindings describe
```

### gcloud network-services service-bindings export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_BINDING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services service-bindings export - export a service binding

SYNOPSIS
    gcloud network-services service-bindings export
        (SERVICE_BINDING : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a service binding to a YAML file.

EXAMPLES
    To export a service binding named 'SERVICE_BINDING_ID' to a YAML file, run:

        $ gcloud network-services service-bindings export \
            SERVICE_BINDING_ID --destination=my-service-binding.yaml \
            --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service binding resource - Name of the service binding to export. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_BINDING
          ID of the service binding or fully qualified identifier for the
          service binding.

          To set the service_binding attribute:
          + provide the argument service_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    These variants are also available:

        $ gcloud alpha network-services service-bindings export

        $ gcloud beta network-services service-bindings export
```

### gcloud network-services service-bindings import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services service-bindings import - import a service binding

SYNOPSIS
    gcloud network-services service-bindings import
        (SERVICE_BINDING : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import a service binding from a YAML file.

EXAMPLES
    To import a service binding named my-service-binding from a YAML file, run:

        $ gcloud network-services service-bindings import \
            my-service-binding --source=my-service-binding.yaml \
            --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service binding resource - Name of the service binding to import. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_BINDING
          ID of the service binding or fully qualified identifier for the
          service binding.

          To set the service_binding attribute:
          + provide the argument service_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    These variants are also available:

        $ gcloud alpha network-services service-bindings import

        $ gcloud beta network-services service-bindings import
```

### gcloud network-services service-bindings list

```text
NAME
    gcloud network-services service-bindings list - list service bindings

SYNOPSIS
    gcloud network-services service-bindings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all service bindings in the specified location of the current project.

EXAMPLES
    To list all the global service bindings in the current project, run:

        $ gcloud network-services service-bindings list --location=global

REQUIRED FLAGS
     Location resource - The project of the service bindings to display. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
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
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-bindings list

        $ gcloud beta network-services service-bindings list
```

### gcloud network-services service-bindings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_BINDING_ID`), also in its description; the `update` example adds a field to change (`--description=DESCRIPTION`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services service-bindings update - update a service binding

SYNOPSIS
    gcloud network-services service-bindings update
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a service binding with the given name.

EXAMPLES
    Update a service binding with the name 'SERVICE_BINDING_ID' and location
    'global'.

        $ gcloud network-services service-bindings update \
            SERVICE_BINDING_ID --location=global \
            --project=PROJECT_ID --description=DESCRIPTION

POSITIONAL ARGUMENTS
     Service binding resource - Name of the service binding to be updated. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_BINDING
          ID of the service binding or fully qualified identifier for the
          service binding.

          To set the service_binding attribute:
          + provide the argument service_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description for the service binding.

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
    These variants are also available:

        $ gcloud alpha network-services service-bindings update

        $ gcloud beta network-services service-bindings update
```

### gcloud beta network-services service-bindings create

```text
NAME
    gcloud beta network-services service-bindings create - create a service
        binding

SYNOPSIS
    gcloud beta network-services service-bindings create
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-bindings delete

```text
NAME
    gcloud beta network-services service-bindings delete - delete service
        binding

SYNOPSIS
    gcloud beta network-services service-bindings delete
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-bindings describe

```text
NAME
    gcloud beta network-services service-bindings describe - describe a service
        binding

SYNOPSIS
    gcloud beta network-services service-bindings describe
        (SERVICE_BINDING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-bindings export

```text
NAME
    gcloud beta network-services service-bindings export - export a service
        binding

SYNOPSIS
    gcloud beta network-services service-bindings export
        (SERVICE_BINDING : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-bindings import

```text
NAME
    gcloud beta network-services service-bindings import - import a service
        binding

SYNOPSIS
    gcloud beta network-services service-bindings import
        (SERVICE_BINDING : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-bindings list

```text
NAME
    gcloud beta network-services service-bindings list - list service bindings

SYNOPSIS
    gcloud beta network-services service-bindings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-bindings update

```text
NAME
    gcloud beta network-services service-bindings update - update a service
        binding

SYNOPSIS
    gcloud beta network-services service-bindings update
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-bindings create

```text
NAME
    gcloud alpha network-services service-bindings create - create a service
        binding

SYNOPSIS
    gcloud alpha network-services service-bindings create
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION]
        [--destination-services=[DESTINATION_SERVICES,...]]
        [--matches-hostname=[MATCHES_HOSTNAME,...]]
        [--source-services=[SOURCE_SERVICES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-bindings delete

```text
NAME
    gcloud alpha network-services service-bindings delete - delete service
        binding

SYNOPSIS
    gcloud alpha network-services service-bindings delete
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-bindings describe

```text
NAME
    gcloud alpha network-services service-bindings describe - describe a
        service binding

SYNOPSIS
    gcloud alpha network-services service-bindings describe
        (SERVICE_BINDING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-bindings export

```text
NAME
    gcloud alpha network-services service-bindings export - export a service
        binding

SYNOPSIS
    gcloud alpha network-services service-bindings export
        (SERVICE_BINDING : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-bindings import

```text
NAME
    gcloud alpha network-services service-bindings import - import a service
        binding

SYNOPSIS
    gcloud alpha network-services service-bindings import
        (SERVICE_BINDING : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-bindings list

```text
NAME
    gcloud alpha network-services service-bindings list - list service bindings

SYNOPSIS
    gcloud alpha network-services service-bindings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-bindings update

```text
NAME
    gcloud alpha network-services service-bindings update - update a service
        binding

SYNOPSIS
    gcloud alpha network-services service-bindings update
        (SERVICE_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-services service-bindings create` | `SERVICE_BINDING` | POSITIONAL ARGUMENTS | ID of the service binding or fully qualified identifier for the service binding. |
| `gcloud network-services service-bindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-bindings create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-bindings create` | `--description=DESCRIPTION` | FLAGS | The description for the service binding. |
| `gcloud network-services service-bindings delete` | `SERVICE_BINDING` | POSITIONAL ARGUMENTS | ID of the service binding or fully qualified identifier for the service binding. |
| `gcloud network-services service-bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-bindings describe` | `SERVICE_BINDING` | POSITIONAL ARGUMENTS | ID of the service binding or fully qualified identifier for the service binding. |
| `gcloud network-services service-bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-bindings export` | `SERVICE_BINDING` | POSITIONAL ARGUMENTS | ID of the service binding or fully qualified identifier for the service binding. |
| `gcloud network-services service-bindings export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-bindings export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud network-services service-bindings import` | `SERVICE_BINDING` | POSITIONAL ARGUMENTS | ID of the service binding or fully qualified identifier for the service binding. |
| `gcloud network-services service-bindings import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-bindings import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-bindings import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud network-services service-bindings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-services service-bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-services service-bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-services service-bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-services service-bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-services service-bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-services service-bindings update` | `SERVICE_BINDING` | POSITIONAL ARGUMENTS | ID of the service binding or fully qualified identifier for the service binding. |
| `gcloud network-services service-bindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-bindings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-bindings update` | `--description=DESCRIPTION` | FLAGS | The description for the service binding. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `import` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_BINDING_ID`), also in their descriptions.
- Corrected from the official docs (update example): the `gcloud network-services service-bindings update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value; the example text above is the help's own and does not name the field. Use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/service-bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
