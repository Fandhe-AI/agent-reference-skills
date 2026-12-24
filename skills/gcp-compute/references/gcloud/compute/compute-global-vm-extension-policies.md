---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/global-vm-extension-policies
---

# gcloud compute global-vm-extension-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute global-vm-extension-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the `--rollout-custom-plan` example in the flag descriptions adds `--extensions=EXTENSION_NAME` (required by the SYNOPSIS) and `--project=PROJECT_ID`, and replaces `canary-rollout-plan` with `ROLLOUT_CUSTOM_PLAN`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute global-vm-extension-policies create - create a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud compute global-vm-extension-policies create NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR]
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Compute Engine global VM extension policy.

EXAMPLES
    To create a global VM extension policy, run:

        $ gcloud compute global-vm-extension-policies create \
            test-policy-name --description="test policy" \
            --extensions=extension1,extension2 \
            --version=extension1=version1,extension2=version2 \
            --config=extension1="config1",extension2="config2" \
            --inclusion-labels=env=prod \
            --inclusion-labels=env=preprod,workload=load-test \
            --rollout-predefined-plan=slow_rollout --priority=1000 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the global vm extension policy to create.

REQUIRED FLAGS
     --extensions=EXTENSION_NAME,[...]
        One or more extensions to be added to the policy.

OPTIONAL FLAGS
     --config=KEY=VALUE,[KEY=VALUE,...]
        Comma-separated list of KEY=VALUE pairs defining configuration settings
        for VM extensions, where each key is the extension name and each value
        is the configuration string for that extension (for example,
        --config=filestore='filestore config',ops-agent='ops agent config').
        Every extension name specified in --config must also be listed in
        --extensions.

     --config-from-file=KEY=FILE_PATH,[...]
        Comma-separated list of KEY=FILE_PATH pairs mapping VM extension names
        to local file paths containing their configuration settings (for
        example,
        --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml).
        Every extension name specified in --config-from-file must also be
        listed in --extensions.

        An extension cannot be specified in both --config and
        --config-from-file.

     --description=DESCRIPTION
        An optional text description for the extension policy.

     --inclusion-labels=INCLUSION_LABELS
        A list of inclusion labels to select the target VMs.

        The expected format for a single selector is "key1=value1,key2=value2".
        A VM is selected if it has ALL the inclusion labels.

        When the option is specified multiple times, it assumes a logical OR
        between the selectors.

        For example, if the inclusion labels are ["env=prod,workload=frontend",
        "workload=backend"], the following VMs will be selected:
        * VM1: env=prod, workload=frontend, something=else
        * VM2: env=prod, workload=backend But not:
        * VM3: env=prod

        If not specified, ALL VMs in the project/folder will be selected.

     --priority=PRIORITY; default=1000
        The priority of the policy. Lower the number, higher the priority. When
        two policies try to apply the same extension to a VM, the policy with
        higher priority takes precedence. If the priorities are the same, the
        policy with the more recent update timestamp takes precedence. If a
        policy is deleted, the extension remains installed on the VM if a
        lower-priority policy still applies.

        Range from 0 to 65535. Default is 1000.

     --rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR
        Specifies the behavior of a rollout if a conflict is detected between a
        zonal policy and a global policy. See gcloud compute
        zone-vm-extension-policies for more details on zonal policies.

        The possible values are:
        * "": The zonal policy value is used in case of a conflict. This is
          the default behavior.
        * overwrite: The global policy overwrites the zonal policy.

        If you set --rollout-conflict-behavior to overwrite and want to revert
        to the default behavior, use the update command and omit the
        --rollout-conflict-behavior flag.

     --rollout-custom-plan=ROLLOUT_CUSTOM_PLAN
        Name of a user-defined custom rollout plan resource to be used for the
        global VM extension policy rollout. This flag accepts a string
        identifier for a pre-existing custom plan that dictates the operational
        timing, batching, and deployment boundaries for the rollout. Exactly
        one of --rollout-predefined-plan or --rollout-custom-plan must be
        specified, as they are mutually exclusive.

        Example: $ gcloud compute global-vm-extension-policies create \
        my-extension-policy --extensions=EXTENSION_NAME \
        --rollout-custom-plan=ROLLOUT_CUSTOM_PLAN --project=PROJECT_ID

     --rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN
        Provide the name of a predefined rollout plan from [fast_rollout,
        slow_rollout] to be used for the rollout.

        One of either --rollout-predefined-plan or --rollout-custom-plan must
        be specified, but not both.

        ROLLOUT_PREDEFINED_PLAN must be one of: fast_rollout, slow_rollout.

     --version=KEY=VALUE,[KEY=VALUE,...]
        A comma separated key:value list where the key is the extension name
        and the value is the desired version for the given extension. The
        extension name must be one of the extensions specified in the
        --extensions flag. If no version is specified for an extension, the
        latest version will be used and will be upgraded automatically.

        E.g. --version=filestore=123ABC,ops-agent=456DEF

        Raises: ArgumentTypeError: If the extension name is not specified in
        the --extensions flag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute global-vm-extension-policies create

        $ gcloud beta compute global-vm-extension-policies create
