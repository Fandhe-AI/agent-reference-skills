---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pam/grants
---

# gcloud pam grants

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pam grants approve

Adapted (not in the official docs): in this help text, the `approve` example names the target project with the `PROJECT_ID` placeholder, and adds `--entitlement=ENTITLEMENT`, `--location=LOCATION`, which the SYNOPSIS requires when the argument is a short ID (with a full resource name they are not needed: omit them and `--project`; the description says `ID` where the help says `full name`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam grants approve - approve a Privileged Access Manager grant

SYNOPSIS
    gcloud pam grants approve
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Approve a Privileged Access Manager (PAM) grant with a reason.

EXAMPLES
    The following command approves a grant with the ID GRANT_NAME and a
    reason of approval reason:

        $ gcloud pam grants approve GRANT_NAME --reason="approval reason" \
            --project=PROJECT_ID \
            --entitlement=ENTITLEMENT \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Grant resource - Name of the grant to approve. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument grant on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements.grants,
        privilegedaccessmanager.folders.locations.entitlements.grants,
        privilegedaccessmanager.organizations.locations.entitlements.grants].

     This must be specified.

       GRANT
          ID of the grant or fully qualified identifier for the grant.

          To set the grant attribute:
          + provide the argument grant on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --entitlement=ENTITLEMENT
          The entitlement id

          To set the entitlement attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --entitlement on the command line.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements.grants].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements.grants].

FLAGS
     --reason=REASON
        Reason for approving the grant.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam grants approve

        $ gcloud beta pam grants approve
```

### gcloud pam grants create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires when the argument is a short ID (with a full resource name they are not needed: omit them and `--project`; the description says `ID` where the help says `full name`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam grants create - create a new Privileged Access Manager grant

SYNOPSIS
    gcloud pam grants create --requested-duration=REQUESTED_DURATION
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--additional-email-recipients=[ADDITIONAL_EMAIL_RECIPIENTS,...]]
        [--justification=JUSTIFICATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Privileged Access Manager (PAM) grant under an entitlement.

EXAMPLES
    The following command creates a new grant against the entitlement with the
    ID ENTITLEMENT_NAME, a requested duration of 1 hour 30 minutes, a
    justification of some justification and two additional email recipients
    abc@example.com and xyz@example.com:

        $ gcloud pam grants create --entitlement=ENTITLEMENT_NAME \
            --requested-duration=5400s \
            --justification="some justification" \
            --additional-email-recipients=abc@example.com,xyz@example.com \
            --project=PROJECT_ID \
            --location=LOCATION

REQUIRED FLAGS
     --requested-duration=REQUESTED_DURATION
        Duration of the grant being created.

     Entitlement resource - Entitlement the grant is to be created against. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       --entitlement=ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument --entitlement on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

OPTIONAL FLAGS
     --additional-email-recipients=[ADDITIONAL_EMAIL_RECIPIENTS,...]
        Additional email addresses that are notified for all actions performed
        on the grant.

     --justification=JUSTIFICATION
        Justification for the grant.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam grants create

        $ gcloud beta pam grants create
```

### gcloud pam grants deny

Adapted (not in the official docs): in this help text, the `deny` example names the target project with the `PROJECT_ID` placeholder, and adds `--entitlement=ENTITLEMENT`, `--location=LOCATION`, which the SYNOPSIS requires when the argument is a short ID (with a full resource name they are not needed: omit them and `--project`; the description says `ID` where the help says `full name`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam grants deny - deny a Privileged Access Manager grant

SYNOPSIS
    gcloud pam grants deny
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deny a Privileged Access Manager (PAM) grant with a reason.

EXAMPLES
    The following command denies a grant with the ID GRANT_NAME and a
    reason of denial reason:

        $ gcloud pam grants deny GRANT_NAME --reason="denial reason" \
            --project=PROJECT_ID \
            --entitlement=ENTITLEMENT \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Grant resource - Name of the grant to deny. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument grant on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements.grants,
        privilegedaccessmanager.folders.locations.entitlements.grants,
        privilegedaccessmanager.organizations.locations.entitlements.grants].

     This must be specified.

       GRANT
          ID of the grant or fully qualified identifier for the grant.

          To set the grant attribute:
          + provide the argument grant on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --entitlement=ENTITLEMENT
          The entitlement id

          To set the entitlement attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --entitlement on the command line.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements.grants].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements.grants].

FLAGS
     --reason=REASON
        Reason for denying the grant.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam grants deny

        $ gcloud beta pam grants deny
