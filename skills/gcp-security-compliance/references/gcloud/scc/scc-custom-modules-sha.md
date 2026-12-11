---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/custom-modules/sha
---

# gcloud scc custom-modules sha

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc custom-modules sha create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha create - create a Security Health Analytics
        custom module

SYNOPSIS
    gcloud scc custom-modules sha create --custom-config-from-file=PATH_TO_FILE
        --display-name=DISPLAY_NAME --enablement-state=ENABLEMENT_STATE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Security Health Analytics custom module.

EXAMPLES
    To create a Security Health Analytics custom module for given organization
    123, run:

        $ gcloud scc custom-modules sha create \
            --organization=organizations/123 \
            --display-name="test_display_name" \
            --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.yaml \
            --project=PROJECT_ID

    To create a Security Health Analytics custom module for given folder 456,
    run:

        $ gcloud scc custom-modules sha create --folder=folders/456 \
            --display-name="test_display_name" \
            --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.yaml \
            --project=PROJECT_ID

    To create a Security Health Analytics custom module for given project 789,
    run:

        $ gcloud scc custom-modules sha create --project=PROJECT_ID/789 \
            --display-name="test_display_name" \
            --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.yaml

REQUIRED FLAGS
     --custom-config-from-file=PATH_TO_FILE
        Path to a YAML file that contains the configuration for the Security
        Health Analytics custom module. Use a full or relative path to a local
        file containing the value of custom_config.

     --display-name=DISPLAY_NAME
        Sets the display name of the Security Health Analytics custom module.
        This display name becomes the finding category for all findings that
        are returned by this custom module. The display name must be between 1
        and 128 characters, start with a lowercase letter, and contain
        alphanumeric characters or underscores only.

     --enablement-state=ENABLEMENT_STATE
        Sets the enablement state of the Security Health Analytics custom
        module. From the following list of possible enablement states, specify
        either enabled or disabled only. ENABLEMENT_STATE must be one of:
        disabled, enabled, enablement-state-unspecified, inherited.

OPTIONAL FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder where the Security Health Analytics custom module resides.
          Formatted as folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the Security Health Analytics custom module
          resides. Formatted as organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project where the Security Health Analytics
          custom module resides. Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha create
```

### gcloud scc custom-modules sha delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_MODULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha delete - delete a Security Health Analytics
        custom module

SYNOPSIS
    gcloud scc custom-modules sha delete CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Security Health Analytics custom module.

EXAMPLES
    To delete a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    organization 123, run:

        $ gcloud scc custom-modules sha delete CUSTOM_MODULE_ID \
            --organization=organizations/123 \
            --project=PROJECT_ID

    To delete a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    folder 456, run:

        $ gcloud scc custom-modules sha delete CUSTOM_MODULE_ID --folder=folders/456 \
            --project=PROJECT_ID

    To delete a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    project 789, run:

        $ gcloud scc custom-modules sha delete CUSTOM_MODULE_ID --project=PROJECT_ID/789

POSITIONAL ARGUMENTS
     CUSTOM_MODULE
        ID or the full resource name of the Security Health Analytics custom
        module. If you specify the full resource name, you do not need to
        specify the --organization, --folder, or --project flags.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder where the Security Health Analytics custom module resides.
          Formatted as folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the Security Health Analytics custom module
          resides. Formatted as organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project where the Security Health Analytics
          custom module resides. Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha delete
```

### gcloud scc custom-modules sha get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_MODULE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha get - get the details of a Security Health
        Analytics custom module

SYNOPSIS
    gcloud scc custom-modules sha get CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details of a Security Health Analytics custom module. It does not
    resolve INHERITED enablement states to ENABLED or DISABLED for modules
    created at ancestor levels. For example, if the module is enabled at the
    ancestor level, modules for all child resources will have the enablement
    state set to INHERITED. Use gcloud scc custom-modules sha get-effective to
    retrieve a custom module with its effective enablement state.

EXAMPLES
    To get the details of a Security Health Analytics custom module with ID
    123456 for organization 123, run:

        $ gcloud scc custom-modules sha get CUSTOM_MODULE_ID \
            --organization=organizations/123 \
            --project=PROJECT_ID

    To get the details of a Security Health Analytics custom module with ID
    123456 for folder 456, run:

        $ gcloud scc custom-modules sha get CUSTOM_MODULE_ID --folder=folders/456 \
            --project=PROJECT_ID

    To get the details of a Security Health Analytics custom module with ID
    123456 for project 789, run:

        $ gcloud scc custom-modules sha get CUSTOM_MODULE_ID --project=PROJECT_ID/789

