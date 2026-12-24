---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compliance-manager/frameworks
---

# gcloud compliance-manager frameworks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compliance-manager frameworks create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLOUD_CONTROL_ID`, `ORGANIZATION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compliance-manager frameworks create - create a framework

SYNOPSIS
    gcloud compliance-manager frameworks create
        (FRAMEWORK : --location=LOCATION --organization=ORGANIZATION)
        [--category=[CATEGORY,...]]
        [--cloud-control-details=[majorRevisionId=MAJORREVISIONID],
          [name=NAME],[parameters=PARAMETERS]] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a framework for a given organization and location.

EXAMPLES
    To create a framework my-framework-id in organization ORGANIZATION_ID
    and location global, run:

        $ gcloud compliance-manager frameworks create my-framework-id \
            --organization=ORGANIZATION_ID --location=global \
            --description="My framework description" \
            --display-name="My framework display name" \
            --controls='[{"name":
         "organizations/ORGANIZATION_ID/locations/global/cloudControls/CLOUD_CONTROL_ID", "majorRevisionId": "1", "parameters": []}]'

    To create a framework my-framework-id in project PROJECT_ID and
    location global, run:

        $ gcloud compliance-manager frameworks create my-framework-id \
            --project=PROJECT_ID --location=global \
            --description="My framework description" \
            --display-name="My framework display name" \
            --controls='[{"name":
         "projects/PROJECT_ID/locations/global/cloudControls/CLOUD_CONTROL_ID", "majorRevisionId": "1", "parameters": []}]'

POSITIONAL ARGUMENTS
     Framework resource - Identifier. The name of the framework, in one of the
     following formats:
     organizations/{organization}/locations/{location}/frameworks/{framework}
     or projects/{project}/locations/{location}/frameworks/{framework}.

     The only supported location is global. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument framework on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [cloudsecuritycompliance.organizations.locations.frameworks,
        cloudsecuritycompliance.projects.locations.frameworks].

     This must be specified.

       FRAMEWORK
          ID of the framework or fully qualified identifier for the framework.

          To set the framework attribute:
          + provide the argument framework on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the framework resource.

          To set the location attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the framework resource.

          To set the organization attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudsecuritycompliance.organizations.locations.frameworks].

FLAGS
     --category=[CATEGORY,...]
        The category of the framework. CATEGORY must be one of:

         assured-workloads
            An Assured Workloads framework.
         custom-framework
            A user-created framework.
         data-security
            A data security posture framework.
         google-best-practices
            A Google's best practices framework.
         industry-defined-standard
            An industry-defined framework.

     --cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]
        The cloud control details that are directly added without any grouping
        in the framework.

         majorRevisionId
            The major version of the cloud control.

         name
            The name of the cloud control, in one of the following formats:
            organizations/{organization}/locations/{location}/cloudControls/{cloud_control}
            or
            projects/{project}/locations/{location}/cloudControls/{cloud_control}.

            The only supported location is global.

         parameters
            Parameters are key-value pairs that let you provide your custom
            location requirements, environment requirements, or other settings
            that are relevant to the cloud control.

             name
                The name or key of the parameter.

        Shorthand Example:

            --cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}] --cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}]

        JSON Example:

            --cloud-control-details='[{"majorRevisionId": int, "name": "string", "parameters": [{"name": "string"}]}]'

        File Example:

            --cloud-control-details=path_to_file.(yaml|json)

     --description=DESCRIPTION
        The description of the framework. The maximum length is 2000
        characters.

     --display-name=DISPLAY_NAME
        The friendly name of the framework. The maximum length is 200
        characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsecuritycompliance/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/security-command-center#compliance-management
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compliance-manager frameworks create my-framework-id \
    --organization=ORGANIZATION_ID \
    --location=global \
    --description="My framework description" \
    --display-name="My framework display name" \
    --cloud-control-details='[{"name": "organizations/ORGANIZATION_ID/locations/global/cloudControls/CLOUD_CONTROL_ID", "majorRevisionId": "1", "parameters": []}]'

