---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app-lifecycle-manager/rollout-kinds
---

# gcloud app-lifecycle-manager rollout-kinds

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app-lifecycle-manager rollout-kinds create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`UNIT_KIND_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager rollout-kinds create - create a rollout kind

SYNOPSIS
    gcloud app-lifecycle-manager rollout-kinds create ROLLOUT_KIND
        --unit-kind=UNIT_KIND [--labels=[LABELS,...]] [--location=LOCATION]
        [--rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY]
        [--unit-filter=UNIT_FILTER]
        [--update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY]
        [--error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT
          --error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an App Lifecycle Manager rollout kind.

    A rollout kind describes the settings of rollout execution for the units of
    a unit kind, such as the orchestration strategy and error budget.

EXAMPLES
    To create a rollout kind named my-rollout-kind for the unit kind
    UNIT_KIND_ID in location us-central1, run:

        $ gcloud app-lifecycle-manager rollout-kinds create \
            my-rollout-kind --location=us-central1 --unit-kind=UNIT_KIND_ID \
            --project=PROJECT_ID

    To create a rollout kind named my-rollout-kind that rolls out to one
    location at a time, never updates the unit kind, and has the label
    env=prod, run:

        $ gcloud app-lifecycle-manager rollout-kinds create \
            my-rollout-kind --location=us-central1 \
            --unit-kind=UNIT_KIND_ID \
            --rollout-orchestration-strategy=Google.Cloud.Simple.OneLocationAtATime --update-unit-kind-strategy=never --labels=env=prod \
            --project=PROJECT_ID

    To create a rollout kind named my-rollout-kind that pauses rollouts when
    more than 2 units fail in a location, run:

        $ gcloud app-lifecycle-manager rollout-kinds create \
            my-rollout-kind --location=us-central1 \
            --unit-kind=UNIT_KIND_ID --error-budget-allowed-count=2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RolloutKindId resource - Rollout kind to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument rollout_kind on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument rollout_kind on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       ROLLOUT_KIND
          ID of the rolloutKindId or fully qualified identifier for the
          rolloutKindId.

          To set the rollout_kind attribute:
          + provide the argument rollout_kind on the command line.

REQUIRED FLAGS
     UnitKind resource - Unit kind that this rollout kind corresponds to.
     Rollouts stemming from this rollout kind target the units of this unit
     kind. The unit kind cannot be changed after the rollout kind is created.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --unit-kind on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --unit-kind on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --unit-kind=UNIT_KIND
          ID of the unitKind or fully qualified identifier for the unitKind.

          To set the unit_kind attribute:
          + provide the argument --unit-kind on the command line.

OPTIONAL FLAGS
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
        For resources [rollout_kind, unit-kind], provides fallback value for
        resource location attribute. When the resource's full URI path is not
        provided, location will fallback to this flag value.

     --rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY
        Strategy to use for executing rollouts. Supported values are
        Google.Cloud.Simple.AllAtOnce, Google.Cloud.Simple.OneLocationAtATime,
        Google.Cloud.Progressive.Gradual.v1, and
        Google.Cloud.Progressive.SingleLocation.v1.

     --unit-filter=UNIT_FILTER
        Filter, in Common Expression Language (CEL) format, that selects the
        eligible units. The filter can only reduce, not expand, the scope of
        the rollout. For more information about CEL, see
        https://github.com/google/cel-spec.

     --update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY
        Strategy for updating the unit kind. By default, the unit kind is
        updated when the rollout starts. UPDATE_UNIT_KIND_STRATEGY must be one
        of:

         never
            Never update the unit kind.
         on-start
            Update the unit kind when the rollout starts.

     Error budget settings.

     Configuration for the error budget. If the number of failed units in a
     location exceeds the larger of --error-budget-allowed-count and
     --error-budget-allowed-percentage percent of the units, the rollout is
     paused. If not set, App Lifecycle Manager attempts to update all units,
     regardless of the number of failures.

     --error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT
        Maximum number of failed units allowed in a location without pausing
        the rollout.

     --error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE
        Maximum percentage of units allowed to fail in a location without
        pausing the rollout. Must be greater than 0 and at most 100.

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

        $ gcloud beta app-lifecycle-manager rollout-kinds create
```

### gcloud app-lifecycle-manager rollout-kinds delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROLLOUT_KIND_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager rollout-kinds delete - delete a rollout kind