```

### gcloud compute global-vm-extension-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and adds `--rollout-predefined-plan` (the help says that one of the two rollout plan flags must be specified); the `--rollout-custom-plan` example in the flag descriptions adds `--extensions=EXTENSION_NAME` (required by the SYNOPSIS) and `--project=PROJECT_ID`, and replaces `canary-rollout-plan` with `ROLLOUT_CUSTOM_PLAN`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute global-vm-extension-policies delete - delete a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud compute global-vm-extension-policies delete NAME
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--rollout-retry-uuid=ROLLOUT_RETRY_UUID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Compute Engine global VM extension policy.

EXAMPLES
    To delete a global VM extension policy, run:

        $ gcloud compute global-vm-extension-policies delete test-policy-name \
            --rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the global vm extension policy to delete.

FLAGS
     --rollout-custom-plan=ROLLOUT_CUSTOM_PLAN
        Name of a user-defined custom rollout plan resource to be used for the
        global VM extension policy rollout. This flag accepts a string
        identifier for a pre-existing custom plan that dictates the operational
        timing, batching, and deployment boundaries for the rollout. Exactly
        one of --rollout-predefined-plan or --rollout-custom-plan must be
        specified, as they are mutually exclusive.

        Example: $ gcloud compute global-vm-extension-policies create \
        my-extension-policy --extensions=EXTENSION_NAME \
        --rollout-custom-plan=ROLLOUT_CUSTOM_PLAN --project=PROJECT_ID

     --rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN
        Provide the name of a predefined rollout plan from [fast_rollout,
        slow_rollout] to be used for the rollout.

        One of either --rollout-predefined-plan or --rollout-custom-plan must
        be specified, but not both.

        ROLLOUT_PREDEFINED_PLAN must be one of: fast_rollout, slow_rollout.

     --rollout-retry-uuid=ROLLOUT_RETRY_UUID
        The UUID of the rollout retry action. Only set it if this is a retry
        for an existing resource.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute global-vm-extension-policies delete

        $ gcloud beta compute global-vm-extension-policies delete
```

### gcloud compute global-vm-extension-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute global-vm-extension-policies describe - describe a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud compute global-vm-extension-policies describe NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Compute Engine global VM extension policy.

EXAMPLES
    To describe a global VM extension policy, run:

        $ gcloud compute global-vm-extension-policies describe \
            test-policy-name \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the global vm extension policy to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute global-vm-extension-policies describe

        $ gcloud beta compute global-vm-extension-policies describe
```

### gcloud compute global-vm-extension-policies list

```text
NAME
    gcloud compute global-vm-extension-policies list - list Compute Engine
        global VM extension policies

SYNOPSIS
    gcloud compute global-vm-extension-policies list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Compute Engine global VM extension policies.

EXAMPLES
    To list all global VM extension policy, run:

        $ gcloud compute global-vm-extension-policies list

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
    These variants are also available:

        $ gcloud alpha compute global-vm-extension-policies list

        $ gcloud beta compute global-vm-extension-policies list