gcloud compliance-manager frameworks create my-framework-id \
    --project=PROJECT_ID \
    --location=global \
    --description="My framework description" \
    --display-name="My framework display name" \
    --cloud-control-details='[{"name": "projects/PROJECT_ID/locations/global/cloudControls/CLOUD_CONTROL_ID", "majorRevisionId": "1", "parameters": []}]'
```

### gcloud compliance-manager frameworks delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FRAMEWORK_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compliance-manager frameworks delete - delete a framework

SYNOPSIS
    gcloud compliance-manager frameworks delete
        (FRAMEWORK : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a specific framework.

EXAMPLES
    To delete framework FRAMEWORK_ID in organization ORGANIZATION_ID and
    location global, run:

        $ gcloud compliance-manager frameworks delete FRAMEWORK_ID \
            --organization=ORGANIZATION_ID --location=global

    To delete framework FRAMEWORK_ID in project PROJECT_ID and
    location global, run:

        $ gcloud compliance-manager frameworks delete FRAMEWORK_ID \
            --project=PROJECT_ID --location=global

POSITIONAL ARGUMENTS
     Framework resource - The name of the resource, in one of the following
     formats:
     organizations/{organization}/locations/{location}/frameworks/{framework}
     or projects/{project}/locations/{location}/frameworks/{framework}.

     The only supported location is global. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument framework on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [cloudsecuritycompliance.organizations.locations.frameworks,
        cloudsecuritycompliance.projects.locations.frameworks].

     This must be specified.

       FRAMEWORK
          ID of the framework or fully qualified identifier for the framework.

          To set the framework attribute:
          + provide the argument framework on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the framework resource.

          To set the location attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the framework resource.

          To set the organization attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudsecuritycompliance.organizations.locations.frameworks].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsecuritycompliance/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/security-command-center#compliance-management
```

### gcloud compliance-manager frameworks describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID`, for checking a resource before a change (give it the same project, location and ID as the change; Notes).

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FRAMEWORK_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compliance-manager frameworks describe - get a framework

SYNOPSIS
    gcloud compliance-manager frameworks describe
        (FRAMEWORK : --location=LOCATION --organization=ORGANIZATION)
        [--major-revision-id=MAJOR_REVISION_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details for a specific framework.

EXAMPLES
    To get framework FRAMEWORK_ID in organization ORGANIZATION_ID and
    location global, run:

        $ gcloud compliance-manager frameworks describe FRAMEWORK_ID \
            --organization=ORGANIZATION_ID --location=global \
            --project=PROJECT_ID

    To get framework FRAMEWORK_ID in project PROJECT_ID and location
    global, run:

        $ gcloud compliance-manager frameworks describe FRAMEWORK_ID \
            --project=PROJECT_ID --location=global

POSITIONAL ARGUMENTS
     Framework resource - The name of the framework to retrieve, in one of the
     following formats:
     organizations/{organization}/locations/{location}/frameworks/{framework}
     or projects/{project}/locations/{location}/frameworks/{framework}.

     The only supported location is global. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument framework on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [cloudsecuritycompliance.organizations.locations.frameworks,
        cloudsecuritycompliance.projects.locations.frameworks].

     This must be specified.

       FRAMEWORK
          ID of the framework or fully qualified identifier for the framework.

          To set the framework attribute:
          + provide the argument framework on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the framework resource.

          To set the location attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the framework resource.

          To set the organization attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudsecuritycompliance.organizations.locations.frameworks].

FLAGS
     --major-revision-id=MAJOR_REVISION_ID
        The framework major version to retrieve. If not specified, the most
        recently updated revision_id is retrieved.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsecuritycompliance/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/security-command-center#compliance-management
```

### gcloud compliance-manager frameworks list

```text
NAME
    gcloud compliance-manager frameworks list - list frameworks

