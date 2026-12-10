---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pam/entitlements
---

# gcloud pam entitlements

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pam entitlements create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam entitlements create - create a new Privileged Access Manager
        entitlement

SYNOPSIS
    gcloud pam entitlements create
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --entitlement-file=PATH_TO_FILE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Privileged Access Manager (PAM) entitlement in a
    project/folder/organization location.

EXAMPLES
    The following command creates a new entitlement with a name of
    sample-entitlement, in a project named PROJECT_ID, in location global,
    and the entitlement configuration stored in a file named
    sample-entitlement.yaml:

        $ gcloud pam entitlements create sample-entitlement \
            --project=PROJECT_ID --location=global \
            --entitlement-file=sample-entitlement.yaml

    The following command creates a new entitlement with a name of
    sample-entitlement, in a folder with ID FOLDER_ID, in location global, and
    the entitlement configuration stored in a file named
    sample-entitlement.yaml:

        $ gcloud pam entitlements create sample-entitlement \
            --folder=FOLDER_ID --location=global \
            --entitlement-file=sample-entitlement.yaml \
            --project=PROJECT_ID

    The following command creates a new entitlement with a name of
    sample-entitlement, in an organization with ID ORGANIZATION_ID, in location
    global, and the entitlement configuration stored in a file named
    sample-entitlement.yaml:

        $ gcloud pam entitlements create sample-entitlement \
            --organization=ORGANIZATION_ID --location=global \
            --entitlement-file=sample-entitlement.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entitlement resource - Name of the entitlement to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument entitlement on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

REQUIRED FLAGS
     --entitlement-file=PATH_TO_FILE
        YAML file containing the configuration of the entitlement. Use a full
        or relative path to a local file containing the value of
        entitlement_file.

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
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam entitlements create

        $ gcloud beta pam entitlements create
```

### gcloud pam entitlements delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam entitlements delete - delete a Privileged Access Manager
        entitlement

SYNOPSIS
    gcloud pam entitlements delete
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Privileged Access Manager (PAM) entitlement along with all grants
    associated with it.

    This command can fail for the following reasons:
      o There are non-terminal grants under the entitlement.

EXAMPLES
    The following command deletes an entitlement with a name of
    sample-entitlement, in a project named PROJECT_ID, and in location
    global:

        $ gcloud pam entitlements delete sample-entitlement \
            --project=PROJECT_ID --location=global

    The following command deletes an entitlement with a name of
    sample-entitlement, in a folder with ID FOLDER_ID, and in location global:

        $ gcloud pam entitlements delete sample-entitlement \
            --folder=FOLDER_ID --location=global \
            --project=PROJECT_ID

    The following command deletes an entitlement with a name of
    sample-entitlement, in an organization with ID ORGANIZATION_ID, and in
    location global:

        $ gcloud pam entitlements delete sample-entitlement \
            --organization=ORGANIZATION_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entitlement resource - Name of the entitlement to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument entitlement on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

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
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam entitlements delete

        $ gcloud beta pam entitlements delete
```

### gcloud pam entitlements describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam entitlements describe - show details of a Privileged Access
        Manager entitlement

SYNOPSIS
    gcloud pam entitlements describe
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a Privileged Access Manager (PAM) entitlement.

EXAMPLES
    The following command describes an entitlement with a name of
    sample-entitlement, in a project named PROJECT_ID, and in location
    global:

        $ gcloud pam entitlements describe sample-entitlement \
            --project=PROJECT_ID --location=global

    The following command describes an entitlement with a name of
    sample-entitlement, in a folder with ID FOLDER_ID, and in location global:

        $ gcloud pam entitlements describe sample-entitlement \
            --folder=FOLDER_ID --location=global \
            --project=PROJECT_ID

    The following command describes an entitlement with a name of
    sample-entitlement, in an organization with ID ORGANIZATION_ID, and in
    location global:

        $ gcloud pam entitlements describe sample-entitlement \
            --organization=ORGANIZATION_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entitlement resource - Name of the entitlement to describe. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument entitlement on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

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

        $ gcloud alpha pam entitlements describe

        $ gcloud beta pam entitlements describe