```

### gcloud compute global-vm-extension-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the `--rollout-custom-plan` example in the flag descriptions adds `--extensions=EXTENSION_NAME` (required by the SYNOPSIS) and `--project=PROJECT_ID`, and replaces `canary-rollout-plan` with `ROLLOUT_CUSTOM_PLAN`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute global-vm-extension-policies update - update a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud compute global-vm-extension-policies update NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR]
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--rollout-retry-uuid=ROLLOUT_RETRY_UUID]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Compute Engine global VM extension policy.

EXAMPLES
    To update a global VM extension policy, run:

        $ gcloud compute global-vm-extension-policies update \
            test-policy-name --description="test policy" \
            --extensions=extension1,extension2 \
            --version=extension1=version1,extension2=version2 \
            --config=extension1="config1",extension2="config2" \
            --inclusion-labels=env=prod \
            --inclusion-labels=env=preprod,workload=load-test \
            --rollout-predefined-plan=slow_rollout --priority=1000 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the global vm extension policy to update.

REQUIRED FLAGS
     --extensions=EXTENSION_NAME,[...]
        One or more extensions to be added to the policy.

OPTIONAL FLAGS
     --config=KEY=VALUE,[KEY=VALUE,...]
        Comma-separated list of KEY=VALUE pairs defining configuration settings
        for VM extensions, where each key is the extension name and each value
        is the configuration string for that extension (for example,
        --config=filestore='filestore config',ops-agent='ops agent config').
        Every extension name specified in --config must also be listed in
        --extensions.

     --config-from-file=KEY=FILE_PATH,[...]
        Comma-separated list of KEY=FILE_PATH pairs mapping VM extension names
        to local file paths containing their configuration settings (for
        example,
        --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml).
        Every extension name specified in --config-from-file must also be
        listed in --extensions.

        An extension cannot be specified in both --config and
        --config-from-file.

     --description=DESCRIPTION
        An optional text description for the extension policy.

     --inclusion-labels=INCLUSION_LABELS
        A list of inclusion labels to select the target VMs.

        The expected format for a single selector is "key1=value1,key2=value2".
        A VM is selected if it has ALL the inclusion labels.

        When the option is specified multiple times, it assumes a logical OR
        between the selectors.

        For example, if the inclusion labels are ["env=prod,workload=frontend",
        "workload=backend"], the following VMs will be selected:
        * VM1: env=prod, workload=frontend, something=else
        * VM2: env=prod, workload=backend But not:
        * VM3: env=prod

        If not specified, ALL VMs in the project/folder will be selected.

     --priority=PRIORITY; default=1000
        The priority of the policy. Lower the number, higher the priority. When
        two policies try to apply the same extension to a VM, the policy with
        higher priority takes precedence. If the priorities are the same, the
        policy with the more recent update timestamp takes precedence. If a
        policy is deleted, the extension remains installed on the VM if a
        lower-priority policy still applies.

        Range from 0 to 65535. Default is 1000.

     --rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR
        Specifies the behavior of a rollout if a conflict is detected between a
        zonal policy and a global policy. See gcloud compute
        zone-vm-extension-policies for more details on zonal policies.

        The possible values are:
        * "": The zonal policy value is used in case of a conflict. This is
          the default behavior.
        * overwrite: The global policy overwrites the zonal policy.

        If you set --rollout-conflict-behavior to overwrite and want to revert
        to the default behavior, use the update command and omit the
        --rollout-conflict-behavior flag.

     --rollout-custom-plan=ROLLOUT_CUSTOM_PLAN
        Name of a user-defined custom rollout plan resource to be used for the
        global VM extension policy rollout. This flag accepts a string
        identifier for a pre-existing custom plan that dictates the operational
        timing, batching, and deployment boundaries for the rollout. Exactly
        one of --rollout-predefined-plan or --rollout-custom-plan must be
        specified, as they are mutually exclusive.

        Example: $ gcloud compute global-vm-extension-policies create \
        my-extension-policy --extensions=EXTENSION_NAME \
        --rollout-custom-plan=ROLLOUT_CUSTOM_PLAN --project=PROJECT_ID

     --rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN
        Provide the name of a predefined rollout plan from [fast_rollout,
        slow_rollout] to be used for the rollout.

        One of either --rollout-predefined-plan or --rollout-custom-plan must
        be specified, but not both.

        ROLLOUT_PREDEFINED_PLAN must be one of: fast_rollout, slow_rollout.

     --rollout-retry-uuid=ROLLOUT_RETRY_UUID
        The UUID of the rollout retry action. Only set it if this is a retry
        for an existing resource.

     --version=KEY=VALUE,[KEY=VALUE,...]
        A comma separated key:value list where the key is the extension name
        and the value is the desired version for the given extension. The
        extension name must be one of the extensions specified in the
        --extensions flag. If no version is specified for an extension, the
        latest version will be used and will be upgraded automatically.

        E.g. --version=filestore=123ABC,ops-agent=456DEF

        Raises: ArgumentTypeError: If the extension name is not specified in
        the --extensions flag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute global-vm-extension-policies update

        $ gcloud beta compute global-vm-extension-policies update
```

