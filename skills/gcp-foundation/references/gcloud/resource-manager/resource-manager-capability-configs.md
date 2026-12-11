---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/capability-configs
---

# gcloud resource-manager capability-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager capability-configs create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`, `PROJECT_NUMBER`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager capability-configs create - create a
        CapabilityConfig under a parent Organization, Folder, or Project

SYNOPSIS
    gcloud resource-manager capability-configs create
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        --types=[TYPES,...] [--async] [--boundaries=[BOUNDARIES,...]]
        [--display-name=DISPLAY_NAME] [--management-project=MANAGEMENT_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creating a CapabilityConfig triggers the creation of a Management Project
    if one is not supplied via --management-project.

EXAMPLES
    To create a CapabilityConfig my-config with type app-management under
    organization ORGANIZATION_ID:

        $ gcloud resource-manager capability-configs create my-config \
        --organization=ORGANIZATION_ID --types=app-management

    To create a CapabilityConfig with display name and pre-existing management
    project:

        $ gcloud resource-manager capability-configs create my-config \
        --folder=FOLDER_ID --types=app-management \
        --display-name="App Hub Config" \
        --management-project=projects/PROJECT_NUMBER

POSITIONAL ARGUMENTS
     Capability config resource - The CapabilityConfig to create. The arguments
     in this group can be used to specify the attributes of this resource. This
     resource can be one of the following types:
     [cloudresourcemanager.organizations.capabilityConfigs,
     cloudresourcemanager.folders.capabilityConfigs,
     cloudresourcemanager.projects.capabilityConfigs].

     This must be specified.

       CAPABILITY_CONFIG
          ID of the capability_config or fully qualified identifier for the
          capability_config.

          To set the capability_config attribute:
          + provide the argument capability_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the capability_config.

          To set the folder attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.capabilityConfigs].

       --organization=ORGANIZATION
          Organization ID or full resource name of the capability_config.

          To set the organization attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.capabilityConfigs].

       --project=PROJECT
          Project number or full resource name of the capability_config.

          To set the project attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --project on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.projects.capabilityConfigs].

REQUIRED FLAGS
     --types=[TYPES,...]
        Comma-separated list of CapabilityConfig types (e.g. app-management,
        agent-management). TYPES must be one of: app-management,
        agent-management.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --boundaries=[BOUNDARIES,...]
        List of Boundaries associated with this CapabilityConfig.

     --display-name=DISPLAY_NAME
        Human-readable display name of the CapabilityConfig (4 to 30
        characters).

     --management-project=MANAGEMENT_PROJECT
        Management Project associated with this CapabilityConfig (e.g.
        projects/123456789012).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager capability-configs create

        $ gcloud beta resource-manager capability-configs create
```

### gcloud resource-manager capability-configs delete

Adapted (not in the official docs): in this help text, the `delete` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`CAPABILITY_CONFIG_ID`, `FOLDER_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager capability-configs delete - delete a
        CapabilityConfig

SYNOPSIS
    gcloud resource-manager capability-configs delete
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes an existing CapabilityConfig given its ID and parent or its
    fully-qualified resource name.

EXAMPLES
    To delete a CapabilityConfig CAPABILITY_CONFIG_ID under folder FOLDER_ID:

        $ gcloud resource-manager capability-configs delete CAPABILITY_CONFIG_ID \
        --folder=FOLDER_ID

    To delete a CapabilityConfig by its full resource name:

        $ gcloud resource-manager capability-configs delete \
        organizations/ORGANIZATION_ID/capabilityConfigs/CAPABILITY_CONFIG_ID \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Capability config resource - The CapabilityConfig to delete. The arguments
     in this group can be used to specify the attributes of this resource. This
     resource can be one of the following types:
     [cloudresourcemanager.organizations.capabilityConfigs,
     cloudresourcemanager.folders.capabilityConfigs,
     cloudresourcemanager.projects.capabilityConfigs].

     This must be specified.

       CAPABILITY_CONFIG
          ID of the capability_config or fully qualified identifier for the
          capability_config.

          To set the capability_config attribute:
          + provide the argument capability_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the capability_config.

          To set the folder attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.capabilityConfigs].

       --organization=ORGANIZATION
          Organization ID or full resource name of the capability_config.

          To set the organization attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.capabilityConfigs].

       --project=PROJECT
          Project number or full resource name of the capability_config.

          To set the project attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --project on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.projects.capabilityConfigs].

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

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager capability-configs delete

        $ gcloud beta resource-manager capability-configs delete