```

### gcloud pam entitlements export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam entitlements export - export a Privileged Access Manager
        entitlement into a local YAML file

SYNOPSIS
    gcloud pam entitlements export
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a Privileged Access Manager (PAM) entitlement into a local YAML
    file.

EXAMPLES
    The following command exports an entitlement with a name of
    sample-entitlement, in a project named PROJECT_ID, and in location
    global to a local YAML file named sample-entitlement.yaml:

        $ gcloud pam entitlements export sample-entitlement \
            --project=PROJECT_ID --location=global \
            --destination=sample-entitlement.yaml

    The following command exports an entitlement with a name of
    sample-entitlement, in a folder with ID FOLDER_ID, and in location global
    to a local YAML file named sample-entitlement.yaml:

        $ gcloud pam entitlements export sample-entitlement \
            --folder=FOLDER_ID --location=global \
            --destination=sample-entitlement.yaml \
            --project=PROJECT_ID

    The following command exports an entitlement with a name of
    sample-entitlement, in an organization with ID ORGANIZATION_ID, and in
    location global to a local YAML file named sample-entitlement.yaml:

        $ gcloud pam entitlements export sample-entitlement \
            --organization=ORGANIZATION_ID --location=global \
            --destination=sample-entitlement.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entitlement resource - Name of the entitlement to export. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument entitlement on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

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
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam entitlements export

        $ gcloud beta pam entitlements export
```

### gcloud pam entitlements list

```text
NAME
    gcloud pam entitlements list - list all Privileged Access Manager
        entitlements under a parent

SYNOPSIS
    gcloud pam entitlements list
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Privileged Access Manager (PAM) entitlements in a
    project/folder/organization location.

EXAMPLES
    The following command lists all entitlements in a project named
    sample-project and in location global:

        $ gcloud pam entitlements list --project=sample-project \
            --location=global

    The following command lists all entitlements in a folder with ID FOLDER_ID
    and in location global:

        $ gcloud pam entitlements list --folder=FOLDER_ID --location=global

    The following command lists all entitlements in an organization with ID
    ORGANIZATION_ID and in location global:

        $ gcloud pam entitlements list --organization=ORGANIZATION_ID \
            --location=global

REQUIRED FLAGS
     Location resource - Location of the entitlements. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [privilegedaccessmanager.projects.locations,
        privilegedaccessmanager.folders.locations,
        privilegedaccessmanager.organizations.locations].

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations].

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations].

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

        $ gcloud alpha pam entitlements list

        $ gcloud beta pam entitlements list
```

### gcloud pam entitlements search

```text
NAME
    gcloud pam entitlements search - search and list all Privileged Access
        Manager entitlements in a parent for which you are a requester/approver

SYNOPSIS
    gcloud pam entitlements search --caller-access-type=CALLER_ACCESS_TYPE
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search and list all Privileged Access Manager (PAM) entitlements in a
    project/folder/organization location for which you are a
    requester/approver.

EXAMPLES
    The following command searches for and lists all entitlements for which you
    are a requester, in a project named sample-project, and in location global:

        $ gcloud pam entitlements search --project=sample-project \
            --location=global --caller-access-type=grant-requester

    The following command searches for and lists all entitlements for which you
    are an approver, in a project named sample-project, and in location global:

        $ gcloud pam entitlements search --project=sample-project \
            --location=global --caller-access-type=grant-approver

    The following command searches for and lists all entitlements for which you
    are a requester, in a folder with ID FOLDER_ID, and in location global:

        $ gcloud pam entitlements search --folder=FOLDER_ID \
            --location=global --caller-access-type=grant-requester

    The following command searches for and lists all entitlements for which you
    are an approver, in a folder with ID FOLDER_ID, and in location global:

        $ gcloud pam entitlements search --folder=FOLDER_ID \
            --location=global --caller-access-type=grant-approver

    The following command searches for and lists all entitlements for which you
    are a requester, in an organization with ID ORGANIZATION_ID, and in
    location global:

        $ gcloud pam entitlements search --organization=ORGANIZATION_ID \
            --location=global --caller-access-type=grant-requester

    The following command searches for and lists all entitlements for which you
    are an approver, in an organization with ID ORGANIZATION_ID, and in
    location global:

        $ gcloud pam entitlements search --organization=ORGANIZATION_ID \
            --location=global --caller-access-type=grant-approver

REQUIRED FLAGS
     --caller-access-type=CALLER_ACCESS_TYPE
        Search for entitlements based on whether you are a requester or
        approver. CALLER_ACCESS_TYPE must be one of: grant-approver,
        grant-requester.

     Location resource - Location of the entitlements. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [privilegedaccessmanager.projects.locations,
        privilegedaccessmanager.folders.locations,
        privilegedaccessmanager.organizations.locations].

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations].

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations].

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

        $ gcloud alpha pam entitlements search

        $ gcloud beta pam entitlements search
```