```

### gcloud pam grants describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--entitlement=ENTITLEMENT`, `--location=LOCATION`, which the SYNOPSIS requires with a short ID (omit them and `--project` when you pass a full resource name), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the description says `ID` where the help says `full name`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam grants describe - show details of a Privileged Access Manager
        grant

SYNOPSIS
    gcloud pam grants describe
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a Privileged Access Manager (PAM) grant.

EXAMPLES
    The following command describes a grant with the ID GRANT_NAME:

        $ gcloud pam grants describe GRANT_NAME \
            --project=PROJECT_ID \
            --entitlement=ENTITLEMENT \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Grant resource - Name of the grant to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument grant on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements.grants,
        privilegedaccessmanager.folders.locations.entitlements.grants,
        privilegedaccessmanager.organizations.locations.entitlements.grants].

     This must be specified.

       GRANT
          ID of the grant or fully qualified identifier for the grant.

          To set the grant attribute:
          + provide the argument grant on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --entitlement=ENTITLEMENT
          The entitlement id

          To set the entitlement attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --entitlement on the command line.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements.grants].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements.grants].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam grants describe

        $ gcloud beta pam grants describe
```

### gcloud pam grants list

Adapted (not in the official docs): in this help text, the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with a short ID (omit them when you pass a full resource name) (the project is left as the help gives it) (Notes); the description says `ID` where the help says `full name`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam grants list - list all Privileged Access Manager grants
        associated with an entitlement

SYNOPSIS
    gcloud pam grants list
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Privileged Access Manager (PAM) grants associated with an
    entitlement.

EXAMPLES
    The following command lists all grants associated with an entitlement with
    the ID ENTITLEMENT_NAME:

        $ gcloud pam grants list --entitlement=ENTITLEMENT_NAME \
            --location=LOCATION

REQUIRED FLAGS
     Entitlement resource - Entitlement the grants are associated with. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       --entitlement=ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument --entitlement on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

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
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam grants list

        $ gcloud beta pam grants list
```

### gcloud pam grants revoke

Adapted (not in the official docs): in this help text, the `revoke` example names the target project with the `PROJECT_ID` placeholder, and adds `--entitlement=ENTITLEMENT`, `--location=LOCATION`, which the SYNOPSIS requires when the argument is a short ID (with a full resource name they are not needed: omit them and `--project`; the description says `ID` where the help says `full name`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam grants revoke - revoke a Privileged Access Manager grant

SYNOPSIS
    gcloud pam grants revoke
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--async] [--reason=REASON] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Revoke a Privileged Access Manager (PAM) grant with a reason.

EXAMPLES
    The following command revokes a grant with the ID GRANT_NAME and a
    reason of revoke reason:

        $ gcloud pam grants revoke GRANT_NAME --reason="revoke reason" \
            --project=PROJECT_ID \
            --entitlement=ENTITLEMENT \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Grant resource - Name of the grant to revoke. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument grant on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements.grants,
        privilegedaccessmanager.folders.locations.entitlements.grants,
        privilegedaccessmanager.organizations.locations.entitlements.grants].

     This must be specified.

       GRANT
          ID of the grant or fully qualified identifier for the grant.

          To set the grant attribute:
          + provide the argument grant on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --entitlement=ENTITLEMENT
          The entitlement id

          To set the entitlement attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --entitlement on the command line.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements.grants].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument grant on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements.grants].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --reason=REASON
        Reason for revoking the grant.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam grants revoke

        $ gcloud beta pam grants revoke
```

### gcloud pam grants search

Adapted (not in the official docs): in this help text, the `search` example adds `--location=LOCATION`, which the SYNOPSIS requires with a short ID (omit them when you pass a full resource name) (the project is left as the help gives it) (Notes); the description says `ID` where the help says `full name`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam grants search - search for and list all Privileged Access
        Manager grants you have created, have approved, or can approve

SYNOPSIS
    gcloud pam grants search --caller-relationship=CALLER_RELATIONSHIP
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search for and list all Privileged Access Manager (PAM) grants you have
    created, have approved, or can approve.

EXAMPLES
    The following command searches for and lists all grants you have created
    which are associated with an entitlement with the ID
    ENTITLEMENT_NAME:

        $ gcloud pam grants search --entitlement=ENTITLEMENT_NAME \
            --caller-relationship=had-created \
            --location=LOCATION

    The following command searches for and lists all grants you have approved
    or denied which are associated with an entitlement with the ID
    ENTITLEMENT_NAME:

        $ gcloud pam grants search --entitlement=ENTITLEMENT_NAME \
            --caller-relationship=had-approved \
            --location=LOCATION

    The following command searches for and lists all grants you can approve
    which are associated with an entitlement with the ID
    ENTITLEMENT_NAME:

        $ gcloud pam grants search --entitlement=ENTITLEMENT_NAME \
            --caller-relationship=can-approve \
            --location=LOCATION

REQUIRED FLAGS
     --caller-relationship=CALLER_RELATIONSHIP
        Whether to return grants you have created, have approved, or can
        approve. CALLER_RELATIONSHIP must be one of: can-approve, had-approved,
        had-created.

     Entitlement resource - Entitlement the grants are associated with. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       --entitlement=ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument --entitlement on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument --entitlement on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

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
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam grants search

        $ gcloud beta pam grants search
```