```

### gcloud resource-manager capability-configs describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`CAPABILITY_CONFIG_ID`, `FOLDER_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager capability-configs describe - describe a
        CapabilityConfig

SYNOPSIS
    gcloud resource-manager capability-configs describe
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves metadata for a CapabilityConfig given its ID and parent or its
    fully-qualified resource name.

EXAMPLES
    To describe a CapabilityConfig CAPABILITY_CONFIG_ID under folder FOLDER_ID:

        $ gcloud resource-manager capability-configs describe CAPABILITY_CONFIG_ID \
        --folder=FOLDER_ID

    To describe a CapabilityConfig by its full resource name:

        $ gcloud resource-manager capability-configs describe \
        organizations/ORGANIZATION_ID/capabilityConfigs/CAPABILITY_CONFIG_ID \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Capability config resource - The CapabilityConfig to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. This resource can be one of the following types:
     [cloudresourcemanager.organizations.capabilityConfigs,
     cloudresourcemanager.folders.capabilityConfigs,
     cloudresourcemanager.projects.capabilityConfigs].

     This must be specified.

       CAPABILITY_CONFIG
          ID of the capability_config or fully qualified identifier for the
          capability_config.

          To set the capability_config attribute:
          + provide the argument capability_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the capability_config.

          To set the folder attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.capabilityConfigs].

       --organization=ORGANIZATION
          Organization ID or full resource name of the capability_config.

          To set the organization attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.capabilityConfigs].

       --project=PROJECT
          Project number or full resource name of the capability_config.

          To set the project attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --project on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.projects.capabilityConfigs].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager capability-configs describe

        $ gcloud beta resource-manager capability-configs describe
```

### gcloud resource-manager capability-configs list

```text
NAME
    gcloud resource-manager capability-configs list - list CapabilityConfigs
        that are direct children of a parent resource

SYNOPSIS
    gcloud resource-manager capability-configs list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT; default=500] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all CapabilityConfigs under an organization, folder, or project.

EXAMPLES
    To list CapabilityConfigs under organization 123456789:

        $ gcloud resource-manager capability-configs list \
        --organization=123456789

    To list CapabilityConfigs under folder 456789012:

        $ gcloud resource-manager capability-configs list --folder=456789012

    To list CapabilityConfigs under project my-project:

        $ gcloud resource-manager capability-configs list \
        --project=my-project

REQUIRED FLAGS
     Parent resource to list capability configs for.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID or full resource name.

       --organization=ORGANIZATION_ID
          Organization ID or full resource name.

       --project=PROJECT_NUMBER
          Project number or full resource name.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT; default=500
        Maximum number of resources to list. The default is 500. This flag
        interacts with other flags that are applied in this order: --flatten,
        --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE; default=100
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 100.
        Paging may be applied before or after --filter and --limit depending on
        the service.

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

        $ gcloud alpha resource-manager capability-configs list

        $ gcloud beta resource-manager capability-configs list
```

### gcloud resource-manager capability-configs update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`CAPABILITY_CONFIG_ID`, `FOLDER_ID`, `ORGANIZATION_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager capability-configs update - update a
        CapabilityConfig

