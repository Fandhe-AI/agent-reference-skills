---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/manage/custom-modules/etd
---

# gcloud scc manage custom-modules etd

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc manage custom-modules etd create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd create - create an Event Threat
        Detection custom module

SYNOPSIS
    gcloud scc manage custom-modules etd create
        --custom-config-file=CUSTOM_CONFIG --display-name=DISPLAY-NAME
        --enablement-state=ENABLEMENT_STATE --module-type=MODULE_TYPE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--validate-only]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an Event Threat Detection custom module for organization 123,
    run:

        $ gcloud scc manage custom-modules etd create \
            --organization=organizations/123 \
            --display-name="test_display_name" \
            --module-type="CONFIGURABLE_BAD_IP" \
            --enablement-state="ENABLED" --custom-config-file=config.json \
            --project=PROJECT_ID

REQUIRED FLAGS
     --custom-config-file=CUSTOM_CONFIG
        Path to a JSON custom configuration file of the ETD custom module. Use
        a full or relative path to a local file containing the value of
        custom_config_file.

     --display-name=DISPLAY-NAME
        The display name of the custom module.

     --enablement-state=ENABLEMENT_STATE
        Sets the enablement state of the Event Threat Detection custom module.
        Valid options are ENABLED, DISABLED, OR INHERITED.

     --module-type=MODULE_TYPE
        Type of the custom module. For a list of valid module types please
        visit
        https://cloud.google.com/security-command-center/docs/custom-modules-etd-overview#custom_modules_and_templates.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

OPTIONAL FLAGS
     --validate-only
        If present, the request is validated (including IAM checks) but no
        action is taken.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd create
```

### gcloud scc manage custom-modules etd delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODULE_ID_OR_NAME_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd delete - delete an Event Threat
        Detection custom module

SYNOPSIS
    gcloud scc manage custom-modules etd delete MODULE_ID_OR_NAME
        [--validate-only]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Event Threat Detection custom module. User specifies the custom
    module as well as the parent of the module to delete. A validation_only
    flag is optional. When set to true only validations (including IAM checks)
    will done for the request (module will not be deleted).

EXAMPLES
    To delete an Event Threat Detection custom module with ID MODULE_ID_OR_NAME_ID for
    organization 123, run:

        $ gcloud scc manage custom-modules etd delete MODULE_ID_OR_NAME_ID \
            --organization=123 \
            --project=PROJECT_ID

    To delete a Event Threat Detection custom module with ID MODULE_ID_OR_NAME_ID for folder
    456, run:

        $ gcloud scc manage custom-modules etd delete MODULE_ID_OR_NAME_ID --folder=456 \
            --project=PROJECT_ID

    To delete a Event Threat Detection custom module with ID MODULE_ID_OR_NAME_ID for project
    789, run:

        $ gcloud scc manage custom-modules etd delete MODULE_ID_OR_NAME_ID --project=789

    You can also specify the parent more generally:

        $ gcloud scc manage custom-modules etd delete MODULE_ID_OR_NAME_ID \
            --parent=organizations/123 \
            --project=PROJECT_ID

    Or just specify the fully qualified module name:

        $ gcloud scc manage custom-modules etd delete \
            organizations/123/locations/global/eventThreatDetectionCustomModules/123456 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MODULE_ID_OR_NAME
        The custom module ID or name. The expected format is
        {parent}/[locations/global]/eventThreatDetectionCustomModules/{module_id}
        or just {module_id}. Where module_id is a numeric identifier 1-20
        characters in length. Parent is of the form organizations/{id},
        projects/{id or name}, folders/{id}.

FLAGS
     --validate-only
        If present, the request is validated (including IAM checks) but no
        action is taken.

     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd delete
```

### gcloud scc manage custom-modules etd describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODULE_ID_OR_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd describe - get the details of a Event
        Threat Detection custom module

SYNOPSIS
    gcloud scc manage custom-modules etd describe MODULE_ID_OR_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details of a Event Threat Detection custom module. It does not
    resolve INHERITED enablement states to ENABLED or DISABLED for modules
    created at ancestor levels. For example, if the module is enabled at the
    ancestor level, modules for all child resources will have the enablement
    state set to INHERITED. Use gcloud scc manage custom-modules etd
    get-effective to retrieve a custom module with its effective enablement
    state.

