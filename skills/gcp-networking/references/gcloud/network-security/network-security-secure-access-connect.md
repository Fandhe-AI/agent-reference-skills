---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/secure-access-connect
---

# gcloud network-security secure-access-connect

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security secure-access-connect attachments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SAC_ATTACHMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security secure-access-connect attachments create - create a
        SAC attachment

SYNOPSIS
    gcloud network-security secure-access-connect attachments create
        (SAC_ATTACHMENT : --location=LOCATION) --gateway=GATEWAY --realm=REALM
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new attachment linked to an existing SAC realm and NCC gateway.

EXAMPLES
    The following command creates a new attachment named SAC_ATTACHMENT_ID in the
    location us-central1.

        $ gcloud network-security secure-access-connect attachments create \
            SAC_ATTACHMENT_ID --location=us-central1 --realm=my-realm \
            --gateway=my-gateway \
            --project=PROJECT_ID

    The attachment adds security inspection from my-realm to traffic within
    my-gateway.

POSITIONAL ARGUMENTS
     SAC attachment resource - Attachment to be created. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument sac_attachment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SAC_ATTACHMENT
          ID of the SAC attachment or fully qualified identifier for the SAC
          attachment.

          To set the sac_attachment attribute:
          + provide the argument sac_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument sac_attachment on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --gateway=GATEWAY
        NCC gateway whose traffic will be inspected by this attachment.

     --realm=REALM
        SAC realm to which this attachment belongs.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect attachments \
            create
```

### gcloud network-security secure-access-connect attachments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SAC_ATTACHMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security secure-access-connect attachments delete - delete a
        SAC attachment

SYNOPSIS
    gcloud network-security secure-access-connect attachments delete
        (SAC_ATTACHMENT : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified SAC attachment.

EXAMPLES
    To delete an attachment named SAC_ATTACHMENT_ID in the location us-central1,
    run:

        $ gcloud network-security secure-access-connect attachments delete \
            SAC_ATTACHMENT_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SAC attachment resource - Attachment to be deleted. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument sac_attachment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SAC_ATTACHMENT
          ID of the SAC attachment or fully qualified identifier for the SAC
          attachment.

          To set the sac_attachment attribute:
          + provide the argument sac_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument sac_attachment on the command line with a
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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect attachments \
            delete
```

### gcloud network-security secure-access-connect attachments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SAC_ATTACHMENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security secure-access-connect attachments describe -
        describe a SAC attachment