SYNOPSIS
    gcloud resource-manager capability-configs update
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [--async] [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [--types=[TYPES,...]]
        [--boundaries=[BOUNDARIES,...] | --clear-boundaries]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates the display name, types, or boundaries of an existing
    CapabilityConfig.

EXAMPLES
    To update the display name of a CapabilityConfig:

        $ gcloud resource-manager capability-configs update CAPABILITY_CONFIG_ID \
        --folder=FOLDER_ID --display-name="Updated Config
        Name"

    To update the associated boundaries:

        $ gcloud resource-manager capability-configs update CAPABILITY_CONFIG_ID \
        --organization=ORGANIZATION_ID \
        --boundaries=organizations/ORGANIZATION_ID/boundaries/b1,organizations/ORGANIZATION_ID/boundaries/b2

    To clear all boundaries associated with a CapabilityConfig:

        $ gcloud resource-manager capability-configs update CAPABILITY_CONFIG_ID \
        --organization=ORGANIZATION_ID --clear-boundaries

POSITIONAL ARGUMENTS
     Capability config resource - The CapabilityConfig to update. The arguments
     in this group can be used to specify the attributes of this resource. This
     resource can be one of the following types:
     [cloudresourcemanager.organizations.capabilityConfigs,
     cloudresourcemanager.folders.capabilityConfigs,
     cloudresourcemanager.projects.capabilityConfigs].

     This must be specified.

       CAPABILITY_CONFIG
          ID of the capability_config or fully qualified identifier for the
          capability_config.

          To set the capability_config attribute:
          + provide the argument capability_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the capability_config.

          To set the folder attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.capabilityConfigs].

       --organization=ORGANIZATION
          Organization ID or full resource name of the capability_config.

          To set the organization attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.capabilityConfigs].

       --project=PROJECT
          Project number or full resource name of the capability_config.

          To set the project attribute:
          + provide the argument capability_config on the command line with a
            fully specified name;
          + provide the argument --project on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.projects.capabilityConfigs].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Human-readable display name of the CapabilityConfig (4 to 30
        characters).

     --etag=ETAG
        Etag string for optimistic concurrency control.

     --types=[TYPES,...]
        Comma-separated list of CapabilityConfig types (e.g. app-management,
        agent-management). TYPES must be one of: app-management,
        agent-management.

     At most one of these can be specified:

       --boundaries=[BOUNDARIES,...]
          List of Boundaries associated with this CapabilityConfig.

       --clear-boundaries
          Clear all Boundaries associated with this CapabilityConfig.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager capability-configs update

        $ gcloud beta resource-manager capability-configs update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud resource-manager capability-configs update CAPABILITY_CONFIG_ID \
    --folder=FOLDER_ID \
    --display-name="Updated Config Name"

gcloud resource-manager capability-configs update CAPABILITY_CONFIG_ID \
    --organization=ORGANIZATION_ID \
    --boundaries=organizations/ORGANIZATION_ID/boundaries/b1,organizations/ORGANIZATION_ID/boundaries/b2
```

### gcloud beta resource-manager capability-configs create

```text
NAME
    gcloud beta resource-manager capability-configs create - create a
        CapabilityConfig under a parent Organization, Folder, or Project