### gcloud pam entitlements update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pam entitlements update - update an existing Privileged Access
        Manager entitlement

SYNOPSIS
    gcloud pam entitlements update
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --entitlement-file=PATH_TO_FILE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Privileged Access Manager (PAM) entitlement.

EXAMPLES
    The following command updates an entitlement with a name of
    sample-entitlement, in a project named PROJECT_ID, in location global,
    and the new entitlement configuration stored in a file named
    sample-entitlement.yaml:

        $ gcloud pam entitlements update sample-entitlement \
            --project=PROJECT_ID --location=global \
            --entitlement-file=sample-entitlement.yaml

    The following command updates an entitlement with a name of
    sample-entitlement, in a folder with ID FOLDER_ID, in location global, and
    the new entitlement configuration stored in a file named
    sample-entitlement.yaml:

        $ gcloud pam entitlements update sample-entitlement \
            --folder=FOLDER_ID --location=global \
            --entitlement-file=sample-entitlement.yaml \
            --project=PROJECT_ID

    The following command updates an entitlement with a name of
    sample-entitlement, in an organization with ID ORGANIZATION_ID, in location
    global, and the new entitlement configuration stored in a file named
    sample-entitlement.yaml:

        $ gcloud pam entitlements update sample-entitlement \
            --organization=ORGANIZATION_ID --location=global \
            --entitlement-file=sample-entitlement.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entitlement resource - Name of the entitlement to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument entitlement on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [privilegedaccessmanager.projects.locations.entitlements,
        privilegedaccessmanager.folders.locations.entitlements,
        privilegedaccessmanager.organizations.locations.entitlements].

     This must be specified.

       ENTITLEMENT
          ID of the entitlement or fully qualified identifier for the
          entitlement.

          To set the entitlement attribute:
          + provide the argument entitlement on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations.entitlements].

       --location=LOCATION
          The resource location

          To set the location attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument entitlement on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations.entitlements].

REQUIRED FLAGS
     --entitlement-file=PATH_TO_FILE
        YAML file containing the new configuration of the entitlement. Use a
        full or relative path to a local file containing the value of
        entitlement_file.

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
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam entitlements update

        $ gcloud beta pam entitlements update
```

### gcloud beta pam entitlements create

```text
NAME
    gcloud beta pam entitlements create - create a new Privileged Access
        Manager entitlement