SYNOPSIS
    gcloud network-security secure-access-connect attachments describe
        (SAC_ATTACHMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details for the specified SAC attachment.

EXAMPLES
    To describe an attachment named SAC_ATTACHMENT_ID in the location us-central1,
    run:

        $ gcloud network-security secure-access-connect attachments \
            describe SAC_ATTACHMENT_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SAC attachment resource - Attachment to be described. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument sac_attachment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SAC_ATTACHMENT
          ID of the SAC attachment or fully qualified identifier for the SAC
          attachment.

          To set the sac_attachment attribute:
          + provide the argument sac_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument sac_attachment on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect attachments \
            describe
```

### gcloud network-security secure-access-connect attachments list

```text
NAME
    gcloud network-security secure-access-connect attachments list - list SAC
        attachments

SYNOPSIS
    gcloud network-security secure-access-connect attachments list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all SAC attachments within a given location.

EXAMPLES
    To list all attachments in the location us-central1, run:

        $ gcloud network-security secure-access-connect attachments list \
            --location=us-central1

REQUIRED FLAGS
     Location resource - Region of the attachments to display. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect attachments list
```

### gcloud network-security secure-access-connect realms create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SAC_REALM_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security secure-access-connect realms create - create a SAC
        realm

SYNOPSIS
    gcloud network-security secure-access-connect realms create
        (SAC_REALM : --location=LOCATION) --security-service=SECURITY_SERVICE
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new realm supported by the specified security service.

EXAMPLES
    To create a realm named SAC_REALM_ID using Prisma Access, run:

        $ gcloud network-security secure-access-connect realms create \
            SAC_REALM_ID --security-service=prisma-access \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SAC realm resource - Realm to be created. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument sac_realm on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SAC_REALM
          ID of the SAC realm or fully qualified identifier for the SAC realm.

          To set the sac_realm attribute:
          + provide the argument sac_realm on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument sac_realm on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + location is global by default.

REQUIRED FLAGS
     --security-service=SECURITY_SERVICE
        Security service supporting this realm. SECURITY_SERVICE must be (only
        one value is supported): prisma-access.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect realms create
```

### gcloud network-security secure-access-connect realms delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SAC_REALM_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security secure-access-connect realms delete - delete a SAC
        realm

SYNOPSIS
    gcloud network-security secure-access-connect realms delete
        (SAC_REALM : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified SAC realm.

EXAMPLES
    To delete a realm named SAC_REALM_ID, run:

        $ gcloud network-security secure-access-connect realms delete \
            SAC_REALM_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SAC realm resource - Realm to be deleted. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument sac_realm on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SAC_REALM
          ID of the SAC realm or fully qualified identifier for the SAC realm.

          To set the sac_realm attribute:
          + provide the argument sac_realm on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument sac_realm on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + location is global by default.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect realms delete
```

### gcloud network-security secure-access-connect realms describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SAC_REALM_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security secure-access-connect realms describe - describe a
        SAC realm

SYNOPSIS
    gcloud network-security secure-access-connect realms describe
        (SAC_REALM : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details for the specified SAC realm.

EXAMPLES
    To describe a realm named SAC_REALM_ID, run:

        $ gcloud network-security secure-access-connect realms describe \
            SAC_REALM_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SAC realm resource - Realm to be described. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument sac_realm on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SAC_REALM
          ID of the SAC realm or fully qualified identifier for the SAC realm.

          To set the sac_realm attribute:
          + provide the argument sac_realm on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument sac_realm on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + location is global by default.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect realms describe
```

### gcloud network-security secure-access-connect realms list

```text
NAME
    gcloud network-security secure-access-connect realms list - list SAC realms

SYNOPSIS
    gcloud network-security secure-access-connect realms list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all SAC realms within a given project.

EXAMPLES
    To list all realms in the current project, run:

        $ gcloud network-security secure-access-connect realms list

FLAGS
     Location resource - Project of the realms to display. The location is
     global by default and should not be set. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * location is global by default with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * location is global by default.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    This variant is also available:

        $ gcloud beta network-security secure-access-connect realms list
```

### gcloud beta network-security secure-access-connect attachments create

```text
NAME
    gcloud beta network-security secure-access-connect attachments create -
        create a SAC attachment

SYNOPSIS
    gcloud beta network-security secure-access-connect attachments create
        (SAC_ATTACHMENT : --location=LOCATION) --gateway=GATEWAY --realm=REALM
        [--async] [--country=COUNTRY]
        [--symantec-location-name=SYMANTEC_LOCATION_NAME]
        [--symantec-site=SYMANTEC_SITE] [--time-zone=TIME_ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security secure-access-connect attachments delete

```text
NAME
    gcloud beta network-security secure-access-connect attachments delete -
        delete a SAC attachment

SYNOPSIS
    gcloud beta network-security secure-access-connect attachments delete
        (SAC_ATTACHMENT : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security secure-access-connect attachments describe

```text
NAME
    gcloud beta network-security secure-access-connect attachments describe -
        describe a SAC attachment

SYNOPSIS
    gcloud beta network-security secure-access-connect attachments describe
        (SAC_ATTACHMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security secure-access-connect attachments list

```text
NAME
    gcloud beta network-security secure-access-connect attachments list - list
        SAC attachments

SYNOPSIS
    gcloud beta network-security secure-access-connect attachments list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security secure-access-connect realms create

```text
NAME
    gcloud beta network-security secure-access-connect realms create - create a
        SAC realm

SYNOPSIS
    gcloud beta network-security secure-access-connect realms create
        (SAC_REALM : --location=LOCATION) --security-service=SECURITY_SERVICE
        [--async] [--symantec-secret=SYMANTEC_SECRET] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security secure-access-connect realms delete

```text
NAME
    gcloud beta network-security secure-access-connect realms delete - delete a
        SAC realm

SYNOPSIS
    gcloud beta network-security secure-access-connect realms delete
        (SAC_REALM : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security secure-access-connect realms describe

```text
NAME
    gcloud beta network-security secure-access-connect realms describe -
        describe a SAC realm

SYNOPSIS
    gcloud beta network-security secure-access-connect realms describe
        (SAC_REALM : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security secure-access-connect realms list

```text
NAME
    gcloud beta network-security secure-access-connect realms list - list SAC
        realms

SYNOPSIS
    gcloud beta network-security secure-access-connect realms list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security secure-access-connect attachments create` | `SAC_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the SAC attachment or fully qualified identifier for the SAC attachment. |
| `gcloud network-security secure-access-connect attachments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security secure-access-connect attachments create` | `--gateway=GATEWAY` | REQUIRED FLAGS | NCC gateway whose traffic will be inspected by this attachment. |
| `gcloud network-security secure-access-connect attachments create` | `--realm=REALM` | REQUIRED FLAGS | SAC realm to which this attachment belongs. |
| `gcloud network-security secure-access-connect attachments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security secure-access-connect attachments delete` | `SAC_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the SAC attachment or fully qualified identifier for the SAC attachment. |
| `gcloud network-security secure-access-connect attachments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security secure-access-connect attachments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security secure-access-connect attachments describe` | `SAC_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the SAC attachment or fully qualified identifier for the SAC attachment. |
| `gcloud network-security secure-access-connect attachments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security secure-access-connect attachments list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security secure-access-connect attachments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security secure-access-connect attachments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security secure-access-connect attachments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security secure-access-connect attachments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security secure-access-connect realms create` | `SAC_REALM` | POSITIONAL ARGUMENTS | ID of the SAC realm or fully qualified identifier for the SAC realm. |
| `gcloud network-security secure-access-connect realms create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security secure-access-connect realms create` | `--security-service=SECURITY_SERVICE` | REQUIRED FLAGS | Security service supporting this realm. |
| `gcloud network-security secure-access-connect realms create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security secure-access-connect realms delete` | `SAC_REALM` | POSITIONAL ARGUMENTS | ID of the SAC realm or fully qualified identifier for the SAC realm. |
| `gcloud network-security secure-access-connect realms delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security secure-access-connect realms delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security secure-access-connect realms describe` | `SAC_REALM` | POSITIONAL ARGUMENTS | ID of the SAC realm or fully qualified identifier for the SAC realm. |
| `gcloud network-security secure-access-connect realms describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security secure-access-connect realms list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security secure-access-connect realms list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security secure-access-connect realms list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security secure-access-connect realms list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security secure-access-connect realms list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SAC_ATTACHMENT_ID`, `SAC_REALM_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/secure-access-connect (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