SYNOPSIS
    gcloud app-lifecycle-manager rollout-kinds delete
        (ROLLOUT_KIND : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an App Lifecycle Manager rollout kind.

    The command prompts for confirmation before the rollout kind is deleted.

EXAMPLES
    To delete the rollout kind named ROLLOUT_KIND_ID in location us-central1,
    run:

        $ gcloud app-lifecycle-manager rollout-kinds delete \
            ROLLOUT_KIND_ID --location=us-central1 \
            --project=PROJECT_ID

    To delete the rollout kind named ROLLOUT_KIND_ID in location us-central1
    without a confirmation prompt, run:

        $ gcloud app-lifecycle-manager rollout-kinds delete \
            ROLLOUT_KIND_ID --location=us-central1 --quiet \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RolloutKindId resource - Rollout kind to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument rollout_kind on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROLLOUT_KIND
          ID of the rolloutKindId or fully qualified identifier for the
          rolloutKindId.

          To set the rollout_kind attribute:
          + provide the argument rollout_kind on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument rollout_kind on the command line with a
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

        $ gcloud beta app-lifecycle-manager rollout-kinds delete
```

### gcloud app-lifecycle-manager rollout-kinds describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROLLOUT_KIND_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager rollout-kinds describe - describe a rollout
        kind

SYNOPSIS
    gcloud app-lifecycle-manager rollout-kinds describe
        (ROLLOUT_KIND : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display the details of an App Lifecycle Manager rollout kind.

EXAMPLES
    To describe the rollout kind named ROLLOUT_KIND_ID in location us-central1,
    run:

        $ gcloud app-lifecycle-manager rollout-kinds describe \
            ROLLOUT_KIND_ID --location=us-central1 \
            --project=PROJECT_ID

    To display only the unit kind and orchestration strategy of the rollout
    kind named ROLLOUT_KIND_ID in location us-central1, run:

        $ gcloud app-lifecycle-manager rollout-kinds describe \
            ROLLOUT_KIND_ID --location=us-central1 \
            --format="yaml(unitKind,rolloutOrchestrationStrategy)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RolloutKindId resource - Rollout kind to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument rollout_kind on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROLLOUT_KIND
          ID of the rolloutKindId or fully qualified identifier for the
          rolloutKindId.

          To set the rollout_kind attribute:
          + provide the argument rollout_kind on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument rollout_kind on the command line with a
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

        $ gcloud beta app-lifecycle-manager rollout-kinds describe
```

### gcloud app-lifecycle-manager rollout-kinds list

```text
NAME
    gcloud app-lifecycle-manager rollout-kinds list - list rollout kinds

SYNOPSIS
    gcloud app-lifecycle-manager rollout-kinds list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List App Lifecycle Manager rollout kinds.

    If --location is not specified, rollout kinds in all locations are listed.

EXAMPLES
    To list all rollout kinds in location us-central1, run:

        $ gcloud app-lifecycle-manager rollout-kinds list \
            --location=us-central1

    To list only the names of rollout kinds with the label env=prod in all
    locations, run:

        $ gcloud app-lifecycle-manager rollout-kinds list \
            --filter="labels.env=prod" --format="value(name)"

FLAGS
     Location resource - Location of the rollout kinds to list. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

        $ gcloud beta app-lifecycle-manager rollout-kinds list
```

### gcloud app-lifecycle-manager rollout-kinds update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROLLOUT_KIND_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager rollout-kinds update - update a rollout kind

SYNOPSIS
    gcloud app-lifecycle-manager rollout-kinds update
        (ROLLOUT_KIND : --location=LOCATION)
        [--rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY]
        [--unit-filter=UNIT_FILTER]
        [--update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY]
        [--clear-error-budget
          --error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT
          --error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an App Lifecycle Manager rollout kind.

EXAMPLES
    To change the orchestration strategy of the rollout kind named
    ROLLOUT_KIND_ID in location us-central1 to roll out to all locations at
    once, run:

        $ gcloud app-lifecycle-manager rollout-kinds update \
            ROLLOUT_KIND_ID --location=us-central1 \
            --rollout-orchestration-strategy=Google.Cloud.Simple.AllAtOnce \
            --project=PROJECT_ID

    To allow up to 10% of units to fail in a location and add or update the
    label env=prod on the rollout kind named ROLLOUT_KIND_ID, run:

        $ gcloud app-lifecycle-manager rollout-kinds update \
            ROLLOUT_KIND_ID --location=us-central1 \
            --error-budget-allowed-percentage=10 --update-labels=env=prod \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RolloutKindId resource - Rollout kind to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument rollout_kind on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROLLOUT_KIND
          ID of the rolloutKindId or fully qualified identifier for the
          rolloutKindId.

          To set the rollout_kind attribute:
          + provide the argument rollout_kind on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument rollout_kind on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY
        Strategy to use for executing rollouts. Supported values are
        Google.Cloud.Simple.AllAtOnce, Google.Cloud.Simple.OneLocationAtATime,
        Google.Cloud.Progressive.Gradual.v1, and
        Google.Cloud.Progressive.SingleLocation.v1.

     --unit-filter=UNIT_FILTER
        Filter, in Common Expression Language (CEL) format, that selects the
        eligible units. The filter can only reduce, not expand, the scope of
        the rollout. For more information about CEL, see
        https://github.com/google/cel-spec.

     --update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY
        Strategy for updating the unit kind. If not set, the unit kind is
        updated when the rollout starts. UPDATE_UNIT_KIND_STRATEGY must be one
        of:

         never
            Never update the unit kind.
         on-start
            Update the unit kind when the rollout starts.

     Error budget settings.

     Configuration for the error budget. If the number of failed units in a
     location exceeds the larger of --error-budget-allowed-count and
     --error-budget-allowed-percentage percent of the units, the rollout is
     paused. If not set, App Lifecycle Manager attempts to update all units,
     regardless of the number of failures.

     --clear-error-budget
        Set rolloutKind.errorBudget back to default value.

     --error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT
        Maximum number of failed units allowed in a location without pausing
        the rollout.

     --error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE
        Maximum percentage of units allowed to fail in a location without
        pausing the rollout. Must be greater than 0 and at most 100.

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

        $ gcloud beta app-lifecycle-manager rollout-kinds update
```

### gcloud beta app-lifecycle-manager rollout-kinds create

```text
NAME
    gcloud beta app-lifecycle-manager rollout-kinds create - create a rollout
        kind

SYNOPSIS
    gcloud beta app-lifecycle-manager rollout-kinds create ROLLOUT_KIND
        --unit-kind=UNIT_KIND [--labels=[LABELS,...]] [--location=LOCATION]
        [--rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY]
        [--unit-filter=UNIT_FILTER]
        [--update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY]
        [--error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT
          --error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager rollout-kinds delete

```text
NAME
    gcloud beta app-lifecycle-manager rollout-kinds delete - delete a rollout
        kind

SYNOPSIS
    gcloud beta app-lifecycle-manager rollout-kinds delete
        (ROLLOUT_KIND : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager rollout-kinds describe

```text
NAME
    gcloud beta app-lifecycle-manager rollout-kinds describe - describe a
        rollout kind

SYNOPSIS
    gcloud beta app-lifecycle-manager rollout-kinds describe
        (ROLLOUT_KIND : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager rollout-kinds list

```text
NAME
    gcloud beta app-lifecycle-manager rollout-kinds list - list rollout kinds

SYNOPSIS
    gcloud beta app-lifecycle-manager rollout-kinds list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager rollout-kinds update

```text
NAME
    gcloud beta app-lifecycle-manager rollout-kinds update - update a rollout
        kind

SYNOPSIS
    gcloud beta app-lifecycle-manager rollout-kinds update
        (ROLLOUT_KIND : --location=LOCATION)
        [--rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY]
        [--unit-filter=UNIT_FILTER]
        [--update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY]
        [--clear-error-budget
          --error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT
          --error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app-lifecycle-manager rollout-kinds create` | `ROLLOUT_KIND` | POSITIONAL ARGUMENTS | ID of the rolloutKindId or fully qualified identifier for the rolloutKindId. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--unit-kind=UNIT_KIND` | REQUIRED FLAGS | ID of the unitKind or fully qualified identifier for the unitKind. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels on the resource, which can be used for categorization, similar to Kubernetes resource labels. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[rollout\_kind, unit-kind\], provides fallback value for resource location attribute. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY` | OPTIONAL FLAGS | Strategy to use for executing rollouts. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--unit-filter=UNIT_FILTER` | OPTIONAL FLAGS | Filter, in Common Expression Language (CEL) format, that selects the eligible units. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY` | OPTIONAL FLAGS | Strategy for updating the unit kind. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT` | OPTIONAL FLAGS | Maximum number of failed units allowed in a location without pausing the rollout. |
| `gcloud app-lifecycle-manager rollout-kinds create` | `--error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE` | OPTIONAL FLAGS | Maximum percentage of units allowed to fail in a location without pausing the rollout. |
| `gcloud app-lifecycle-manager rollout-kinds delete` | `ROLLOUT_KIND` | POSITIONAL ARGUMENTS | ID of the rolloutKindId or fully qualified identifier for the rolloutKindId. |
| `gcloud app-lifecycle-manager rollout-kinds delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager rollout-kinds describe` | `ROLLOUT_KIND` | POSITIONAL ARGUMENTS | ID of the rolloutKindId or fully qualified identifier for the rolloutKindId. |
| `gcloud app-lifecycle-manager rollout-kinds describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager rollout-kinds list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud app-lifecycle-manager rollout-kinds list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app-lifecycle-manager rollout-kinds list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app-lifecycle-manager rollout-kinds list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app-lifecycle-manager rollout-kinds list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app-lifecycle-manager rollout-kinds list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `ROLLOUT_KIND` | POSITIONAL ARGUMENTS | ID of the rolloutKindId or fully qualified identifier for the rolloutKindId. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--rollout-orchestration-strategy=ROLLOUT_ORCHESTRATION_STRATEGY` | FLAGS | Strategy to use for executing rollouts. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--unit-filter=UNIT_FILTER` | FLAGS | Filter, in Common Expression Language (CEL) format, that selects the eligible units. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--update-unit-kind-strategy=UPDATE_UNIT_KIND_STRATEGY` | FLAGS | Strategy for updating the unit kind. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--clear-error-budget` | FLAGS | Set rolloutKind.errorBudget back to default value. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--error-budget-allowed-count=ERROR_BUDGET_ALLOWED_COUNT` | FLAGS | Maximum number of failed units allowed in a location without pausing the rollout. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--error-budget-allowed-percentage=ERROR_BUDGET_ALLOWED_PERCENTAGE` | FLAGS | Maximum percentage of units allowed to fail in a location without pausing the rollout. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud app-lifecycle-manager rollout-kinds update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ROLLOUT_KIND_ID`, `UNIT_KIND_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app-lifecycle-manager/rollout-kinds (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