### gcloud beta compute global-vm-extension-policies create

```text
NAME
    gcloud beta compute global-vm-extension-policies create - create a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud beta compute global-vm-extension-policies create NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR]
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute global-vm-extension-policies delete

```text
NAME
    gcloud beta compute global-vm-extension-policies delete - delete a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud beta compute global-vm-extension-policies delete NAME
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--rollout-retry-uuid=ROLLOUT_RETRY_UUID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute global-vm-extension-policies describe

```text
NAME
    gcloud beta compute global-vm-extension-policies describe - describe a
        Compute Engine global VM extension policy

SYNOPSIS
    gcloud beta compute global-vm-extension-policies describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute global-vm-extension-policies list

```text
NAME
    gcloud beta compute global-vm-extension-policies list - list Compute Engine
        global VM extension policies

SYNOPSIS
    gcloud beta compute global-vm-extension-policies list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute global-vm-extension-policies update

```text
NAME
    gcloud beta compute global-vm-extension-policies update - update a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud beta compute global-vm-extension-policies update NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR]
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--rollout-retry-uuid=ROLLOUT_RETRY_UUID]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute global-vm-extension-policies create

```text
NAME
    gcloud alpha compute global-vm-extension-policies create - create a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud alpha compute global-vm-extension-policies create NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR]
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--version=KEY=VALUE,[KEY=VALUE,...]]
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute global-vm-extension-policies delete

```text
NAME
    gcloud alpha compute global-vm-extension-policies delete - delete a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud alpha compute global-vm-extension-policies delete NAME
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--rollout-retry-uuid=ROLLOUT_RETRY_UUID]
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute global-vm-extension-policies describe

```text
NAME
    gcloud alpha compute global-vm-extension-policies describe - describe a
        Compute Engine global VM extension policy

SYNOPSIS
    gcloud alpha compute global-vm-extension-policies describe NAME
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute global-vm-extension-policies extensions describe

```text
NAME
    gcloud alpha compute global-vm-extension-policies extensions describe -
        describe a vm extension at the global level

SYNOPSIS
    gcloud alpha compute global-vm-extension-policies extensions describe NAME
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a vm extension at the global level, run:

        $ gcloud alpha compute global-vm-extension-policies extensions \
            describe extension-name
```

### gcloud alpha compute global-vm-extension-policies extensions list

```text
NAME
    gcloud alpha compute global-vm-extension-policies extensions list - list Vm
        Extensions globally

SYNOPSIS
    gcloud alpha compute global-vm-extension-policies extensions list
        [--folder=FOLDER | --organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Vm Extensions globally, run:

        $ gcloud alpha compute global-vm-extension-policies extensions list
```

### gcloud alpha compute global-vm-extension-policies list

```text
NAME
    gcloud alpha compute global-vm-extension-policies list - list Compute
        Engine global VM extension policies

SYNOPSIS
    gcloud alpha compute global-vm-extension-policies list
        [--folder=FOLDER | --organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute global-vm-extension-policies update

```text
NAME
    gcloud alpha compute global-vm-extension-policies update - update a Compute
        Engine global VM extension policy