POSITIONAL ARGUMENTS
     CUSTOM_MODULE
        ID or the full resource name of the Security Health Analytics custom
        module. If you specify the full resource name, you do not need to
        specify the --organization, --folder, or --project flags.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder from which to get the custom module details. Formatted as
          folders/456 or just 456.

       --organization=ORGANIZATION
          Organization from which to get the custom module details. Formatted
          as organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project from which to get the custom module
          details. Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha get
```

### gcloud scc custom-modules sha get-effective

```text
NAME
    gcloud scc custom-modules sha get-effective - get the details of a Security
        Health Analytics custom module with effective enablement state

SYNOPSIS
    gcloud scc custom-modules sha get-effective CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details of a Security Health Analytics custom module. For inherited
    custom modules, the get-effective command resolves INHERITED enablement
    states to ENABLED or DISABLED. For example, if an inherited custom module
    is enabled at the ancestor level, then the get-effective command displays
    the enablement state as ENABLED instead of INHERITED in a child folder or
    project.

EXAMPLES
    To get the details of a Security Health Analytics custom module 123456 with
    its effective enablement state from organization 123, run:

        $ gcloud scc custom-modules sha get-effective 123456 \
            --organization=organizations/123

    To get the details of a Security Health Analytics custom module 123456 with
    its effective enablement state from folder 456, run:

        $ gcloud scc custom-modules sha get-effective 123456 \
            --folder=folders/456

    To get the details of a Security Health Analytics custom module 123456 with
    its effective enablement state from project 789, run:

        $ gcloud scc custom-modules sha get-effective 123456 \
            --project=projects/789

POSITIONAL ARGUMENTS
     CUSTOM_MODULE
        ID or the full resource name of the effective Security Health Analytics
        custom module. If you specify the full resource name, you do not need
        to specify the --organization, --folder, or --project flags.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder from which to get the custom module details. Formatted as
          folders/456 or just 456.

       --organization=ORGANIZATION
          Organization from which to get the custom module details. Formatted
          as organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project from which to get the custom module
          details. Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha get-effective