SYNOPSIS
    gcloud beta resource-manager capability-configs create
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        --types=[TYPES,...] [--async] [--boundaries=[BOUNDARIES,...]]
        [--display-name=DISPLAY_NAME] [--management-project=MANAGEMENT_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager capability-configs delete

```text
NAME
    gcloud beta resource-manager capability-configs delete - delete a
        CapabilityConfig

SYNOPSIS
    gcloud beta resource-manager capability-configs delete
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager capability-configs describe

```text
NAME
    gcloud beta resource-manager capability-configs describe - describe a
        CapabilityConfig

SYNOPSIS
    gcloud beta resource-manager capability-configs describe
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager capability-configs list

```text
NAME
    gcloud beta resource-manager capability-configs list - list
        CapabilityConfigs that are direct children of a parent resource

SYNOPSIS
    gcloud beta resource-manager capability-configs list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT; default=500] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager capability-configs update

```text
NAME
    gcloud beta resource-manager capability-configs update - update a
        CapabilityConfig

SYNOPSIS
    gcloud beta resource-manager capability-configs update
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [--async] [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [--types=[TYPES,...]]
        [--boundaries=[BOUNDARIES,...] | --clear-boundaries]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager capability-configs create

```text
NAME
    gcloud alpha resource-manager capability-configs create - create a
        CapabilityConfig under a parent Organization, Folder, or Project

SYNOPSIS
    gcloud alpha resource-manager capability-configs create
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        --types=[TYPES,...] [--async] [--boundaries=[BOUNDARIES,...]]
        [--display-name=DISPLAY_NAME] [--management-project=MANAGEMENT_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager capability-configs delete

```text
NAME
    gcloud alpha resource-manager capability-configs delete - delete a
        CapabilityConfig

SYNOPSIS
    gcloud alpha resource-manager capability-configs delete
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager capability-configs describe

```text
NAME
    gcloud alpha resource-manager capability-configs describe - describe a
        CapabilityConfig

SYNOPSIS
    gcloud alpha resource-manager capability-configs describe
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager capability-configs list

```text
NAME
    gcloud alpha resource-manager capability-configs list - list
        CapabilityConfigs that are direct children of a parent resource

SYNOPSIS
    gcloud alpha resource-manager capability-configs list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT; default=500] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager capability-configs update

```text
NAME
    gcloud alpha resource-manager capability-configs update - update a
        CapabilityConfig

SYNOPSIS
    gcloud alpha resource-manager capability-configs update
        (CAPABILITY_CONFIG
          : --folder=FOLDER --organization=ORGANIZATION --project=PROJECT)
        [--async] [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [--types=[TYPES,...]]
        [--boundaries=[BOUNDARIES,...] | --clear-boundaries]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager capability-configs create` | `CAPABILITY_CONFIG` | POSITIONAL ARGUMENTS | ID of the capability\_config or fully qualified identifier for the capability\_config. |
| `gcloud resource-manager capability-configs create` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs create` | `--project=PROJECT` | POSITIONAL ARGUMENTS | Project number or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs create` | `--types=[TYPES,...]` | REQUIRED FLAGS | Comma-separated list of CapabilityConfig types (e.g. app-management, agent-management). |
| `gcloud resource-manager capability-configs create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager capability-configs create` | `--boundaries=[BOUNDARIES,...]` | OPTIONAL FLAGS | List of Boundaries associated with this CapabilityConfig. |
| `gcloud resource-manager capability-configs create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Human-readable display name of the CapabilityConfig (4 to 30 characters). |
| `gcloud resource-manager capability-configs create` | `--management-project=MANAGEMENT_PROJECT` | OPTIONAL FLAGS | Management Project associated with this CapabilityConfig (e.g. projects/123456789012). |
| `gcloud resource-manager capability-configs delete` | `CAPABILITY_CONFIG` | POSITIONAL ARGUMENTS | ID of the capability\_config or fully qualified identifier for the capability\_config. |
| `gcloud resource-manager capability-configs delete` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs delete` | `--project=PROJECT` | POSITIONAL ARGUMENTS | Project number or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager capability-configs describe` | `CAPABILITY_CONFIG` | POSITIONAL ARGUMENTS | ID of the capability\_config or fully qualified identifier for the capability\_config. |
| `gcloud resource-manager capability-configs describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs describe` | `--project=PROJECT` | POSITIONAL ARGUMENTS | Project number or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID or full resource name. |
| `gcloud resource-manager capability-configs list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID or full resource name. |
| `gcloud resource-manager capability-configs list` | `--project=PROJECT_NUMBER` | REQUIRED FLAGS | Project number or full resource name. |
| `gcloud resource-manager capability-configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager capability-configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. Default: 500. |
| `gcloud resource-manager capability-configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud resource-manager capability-configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager capability-configs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud resource-manager capability-configs update` | `CAPABILITY_CONFIG` | POSITIONAL ARGUMENTS | ID of the capability\_config or fully qualified identifier for the capability\_config. |
| `gcloud resource-manager capability-configs update` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs update` | `--project=PROJECT` | POSITIONAL ARGUMENTS | Project number or full resource name of the capability\_config. |
| `gcloud resource-manager capability-configs update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager capability-configs update` | `--display-name=DISPLAY_NAME` | FLAGS | Human-readable display name of the CapabilityConfig (4 to 30 characters). |
| `gcloud resource-manager capability-configs update` | `--etag=ETAG` | FLAGS | Etag string for optimistic concurrency control. |
| `gcloud resource-manager capability-configs update` | `--types=[TYPES,...]` | FLAGS | Comma-separated list of CapabilityConfig types (e.g. app-management, agent-management). |
| `gcloud resource-manager capability-configs update` | `--boundaries=[BOUNDARIES,...]` | FLAGS | List of Boundaries associated with this CapabilityConfig. |
| `gcloud resource-manager capability-configs update` | `--clear-boundaries` | FLAGS | Clear all Boundaries associated with this CapabilityConfig. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same group where it exists. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CAPABILITY_CONFIG_ID`, `FOLDER_ID`, `ORGANIZATION_ID`, `PROJECT_NUMBER`), also in their descriptions; the IDs in read-only examples (such as `list`) and in flag descriptions are kept as the help gives them.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same resource ID (and, where the command takes one, location) as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/capability-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