SYNOPSIS
    gcloud alpha compute global-vm-extension-policies update NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR]
        [--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN]
        [--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN]
        [--rollout-retry-uuid=ROLLOUT_RETRY_UUID]
        [--version=KEY=VALUE,[KEY=VALUE,...]]
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute global-vm-extension-policies create` | `NAME` | POSITIONAL ARGUMENTS | Name of the global vm extension policy to create. |
| `gcloud compute global-vm-extension-policies create` | `--extensions=EXTENSION_NAME,[...]` | REQUIRED FLAGS | One or more extensions to be added to the policy. |
| `gcloud compute global-vm-extension-policies create` | `--config=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of KEY=VALUE pairs defining configuration settings for VM extensions, where each key is the extension name and each value is the configuration string for that extension (for example, --config=filestore='filestore config',ops-agent='ops agent config'). |
| `gcloud compute global-vm-extension-policies create` | `--config-from-file=KEY=FILE_PATH,[...]` | OPTIONAL FLAGS | Comma-separated list of KEY=FILE\_PATH pairs mapping VM extension names to local file paths containing their configuration settings (for example, --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml). |
| `gcloud compute global-vm-extension-policies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional text description for the extension policy. |
| `gcloud compute global-vm-extension-policies create` | `--inclusion-labels=INCLUSION_LABELS` | OPTIONAL FLAGS | A list of inclusion labels to select the target VMs. |
| `gcloud compute global-vm-extension-policies create` | `--priority=PRIORITY` | OPTIONAL FLAGS | The priority of the policy. Default: 1000. |
| `gcloud compute global-vm-extension-policies create` | `--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR` | OPTIONAL FLAGS | Specifies the behavior of a rollout if a conflict is detected between a zonal policy and a global policy. |
| `gcloud compute global-vm-extension-policies create` | `--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN` | OPTIONAL FLAGS | Name of a user-defined custom rollout plan resource to be used for the global VM extension policy rollout. |
| `gcloud compute global-vm-extension-policies create` | `--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN` | OPTIONAL FLAGS | Provide the name of a predefined rollout plan from \[fast\_rollout, slow\_rollout\] to be used for the rollout. |
| `gcloud compute global-vm-extension-policies create` | `--version=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma separated key:value list where the key is the extension name and the value is the desired version for the given extension. |
| `gcloud compute global-vm-extension-policies delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the global vm extension policy to delete. |
| `gcloud compute global-vm-extension-policies delete` | `--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN` | FLAGS | Name of a user-defined custom rollout plan resource to be used for the global VM extension policy rollout. |
| `gcloud compute global-vm-extension-policies delete` | `--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN` | FLAGS | Provide the name of a predefined rollout plan from \[fast\_rollout, slow\_rollout\] to be used for the rollout. |
| `gcloud compute global-vm-extension-policies delete` | `--rollout-retry-uuid=ROLLOUT_RETRY_UUID` | FLAGS | The UUID of the rollout retry action. |
| `gcloud compute global-vm-extension-policies describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the global vm extension policy to describe. |
| `gcloud compute global-vm-extension-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute global-vm-extension-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute global-vm-extension-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute global-vm-extension-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute global-vm-extension-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute global-vm-extension-policies update` | `NAME` | POSITIONAL ARGUMENTS | Name of the global vm extension policy to update. |
| `gcloud compute global-vm-extension-policies update` | `--extensions=EXTENSION_NAME,[...]` | REQUIRED FLAGS | One or more extensions to be added to the policy. |
| `gcloud compute global-vm-extension-policies update` | `--config=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of KEY=VALUE pairs defining configuration settings for VM extensions, where each key is the extension name and each value is the configuration string for that extension (for example, --config=filestore='filestore config',ops-agent='ops agent config'). |
| `gcloud compute global-vm-extension-policies update` | `--config-from-file=KEY=FILE_PATH,[...]` | OPTIONAL FLAGS | Comma-separated list of KEY=FILE\_PATH pairs mapping VM extension names to local file paths containing their configuration settings (for example, --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml). |
| `gcloud compute global-vm-extension-policies update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional text description for the extension policy. |
| `gcloud compute global-vm-extension-policies update` | `--inclusion-labels=INCLUSION_LABELS` | OPTIONAL FLAGS | A list of inclusion labels to select the target VMs. |
| `gcloud compute global-vm-extension-policies update` | `--priority=PRIORITY` | OPTIONAL FLAGS | The priority of the policy. Default: 1000. |
| `gcloud compute global-vm-extension-policies update` | `--rollout-conflict-behavior=ROLLOUT_CONFLICT_BEHAVIOR` | OPTIONAL FLAGS | Specifies the behavior of a rollout if a conflict is detected between a zonal policy and a global policy. |
| `gcloud compute global-vm-extension-policies update` | `--rollout-custom-plan=ROLLOUT_CUSTOM_PLAN` | OPTIONAL FLAGS | Name of a user-defined custom rollout plan resource to be used for the global VM extension policy rollout. |
| `gcloud compute global-vm-extension-policies update` | `--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN` | OPTIONAL FLAGS | Provide the name of a predefined rollout plan from \[fast\_rollout, slow\_rollout\] to be used for the rollout. |
| `gcloud compute global-vm-extension-policies update` | `--rollout-retry-uuid=ROLLOUT_RETRY_UUID` | OPTIONAL FLAGS | The UUID of the rollout retry action. |
| `gcloud compute global-vm-extension-policies update` | `--version=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma separated key:value list where the key is the extension name and the value is the desired version for the given extension. |
| `gcloud alpha compute global-vm-extension-policies extensions describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the global vm extension policy to describe. |
| `gcloud alpha compute global-vm-extension-policies extensions describe` | `--folder=FOLDER` | FLAGS | Folder that owns the policy, either as a bare ID, 123456, or as a qualified ID, folders/123456. |
| `gcloud alpha compute global-vm-extension-policies extensions describe` | `--organization=ORGANIZATION` | FLAGS | Organization that owns the policy, either as a bare ID, 123456, or as a qualified ID, organizations/123456. |
| `gcloud alpha compute global-vm-extension-policies extensions list` | `--folder=FOLDER` | FLAGS | Folder that owns the policy, either as a bare ID, 123456, or as a qualified ID, folders/123456. |
| `gcloud alpha compute global-vm-extension-policies extensions list` | `--organization=ORGANIZATION` | FLAGS | Organization that owns the policy, either as a bare ID, 123456, or as a qualified ID, organizations/123456. |
| `gcloud alpha compute global-vm-extension-policies extensions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute global-vm-extension-policies extensions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute global-vm-extension-policies extensions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute global-vm-extension-policies extensions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute global-vm-extension-policies extensions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples in the `EXAMPLES` sections and the `Example:` commands in the `--rollout-custom-plan` descriptions use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted: the `Example:` commands inside the `--rollout-custom-plan` descriptions are part of the official `gcloud help` text; changed here (not in the official docs): `--extensions=EXTENSION_NAME` (required by the SYNOPSIS) and `--project=PROJECT_ID` are added, and `canary-rollout-plan` is replaced with `ROLLOUT_CUSTOM_PLAN`.
- Corrected from the official docs (`delete` example): the example in `gcloud help` passes no rollout plan flag, but the flag descriptions of the same command say "One of either --rollout-predefined-plan or --rollout-custom-plan must be specified, but not both."; the example here adds `--rollout-predefined-plan=ROLLOUT_PREDEFINED_PLAN` (`fast_rollout` or `slow_rollout`), as the project-scoped `delete` example of the official guide does (https://docs.cloud.google.com/compute/docs/vm-extensions/manage-vm-extensions).
- Note on `update` (not in the help text): the `--extensions` description says "to be added to the policy", but "When you update a policy by using gcloud, the request acts as a complete replacement. Any optional fields you omit revert to their default values instead of retaining existing values from the modified policy." (https://docs.cloud.google.com/compute/docs/vm-extensions/manage-vm-extensions). Pass every setting to keep: without `--inclusion-labels`, the same guide says that "the policy targets all VMs in all zones in the project".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/global-vm-extension-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
