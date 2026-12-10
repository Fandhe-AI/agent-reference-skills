---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/azure/clients
---

# gcloud container azure clients

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container azure clients create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container azure clients create - create an Azure client

SYNOPSIS
    gcloud container azure clients create (CLIENT : --location=LOCATION)
        --application-id=APP_ID --tenant-id=TENANT_ID [--async]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Create an Azure client.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To create an Azure client named my-client in location us-west1, run:

        $ gcloud container azure clients create my-client \
            --location=us-west1 --application-id=APP_ID \
            --tenant-id=TENANT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Client resource - Azure client to create. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLIENT
          ID of the client or fully qualified identifier for the client.

          To set the client attribute:
          + provide the argument client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the client.

          To set the location attribute:
          + provide the argument client on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

REQUIRED FLAGS
     --application-id=APP_ID
        Azure Active Directory (AAD) Application/Client ID (GUID).

     --tenant-id=TENANT_ID
        Azure Active Directory (AAD) tenant ID (GUID) to associate with the
        client.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --validate-only
        Validate the creation of the client, but don't actually perform it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure clients create
```

### gcloud container azure clients delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLIENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container azure clients delete - delete an Azure client

SYNOPSIS
    gcloud container azure clients delete (CLIENT : --location=LOCATION)
        [--allow-missing] [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Delete an Azure client.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To delete an Azure client named CLIENT_ID in location us-west1, run:

        $ gcloud container azure clients delete CLIENT_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Client resource - Azure client to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLIENT
          ID of the client or fully qualified identifier for the client.

          To set the client attribute:
          + provide the argument client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the client.

          To set the location attribute:
          + provide the argument client on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

FLAGS
     --allow-missing
        Allow idempotent deletion of client. The request will still succeed in
        case the client does not exist.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure clients delete
```

### gcloud container azure clients describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLIENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container azure clients describe - describe an Azure client

SYNOPSIS
    gcloud container azure clients describe (CLIENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Describe an Azure client.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To describe an Azure client named CLIENT_ID in location us-west1, run:

        $ gcloud container azure clients describe CLIENT_ID \
            --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Client resource - Azure client to describe. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLIENT
          ID of the client or fully qualified identifier for the client.

          To set the client attribute:
          + provide the argument client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the client.

          To set the location attribute:
          + provide the argument client on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure clients describe
```

### gcloud container azure clients get-public-cert

```text
NAME
    gcloud container azure clients get-public-cert - get the public certificate
        of an Azure client

SYNOPSIS
    gcloud container azure clients get-public-cert
        (CLIENT : --location=LOCATION) [--output-file=OUTPUT_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Get the public certificate of an Azure client.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To get the public certificate of an Azure client named my-client in
    location us-west1, run:

        $ gcloud container azure clients get-public-cert my-client \
            --location=us-west1

    To store the certificate in a file named client.crt, run:

        $ gcloud container azure clients get-public-cert my-client \
            --location=us-west1 --output-file=client.crt

POSITIONAL ARGUMENTS
     Client resource - Azure client to get the public certificate. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLIENT
          ID of the client or fully qualified identifier for the client.

          To set the client attribute:
          + provide the argument client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the client.

          To set the location attribute:
          + provide the argument client on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

FLAGS
     --output-file=OUTPUT_FILE
        Path to the output file to store PEM.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure clients get-public-cert
```

### gcloud container azure clients list

```text
NAME
    gcloud container azure clients list - list Azure clients

SYNOPSIS
    gcloud container azure clients list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) List Azure clients.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To lists all clients in location us-west1, run:

        $ gcloud container azure clients list --location=us-west1

FLAGS
     Location resource - Google Cloud location to list Azure clients. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property container_azure/location with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property container_azure/location.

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

        $ gcloud alpha container azure clients list
```

### gcloud alpha container azure clients create

```text
NAME
    gcloud alpha container azure clients create - create an Azure client

SYNOPSIS
    gcloud alpha container azure clients create (CLIENT : --location=LOCATION)
        --application-id=APP_ID --tenant-id=TENANT_ID [--async]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure clients delete

```text
NAME
    gcloud alpha container azure clients delete - delete an Azure client

SYNOPSIS
    gcloud alpha container azure clients delete (CLIENT : --location=LOCATION)
        [--allow-missing] [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure clients describe

```text
NAME
    gcloud alpha container azure clients describe - describe an Azure client

SYNOPSIS
    gcloud alpha container azure clients describe
        (CLIENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure clients get-public-cert

```text
NAME
    gcloud alpha container azure clients get-public-cert - get the public
        certificate of an Azure client

SYNOPSIS
    gcloud alpha container azure clients get-public-cert
        (CLIENT : --location=LOCATION) [--output-file=OUTPUT_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure clients list

```text
NAME
    gcloud alpha container azure clients list - list Azure clients

SYNOPSIS
    gcloud alpha container azure clients list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container azure clients create` | `CLIENT` | POSITIONAL ARGUMENTS | ID of the client or fully qualified identifier for the client. |
| `gcloud container azure clients create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the client. |
| `gcloud container azure clients create` | `--application-id=APP_ID` | REQUIRED FLAGS | Azure Active Directory (AAD) Application/Client ID (GUID). |
| `gcloud container azure clients create` | `--tenant-id=TENANT_ID` | REQUIRED FLAGS | Azure Active Directory (AAD) tenant ID (GUID) to associate with the client. |
| `gcloud container azure clients create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container azure clients create` | `--validate-only` | OPTIONAL FLAGS | Validate the creation of the client, but don't actually perform it. |
| `gcloud container azure clients delete` | `CLIENT` | POSITIONAL ARGUMENTS | ID of the client or fully qualified identifier for the client. |
| `gcloud container azure clients delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the client. |
| `gcloud container azure clients delete` | `--allow-missing` | FLAGS | Allow idempotent deletion of client. |
| `gcloud container azure clients delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container azure clients describe` | `CLIENT` | POSITIONAL ARGUMENTS | ID of the client or fully qualified identifier for the client. |
| `gcloud container azure clients describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the client. |
| `gcloud container azure clients get-public-cert` | `CLIENT` | POSITIONAL ARGUMENTS | ID of the client or fully qualified identifier for the client. |
| `gcloud container azure clients get-public-cert` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the client. |
| `gcloud container azure clients get-public-cert` | `--output-file=OUTPUT_FILE` | FLAGS | Path to the output file to store PEM. |
| `gcloud container azure clients list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud container azure clients list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container azure clients list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container azure clients list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container azure clients list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container azure clients list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLIENT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud container azure clients create`: "Create an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure clients delete`: "Delete an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure clients describe`: "Describe an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure clients get-public-cert`: "Get the public certificate of an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure clients list`: "List Azure clients. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud alpha container azure clients create`: "Create an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure clients delete`: "Delete an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure clients describe`: "Describe an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure clients get-public-cert`: "Get the public certificate of an Azure client. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure clients list`: "List Azure clients. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/azure/clients (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