SYNOPSIS
    gcloud beta pam entitlements create
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --entitlement-file=PATH_TO_FILE [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam entitlements delete

```text
NAME
    gcloud beta pam entitlements delete - delete a Privileged Access Manager
        entitlement

SYNOPSIS
    gcloud beta pam entitlements delete
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam entitlements describe

```text
NAME
    gcloud beta pam entitlements describe - show details of a Privileged Access
        Manager entitlement

SYNOPSIS
    gcloud beta pam entitlements describe
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam entitlements export

```text
NAME
    gcloud beta pam entitlements export - export a Privileged Access Manager
        entitlement into a local YAML file

SYNOPSIS
    gcloud beta pam entitlements export
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam entitlements list

```text
NAME
    gcloud beta pam entitlements list - list all Privileged Access Manager
        entitlements under a parent

SYNOPSIS
    gcloud beta pam entitlements list
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam entitlements search

```text
NAME
    gcloud beta pam entitlements search - search and list all Privileged Access
        Manager entitlements in a parent for which you are a requester/approver

SYNOPSIS
    gcloud beta pam entitlements search --caller-access-type=CALLER_ACCESS_TYPE
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pam entitlements update

```text
NAME
    gcloud beta pam entitlements update - update an existing Privileged Access
        Manager entitlement

SYNOPSIS
    gcloud beta pam entitlements update
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --entitlement-file=PATH_TO_FILE [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam entitlements create

```text
NAME
    gcloud alpha pam entitlements create - create a new Privileged Access
        Manager entitlement

SYNOPSIS
    gcloud alpha pam entitlements create
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --entitlement-file=PATH_TO_FILE [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam entitlements delete

```text
NAME
    gcloud alpha pam entitlements delete - delete a Privileged Access Manager
        entitlement

SYNOPSIS
    gcloud alpha pam entitlements delete
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam entitlements describe

```text
NAME
    gcloud alpha pam entitlements describe - show details of a Privileged
        Access Manager entitlement

SYNOPSIS
    gcloud alpha pam entitlements describe
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam entitlements export

```text
NAME
    gcloud alpha pam entitlements export - export a Privileged Access Manager
        entitlement into a local YAML file

SYNOPSIS
    gcloud alpha pam entitlements export
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam entitlements list

```text
NAME
    gcloud alpha pam entitlements list - list all Privileged Access Manager
        entitlements under a parent

SYNOPSIS
    gcloud alpha pam entitlements list
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam entitlements search

```text
NAME
    gcloud alpha pam entitlements search - search and list all Privileged
        Access Manager entitlements in a parent for which you are a
        requester/approver

SYNOPSIS
    gcloud alpha pam entitlements search
        --caller-access-type=CALLER_ACCESS_TYPE
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam entitlements update

```text
NAME
    gcloud alpha pam entitlements update - update an existing Privileged Access
        Manager entitlement

SYNOPSIS
    gcloud alpha pam entitlements update
        (ENTITLEMENT
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --entitlement-file=PATH_TO_FILE [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pam entitlements create` | `ENTITLEMENT` | POSITIONAL ARGUMENTS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam entitlements create` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam entitlements create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam entitlements create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam entitlements create` | `--entitlement-file=PATH_TO_FILE` | REQUIRED FLAGS | YAML file containing the configuration of the entitlement. |
| `gcloud pam entitlements create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud pam entitlements delete` | `ENTITLEMENT` | POSITIONAL ARGUMENTS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam entitlements delete` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam entitlements delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam entitlements delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam entitlements delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud pam entitlements describe` | `ENTITLEMENT` | POSITIONAL ARGUMENTS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam entitlements describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam entitlements describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam entitlements describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam entitlements export` | `ENTITLEMENT` | POSITIONAL ARGUMENTS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam entitlements export` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam entitlements export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam entitlements export` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam entitlements export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud pam entitlements list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud pam entitlements list` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud pam entitlements list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud pam entitlements list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pam entitlements list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pam entitlements list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pam entitlements list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pam entitlements search` | `--caller-access-type=CALLER_ACCESS_TYPE` | REQUIRED FLAGS | Search for entitlements based on whether you are a requester or approver. |
| `gcloud pam entitlements search` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud pam entitlements search` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud pam entitlements search` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud pam entitlements search` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pam entitlements search` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pam entitlements search` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pam entitlements search` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pam entitlements update` | `ENTITLEMENT` | POSITIONAL ARGUMENTS | ID of the entitlement or fully qualified identifier for the entitlement. |
| `gcloud pam entitlements update` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The name of the folder |
| `gcloud pam entitlements update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource location |
| `gcloud pam entitlements update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of the organization |
| `gcloud pam entitlements update` | `--entitlement-file=PATH_TO_FILE` | REQUIRED FLAGS | YAML file containing the new configuration of the entitlement. |
| `gcloud pam entitlements update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pam/entitlements (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