EXAMPLES
    To get the details of a Event Threat Detection custom module with ID MODULE_ID_OR_NAME_ID
    for organization 123, run:

        $ gcloud scc manage custom-modules etd describe MODULE_ID_OR_NAME_ID \
            --organization=123 \
            --project=PROJECT_ID

    To get the details of a Event Threat Detection custom module with ID MODULE_ID_OR_NAME_ID
    for folder 456, run:

        $ gcloud scc manage custom-modules etd describe MODULE_ID_OR_NAME_ID --folder=456 \
            --project=PROJECT_ID

    To get the details of a Event Threat Detection custom module with ID MODULE_ID_OR_NAME_ID
    for project 789, run:

        $ gcloud scc manage custom-modules etd describe MODULE_ID_OR_NAME_ID --project=789

    You can also specify the parent more generally:

        $ gcloud scc manage custom-modules etd describe MODULE_ID_OR_NAME_ID \
            --parent=organizations/123 \
            --project=PROJECT_ID

    Or just specify the fully qualified module name:

        $ gcloud scc manage custom-modules etd describe \
            organizations/123/locations/global/eventThreatDetectionCustomModules/123456 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MODULE_ID_OR_NAME
        The custom module ID or name. The expected format is
        {parent}/[locations/global]/eventThreatDetectionCustomModules/{module_id}
        or just {module_id}. Where module_id is a numeric identifier 1-20
        characters in length. Parent is of the form organizations/{id},
        projects/{id or name}, folders/{id}.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd describe
```

### gcloud scc manage custom-modules etd describe-effective

Adapted (not in the official docs): in this help text, the `describe-effective` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODULE_ID_OR_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd describe-effective - get the effective
        details of a Event Threat Detection effective custom module

SYNOPSIS
    gcloud scc manage custom-modules etd describe-effective MODULE_ID_OR_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the effective details of a Event Threat Detection effective custom
    module. It retrieves a custom module with its effective enablement state.

EXAMPLES
    To get the effective details of a Event Threat Detection custom module with
    ID MODULE_ID_OR_NAME_ID for organization 123, run:

        $ gcloud scc manage custom-modules etd describe-effective MODULE_ID_OR_NAME_ID \
            --organization=123 \
            --project=PROJECT_ID

    To get the effective details of a Event Threat Detection custom module with
    ID MODULE_ID_OR_NAME_ID for folder 456, run:

        $ gcloud scc manage custom-modules etd describe-effective MODULE_ID_OR_NAME_ID \
            --folder=456 \
            --project=PROJECT_ID

    To get the effective details of a Event Threat Detection custom module with
    ID MODULE_ID_OR_NAME_ID for project 789, run:

        $ gcloud scc manage custom-modules etd describe-effective MODULE_ID_OR_NAME_ID \
            --project=789

    You can also specify the parent more generally:

        $ gcloud scc manage custom-modules etd describe-effective MODULE_ID_OR_NAME_ID \
            --parent=organizations/123 \
            --project=PROJECT_ID

    Or just specify the fully qualified module name:

        $ gcloud scc manage custom-modules etd describe-effective \
            organizations/123/locations/global/effectiveEventThreatDetectionCustomModules/123456 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MODULE_ID_OR_NAME
        The custom module ID or name. The expected format is
        {parent}/[locations/global]/effectiveEventThreatDetectionCustomModules/{module_id}
        or just {module_id}. Where module_id is a numeric identifier 1-20
        characters in length. Parent is of the form organizations/{id},
        projects/{id or name}, folders/{id}.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd describe-effective
```

### gcloud scc manage custom-modules etd list

Adapted (not in the official docs): in this help text, the `gcloud scc manage custom-modules etd list` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER_ID`), using the first alternative of each required choice (`--folder=FOLDER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd list - list details of resident and
        inherited Event Threat Detection Custom Modules

SYNOPSIS
    gcloud scc manage custom-modules etd list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of the resident and inherited Event Threat Detection
    custom modules for the specified folder or project. For an organization,
    this command lists only the custom modules that are created at the
    organization level. Custom modules created in child folders or projects are
    not included in the list. To list the resident custom modules and the
    modules that are created in child folders or projects, use gcloud scc
    manage custom-modules etd list-descendant.

