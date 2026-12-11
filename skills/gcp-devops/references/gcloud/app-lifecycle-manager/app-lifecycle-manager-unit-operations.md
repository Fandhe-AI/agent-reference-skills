---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app-lifecycle-manager/unit-operations
---

# gcloud app-lifecycle-manager unit-operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app-lifecycle-manager unit-operations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVISION_RELEASE_ID`, `UNIT_ID`, `UPGRADE_RELEASE_ID`, `VALUE`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager unit-operations create - create a unit
        operation

SYNOPSIS
    gcloud app-lifecycle-manager unit-operations create UNIT_OPERATION
        --unit=UNIT [--cancel] [--labels=[LABELS,...]] [--location=LOCATION]
        [--parent-unit-operation=PARENT_UNIT_OPERATION] [--rollout=ROLLOUT]
        [--schedule-start-time=SCHEDULE_START_TIME]
        [--deprovision | --provision
          --provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          --provision-release=PROVISION_RELEASE | --upgrade
          --upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --upgrade-release=UPGRADE_RELEASE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an App Lifecycle Manager unit operation.

    A unit operation encapsulates the intent to change or interact with the
    service component represented by a specific unit. For example, a unit
    operation can provision, upgrade, or deprovision the unit. Multiple unit
    operations can be requested and scheduled, but only one runs at a time.

EXAMPLES
    To create a unit operation named my-unit-operation in location us-central1
    that provisions the unit UNIT_ID with the release PROVISION_RELEASE_ID, run:

        $ gcloud app-lifecycle-manager unit-operations create \
            my-unit-operation --location=us-central1 --unit=UNIT_ID \
            --provision --provision-release=PROVISION_RELEASE_ID \
            --project=PROJECT_ID

    To create a unit operation named my-unit-operation that deprovisions the
    unit UNIT_ID, run:

        $ gcloud app-lifecycle-manager unit-operations create \
            my-unit-operation --location=us-central1 --unit=UNIT_ID \
            --deprovision \
            --project=PROJECT_ID

    To create a unit operation named my-unit-operation that upgrades the unit
    UNIT_ID to the release UPGRADE_RELEASE_ID with the input variable instance_name
    set to VALUE, scheduled to start at 2099-01-01T10:00:00Z, run:

        $ gcloud app-lifecycle-manager unit-operations create \
            my-unit-operation --location=us-central1 --unit=UNIT_ID \
            --upgrade --upgrade-release=UPGRADE_RELEASE_ID \
            --upgrade-input-variables=variable=instance_name,value=VALUE,type=string \
            --schedule-start-time=2099-01-01T10:00:00Z \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     UnitOperation resource - Unit operation to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument unit_operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument unit_operation on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       UNIT_OPERATION
          ID of the unitOperation or fully qualified identifier for the
          unitOperation.

          To set the unit_operation attribute:
          + provide the argument unit_operation on the command line.

REQUIRED FLAGS
     Unit resource - Unit that the unit operation acts upon. The unit cannot be
     changed after the unit operation is created. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --unit on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --unit on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --unit=UNIT
          ID of the unit or fully qualified identifier for the unit.

          To set the unit attribute:
          + provide the argument --unit on the command line.

OPTIONAL FLAGS
     --cancel
        Attempt to cancel the operation. Cancellation might fail if the
        operation is already running.

     --labels=[LABELS,...]
        Labels on the resource, which can be used for categorization, similar
        to Kubernetes resource labels.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --location=LOCATION
        For resources [parent-unit-operation, provision-release, rollout, unit,
        unit_operation, upgrade-release], provides fallback value for resource
        location attribute. When the resource's full URI path is not provided,
        location will fallback to this flag value.

     ParentUnitOperation resource - Parent unit operation. If an operation
     creates child operations as part of its workflow, set this flag on each
     child operation to the parent unit operation for tracing. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --parent-unit-operation on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --parent-unit-operation on the command line with
        a fully specified name;
      * provide the argument --location on the command line.

     --parent-unit-operation=PARENT_UNIT_OPERATION
        ID of the parentUnitOperation or fully qualified identifier for the
        parentUnitOperation.

        To set the unit-operation attribute:
        * provide the argument --parent-unit-operation on the command line.

     RolloutId resource - Rollout that created this unit operation. The rollout
     cannot be changed after it is set and is used only for filtering. If a
     dependent unit and unit operation are created as part of another unit
     operation, they use the same rollout. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --rollout on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --rollout on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     --rollout=ROLLOUT
        ID of the rolloutId or fully qualified identifier for the rolloutId.

        To set the rollout attribute:
        * provide the argument --rollout on the command line.

     Time specification to schedule the operation.

     --schedule-start-time=SCHEDULE_START_TIME
        Start time of the operation. If not set, the start of the next
        maintenance window is used.

     Unit operation type.

     At most one of these can be specified:

       Deprovision operation, which deprovisions the underlying resources
       represented by the unit. The operation can run only if the unit is
       provisioned.

       --deprovision
          Deprovision the unit.

       Provision operation, which provisions the underlying resources
       represented by the unit. The operation can run only if the unit is not
       provisioned.

       --provision
          Provision the unit.

       --provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
          Input variables for the provision operation. A maximum of 100 input
          variables can be specified.

           type
              Name of a supported variable type. Supported types are string,
              int, bool, struct, and list.

           value
              String-encoded value for the variable. Values of type struct or
              list must be JSON-encoded strings.

           variable
              Required, Name of the variable from the actuation configuration.

          Shorthand Example:

              --provision-input-variables=type=string,value=string,variable=string --provision-input-variables=type=string,value=string,variable=string

          JSON Example:

              --provision-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

          File Example:

              --provision-input-variables=path_to_file.(yaml|json)

       Release resource - Release to use for the unit. This represents a Cloud
       resource. (NOTE) Some attributes are not given arguments in this group
       but can be set in other ways.

       To set the project attribute:
        + provide the argument --provision-release on the command line with a
          fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --provision-release on the command line with a
          fully specified name;
        + provide the argument --location on the command line.

       --provision-release=PROVISION_RELEASE
          ID of the release or fully qualified identifier for the release.

          To set the release attribute:
          + provide the argument --provision-release on the command line.

       Upgrade operation, which upgrades a provisioned unit, possibly including
       the underlying resources represented by the unit. The operation can run
       only if the unit is provisioned.

       --upgrade
          Upgrade the unit.

       --upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
          Input variables for the upgrade operation. A maximum of 100 input
          variables can be specified.

           type
              Name of a supported variable type. Supported types are string,
              int, bool, struct, and list.

           value
              String-encoded value for the variable. Values of type struct or
              list must be JSON-encoded strings.

           variable
              Required, Name of the variable from the actuation configuration.

          Shorthand Example:

              --upgrade-input-variables=type=string,value=string,variable=string --upgrade-input-variables=type=string,value=string,variable=string

          JSON Example:

              --upgrade-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

          File Example:

              --upgrade-input-variables=path_to_file.(yaml|json)

       Release resource - Release to use for the unit. This represents a Cloud
       resource. (NOTE) Some attributes are not given arguments in this group
       but can be set in other ways.

       To set the project attribute:
        + provide the argument --upgrade-release on the command line with a
          fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --upgrade-release on the command line with a
          fully specified name;
        + provide the argument --location on the command line.

       --upgrade-release=UPGRADE_RELEASE
          ID of the release or fully qualified identifier for the release.

          To set the release attribute:
          + provide the argument --upgrade-release on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager unit-operations create
```

### gcloud app-lifecycle-manager unit-operations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`UNIT_OPERATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager unit-operations delete - delete a unit
        operation

SYNOPSIS
    gcloud app-lifecycle-manager unit-operations delete
        (UNIT_OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an App Lifecycle Manager unit operation.

    The command prompts for confirmation before the unit operation is deleted.

EXAMPLES
    To delete the unit operation named UNIT_OPERATION_ID in location
    us-central1, run:

        $ gcloud app-lifecycle-manager unit-operations delete \
            UNIT_OPERATION_ID --location=us-central1 \
            --project=PROJECT_ID

    To delete the unit operation named UNIT_OPERATION_ID in location
    us-central1 without a confirmation prompt, run:

        $ gcloud app-lifecycle-manager unit-operations delete \
            UNIT_OPERATION_ID --location=us-central1 --quiet \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     UnitOperation resource - Unit operation to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument unit_operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       UNIT_OPERATION
          ID of the unitOperation or fully qualified identifier for the
          unitOperation.

          To set the unit_operation attribute:
          + provide the argument unit_operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument unit_operation on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager unit-operations delete
```

### gcloud app-lifecycle-manager unit-operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`UNIT_OPERATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager unit-operations describe - describe a unit
        operation

SYNOPSIS
    gcloud app-lifecycle-manager unit-operations describe
        (UNIT_OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display the details of an App Lifecycle Manager unit operation.

EXAMPLES
    To describe the unit operation named UNIT_OPERATION_ID in location
    us-central1, run:

        $ gcloud app-lifecycle-manager unit-operations describe \
            UNIT_OPERATION_ID --location=us-central1 \
            --project=PROJECT_ID

    To display only the unit and state of the unit operation named
    UNIT_OPERATION_ID in location us-central1, run:

        $ gcloud app-lifecycle-manager unit-operations describe \
            UNIT_OPERATION_ID --location=us-central1 \
            --format="yaml(unit,state)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     UnitOperation resource - Unit operation to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument unit_operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       UNIT_OPERATION
          ID of the unitOperation or fully qualified identifier for the
          unitOperation.

          To set the unit_operation attribute:
          + provide the argument unit_operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument unit_operation on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager unit-operations describe
```

### gcloud app-lifecycle-manager unit-operations list

```text
NAME
    gcloud app-lifecycle-manager unit-operations list - list unit operations

SYNOPSIS
    gcloud app-lifecycle-manager unit-operations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List App Lifecycle Manager unit operations.

    If --location is not specified, unit operations in all locations are
    listed.

EXAMPLES
    To list all unit operations in location us-central1, run:

        $ gcloud app-lifecycle-manager unit-operations list \
            --location=us-central1

    To list only the names of unit operations with the label env=prod in all
    locations, run:

        $ gcloud app-lifecycle-manager unit-operations list \
            --filter="labels.env=prod" --format="value(name)"

FLAGS
     Location resource - Location of the unit operations to list. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * if left empty, will use the wildcard '-' to list all locations with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * if left empty, will use the wildcard '-' to list all locations.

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
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager unit-operations list
```

### gcloud app-lifecycle-manager unit-operations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`UNIT_OPERATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager unit-operations update - update a unit
        operation

SYNOPSIS
    gcloud app-lifecycle-manager unit-operations update UNIT_OPERATION
        [--cancel] [--location=LOCATION]
        [--schedule-start-time=SCHEDULE_START_TIME]
        [--clear-parent-unit-operation
          | --parent-unit-operation=PARENT_UNIT_OPERATION]
        [--clear-rollout | --rollout=ROLLOUT]
        [--deprovision | --provision --clear-provision-release
          | --provision-release=PROVISION_RELEASE
          --provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          | --add-provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --clear-provision-input-variables
          | --remove-provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] | --upgrade --clear-upgrade-release
          | --upgrade-release=UPGRADE_RELEASE
          --upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          | --add-upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --clear-upgrade-input-variables
          | --remove-upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an App Lifecycle Manager unit operation.

    Use --cancel to request cancellation of a unit operation.

EXAMPLES
    To request cancellation of the unit operation named UNIT_OPERATION_ID in
    location us-central1, run:

        $ gcloud app-lifecycle-manager unit-operations update \
            UNIT_OPERATION_ID --location=us-central1 --cancel \
            --project=PROJECT_ID

    To reschedule the unit operation named UNIT_OPERATION_ID to start at
    2099-01-02T10:00:00Z and add or update the label env=prod, run:

        $ gcloud app-lifecycle-manager unit-operations update \
            UNIT_OPERATION_ID --location=us-central1 \
            --schedule-start-time=2099-01-02T10:00:00Z \
            --update-labels=env=prod \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     UnitOperation resource - Unit operation to update. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument unit_operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument unit_operation on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       UNIT_OPERATION
          ID of the unitOperation or fully qualified identifier for the
          unitOperation.

          To set the unit_operation attribute:
          + provide the argument unit_operation on the command line.

FLAGS
     --cancel
        Attempt to cancel the operation. Cancellation might fail if the
        operation is already running.

     --location=LOCATION
        For resources [parent-unit-operation, provision-release, rollout,
        unit_operation, upgrade-release], provides fallback value for resource
        location attribute. When the resource's full URI path is not provided,
        location will fallback to this flag value.

     Time specification to schedule the operation.

     --schedule-start-time=SCHEDULE_START_TIME
        Start time of the operation. If not set, the start of the next
        maintenance window is used.

     Update parent_unit_operation.

     At most one of these can be specified:

       --clear-parent-unit-operation
          Clear parent_unit_operation value and set to null.

       ParentUnitOperation resource - Set parent_unit_operation to new value.

       Parent unit operation. If an operation creates child operations as part
       of its workflow, set this flag on each child operation to the parent
       unit operation for tracing. This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument --parent-unit-operation on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --parent-unit-operation on the command line
          with a fully specified name;
        + provide the argument --location on the command line.

       --parent-unit-operation=PARENT_UNIT_OPERATION
          ID of the parentUnitOperation or fully qualified identifier for the
          parentUnitOperation.

          To set the unit-operation attribute:
          + provide the argument --parent-unit-operation on the command line.

     Update rollout.

     At most one of these can be specified:

       --clear-rollout
          Clear rollout value and set to null.

       RolloutId resource - Set rollout to new value.

       Rollout that created this unit operation. The rollout cannot be changed
       after it is set and is used only for filtering. If a dependent unit and
       unit operation are created as part of another unit operation, they use
       the same rollout. This represents a Cloud resource. (NOTE) Some
       attributes are not given arguments in this group but can be set in other
       ways.

       To set the project attribute:
        + provide the argument --rollout on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --rollout on the command line with a fully
          specified name;
        + provide the argument --location on the command line.

       --rollout=ROLLOUT
          ID of the rolloutId or fully qualified identifier for the rolloutId.

          To set the rollout attribute:
          + provide the argument --rollout on the command line.

     Unit operation type.

     At most one of these can be specified:

       Deprovision operation, which deprovisions the underlying resources
       represented by the unit. The operation can run only if the unit is
       provisioned.

       --deprovision
          Deprovision the unit.

       Provision operation, which provisions the underlying resources
       represented by the unit. The operation can run only if the unit is not
       provisioned.

       --provision
          Provision the unit.

       Update provision_release.

       At most one of these can be specified:

         --clear-provision-release
            Clear provision_release value and set to null.

         Release resource - Set provision_release to new value.

         Release to use for the unit. This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument --provision-release on the command line with
            a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument --provision-release on the command line with
            a fully specified name;
          - provide the argument --location on the command line.

         --provision-release=PROVISION_RELEASE
            ID of the release or fully qualified identifier for the release.

            To set the release attribute:
            - provide the argument --provision-release on the command line.

       Update provision_input_variables.

       At most one of these can be specified:

         --provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
            Set provision_input_variables to new value. Input variables for the
            provision operation. A maximum of 100 input variables can be
            specified.

             type
                Name of a supported variable type. Supported types are string,
                int, bool, struct, and list.

             value
                String-encoded value for the variable. Values of type struct or
                list must be JSON-encoded strings.

             variable
                Required, Name of the variable from the actuation
                configuration.

            Shorthand Example:

                --provision-input-variables=type=string,value=string,variable=string --provision-input-variables=type=string,value=string,variable=string

            JSON Example:

                --provision-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

            File Example:

                --provision-input-variables=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
              Add new value to provision_input_variables list. Input variables
              for the provision operation. A maximum of 100 input variables can
              be specified.

               type
                  Name of a supported variable type. Supported types are
                  string, int, bool, struct, and list.

               value
                  String-encoded value for the variable. Values of type struct
                  or list must be JSON-encoded strings.

               variable
                  Required, Name of the variable from the actuation
                  configuration.

              Shorthand Example:

                  --add-provision-input-variables=type=string,value=string,variable=string --add-provision-input-variables=type=string,value=string,variable=string

              JSON Example:

                  --add-provision-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

              File Example:

                  --add-provision-input-variables=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-provision-input-variables
                Clear provision_input_variables value and set to empty list.

             --remove-provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
                Remove existing value from provision_input_variables list.
                Input variables for the provision operation. A maximum of 100
                input variables can be specified.

                 type
                    Name of a supported variable type. Supported types are
                    string, int, bool, struct, and list.

                 value
                    String-encoded value for the variable. Values of type
                    struct or list must be JSON-encoded strings.

                 variable
                    Required, Name of the variable from the actuation
                    configuration.

                Shorthand Example:

                    --remove-provision-input-variables=type=string,value=string,variable=string --remove-provision-input-variables=type=string,value=string,variable=string

                JSON Example:

                    --remove-provision-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

                File Example:

                    --remove-provision-input-variables=path_to_file.(yaml|json)

       Upgrade operation, which upgrades a provisioned unit, possibly including
       the underlying resources represented by the unit. The operation can run
       only if the unit is provisioned.

       --upgrade
          Upgrade the unit.

       Update upgrade_release.

       At most one of these can be specified:

         --clear-upgrade-release
            Clear upgrade_release value and set to null.

         Release resource - Set upgrade_release to new value.

         Release to use for the unit. This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument --upgrade-release on the command line with a
            fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument --upgrade-release on the command line with a
            fully specified name;
          - provide the argument --location on the command line.

         --upgrade-release=UPGRADE_RELEASE
            ID of the release or fully qualified identifier for the release.

            To set the release attribute:
            - provide the argument --upgrade-release on the command line.

       Update upgrade_input_variables.

       At most one of these can be specified:

         --upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
            Set upgrade_input_variables to new value. Input variables for the
            upgrade operation. A maximum of 100 input variables can be
            specified.

             type
                Name of a supported variable type. Supported types are string,
                int, bool, struct, and list.

             value
                String-encoded value for the variable. Values of type struct or
                list must be JSON-encoded strings.

             variable
                Required, Name of the variable from the actuation
                configuration.

            Shorthand Example:

                --upgrade-input-variables=type=string,value=string,variable=string --upgrade-input-variables=type=string,value=string,variable=string

            JSON Example:

                --upgrade-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

            File Example:

                --upgrade-input-variables=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
              Add new value to upgrade_input_variables list. Input variables
              for the upgrade operation. A maximum of 100 input variables can
              be specified.

               type
                  Name of a supported variable type. Supported types are
                  string, int, bool, struct, and list.

               value
                  String-encoded value for the variable. Values of type struct
                  or list must be JSON-encoded strings.

               variable
                  Required, Name of the variable from the actuation
                  configuration.

              Shorthand Example:

                  --add-upgrade-input-variables=type=string,value=string,variable=string --add-upgrade-input-variables=type=string,value=string,variable=string

              JSON Example:

                  --add-upgrade-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

              File Example:

                  --add-upgrade-input-variables=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-upgrade-input-variables
                Clear upgrade_input_variables value and set to empty list.

             --remove-upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]
                Remove existing value from upgrade_input_variables list. Input
                variables for the upgrade operation. A maximum of 100 input
                variables can be specified.

                 type
                    Name of a supported variable type. Supported types are
                    string, int, bool, struct, and list.

                 value
                    String-encoded value for the variable. Values of type
                    struct or list must be JSON-encoded strings.

                 variable
                    Required, Name of the variable from the actuation
                    configuration.

                Shorthand Example:

                    --remove-upgrade-input-variables=type=string,value=string,variable=string --remove-upgrade-input-variables=type=string,value=string,variable=string

                JSON Example:

                    --remove-upgrade-input-variables='[{"type": "string", "value": "string", "variable": "string"}]'

                File Example:

                    --remove-upgrade-input-variables=path_to_file.(yaml|json)

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels on the resource, which can be used
          for categorization, similar to Kubernetes resource labels.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels on the resource,
            which can be used for categorization, similar to Kubernetes
            resource labels.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager unit-operations update
```

### gcloud beta app-lifecycle-manager unit-operations create

```text
NAME
    gcloud beta app-lifecycle-manager unit-operations create - create a unit
        operation

SYNOPSIS
    gcloud beta app-lifecycle-manager unit-operations create UNIT_OPERATION
        --unit=UNIT [--cancel] [--labels=[LABELS,...]] [--location=LOCATION]
        [--parent-unit-operation=PARENT_UNIT_OPERATION] [--rollout=ROLLOUT]
        [--schedule-start-time=SCHEDULE_START_TIME]
        [--deprovision | --flag-update=FLAG_UPDATE | --provision
          --provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          --provision-release=PROVISION_RELEASE | --upgrade
          --upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --upgrade-release=UPGRADE_RELEASE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager unit-operations delete

```text
NAME
    gcloud beta app-lifecycle-manager unit-operations delete - delete a unit
        operation

SYNOPSIS
    gcloud beta app-lifecycle-manager unit-operations delete
        (UNIT_OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager unit-operations describe

```text
NAME
    gcloud beta app-lifecycle-manager unit-operations describe - describe a
        unit operation

SYNOPSIS
    gcloud beta app-lifecycle-manager unit-operations describe
        (UNIT_OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager unit-operations list

```text
NAME
    gcloud beta app-lifecycle-manager unit-operations list - list unit
        operations

SYNOPSIS
    gcloud beta app-lifecycle-manager unit-operations list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager unit-operations update

```text
NAME
    gcloud beta app-lifecycle-manager unit-operations update - update a unit
        operation

SYNOPSIS
    gcloud beta app-lifecycle-manager unit-operations update UNIT_OPERATION
        [--cancel] [--location=LOCATION]
        [--schedule-start-time=SCHEDULE_START_TIME]
        [--clear-parent-unit-operation
          | --parent-unit-operation=PARENT_UNIT_OPERATION]
        [--clear-rollout | --rollout=ROLLOUT]
        [--deprovision | --flag-update=FLAG_UPDATE
          | --provision --clear-provision-release
          | --provision-release=PROVISION_RELEASE
          --provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          | --add-provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --clear-provision-input-variables
          | --remove-provision-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] | --upgrade --clear-upgrade-release
          | --upgrade-release=UPGRADE_RELEASE
          --upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          | --add-upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --clear-upgrade-input-variables
          | --remove-upgrade-input-variables=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app-lifecycle-manager unit-operations create` | `UNIT_OPERATION` | POSITIONAL ARGUMENTS | ID of the unitOperation or fully qualified identifier for the unitOperation. |
| `gcloud app-lifecycle-manager unit-operations create` | `--unit=UNIT` | REQUIRED FLAGS | ID of the unit or fully qualified identifier for the unit. |
| `gcloud app-lifecycle-manager unit-operations create` | `--cancel` | OPTIONAL FLAGS | Attempt to cancel the operation. |
| `gcloud app-lifecycle-manager unit-operations create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels on the resource, which can be used for categorization, similar to Kubernetes resource labels. |
| `gcloud app-lifecycle-manager unit-operations create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[parent-unit-operation, provision-release, rollout, unit, unit\_operation, upgrade-release\], provides fallback value for resource location attribute. |
| `gcloud app-lifecycle-manager unit-operations create` | `--parent-unit-operation=PARENT_UNIT_OPERATION` | OPTIONAL FLAGS | ID of the parentUnitOperation or fully qualified identifier for the parentUnitOperation. |
| `gcloud app-lifecycle-manager unit-operations create` | `--rollout=ROLLOUT` | OPTIONAL FLAGS | ID of the rolloutId or fully qualified identifier for the rolloutId. |
| `gcloud app-lifecycle-manager unit-operations create` | `--schedule-start-time=SCHEDULE_START_TIME` | OPTIONAL FLAGS | Start time of the operation. |
| `gcloud app-lifecycle-manager unit-operations create` | `--deprovision` | OPTIONAL FLAGS | Deprovision the unit. |
| `gcloud app-lifecycle-manager unit-operations create` | `--provision` | OPTIONAL FLAGS | Provision the unit. |
| `gcloud app-lifecycle-manager unit-operations create` | `--provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | OPTIONAL FLAGS | Input variables for the provision operation. |
| `gcloud app-lifecycle-manager unit-operations create` | `--provision-release=PROVISION_RELEASE` | OPTIONAL FLAGS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager unit-operations create` | `--upgrade` | OPTIONAL FLAGS | Upgrade the unit. |
| `gcloud app-lifecycle-manager unit-operations create` | `--upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | OPTIONAL FLAGS | Input variables for the upgrade operation. |
| `gcloud app-lifecycle-manager unit-operations create` | `--upgrade-release=UPGRADE_RELEASE` | OPTIONAL FLAGS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager unit-operations delete` | `UNIT_OPERATION` | POSITIONAL ARGUMENTS | ID of the unitOperation or fully qualified identifier for the unitOperation. |
| `gcloud app-lifecycle-manager unit-operations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager unit-operations describe` | `UNIT_OPERATION` | POSITIONAL ARGUMENTS | ID of the unitOperation or fully qualified identifier for the unitOperation. |
| `gcloud app-lifecycle-manager unit-operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager unit-operations list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud app-lifecycle-manager unit-operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app-lifecycle-manager unit-operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app-lifecycle-manager unit-operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app-lifecycle-manager unit-operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app-lifecycle-manager unit-operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app-lifecycle-manager unit-operations update` | `UNIT_OPERATION` | POSITIONAL ARGUMENTS | ID of the unitOperation or fully qualified identifier for the unitOperation. |
| `gcloud app-lifecycle-manager unit-operations update` | `--cancel` | FLAGS | Attempt to cancel the operation. |
| `gcloud app-lifecycle-manager unit-operations update` | `--location=LOCATION` | FLAGS | For resources \[parent-unit-operation, provision-release, rollout, unit\_operation, upgrade-release\], provides fallback value for resource location attribute. |
| `gcloud app-lifecycle-manager unit-operations update` | `--schedule-start-time=SCHEDULE_START_TIME` | FLAGS | Start time of the operation. |
| `gcloud app-lifecycle-manager unit-operations update` | `--clear-parent-unit-operation` | FLAGS | Clear parent\_unit\_operation value and set to null. |
| `gcloud app-lifecycle-manager unit-operations update` | `--parent-unit-operation=PARENT_UNIT_OPERATION` | FLAGS | ID of the parentUnitOperation or fully qualified identifier for the parentUnitOperation. |
| `gcloud app-lifecycle-manager unit-operations update` | `--clear-rollout` | FLAGS | Clear rollout value and set to null. |
| `gcloud app-lifecycle-manager unit-operations update` | `--rollout=ROLLOUT` | FLAGS | ID of the rolloutId or fully qualified identifier for the rolloutId. |
| `gcloud app-lifecycle-manager unit-operations update` | `--deprovision` | FLAGS | Deprovision the unit. |
| `gcloud app-lifecycle-manager unit-operations update` | `--provision` | FLAGS | Provision the unit. |
| `gcloud app-lifecycle-manager unit-operations update` | `--clear-provision-release` | FLAGS | Clear provision\_release value and set to null. |
| `gcloud app-lifecycle-manager unit-operations update` | `--provision-release=PROVISION_RELEASE` | FLAGS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager unit-operations update` | `--provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Set provision\_input\_variables to new value. |
| `gcloud app-lifecycle-manager unit-operations update` | `--add-provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Add new value to provision\_input\_variables list. |
| `gcloud app-lifecycle-manager unit-operations update` | `--clear-provision-input-variables` | FLAGS | Clear provision\_input\_variables value and set to empty list. |
| `gcloud app-lifecycle-manager unit-operations update` | `--remove-provision-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Remove existing value from provision\_input\_variables list. |
| `gcloud app-lifecycle-manager unit-operations update` | `--upgrade` | FLAGS | Upgrade the unit. |
| `gcloud app-lifecycle-manager unit-operations update` | `--clear-upgrade-release` | FLAGS | Clear upgrade\_release value and set to null. |
| `gcloud app-lifecycle-manager unit-operations update` | `--upgrade-release=UPGRADE_RELEASE` | FLAGS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager unit-operations update` | `--upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Set upgrade\_input\_variables to new value. |
| `gcloud app-lifecycle-manager unit-operations update` | `--add-upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Add new value to upgrade\_input\_variables list. |
| `gcloud app-lifecycle-manager unit-operations update` | `--clear-upgrade-input-variables` | FLAGS | Clear upgrade\_input\_variables value and set to empty list. |
| `gcloud app-lifecycle-manager unit-operations update` | `--remove-upgrade-input-variables=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Remove existing value from upgrade\_input\_variables list. |
| `gcloud app-lifecycle-manager unit-operations update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud app-lifecycle-manager unit-operations update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud app-lifecycle-manager unit-operations update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud app-lifecycle-manager unit-operations update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--upgrade-input-variables=key=value,...` are written as placeholders (`PROVISION_RELEASE_ID`, `UNIT_ID`, `UNIT_OPERATION_ID`, `UPGRADE_RELEASE_ID`, `VALUE`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app-lifecycle-manager/unit-operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
