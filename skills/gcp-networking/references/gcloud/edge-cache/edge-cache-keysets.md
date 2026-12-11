---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cache/keysets
---

# gcloud edge-cache keysets

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cache keysets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache keysets create - create an EdgeCacheKeyset resource

SYNOPSIS
    gcloud edge-cache keysets create (KEYSET : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--public-key=[id=ID],[managed=MANAGED],[value=VALUE]]
        [--validation-shared-key=[secret_version=SECRET_VERSION]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new EdgeCacheKeyset resource.

EXAMPLES
    To create an EdgeCacheKeyset resource called 'my-keyset', run:

        $ gcloud edge-cache keysets create my-keyset \
            --public-key='id=KEYID,value=BASE64PUBLICKEY' \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Keyset resource - The name of the EdgeCacheKeyset resource to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYSET
          ID of the keyset or fully qualified identifier for the keyset.

          To set the keyset attribute:
          + provide the argument keyset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument keyset on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Human-readable description of the resource.

     --labels=[KEY=VALUE,...]
        List of KEY=VALUE labels to attach to this resource.

     --public-key=[id=ID],[managed=MANAGED],[value=VALUE]
        Set of public keys to use for validating signed requests, when
        associated with a route. This flag can be repeated to create a Keyset
        with multiple public keys.

        If you are providing your own public keys, specify the key in the form
        id=ID,value=BASE64ENCODEDPUBLICKEY.

        If you are using Google-managed public keys as part of a dual-token
        setup, specify the key in the form id=ID,managed=true.

         id
            id (name) name of the key within the keyset.

         value
            URL-safe base64 encoded public key. Cannot be specified if
            managed=true.

         managed
            Boolean indicating this is a Google-managed key. Cannot be
            specified if value=true.

        To create a public key with id 'foo', pass
        --public-key='id=foo,value=VALUE' to gcloud edge-cache keysets create.

        To create a Google-managed public key with id 'bar', pass
        --public-key='id=foo,managed=true' to gcloud edge-cache keysets create.

        At least one of public-key or validation-shared-key must be specified.

     --validation-shared-key=[secret_version=SECRET_VERSION]
        An ordered list of shared keys to use for validating signed requests.

        To create a validation shared key pointing to a Secret Manager secret
        version with name projects/PROJECT/secrets/SECRET/versions/VERSION,
        pass
        --validation-shared-key='secret_version=projects/PROJECT/secrets/SECRET/versions/VERSION'
        to gcloud edge-cache keysets create.

         secret_version
            The name of the secret in Secret Manager. Must be in the format
            projects/PROJECT/secrets/SECRET/versions/VERSION.

        At least one of public-key or validation-shared-key must be specified.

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

        $ gcloud alpha edge-cache keysets create
```

### gcloud edge-cache keysets delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEYSET_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache keysets delete - delete an EdgeCacheKeyset resource

SYNOPSIS
    gcloud edge-cache keysets delete (KEYSET : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an EdgeCacheKeyset resource.

EXAMPLES
    To delete an EdgeCacheKeyset resource called 'KEYSET_ID', run:

        $ gcloud edge-cache keysets delete KEYSET_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Keyset resource - The name of the EdgeCacheKeyset resource to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYSET
          ID of the keyset or fully qualified identifier for the keyset.

          To set the keyset attribute:
          + provide the argument keyset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument keyset on the command line with a fully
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

        $ gcloud alpha edge-cache keysets delete
```

### gcloud edge-cache keysets describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEYSET_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache keysets describe - show details about an EdgeCacheKeyset
        resource

SYNOPSIS
    gcloud edge-cache keysets describe (KEYSET : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about an EdgeCacheKeyset resource.

EXAMPLES
    To show details for an EdgeCacheKeyset resource named 'KEYSET_ID', run:

        $ gcloud edge-cache keysets describe KEYSET_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Keyset resource - The EdgeCacheKeyset resource you want to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYSET
          ID of the keyset or fully qualified identifier for the keyset.

          To set the keyset attribute:
          + provide the argument keyset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument keyset on the command line with a fully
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

        $ gcloud alpha edge-cache keysets describe
```

### gcloud edge-cache keysets export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEYSET_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache keysets export - export an EdgeCacheKeyset resource

SYNOPSIS
    gcloud edge-cache keysets export (KEYSET : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export an EdgeCacheKeyset resource to YAML.

EXAMPLES
    To export an EdgeCacheKeyset resourced named 'KEYSET_ID', run:

        $ gcloud edge-cache keysets export KEYSET_ID \
            --destination=keyset.yaml \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Keyset resource - The EdgeCacheKeyset resource you want to export. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYSET
          ID of the keyset or fully qualified identifier for the keyset.

          To set the keyset attribute:
          + provide the argument keyset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument keyset on the command line with a fully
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

        $ gcloud alpha edge-cache keysets export
```

### gcloud edge-cache keysets import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache keysets import - import an EdgeCacheKeyset resource

SYNOPSIS
    gcloud edge-cache keysets import (KEYSET : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import an EdgeCacheKeyset resource. If the named EdgeCacheKeyset resource
    already exists, the resource will be updated to match the imported resource
    configuration.

    Note: If you are updating an existing EdgeCacheKeyset resource, you should
    ensure that it includes any public keys still needed to validate incoming
    user requests.

    If the named EdgeCacheKeyset resource does not already exist, a new
    EdgeCacheKeyset resource will be created with that name.

EXAMPLES
    To import an EdgeCacheKeyset resource named 'my-keyset' from a YAML file,
    run:

        $ gcloud edge-cache keysets import my-keyset --source=my-keyset.yaml \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Keyset resource - The EdgeCacheKeyset resource you want to import. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYSET
          ID of the keyset or fully qualified identifier for the keyset.

          To set the keyset attribute:
          + provide the argument keyset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument keyset on the command line with a fully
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

        $ gcloud alpha edge-cache keysets import
```

### gcloud edge-cache keysets list

```text
NAME
    gcloud edge-cache keysets list - list EdgeCacheKeyset resources

SYNOPSIS
    gcloud edge-cache keysets list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List EdgeCacheKeyset resources.

EXAMPLES
    To list existing EdgeCacheKeyset resources, run:

        $ gcloud edge-cache keysets list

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

        $ gcloud alpha edge-cache keysets list
```

### gcloud edge-cache keysets update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEYSET_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cache keysets update - update an EdgeCacheKeyset resource

SYNOPSIS
    gcloud edge-cache keysets update (KEYSET : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--public-key=[id=ID],[managed=MANAGED],[value=VALUE]]
        [--validation-shared-key=[secret_version=SECRET_VERSION]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing EdgeCacheKeyset resource.

EXAMPLES
    To update an EdgeCacheKeyset resource called 'KEYSET_ID', run:

        $ gcloud edge-cache keysets update KEYSET_ID \
            --public-key='id=KEYID,value=BASE64PUBLICKEY' \
            --project=PROJECT_ID \
            --location=LOCATION

    The update command appends keys to an existing EdgeCacheKeyset resource. To
    add more than one key to an EdgeCacheKeyset resource, provide multiple
    --public-key values:

        $ gcloud edge-cache keysets update KEYSET_ID \
            --public-key='id=KEYID,value=BASE64PUBLICKEY' \
            --public-key='id=EXISTING,value=EXISTINGPUBLICKEY' \
            --project=PROJECT_ID \
            --location=LOCATION

    You can specify, and an EdgeCacheKeyset resource can contain, up to three
    (3) public keys. To delete unused public keys within an existing Keyset,
    use the import command to specify the EdgeCacheKeyset resource in full,
    omitting any unused publicKey items.

POSITIONAL ARGUMENTS
     Keyset resource - The name of the EdgeCacheKeyset resource to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYSET
          ID of the keyset or fully qualified identifier for the keyset.

          To set the keyset attribute:
          + provide the argument keyset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument keyset on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Human-readable description of the resource.

     --labels=[KEY=VALUE,...]
        List of KEY=VALUE labels to attach to this resource.

     --public-key=[id=ID],[managed=MANAGED],[value=VALUE]
        Set of public keys to use for validating signed requests, when
        associated with a route. This flag can be repeated to create a Keyset
        with multiple public keys.

        If you are providing your own public keys, specify the key in the form
        id=ID,value=BASE64ENCODEDPUBLICKEY.

        If you are using Google-managed public keys as part of a dual-token
        setup, specify the key in the form id=ID,managed=true.

         id
            id (name) name of the key within the keyset.

         value
            URL-safe base64 encoded public key. Cannot be specified if
            managed=true.

         managed
            Boolean indicating this is a Google-managed key. Cannot be
            specified if value=true.

        To create a public key with id 'foo', pass
        --public-key='id=foo,value=VALUE' to gcloud edge-cache keysets update.

        To create a Google-managed public key with id 'bar', pass
        --public-key='id=foo,managed=true' to gcloud edge-cache keysets update.

        At least one of public-key or validation-shared-key must be specified.

     --validation-shared-key=[secret_version=SECRET_VERSION]
        An ordered list of shared keys to use for validating signed requests.

        To create a validation shared key pointing to a Secret Manager secret
        version with name projects/PROJECT/secrets/SECRET/versions/VERSION,
        pass
        --validation-shared-key='secret_version=projects/PROJECT/secrets/SECRET/versions/VERSION'
        to gcloud edge-cache keysets update.

         secret_version
            The name of the secret in Secret Manager. Must be in the format
            projects/PROJECT/secrets/SECRET/versions/VERSION.

        At least one of public-key or validation-shared-key must be specified.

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

        $ gcloud alpha edge-cache keysets update
```

### gcloud alpha edge-cache keysets create

```text
NAME
    gcloud alpha edge-cache keysets create - create an EdgeCacheKeyset resource

SYNOPSIS
    gcloud alpha edge-cache keysets create (KEYSET : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--public-key=[id=ID],[managed=MANAGED],[value=VALUE]]
        [--validation-shared-key=[secret_version=SECRET_VERSION]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache keysets delete

```text
NAME
    gcloud alpha edge-cache keysets delete - delete an EdgeCacheKeyset resource

SYNOPSIS
    gcloud alpha edge-cache keysets delete (KEYSET : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache keysets describe

```text
NAME
    gcloud alpha edge-cache keysets describe - show details about an
        EdgeCacheKeyset resource

SYNOPSIS
    gcloud alpha edge-cache keysets describe (KEYSET : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache keysets export

```text
NAME
    gcloud alpha edge-cache keysets export - export an EdgeCacheKeyset resource

SYNOPSIS
    gcloud alpha edge-cache keysets export (KEYSET : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache keysets import

```text
NAME
    gcloud alpha edge-cache keysets import - import an EdgeCacheKeyset resource

SYNOPSIS
    gcloud alpha edge-cache keysets import (KEYSET : --location=LOCATION)
        [--async] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache keysets list

```text
NAME
    gcloud alpha edge-cache keysets list - list EdgeCacheKeyset resources

SYNOPSIS
    gcloud alpha edge-cache keysets list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cache keysets update

```text
NAME
    gcloud alpha edge-cache keysets update - update an EdgeCacheKeyset resource

SYNOPSIS
    gcloud alpha edge-cache keysets update (KEYSET : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--public-key=[id=ID],[managed=MANAGED],[value=VALUE]]
        [--validation-shared-key=[secret_version=SECRET_VERSION]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cache keysets create` | `KEYSET` | POSITIONAL ARGUMENTS | ID of the keyset or fully qualified identifier for the keyset. |
| `gcloud edge-cache keysets create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache keysets create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cache keysets create` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the resource. |
| `gcloud edge-cache keysets create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of KEY=VALUE labels to attach to this resource. |
| `gcloud edge-cache keysets create` | `--public-key=[id=ID],[managed=MANAGED],[value=VALUE]` | FLAGS | Set of public keys to use for validating signed requests, when associated with a route. |
| `gcloud edge-cache keysets create` | `--validation-shared-key=[secret_version=SECRET_VERSION]` | FLAGS | An ordered list of shared keys to use for validating signed requests. |
| `gcloud edge-cache keysets delete` | `KEYSET` | POSITIONAL ARGUMENTS | ID of the keyset or fully qualified identifier for the keyset. |
| `gcloud edge-cache keysets delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache keysets delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cache keysets describe` | `KEYSET` | POSITIONAL ARGUMENTS | ID of the keyset or fully qualified identifier for the keyset. |
| `gcloud edge-cache keysets describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache keysets export` | `KEYSET` | POSITIONAL ARGUMENTS | ID of the keyset or fully qualified identifier for the keyset. |
| `gcloud edge-cache keysets export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache keysets export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud edge-cache keysets import` | `KEYSET` | POSITIONAL ARGUMENTS | ID of the keyset or fully qualified identifier for the keyset. |
| `gcloud edge-cache keysets import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache keysets import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cache keysets import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud edge-cache keysets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cache keysets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cache keysets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cache keysets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cache keysets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud edge-cache keysets update` | `KEYSET` | POSITIONAL ARGUMENTS | ID of the keyset or fully qualified identifier for the keyset. |
| `gcloud edge-cache keysets update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud edge-cache keysets update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cache keysets update` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the resource. |
| `gcloud edge-cache keysets update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of KEY=VALUE labels to attach to this resource. |
| `gcloud edge-cache keysets update` | `--public-key=[id=ID],[managed=MANAGED],[value=VALUE]` | FLAGS | Set of public keys to use for validating signed requests, when associated with a route. |
| `gcloud edge-cache keysets update` | `--validation-shared-key=[secret_version=SECRET_VERSION]` | FLAGS | An ordered list of shared keys to use for validating signed requests. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `import` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`KEYSET_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cache/keysets (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
