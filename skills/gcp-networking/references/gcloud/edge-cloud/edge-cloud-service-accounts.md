---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/service-accounts
---

# gcloud edge-cloud service-accounts

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cloud service-accounts create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud service-accounts create - creates a Service Account on a
        Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts create
        (SERVICE_ACCOUNT : --location=LOCATION) --zone=ZONE [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a Service Account on a Google Distributed Cloud zone.

EXAMPLES
    To create a Service Account called sample-service-account in project
    PROJECT_ID and location us-central1 and zone sample-zone, run:

        $ gcloud edge-cloud service-accounts create sample-service-account \
            --location=us-central1 --project=PROJECT_ID \
            --zone=sample-zone

POSITIONAL ARGUMENTS
     Service Account resource - Google Distributed Cloud Service Account The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_account on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_ACCOUNT
          ID of the Service Account or fully qualified identifier for the
          Service Account.

          To set the service_account attribute:
          + provide the argument service_account on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument service_account on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --zone=ZONE
        Google Distributed Cloud zone name.

OPTIONAL FLAGS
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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts create
```

### gcloud edge-cloud service-accounts delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud service-accounts delete - deletes a Service Account on a
        Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts delete
        (SERVICE_ACCOUNT : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a service account on a Google Distributed Cloud zone.

EXAMPLES
    To delete a service account called sample-service-account in project
    PROJECT_ID and location us-central1, run:

        $ gcloud edge-cloud service-accounts delete sample-service-account \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service Account resource - Google Distributed Cloud Service Account The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_account on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_ACCOUNT
          ID of the Service Account or fully qualified identifier for the
          Service Account.

          To set the service_account attribute:
          + provide the argument service_account on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument service_account on the command line with a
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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts delete
```

### gcloud edge-cloud service-accounts describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud service-accounts describe - describes a Service Account
        on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts describe
        (SERVICE_ACCOUNT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a service account on a Google Distributed Cloud zone.

EXAMPLES
    To describe a Service Account called sample-service-account in project
    PROJECT_ID and location us-central1, run:

        $ gcloud edge-cloud service-accounts describe \
            sample-service-account --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service Account resource - Google Distributed Cloud Service Account The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_account on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_ACCOUNT
          ID of the Service Account or fully qualified identifier for the
          Service Account.

          To set the service_account attribute:
          + provide the argument service_account on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument service_account on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts describe
```

### gcloud edge-cloud service-accounts keys create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud service-accounts keys create - create service account key
        for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts keys create OUTPUT_FILE
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [--ca-cert-path=CA_CERT_PATH] [--validity=VALIDITY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create service account key for a service account on a Google Distributed
    Cloud zone.

EXAMPLES
    To create service account key for a service account called
    sample-service-account in project PROJECT_ID and location us-central1,
    run:

        $ gcloud edge-cloud service-accounts keys create OUTPUT_FILE \
            --service-account=sample-service-account \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OUTPUT_FILE
        Output file to write the service account key.

REQUIRED FLAGS
     Service Account resource - Google Distributed Cloud service account. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --service-account on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --service-account=SERVICE_ACCOUNT
          ID of the Service Account or fully qualified identifier for the
          Service Account.

          To set the service-account attribute:
          + provide the argument --service-account on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument --service-account on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --ca-cert-path=CA_CERT_PATH
        File that contains the CA certificate of the Google Distributed Cloud
        zone.

     --validity=VALIDITY
        Validity of the service account key.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts keys create
```

### gcloud edge-cloud service-accounts keys describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud service-accounts keys describe - describe a service
        account key for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts keys describe KEY_ID
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a service account key for a service account on a Google
    Distributed Cloud zone.

EXAMPLES
    To describe service account key with ID KEY_ID for a service account called
    sample-service-account in project PROJECT_ID and location us-central1,
    run:

        $ gcloud edge-cloud service-accounts keys describe KEY_ID \
            --service-account=sample-service-account \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     KEY_ID
        The service account key ID to describe.

REQUIRED FLAGS
     Service Account resource - Google Distributed Cloud service account. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --service-account on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --service-account=SERVICE_ACCOUNT
          ID of the Service Account or fully qualified identifier for the
          Service Account.

          To set the service-account attribute:
          + provide the argument --service-account on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument --service-account on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts keys describe
```

### gcloud edge-cloud service-accounts keys disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud service-accounts keys disable - disable a service account
        key for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts keys disable KEY_ID
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disable a service account key for a service account on a Google Distributed
    Cloud zone.

EXAMPLES
    To disable a service account key with ID KEY_ID for a service account
    called sample-service-account in project PROJECT_ID and location
    us-central1, run:

        $ gcloud edge-cloud service-accounts keys disable KEY_ID \
            --service-account=sample-service-account \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     KEY_ID
        The service account key ID to disable.

REQUIRED FLAGS
     Service Account resource - Google Distributed Cloud service account. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --service-account on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --service-account=SERVICE_ACCOUNT
          ID of the Service Account or fully qualified identifier for the
          Service Account.

          To set the service-account attribute:
          + provide the argument --service-account on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument --service-account on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts keys disable
```

### gcloud edge-cloud service-accounts keys list

```text
NAME
    gcloud edge-cloud service-accounts keys list - list service account keys
        for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts keys list
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List service account keys for a service account on a Google Distributed
    Cloud zone.

EXAMPLES
    To list service account keys for a service account called
    sample-service-account in project sample-project and location us-central1,
    run:

        $ gcloud edge-cloud service-accounts keys list \
            --service-account=sample-service-account \
            --location=us-central1 --project=sample-project

REQUIRED FLAGS
     Service Account resource - Google Distributed Cloud service account. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --service-account on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --service-account=SERVICE_ACCOUNT
          ID of the Service Account or fully qualified identifier for the
          Service Account.

          To set the service-account attribute:
          + provide the argument --service-account on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument --service-account on the command line with a
            fully specified name;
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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts keys list
```

### gcloud edge-cloud service-accounts list

```text
NAME
    gcloud edge-cloud service-accounts list - list Service Accounts in a given
        project and location on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud service-accounts list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Service Accounts in a given project and location on a Google
    Distributed Cloud zone.

EXAMPLES
    To list service accounts in project sample-project and location
    us-central1, run:

        $ gcloud edge-cloud service-accounts list --location=us-central1 \
            --project=sample-project

REQUIRED FLAGS
     Location resource - Google Cloud Platform location. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud service-accounts list
```

### gcloud alpha edge-cloud service-accounts create

```text
NAME
    gcloud alpha edge-cloud service-accounts create - creates a Service Account
        on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts create
        (SERVICE_ACCOUNT : --location=LOCATION) --zone=ZONE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud service-accounts delete

```text
NAME
    gcloud alpha edge-cloud service-accounts delete - deletes a Service Account
        on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts delete
        (SERVICE_ACCOUNT : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud service-accounts describe

```text
NAME
    gcloud alpha edge-cloud service-accounts describe - describes a Service
        Account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts describe
        (SERVICE_ACCOUNT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud service-accounts keys create

```text
NAME
    gcloud alpha edge-cloud service-accounts keys create - create service
        account key for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts keys create OUTPUT_FILE
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [--ca-cert-path=CA_CERT_PATH] [--validity=VALIDITY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud service-accounts keys describe

```text
NAME
    gcloud alpha edge-cloud service-accounts keys describe - describe a service
        account key for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts keys describe KEY_ID
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud service-accounts keys disable

```text
NAME
    gcloud alpha edge-cloud service-accounts keys disable - disable a service
        account key for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts keys disable KEY_ID
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud service-accounts keys list

```text
NAME
    gcloud alpha edge-cloud service-accounts keys list - list service account
        keys for a service account on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts keys list
        (--service-account=SERVICE_ACCOUNT : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud service-accounts list

```text
NAME
    gcloud alpha edge-cloud service-accounts list - list Service Accounts in a
        given project and location on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud service-accounts list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cloud service-accounts create` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | ID of the Service Account or fully qualified identifier for the Service Account. |
| `gcloud edge-cloud service-accounts create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud edge-cloud service-accounts create` | `--zone=ZONE` | REQUIRED FLAGS | Google Distributed Cloud zone name. |
| `gcloud edge-cloud service-accounts create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cloud service-accounts delete` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | ID of the Service Account or fully qualified identifier for the Service Account. |
| `gcloud edge-cloud service-accounts delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud edge-cloud service-accounts delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cloud service-accounts describe` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | ID of the Service Account or fully qualified identifier for the Service Account. |
| `gcloud edge-cloud service-accounts describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud edge-cloud service-accounts keys create` | `OUTPUT_FILE` | POSITIONAL ARGUMENTS | Output file to write the service account key. |
| `gcloud edge-cloud service-accounts keys create` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | ID of the Service Account or fully qualified identifier for the Service Account. |
| `gcloud edge-cloud service-accounts keys create` | `--location=LOCATION` | REQUIRED FLAGS | The location name. |
| `gcloud edge-cloud service-accounts keys create` | `--ca-cert-path=CA_CERT_PATH` | OPTIONAL FLAGS | File that contains the CA certificate of the Google Distributed Cloud zone. |
| `gcloud edge-cloud service-accounts keys create` | `--validity=VALIDITY` | OPTIONAL FLAGS | Validity of the service account key. |
| `gcloud edge-cloud service-accounts keys describe` | `KEY_ID` | POSITIONAL ARGUMENTS | The service account key ID to describe. |
| `gcloud edge-cloud service-accounts keys describe` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | ID of the Service Account or fully qualified identifier for the Service Account. |
| `gcloud edge-cloud service-accounts keys describe` | `--location=LOCATION` | REQUIRED FLAGS | The location name. |
| `gcloud edge-cloud service-accounts keys disable` | `KEY_ID` | POSITIONAL ARGUMENTS | The service account key ID to disable. |
| `gcloud edge-cloud service-accounts keys disable` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | ID of the Service Account or fully qualified identifier for the Service Account. |
| `gcloud edge-cloud service-accounts keys disable` | `--location=LOCATION` | REQUIRED FLAGS | The location name. |
| `gcloud edge-cloud service-accounts keys list` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | ID of the Service Account or fully qualified identifier for the Service Account. |
| `gcloud edge-cloud service-accounts keys list` | `--location=LOCATION` | REQUIRED FLAGS | The location name. |
| `gcloud edge-cloud service-accounts keys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud service-accounts keys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud service-accounts keys list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud service-accounts keys list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud service-accounts keys list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud edge-cloud service-accounts list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud edge-cloud service-accounts list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud service-accounts list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud service-accounts list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud service-accounts list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud service-accounts list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `disable` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/service-accounts (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