SYNOPSIS
    gcloud compliance-manager frameworks list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all frameworks for a given organization and location.

EXAMPLES
    To list all frameworks in organization my-organization-id and location
    global, run:

        $ gcloud compliance-manager frameworks list \
            --organization=my-organization-id --location=global

    To list all frameworks in project my-project-number and location global,
    run:

        $ gcloud compliance-manager frameworks list \
            --project=my-project-number --location=global

REQUIRED FLAGS
     Location resource - The parent resource name, in one of the following
     formats:
      * organizations/{organization}/locations/{location}
      * projects/{project}/locations/{location}.

     The only supported location is global. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [cloudsecuritycompliance.organizations.locations,
        cloudsecuritycompliance.projects.locations].

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --organization=ORGANIZATION
          The organization id of the location resource.

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudsecuritycompliance.organizations.locations].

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
    This command uses the cloudsecuritycompliance/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/security-command-center#compliance-management
```

### gcloud compliance-manager frameworks update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FRAMEWORK_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compliance-manager frameworks update - update a framework

SYNOPSIS
    gcloud compliance-manager frameworks update
        (FRAMEWORK : --location=LOCATION --organization=ORGANIZATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--category=[CATEGORY,...]
          | --add-category=[ADD_CATEGORY,...] --clear-category
          | --remove-category=[REMOVE_CATEGORY,...]]
        [--cloud-control-details=[majorRevisionId=MAJORREVISIONID],
          [name=NAME],[parameters=PARAMETERS]
          | --add-cloud-control-details=[majorRevisionId=MAJORREVISIONID],
          [name=NAME],[parameters=PARAMETERS] --clear-cloud-control-details
          | --remove-cloud-control-details=[majorRevisionId=MAJORREVISIONID],
          [name=NAME],[parameters=PARAMETERS]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a specific framework.

EXAMPLES
    To update framework FRAMEWORK_ID in organization ORGANIZATION_ID and
    location global, run:

        $ gcloud compliance-manager frameworks update FRAMEWORK_ID \
            --organization=ORGANIZATION_ID --location=global \
            --description="New framework description"

    To update framework FRAMEWORK_ID in project PROJECT_ID and
    location global, run:

        $ gcloud compliance-manager frameworks update FRAMEWORK_ID \
            --project=PROJECT_ID --location=global \
            --description="New framework description"

POSITIONAL ARGUMENTS
     Framework resource - Identifier. The name of the framework, in one of the
     following formats:
     organizations/{organization}/locations/{location}/frameworks/{framework}
     or projects/{project}/locations/{location}/frameworks/{framework}.

     The only supported location is global. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument framework on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [cloudsecuritycompliance.organizations.locations.frameworks,
        cloudsecuritycompliance.projects.locations.frameworks].

     This must be specified.

       FRAMEWORK
          ID of the framework or fully qualified identifier for the framework.

          To set the framework attribute:
          + provide the argument framework on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the framework resource.

          To set the location attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the framework resource.

          To set the organization attribute:
          + provide the argument framework on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudsecuritycompliance.organizations.locations.frameworks].

FLAGS
     --description=DESCRIPTION
        The description of the framework. The maximum length is 2000
        characters.

     --display-name=DISPLAY_NAME
        The friendly name of the framework. The maximum length is 200
        characters.

     Update category.

     At most one of these can be specified:

       --category=[CATEGORY,...]
          Set category to new value. CATEGORY must be one of:

           assured-workloads
              An Assured Workloads framework.
           custom-framework
              A user-created framework.
           data-security
              A data security posture framework.
           google-best-practices
              A Google's best practices framework.
           industry-defined-standard
              An industry-defined framework.

       Or at least one of these can be specified:

         --add-category=[ADD_CATEGORY,...]
            Add new value to category list. ADD_CATEGORY must be one of:

             assured-workloads
                An Assured Workloads framework.
             custom-framework
                A user-created framework.
             data-security
                A data security posture framework.
             google-best-practices
                A Google's best practices framework.
             industry-defined-standard
                An industry-defined framework.

         At most one of these can be specified:

           --clear-category
              Clear category value and set to empty list.

           --remove-category=[REMOVE_CATEGORY,...]
              Remove existing value from category list. REMOVE_CATEGORY must be
              one of:

               assured-workloads
                  An Assured Workloads framework.
               custom-framework
                  A user-created framework.
               data-security
                  A data security posture framework.
               google-best-practices
                  A Google's best practices framework.
               industry-defined-standard
                  An industry-defined framework.

     Update cloud_control_details.

     At most one of these can be specified:

       --cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]
          Set cloud_control_details to new value. The cloud control details
          that are directly added without any grouping in the framework.

           majorRevisionId
              The major version of the cloud control.

           name
              The name of the cloud control, in one of the following formats:
              organizations/{organization}/locations/{location}/cloudControls/{cloud_control}
              or
              projects/{project}/locations/{location}/cloudControls/{cloud_control}.

              The only supported location is global.

           parameters
              Parameters are key-value pairs that let you provide your custom
              location requirements, environment requirements, or other
              settings that are relevant to the cloud control.

               name
                  The name or key of the parameter.

          Shorthand Example:

              --cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}] --cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}]

          JSON Example:

              --cloud-control-details='[{"majorRevisionId": int, "name": "string", "parameters": [{"name": "string"}]}]'

          File Example:

              --cloud-control-details=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]
            Add new value to cloud_control_details list. The cloud control
            details that are directly added without any grouping in the
            framework.

             majorRevisionId
                The major version of the cloud control.

             name
                The name of the cloud control, in one of the following formats:
                organizations/{organization}/locations/{location}/cloudControls/{cloud_control}
                or
                projects/{project}/locations/{location}/cloudControls/{cloud_control}.

                The only supported location is global.

             parameters
                Parameters are key-value pairs that let you provide your custom
                location requirements, environment requirements, or other
                settings that are relevant to the cloud control.

                 name
                    The name or key of the parameter.

            Shorthand Example:

                --add-cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}] --add-cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}]

            JSON Example:

                --add-cloud-control-details='[{"majorRevisionId": int, "name": "string", "parameters": [{"name": "string"}]}]'

            File Example:

                --add-cloud-control-details=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-cloud-control-details
              Clear cloud_control_details value and set to empty list.

           --remove-cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]
              Remove existing value from cloud_control_details list. The cloud
              control details that are directly added without any grouping in
              the framework.

               majorRevisionId
                  The major version of the cloud control.

               name
                  The name of the cloud control, in one of the following
                  formats:
                  organizations/{organization}/locations/{location}/cloudControls/{cloud_control}
                  or
                  projects/{project}/locations/{location}/cloudControls/{cloud_control}.

                  The only supported location is global.

               parameters
                  Parameters are key-value pairs that let you provide your
                  custom location requirements, environment requirements, or
                  other settings that are relevant to the cloud control.

                   name
                      The name or key of the parameter.

              Shorthand Example:

                  --remove-cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}] --remove-cloud-control-details=majorRevisionId=int,name=string,parameters=[{name=string}]

              JSON Example:

                  --remove-cloud-control-details='[{"majorRevisionId": int, "name": "string", "parameters": [{"name": "string"}]}]'

              File Example:

                  --remove-cloud-control-details=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsecuritycompliance/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/security-command-center#compliance-management
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compliance-manager frameworks create` | `FRAMEWORK` | POSITIONAL ARGUMENTS | ID of the framework or fully qualified identifier for the framework. |
| `gcloud compliance-manager frameworks create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the framework resource. |
| `gcloud compliance-manager frameworks create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the framework resource. |
| `gcloud compliance-manager frameworks create` | `--category=[CATEGORY,...]` | FLAGS | The category of the framework. |
| `gcloud compliance-manager frameworks create` | `--cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]` | FLAGS | The cloud control details that are directly added without any grouping in the framework. |
| `gcloud compliance-manager frameworks create` | `--description=DESCRIPTION` | FLAGS | The description of the framework. |
| `gcloud compliance-manager frameworks create` | `--display-name=DISPLAY_NAME` | FLAGS | The friendly name of the framework. |
| `gcloud compliance-manager frameworks delete` | `FRAMEWORK` | POSITIONAL ARGUMENTS | ID of the framework or fully qualified identifier for the framework. |
| `gcloud compliance-manager frameworks delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the framework resource. |
| `gcloud compliance-manager frameworks delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the framework resource. |
| `gcloud compliance-manager frameworks describe` | `FRAMEWORK` | POSITIONAL ARGUMENTS | ID of the framework or fully qualified identifier for the framework. |
| `gcloud compliance-manager frameworks describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the framework resource. |
| `gcloud compliance-manager frameworks describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the framework resource. |
| `gcloud compliance-manager frameworks describe` | `--major-revision-id=MAJOR_REVISION_ID` | FLAGS | The framework major version to retrieve. |
| `gcloud compliance-manager frameworks list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud compliance-manager frameworks list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization id of the location resource. |
| `gcloud compliance-manager frameworks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compliance-manager frameworks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compliance-manager frameworks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compliance-manager frameworks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compliance-manager frameworks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compliance-manager frameworks update` | `FRAMEWORK` | POSITIONAL ARGUMENTS | ID of the framework or fully qualified identifier for the framework. |
| `gcloud compliance-manager frameworks update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the framework resource. |
| `gcloud compliance-manager frameworks update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the framework resource. |
| `gcloud compliance-manager frameworks update` | `--description=DESCRIPTION` | FLAGS | The description of the framework. |
| `gcloud compliance-manager frameworks update` | `--display-name=DISPLAY_NAME` | FLAGS | The friendly name of the framework. |
| `gcloud compliance-manager frameworks update` | `--category=[CATEGORY,...]` | FLAGS | Set category to new value. |
| `gcloud compliance-manager frameworks update` | `--add-category=[ADD_CATEGORY,...]` | FLAGS | Add new value to category list. |
| `gcloud compliance-manager frameworks update` | `--clear-category` | FLAGS | Clear category value and set to empty list. |
| `gcloud compliance-manager frameworks update` | `--remove-category=[REMOVE_CATEGORY,...]` | FLAGS | Remove existing value from category list. |
| `gcloud compliance-manager frameworks update` | `--cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]` | FLAGS | Set cloud\_control\_details to new value. |
| `gcloud compliance-manager frameworks update` | `--add-cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]` | FLAGS | Add new value to cloud\_control\_details list. |
| `gcloud compliance-manager frameworks update` | `--clear-cloud-control-details` | FLAGS | Clear cloud\_control\_details value and set to empty list. |
| `gcloud compliance-manager frameworks update` | `--remove-cloud-control-details=[majorRevisionId=MAJORREVISIONID],[name=NAME],[parameters=PARAMETERS]` | FLAGS | Remove existing value from cloud\_control\_details list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLOUD_CONTROL_ID`, `FRAMEWORK_ID`, `ORGANIZATION_ID`), also in their descriptions. In the organization examples, `--project` is not given, because the organization and project attributes of a multitype resource are alternatives (use one of `--organization` and `--project`); the project examples use `--project=PROJECT_ID`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` examples pass `--controls=...`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --controls=... (did you mean '--account'?)"); the SYNOPSIS flag that takes this JSON list is `--cloud-control-details` (FLAGS example: `--cloud-control-details='[{"majorRevisionId": int, "name": "string", "parameters": [{"name": "string"}]}]'`), which the runnable form uses.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compliance-manager/frameworks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