```

### gcloud scc custom-modules sha list

Adapted (not in the official docs): in this help text, the `gcloud scc custom-modules sha list` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER`), using the first alternative of each required choice (`--folder=FOLDER`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha list - list the details of Security Health
        Analytics custom modules

SYNOPSIS
    gcloud scc custom-modules sha list
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of the resident and inherited Security Health Analytics
    custom modules for the specified folder or project. For an organization,
    this command lists only the custom modules that are created at the
    organization level. Custom modules created in child folders or projects are
    not included in the list. To list the resident custom modules and the
    modules that are created in child folders or projects, use gcloud scc
    custom-modules sha list-descendant.

EXAMPLES
    To list resident and inherited Security Health Analytics custom modules for
    organization 123, run:

        $ gcloud scc custom-modules sha list --organization=organizations/123

    To list resident and inherited Security Health Analytics custom modules for
    folder 456, run:

        $ gcloud scc custom-modules sha list --folder=folders/456

    To list resident and inherited Security Health Analytics custom modules for
    project 789, run:

        $ gcloud scc custom-modules sha list --folder=FOLDER --project=projects/789

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER
          Folder for listing the Security Health Analytics custom modules
          created at the current folder level and inherited modules from CRM
          ancestors. Formatted as folders/456 or just 456.

       --organization=ORGANIZATION
          Organization for listing the Security Health Analytics custom modules
          created at the organization level. Formatted as organizations/123 or
          just 123.

       --project=PROJECT
          ID or number of the project for listing the Security Health Analytics
          custom modules created at current project level and inherited modules
          from CRM ancestors. Formatted as projects/789 or just 789.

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
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha list
```

### gcloud scc custom-modules sha list-descendant

Adapted (not in the official docs): in this help text, the `gcloud scc custom-modules sha list-descendant` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER`), using the first alternative of each required choice (`--folder=FOLDER`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha list-descendant - list the details of the
        resident and descendant Security Health Analytics custom modules

SYNOPSIS
    gcloud scc custom-modules sha list-descendant
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of the resident and descendant Security Health Analytics
    custom modules for a specified organization or folder. For a project, this
    command lists only the custom modules that are created in the project.
    Modules created in a parent organization or folder are excluded from the
    list. To list the resident custom modules and the modules that are
    inherited from a parent organization and folder, use gcloud scc
    custom-modules sha list.

EXAMPLES
    To list resident and descendant Security Health Analytics custom modules
    for organization 123, run:

        $ gcloud scc custom-modules sha list-descendant \
            --organization=organizations/123

    To list resident and descendant Security Health Analytics custom modules
    for folder 456, run:

        $ gcloud scc custom-modules sha list-descendant --folder=folders/456

    To list resident and descendant Security Health Analytics custom modules
    for project 789, run:

        $ gcloud scc custom-modules sha list-descendant --folder=FOLDER --project=projects/789

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER
          Folder for listing the Security Health Analytics custom modules
          created at the current folder level and its child resources.
          Formatted as folders/456 or just 456.

       --organization=ORGANIZATION
          Organization for listing the Security Health Analytics custom modules
          created at the organization level and its child resources. Formatted
          as organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project for listing the Security Health Analytics
          custom modules at current project level. Formatted as projects/789 or
          just 789.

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
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha list-descendant
```

### gcloud scc custom-modules sha list-effective

Adapted (not in the official docs): in this help text, the `gcloud scc custom-modules sha list-effective` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER`), using the first alternative of each required choice (`--folder=FOLDER`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha list-effective - list the details of Security
        Health Analytics custom modules with effective enablement states

SYNOPSIS
    gcloud scc custom-modules sha list-effective
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of resident and inherited Security Health Analytics custom
    modules for the specified folder or project with their effective enablement
    states. For an organization, this command lists only the custom modules
    that are created at the organization level. Custom modules created in child
    folders or projects are not included in the list.

EXAMPLES
    To list resident and inherited Security Health Analytics custom modules
    with effective enablement states for organization 123, run:

        $ gcloud scc custom-modules sha list-effective \
            --organization=organizations/123

    To list resident and inherited effective Security Health Analytics custom
    modules with effective enablement states for folder 456, run:

        $ gcloud scc custom-modules sha list-effective --folder=folders/456

    To list resident and inherited effective Security Health Analytics custom
    modules with effective enablement states for project 789, run:

        $ gcloud scc custom-modules sha list-effective --folder=FOLDER --project=projects/789

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER
          Folder for listing the effective Security Health Analytics custom
          modules created at the current folder level and inherited modules
          from CRM ancestors. Formatted as folders/456 or just 456.

       --organization=ORGANIZATION
          Organization for listing the effective Security Health Analytics
          custom modules created at the organization level. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project for listing the effective Security Health
          Analytics custom modules for the current project level and inherited
          modules from CRM ancestors. Formatted as projects/789 or just 789.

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
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha list-effective
```

### gcloud scc custom-modules sha simulate

Adapted (not in the official docs): in this help text, the `simulate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha simulate - validates a Security Health
        Analytics custom module

SYNOPSIS
    gcloud scc custom-modules sha simulate
        --custom-config-from-file=PATH_TO_FILE
        --resource-from-file=PATH_TO_FILE
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Validates a given Security Health Analytics custom module and resource.

EXAMPLES
    To validate a Security Health Analytics custom module against a custom
    resource for organization 123, run:

        $ gcloud scc custom-modules sha simulate \
            --organization=organizations/123 \
            --custom-config-from-file=/tmp/custom_config.yaml \
            --resource-from-file=/tmp/resource.yaml \
            --project=PROJECT_ID

    To validate a Security Health Analytics custom module against a custom
    resource for folder 456, run:

        $ gcloud scc custom-modules sha simulate --folder=folders/456 \
            --custom-config-from-file=/tmp/custom_config.yaml \
            --resource-from-file=/tmp/resource.yaml \
            --project=PROJECT_ID

    To validate a Security Health Analytics custom module against a custom
    resource for project 789, run:

        $ gcloud scc custom-modules sha simulate --project=PROJECT_ID/789 \
            --custom-config-from-file=/tmp/custom_config.yaml \
            --resource-from-file=/tmp/resource.yaml

REQUIRED FLAGS
     --custom-config-from-file=PATH_TO_FILE
        Path to a YAML file that contains the configuration for the Security
        Health Analytics custom module. Use a full or relative path to a local
        file containing the value of custom_config.

     --resource-from-file=PATH_TO_FILE
        Path to a YAML file that contains the resource data to validate the
        Security Health Analytics custom module against. Use a full or relative
        path to a local file containing the value of resource.

     Exactly one of these must be specified:

       --folder=FOLDER
          Folder that will own the Security Health Analytics custom module.
          Formatted as folders/456 or just 456.

       --organization=ORGANIZATION
          Organization that will own the Security Health Analytics custom
          module. Formatted as organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project that will own the Security Health
          Analytics custom module. Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha simulate
```

### gcloud scc custom-modules sha update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_MODULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc custom-modules sha update - update a Security Health Analytics
        custom module

SYNOPSIS
    gcloud scc custom-modules sha update CUSTOM_MODULE
        [--custom-config-from-file=PATH_TO_FILE]
        [--enablement-state=ENABLEMENT_STATE] [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Security Health Analytics custom module.

EXAMPLES
    To update a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    organization 123, run:

        $ gcloud scc custom-modules sha update CUSTOM_MODULE_ID \
            --organization=organizations/123 --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.yaml \
            --project=PROJECT_ID

    To update a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    folder 456, run:

        $ gcloud scc custom-modules sha update CUSTOM_MODULE_ID --folder=folders/456 \
            --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.yaml \
            --project=PROJECT_ID

    To update a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    project 789, run:

        $ gcloud scc custom-modules sha update CUSTOM_MODULE_ID \
            --project=PROJECT_ID/789 --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.yaml

POSITIONAL ARGUMENTS
     CUSTOM_MODULE
        ID or the full resource name of the Security Health Analytics custom
        module. If you specify the full resource name, you do not need to
        specify the --organization, --folder, or --project flags.

FLAGS
     --custom-config-from-file=PATH_TO_FILE
        Path to a YAML file that contains the configuration for the Security
        Health Analytics custom module. Use a full or relative path to a local
        file containing the value of custom_config.

     --enablement-state=ENABLEMENT_STATE
        Sets the enablement state of the Security Health Analytics custom
        module. From the following list of possible enablement states, specify
        either enabled, disabled or inherited only. ENABLEMENT_STATE must be
        one of: disabled, enabled, enablement-state-unspecified, inherited.

     --update-mask=UPDATE_MASK
        Optional: If left unspecified (default), an update-mask is
        automatically created using the flags specified in the command and only
        those values are updated.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the Security Health Analytics custom module resides.
          Formatted as folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the Security Health Analytics custom module
          resides. Formatted as organizations/123 or just 123.

       --project=PROJECT
          ID or number of the project where the Security Health Analytics
          custom module resides. Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securitycenter/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc custom-modules sha update
```

### gcloud alpha scc custom-modules sha create

```text
NAME
    gcloud alpha scc custom-modules sha create - create a Security Health
        Analytics custom module

SYNOPSIS
    gcloud alpha scc custom-modules sha create
        --custom-config-from-file=PATH_TO_FILE --display-name=DISPLAY_NAME
        --enablement-state=ENABLEMENT_STATE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha delete

```text
NAME
    gcloud alpha scc custom-modules sha delete - delete a Security Health
        Analytics custom module

SYNOPSIS
    gcloud alpha scc custom-modules sha delete CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha get

```text
NAME
    gcloud alpha scc custom-modules sha get - get the details of a Security
        Health Analytics custom module

SYNOPSIS
    gcloud alpha scc custom-modules sha get CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha get-effective

```text
NAME
    gcloud alpha scc custom-modules sha get-effective - get the details of a
        Security Health Analytics custom module with effective enablement state

SYNOPSIS
    gcloud alpha scc custom-modules sha get-effective CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha list

```text
NAME
    gcloud alpha scc custom-modules sha list - list the details of Security
        Health Analytics custom modules

SYNOPSIS
    gcloud alpha scc custom-modules sha list
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha list-descendant

```text
NAME
    gcloud alpha scc custom-modules sha list-descendant - list the details of
        the resident and descendant Security Health Analytics custom modules

SYNOPSIS
    gcloud alpha scc custom-modules sha list-descendant
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha list-effective

```text
NAME
    gcloud alpha scc custom-modules sha list-effective - list the details of
        Security Health Analytics custom modules with effective enablement
        states

SYNOPSIS
    gcloud alpha scc custom-modules sha list-effective
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha simulate

```text
NAME
    gcloud alpha scc custom-modules sha simulate - validates a Security Health
        Analytics custom module

SYNOPSIS
    gcloud alpha scc custom-modules sha simulate
        --custom-config-from-file=PATH_TO_FILE
        --resource-from-file=PATH_TO_FILE
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc custom-modules sha test

Adapted (not in the official docs): in this help text, the `test` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_MODULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc custom-modules sha test - test a Security Health Analytics
        custom module

SYNOPSIS
    gcloud alpha scc custom-modules sha test CUSTOM_MODULE
        --test-data-from-file=PATH_TO_FILE
        [--custom-config-from-file=PATH_TO_FILE] [--display-name=DISPLAY_NAME]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    organization 123, run:

        $ gcloud alpha scc custom-modules sha test CUSTOM_MODULE_ID \
            --organization=organizations/123 \
            --display-name="test_display_name" \
            --custom-config-from-file=/tmp/custom_config.yaml \
            --test-data-from-file=/tmp/test_data.yaml \
            --project=PROJECT_ID

    To test a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for folder
    456, run:

        $ gcloud alpha scc custom-modules sha test CUSTOM_MODULE_ID \
            --folder=folders/456 --display-name="test_display_name" \
            --custom-config-from-file=/tmp/custom_config.yaml \
            --test-data-from-file=/tmp/test_data.yaml \
            --project=PROJECT_ID

    To test a Security Health Analytics custom module with ID CUSTOM_MODULE_ID for
    project 789, run:

        $ gcloud alpha scc custom-modules sha test CUSTOM_MODULE_ID \
            --project=PROJECT_ID/789 --display-name="test_display_name" \
            --custom-config-from-file=/tmp/custom_config.yaml \
            --test-data-from-file=/tmp/test_data.yaml
```

### gcloud alpha scc custom-modules sha update

```text
NAME
    gcloud alpha scc custom-modules sha update - update a Security Health
        Analytics custom module

SYNOPSIS
    gcloud alpha scc custom-modules sha update CUSTOM_MODULE
        [--custom-config-from-file=PATH_TO_FILE]
        [--enablement-state=ENABLEMENT_STATE] [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc custom-modules sha create` | `--custom-config-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a YAML file that contains the configuration for the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Sets the display name of the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha create` | `--enablement-state=ENABLEMENT_STATE` | REQUIRED FLAGS | Sets the enablement state of the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha create` | `--folder=FOLDER` | OPTIONAL FLAGS | Folder where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha create` | `--project=PROJECT` | OPTIONAL FLAGS | ID or number of the project where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha delete` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha delete` | `--folder=FOLDER` | FLAGS | Folder where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha delete` | `--organization=ORGANIZATION` | FLAGS | Organization where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha delete` | `--project=PROJECT` | FLAGS | ID or number of the project where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha get` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha get` | `--folder=FOLDER` | FLAGS | Folder from which to get the custom module details. |
| `gcloud scc custom-modules sha get` | `--organization=ORGANIZATION` | FLAGS | Organization from which to get the custom module details. |
| `gcloud scc custom-modules sha get` | `--project=PROJECT` | FLAGS | ID or number of the project from which to get the custom module details. |
| `gcloud scc custom-modules sha get-effective` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the effective Security Health Analytics custom module. |
| `gcloud scc custom-modules sha get-effective` | `--folder=FOLDER` | FLAGS | Folder from which to get the custom module details. |
| `gcloud scc custom-modules sha get-effective` | `--organization=ORGANIZATION` | FLAGS | Organization from which to get the custom module details. |
| `gcloud scc custom-modules sha get-effective` | `--project=PROJECT` | FLAGS | ID or number of the project from which to get the custom module details. |
| `gcloud scc custom-modules sha list` | `--folder=FOLDER` | REQUIRED FLAGS | Folder for listing the Security Health Analytics custom modules created at the current folder level and inherited modules from CRM ancestors. |
| `gcloud scc custom-modules sha list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization for listing the Security Health Analytics custom modules created at the organization level. |
| `gcloud scc custom-modules sha list` | `--project=PROJECT` | REQUIRED FLAGS | ID or number of the project for listing the Security Health Analytics custom modules created at current project level and inherited modules from CRM ancestors. |
| `gcloud scc custom-modules sha list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc custom-modules sha list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc custom-modules sha list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc custom-modules sha list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc custom-modules sha list-descendant` | `--folder=FOLDER` | REQUIRED FLAGS | Folder for listing the Security Health Analytics custom modules created at the current folder level and its child resources. |
| `gcloud scc custom-modules sha list-descendant` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization for listing the Security Health Analytics custom modules created at the organization level and its child resources. |
| `gcloud scc custom-modules sha list-descendant` | `--project=PROJECT` | REQUIRED FLAGS | ID or number of the project for listing the Security Health Analytics custom modules at current project level. |
| `gcloud scc custom-modules sha list-descendant` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc custom-modules sha list-descendant` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc custom-modules sha list-descendant` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc custom-modules sha list-descendant` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc custom-modules sha list-effective` | `--folder=FOLDER` | REQUIRED FLAGS | Folder for listing the effective Security Health Analytics custom modules created at the current folder level and inherited modules from CRM ancestors. |
| `gcloud scc custom-modules sha list-effective` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization for listing the effective Security Health Analytics custom modules created at the organization level. |
| `gcloud scc custom-modules sha list-effective` | `--project=PROJECT` | REQUIRED FLAGS | ID or number of the project for listing the effective Security Health Analytics custom modules for the current project level and inherited modules from CRM ancestors. |
| `gcloud scc custom-modules sha list-effective` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc custom-modules sha list-effective` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc custom-modules sha list-effective` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc custom-modules sha list-effective` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc custom-modules sha simulate` | `--custom-config-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a YAML file that contains the configuration for the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha simulate` | `--resource-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a YAML file that contains the resource data to validate the Security Health Analytics custom module against. |
| `gcloud scc custom-modules sha simulate` | `--folder=FOLDER` | REQUIRED FLAGS | Folder that will own the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha simulate` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization that will own the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha simulate` | `--project=PROJECT` | REQUIRED FLAGS | ID or number of the project that will own the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha update` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha update` | `--custom-config-from-file=PATH_TO_FILE` | FLAGS | Path to a YAML file that contains the configuration for the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha update` | `--enablement-state=ENABLEMENT_STATE` | FLAGS | Sets the enablement state of the Security Health Analytics custom module. |
| `gcloud scc custom-modules sha update` | `--update-mask=UPDATE_MASK` | FLAGS | Optional: If left unspecified (default), an update-mask is automatically created using the flags specified in the command and only those values are updated. |
| `gcloud scc custom-modules sha update` | `--folder=FOLDER` | FLAGS | Folder where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha update` | `--organization=ORGANIZATION` | FLAGS | Organization where the Security Health Analytics custom module resides. |
| `gcloud scc custom-modules sha update` | `--project=PROJECT` | FLAGS | ID or number of the project where the Security Health Analytics custom module resides. |
| `gcloud alpha scc custom-modules sha test` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the Security Health Analytics custom module. |
| `gcloud alpha scc custom-modules sha test` | `--test-data-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a YAML file that contains the resource data to test the Security Health Analytics custom module against. |
| `gcloud alpha scc custom-modules sha test` | `--custom-config-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a YAML file that contains the configuration for the Security Health Analytics custom module. |
| `gcloud alpha scc custom-modules sha test` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Sets the display name of the Security Health Analytics custom module. |
| `gcloud alpha scc custom-modules sha test` | `--folder=FOLDER` | OPTIONAL FLAGS | Folder where the Security Health Analytics custom module resides. |
| `gcloud alpha scc custom-modules sha test` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization where the Security Health Analytics custom module resides. |
| `gcloud alpha scc custom-modules sha test` | `--project=PROJECT` | OPTIONAL FLAGS | ID or number of the project where the Security Health Analytics custom module resides. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `get` / `simulate` / `test` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`CUSTOM_MODULE_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud scc custom-modules sha list` (added: `--folder=FOLDER`); `gcloud scc custom-modules sha list-descendant` (added: `--folder=FOLDER`); `gcloud scc custom-modules sha list-effective` (added: `--folder=FOLDER`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders. Replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc custom-modules sha list` requires one of 3 alternatives; the example uses the first one listed (`--folder=FOLDER`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc custom-modules sha list-descendant` requires one of 3 alternatives; the example uses the first one listed (`--folder=FOLDER`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc custom-modules sha list-effective` requires one of 3 alternatives; the example uses the first one listed (`--folder=FOLDER`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/custom-modules/sha (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