### gcloud beta pam grants approve

```text
NAME
    gcloud beta pam grants approve - approve a Privileged Access Manager grant

SYNOPSIS
    gcloud beta pam grants approve
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam grants create

```text
NAME
    gcloud beta pam grants create - create a new Privileged Access Manager
        grant

SYNOPSIS
    gcloud beta pam grants create --requested-duration=REQUESTED_DURATION
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--additional-email-recipients=[ADDITIONAL_EMAIL_RECIPIENTS,...]]
        [--justification=JUSTIFICATION]
        [--scheduled-activation-time=SCHEDULED_ACTIVATION_TIME]
        [--requested-access-from-file=[REQUESTED_ACCESS_FROM_FILE,...]
          | --requested-resources=[REQUESTED_RESOURCES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam grants deny

```text
NAME
    gcloud beta pam grants deny - deny a Privileged Access Manager grant

SYNOPSIS
    gcloud beta pam grants deny
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam grants describe

```text
NAME
    gcloud beta pam grants describe - show details of a Privileged Access
        Manager grant

SYNOPSIS
    gcloud beta pam grants describe
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam grants list

```text
NAME
    gcloud beta pam grants list - list all Privileged Access Manager grants
        associated with an entitlement

SYNOPSIS
    gcloud beta pam grants list
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam grants revoke

```text
NAME
    gcloud beta pam grants revoke - revoke a Privileged Access Manager grant

SYNOPSIS
    gcloud beta pam grants revoke
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--async] [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam grants search

```text
NAME
    gcloud beta pam grants search - search for and list all Privileged Access
        Manager grants you have created, have approved, or can approve

SYNOPSIS
    gcloud beta pam grants search --caller-relationship=CALLER_RELATIONSHIP
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam grants withdraw

Adapted (not in the official docs): in this help text, the `withdraw` example names the target project with the `PROJECT_ID` placeholder, and adds `--entitlement=ENTITLEMENT`, `--location=LOCATION`, which the SYNOPSIS requires when the argument is a short ID (with a full resource name they are not needed: omit them and `--project`; the description says `ID` where the help says `full name`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta pam grants withdraw - withdraw a Privileged Access Manager
        grant

SYNOPSIS
    gcloud beta pam grants withdraw
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command withdraws a grant with the ID GRANT_NAME:

        $ gcloud beta pam grants withdraw GRANT_NAME \
            --project=PROJECT_ID \
            --entitlement=ENTITLEMENT \
            --location=LOCATION
```

### gcloud alpha pam grants approve

```text
NAME
    gcloud alpha pam grants approve - approve a Privileged Access Manager grant

SYNOPSIS
    gcloud alpha pam grants approve
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam grants create

```text
NAME
    gcloud alpha pam grants create - create a new Privileged Access Manager
        grant

SYNOPSIS
    gcloud alpha pam grants create --requested-duration=REQUESTED_DURATION
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--additional-email-recipients=[ADDITIONAL_EMAIL_RECIPIENTS,...]]
        [--justification=JUSTIFICATION]
        [--scheduled-activation-time=SCHEDULED_ACTIVATION_TIME]
        [--requested-access-from-file=[REQUESTED_ACCESS_FROM_FILE,...]
          | --requested-resources=[REQUESTED_RESOURCES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam grants deny

```text
NAME
    gcloud alpha pam grants deny - deny a Privileged Access Manager grant

SYNOPSIS
    gcloud alpha pam grants deny
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam grants describe

```text
NAME
    gcloud alpha pam grants describe - show details of a Privileged Access
        Manager grant

SYNOPSIS
    gcloud alpha pam grants describe
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam grants list

```text
NAME
    gcloud alpha pam grants list - list all Privileged Access Manager grants
        associated with an entitlement

SYNOPSIS
    gcloud alpha pam grants list
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam grants revoke

```text
NAME
    gcloud alpha pam grants revoke - revoke a Privileged Access Manager grant

SYNOPSIS
    gcloud alpha pam grants revoke
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--async] [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam grants search

```text
NAME
    gcloud alpha pam grants search - search for and list all Privileged Access
        Manager grants you have created, have approved, or can approve

SYNOPSIS
    gcloud alpha pam grants search --caller-relationship=CALLER_RELATIONSHIP
        (--entitlement=ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam grants withdraw

```text
NAME
    gcloud alpha pam grants withdraw - withdraw a Privileged Access Manager
        grant

SYNOPSIS
    gcloud alpha pam grants withdraw
        (GRANT : --entitlement=ENTITLEMENT
          --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pam grants approve` | `GRANT` | POSITIONAL ARGUMENTS | ID of the grant or fully qualified identifier for the grant. |
| `gcloud pam grants approve` | `--entitlement=ENTITLEMENT` | POSITIONAL ARGUMENTS | The entitlement id |
| `gcloud pam grants approve` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam grants approve` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam grants approve` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam grants approve` | `--reason=REASON` | FLAGS | Reason for approving the grant. |
| `gcloud pam grants create` | `--requested-duration=REQUESTED_DURATION` | REQUIRED FLAGS | Duration of the grant being created. |
| `gcloud pam grants create` | `--entitlement=ENTITLEMENT` | REQUIRED FLAGS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam grants create` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud pam grants create` | `--location=LOCATION` | REQUIRED FLAGS | The resource location |
| `gcloud pam grants create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud pam grants create` | `--additional-email-recipients=[ADDITIONAL_EMAIL_RECIPIENTS,...]` | OPTIONAL FLAGS | Additional email addresses that are notified for all actions performed on the grant. |
| `gcloud pam grants create` | `--justification=JUSTIFICATION` | OPTIONAL FLAGS | Justification for the grant. |
| `gcloud pam grants deny` | `GRANT` | POSITIONAL ARGUMENTS | ID of the grant or fully qualified identifier for the grant. |
| `gcloud pam grants deny` | `--entitlement=ENTITLEMENT` | POSITIONAL ARGUMENTS | The entitlement id |
| `gcloud pam grants deny` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam grants deny` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam grants deny` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam grants deny` | `--reason=REASON` | FLAGS | Reason for denying the grant. |
| `gcloud pam grants describe` | `GRANT` | POSITIONAL ARGUMENTS | ID of the grant or fully qualified identifier for the grant. |
| `gcloud pam grants describe` | `--entitlement=ENTITLEMENT` | POSITIONAL ARGUMENTS | The entitlement id |
| `gcloud pam grants describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam grants describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam grants describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam grants list` | `--entitlement=ENTITLEMENT` | REQUIRED FLAGS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam grants list` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud pam grants list` | `--location=LOCATION` | REQUIRED FLAGS | The resource location |
| `gcloud pam grants list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud pam grants list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pam grants list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pam grants list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pam grants list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pam grants revoke` | `GRANT` | POSITIONAL ARGUMENTS | ID of the grant or fully qualified identifier for the grant. |
| `gcloud pam grants revoke` | `--entitlement=ENTITLEMENT` | POSITIONAL ARGUMENTS | The entitlement id |
| `gcloud pam grants revoke` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam grants revoke` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam grants revoke` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam grants revoke` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud pam grants revoke` | `--reason=REASON` | FLAGS | Reason for revoking the grant. |
| `gcloud pam grants search` | `--caller-relationship=CALLER_RELATIONSHIP` | REQUIRED FLAGS | Whether to return grants you have created, have approved, or can approve. |
| `gcloud pam grants search` | `--entitlement=ENTITLEMENT` | REQUIRED FLAGS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam grants search` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud pam grants search` | `--location=LOCATION` | REQUIRED FLAGS | The resource location |
| `gcloud pam grants search` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud pam grants search` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pam grants search` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pam grants search` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pam grants search` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta pam grants withdraw` | `GRANT` | POSITIONAL ARGUMENTS | ID of the grant or fully qualified identifier for the grant. |
| `gcloud beta pam grants withdraw` | `--entitlement=ENTITLEMENT` | POSITIONAL ARGUMENTS | The entitlement id |
| `gcloud beta pam grants withdraw` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud beta pam grants withdraw` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud beta pam grants withdraw` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `approve` / `create` / `deny` / `revoke` / `withdraw` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--entitlement` / `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--entitlement=ENTITLEMENT`, `--location=LOCATION`; these flags apply to a short ID only, so drop them and `--project` when the argument is a full resource name.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--entitlement` / `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--entitlement=ENTITLEMENT`, `--location=LOCATION`; these flags apply to a short ID only, so drop them and `--project` when the argument is a full resource name.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pam/grants (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