EXAMPLES
    To list resident and inherited Event Threat Detection custom modules for
    organization 123, run:

        $ gcloud scc manage custom-modules etd list \
            --organization=organizations/123

    To list resident and inherited Event Threat Detection custom modules for
    folder 456, run:

        $ gcloud scc manage custom-modules etd list --folder=folders/456

    To list resident and inherited Event Threat Detection custom modules for
    project 789, run:

        $ gcloud scc manage custom-modules etd list --folder=FOLDER_ID --project=projects/789

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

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

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd list
```

### gcloud scc manage custom-modules etd list-descendant

Adapted (not in the official docs): in this help text, the `gcloud scc manage custom-modules etd list-descendant` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER_ID`), using the first alternative of each required choice (`--folder=FOLDER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd list-descendant - list the details of
        the resident and descendant Event Threat Detection custom modules

SYNOPSIS
    gcloud scc manage custom-modules etd list-descendant
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of the resident and descendant Event Threat Detection
    custom modules for a specified organization or folder. For a project, this
    command lists only the custom modules that are created in the project.
    Modules created in a parent organization or folder are excluded from the
    list. To list the resident custom modules and the modules that are
    inherited from a parent organization and folder, use gcloud scc manage
    custom-modules etd list.

EXAMPLES
    To list resident and descendant Event Threat Detection custom modules for
    organization 123, run:

        $ gcloud scc manage custom-modules etd list-descendant \
            --organization=organizations/123

    To list resident and descendant Event Threat Detection custom modules for
    folder 456, run:

        $ gcloud scc manage custom-modules etd list-descendant \
            --folder=folders/456

    To list resident and descendant Event Threat Detection custom modules for
    project 789, run:

        $ gcloud scc manage custom-modules etd list-descendant --folder=FOLDER_ID --project=projects/789

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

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

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd list-descendant
```

### gcloud scc manage custom-modules etd list-effective

Adapted (not in the official docs): in this help text, the `gcloud scc manage custom-modules etd list-effective` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER_ID`), using the first alternative of each required choice (`--folder=FOLDER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd list-effective - list the details of
        an Event Threat Detection effective custom module

SYNOPSIS
    gcloud scc manage custom-modules etd list-effective
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of resident and inherited Event Threat Detection custom
    modules for the specified folder or project with their effective enablement
    states. For an organization, this command lists only the custom modules
    that are created at the organization level. Custom modules created in child
    folders or projects are not included in the list.

EXAMPLES
    To list resident and inherited Event Threat Detection custom modules with
    effective enablement states for organization 123, run:

        $ gcloud scc manage custom-modules etd list-effective \
            --organization=organizations/123

    To list resident and inherited effective Event Threat Detection custom
    modules with effective enablement states for folder 456, run:

        $ gcloud scc manage custom-modules etd list-effective \
            --folder=folders/456

    To list resident and inherited effective Event Threat Detection custom
    modules with effective enablement states for project 789, run:

        $ gcloud scc manage custom-modules etd list-effective --folder=FOLDER_ID --project=projects/789

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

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

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd list-effective
```

### gcloud scc manage custom-modules etd update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODULE_ID_OR_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage custom-modules etd update - update an Event Threat
        Detection custom module

SYNOPSIS
    gcloud scc manage custom-modules etd update MODULE_ID_OR_NAME
        (--custom-config-file=PATH_TO_FILE --enablement-state=ENABLEMENT_STATE)
        [--validate-only]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update an Event Threat Detection custom module with ID MODULE_ID_OR_NAME_ID for
    organization 123, run:

        $ gcloud scc manage custom-modules etd update MODULE_ID_OR_NAME_ID \
          --organization=organizations/123 --enablement-state="ENABLED" \
          --custom-config-file=custom_config.json \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MODULE_ID_OR_NAME
        The custom module ID or name. The expected format is
        {parent}/[locations/global]/eventThreatDetectionCustomModules/{module_id}
        or just {module_id}. Where module_id is a numeric identifier 1-20
        characters in length. Parent is of the form organizations/{id},
        projects/{id or name}, folders/{id}.

REQUIRED FLAGS
     At least one of these must be specified:

       --custom-config-file=PATH_TO_FILE
          Path to a JSON file that contains the custom config to set for the
          module. Use a full or relative path to a local file containing the
          value of custom_config_file.

       --enablement-state=ENABLEMENT_STATE
          Sets the enablement state of the Event Threat Detection custom
          module. Valid options are ENABLED, DISABLED, OR INHERITED.

OPTIONAL FLAGS
     --validate-only
        If present, the request is validated (including IAM checks) but no
        action is taken.

     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd update
```

### gcloud scc manage custom-modules etd validate

```text
NAME
    gcloud scc manage custom-modules etd validate - command to validate an ETD
        custom module

SYNOPSIS
    gcloud scc manage custom-modules etd validate
        --custom-config-file=CUSTOM_CONFIG --module-type=MODULE_TYPE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To validate an Event Threat Detection custom module 'config.json' with a
    module type 'CONFIGURABLE_BAD_IP', run:

        $ gcloud scc manage custom-modules etd validate \
            --organization=organizations/252600681248 \
            --custom-config-file=config.json \
            --module-type=CONFIGURABLE_BAD_IP

    You can also specify the parent more generally:

        $ gcloud scc manage custom-modules etd validate \
            --parent=organizations/252600681248 \
            --custom-config-file=config.json \
            --module-type=CONFIGURABLE_BAD_IP

REQUIRED FLAGS
     --custom-config-file=CUSTOM_CONFIG
        Path to a JSON custom configuration file of the ETD custom module. Use
        a full or relative path to a local file containing the value of
        custom_config_file.

     --module-type=MODULE_TYPE
        Type of the custom module. For a list of valid module types please
        visit
        https://cloud.google.com/security-command-center/docs/custom-modules-etd-overview#custom_modules_and_templates.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha scc manage custom-modules etd validate
```

### gcloud alpha scc manage custom-modules etd create

```text
NAME
    gcloud alpha scc manage custom-modules etd create - create an Event Threat
        Detection custom module

SYNOPSIS
    gcloud alpha scc manage custom-modules etd create
        --custom-config-file=CUSTOM_CONFIG --display-name=DISPLAY-NAME
        --enablement-state=ENABLEMENT_STATE --module-type=MODULE_TYPE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd delete

```text
NAME
    gcloud alpha scc manage custom-modules etd delete - delete an Event Threat
        Detection custom module

SYNOPSIS
    gcloud alpha scc manage custom-modules etd delete MODULE_ID_OR_NAME
        [--validate-only]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd describe

```text
NAME
    gcloud alpha scc manage custom-modules etd describe - get the details of a
        Event Threat Detection custom module

SYNOPSIS
    gcloud alpha scc manage custom-modules etd describe MODULE_ID_OR_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd describe-effective

```text
NAME
    gcloud alpha scc manage custom-modules etd describe-effective - get the
        effective details of a Event Threat Detection effective custom module

SYNOPSIS
    gcloud alpha scc manage custom-modules etd describe-effective
        MODULE_ID_OR_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd list

```text
NAME
    gcloud alpha scc manage custom-modules etd list - list details of resident
        and inherited Event Threat Detection Custom Modules

SYNOPSIS
    gcloud alpha scc manage custom-modules etd list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd list-descendant

```text
NAME
    gcloud alpha scc manage custom-modules etd list-descendant - list the
        details of the resident and descendant Event Threat Detection custom
        modules

SYNOPSIS
    gcloud alpha scc manage custom-modules etd list-descendant
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd list-effective

```text
NAME
    gcloud alpha scc manage custom-modules etd list-effective - list the
        details of an Event Threat Detection effective custom module

SYNOPSIS
    gcloud alpha scc manage custom-modules etd list-effective
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd update

```text
NAME
    gcloud alpha scc manage custom-modules etd update - update an Event Threat
        Detection custom module

SYNOPSIS
    gcloud alpha scc manage custom-modules etd update MODULE_ID_OR_NAME
        (--custom-config-file=PATH_TO_FILE --enablement-state=ENABLEMENT_STATE)
        [--validate-only]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc manage custom-modules etd validate

```text
NAME
    gcloud alpha scc manage custom-modules etd validate - command to validate
        an ETD custom module

SYNOPSIS
    gcloud alpha scc manage custom-modules etd validate
        --custom-config-file=CUSTOM_CONFIG --module-type=MODULE_TYPE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc manage custom-modules etd create` | `--custom-config-file=CUSTOM_CONFIG` | REQUIRED FLAGS | Path to a JSON custom configuration file of the ETD custom module. |
| `gcloud scc manage custom-modules etd create` | `--display-name=DISPLAY-NAME` | REQUIRED FLAGS | The display name of the custom module. |
| `gcloud scc manage custom-modules etd create` | `--enablement-state=ENABLEMENT_STATE` | REQUIRED FLAGS | Sets the enablement state of the Event Threat Detection custom module. |
| `gcloud scc manage custom-modules etd create` | `--module-type=MODULE_TYPE` | REQUIRED FLAGS | Type of the custom module. |
| `gcloud scc manage custom-modules etd create` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd create` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd create` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd create` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd create` | `--validate-only` | OPTIONAL FLAGS | If present, the request is validated (including IAM checks) but no action is taken. |
| `gcloud scc manage custom-modules etd delete` | `MODULE_ID_OR_NAME` | POSITIONAL ARGUMENTS | The custom module ID or name. |
| `gcloud scc manage custom-modules etd delete` | `--validate-only` | FLAGS | If present, the request is validated (including IAM checks) but no action is taken. |
| `gcloud scc manage custom-modules etd delete` | `--folder=FOLDER_ID` | FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd delete` | `--organization=ORGANIZATION_ID` | FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd delete` | `--parent=PARENT` | FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd delete` | `--project=PROJECT_ID_OR_NUMBER` | FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd describe` | `MODULE_ID_OR_NAME` | POSITIONAL ARGUMENTS | The custom module ID or name. |
| `gcloud scc manage custom-modules etd describe` | `--folder=FOLDER_ID` | FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd describe` | `--organization=ORGANIZATION_ID` | FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd describe` | `--parent=PARENT` | FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd describe` | `--project=PROJECT_ID_OR_NUMBER` | FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd describe-effective` | `MODULE_ID_OR_NAME` | POSITIONAL ARGUMENTS | The custom module ID or name. |
| `gcloud scc manage custom-modules etd describe-effective` | `--folder=FOLDER_ID` | FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd describe-effective` | `--organization=ORGANIZATION_ID` | FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd describe-effective` | `--parent=PARENT` | FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd describe-effective` | `--project=PROJECT_ID_OR_NUMBER` | FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd list` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd list` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc manage custom-modules etd list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc manage custom-modules etd list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc manage custom-modules etd list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc manage custom-modules etd list-descendant` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd list-descendant` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd list-descendant` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd list-descendant` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd list-descendant` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc manage custom-modules etd list-descendant` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc manage custom-modules etd list-descendant` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc manage custom-modules etd list-descendant` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc manage custom-modules etd list-effective` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd list-effective` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd list-effective` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd list-effective` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd list-effective` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc manage custom-modules etd list-effective` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc manage custom-modules etd list-effective` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc manage custom-modules etd list-effective` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc manage custom-modules etd update` | `MODULE_ID_OR_NAME` | POSITIONAL ARGUMENTS | The custom module ID or name. |
| `gcloud scc manage custom-modules etd update` | `--custom-config-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a JSON file that contains the custom config to set for the module. |
| `gcloud scc manage custom-modules etd update` | `--enablement-state=ENABLEMENT_STATE` | REQUIRED FLAGS | Sets the enablement state of the Event Threat Detection custom module. |
| `gcloud scc manage custom-modules etd update` | `--validate-only` | OPTIONAL FLAGS | If present, the request is validated (including IAM checks) but no action is taken. |
| `gcloud scc manage custom-modules etd update` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd update` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd update` | `--parent=PARENT` | OPTIONAL FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd update` | `--project=PROJECT_ID_OR_NUMBER` | OPTIONAL FLAGS | Project associated with the custom module. |
| `gcloud scc manage custom-modules etd validate` | `--custom-config-file=CUSTOM_CONFIG` | REQUIRED FLAGS | Path to a JSON custom configuration file of the ETD custom module. |
| `gcloud scc manage custom-modules etd validate` | `--module-type=MODULE_TYPE` | REQUIRED FLAGS | Type of the custom module. |
| `gcloud scc manage custom-modules etd validate` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder associated with the custom module. |
| `gcloud scc manage custom-modules etd validate` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the custom module. |
| `gcloud scc manage custom-modules etd validate` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the custom module. |
| `gcloud scc manage custom-modules etd validate` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the custom module. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`MODULE_ID_OR_NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud scc manage custom-modules etd list` (added: `--folder=FOLDER_ID`); `gcloud scc manage custom-modules etd list-descendant` (added: `--folder=FOLDER_ID`); `gcloud scc manage custom-modules etd list-effective` (added: `--folder=FOLDER_ID`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders. Replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc manage custom-modules etd list` requires one of 4 alternatives; the example uses the first one listed (`--folder=FOLDER_ID`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc manage custom-modules etd list-descendant` requires one of 4 alternatives; the example uses the first one listed (`--folder=FOLDER_ID`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc manage custom-modules etd list-effective` requires one of 4 alternatives; the example uses the first one listed (`--folder=FOLDER_ID`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `describe-effective` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs (the help text above is verbatim): the `describe` description says to use "gcloud scc manage custom-modules etd get-effective" to retrieve a custom module with its effective enablement state, but this group has no `get-effective` command; the command on this page that does this is `gcloud scc manage custom-modules etd describe-effective` (`get-effective` is a command of the separate `gcloud scc custom-modules sha` and `gcloud alpha scc custom-modules etd` groups).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/manage/custom-modules/etd (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
