---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/notifications
---

# gcloud scc notifications

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc notifications create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc notifications create - create a Security Command Center
        notification config

SYNOPSIS
    gcloud scc notifications create NOTIFICATION_CONFIG_ID
        --pubsub-topic=PUBSUB_TOPIC [--[no-]deletion-notifications-enabled]
        [--description=DESCRIPTION] [--filter=FILTER]
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Security Command Center notification config.

    Notification configs that are created with Security Command Center API V2
    and later include a location attribute. If a location is not specified, the
    default global location is used. For example, the following Notification
    config name has location=global attribute:
    organizations/123/locations/global/notificationConfigs/my-config.

EXAMPLES
    Create a notification config test-config under organization 123 for
    findings for pubsub-topic projects/PROJECT_ID/topics/notification-test
    with a filter on resource name:

        $ gcloud scc notifications create test-config --organization=123 \
            --pubsub-topic=projects/PROJECT_ID/topics/notification-test \
            --filter="resource_name: \"a\"" \
            --project=PROJECT_ID

    Create a notification config test-config under folder 456 for findings for
    pubsub-topic projects/PROJECT_ID/topics/notification-test with a filter
    on resource name:

        $ gcloud scc notifications create test-config --folder=456 \
            --pubsub-topic=projects/PROJECT_ID/topics/notification-test \
            --filter="resource_name: \"a\"" \
            --project=PROJECT_ID

    Create a notification config test-config under project 789 for findings for
    pubsub-topic projects/PROJECT_ID/topics/notification-test with a filter
    on resource name:

        $ gcloud scc notifications create test-config --project=789 \
            --pubsub-topic=projects/PROJECT_ID/topics/notification-test \
            --filter="resource_name: \"a\""

    Create a notification config test-config under organization 123 for
    findings for pubsub-topic projects/PROJECT_ID/topics/notification-test
    with a filter on resource name and location=eu

        $ gcloud scc notifications create test-config --project=789 \
            --pubsub-topic=projects/PROJECT_ID/topics/notification-test \
            --filter="resource_name: \"a\"" --location=eu

POSITIONAL ARGUMENTS
     NOTIFICATION_CONFIG_ID
        The ID of the notification config. Formatted as
        "organizations/123/notificationConfigs/456" or just "456".

REQUIRED FLAGS
     --pubsub-topic=PUBSUB_TOPIC
        The Pub/Sub topic which will receive notifications. Its format is
        "projects/[project_id]/topics/[topic]".

OPTIONAL FLAGS
     --[no-]deletion-notifications-enabled
        Indicates whether the notifications will be sent for deleted findings.
        Use --deletion-notifications-enabled to enable and
        --no-deletion-notifications-enabled to disable.

     --description=DESCRIPTION
        The text that will be used to describe a notification configuration.

     --filter=FILTER
        Filter to be used for notification config.

     --location=LOCATION; default="global"
        If data residency is enabled, specify the Security Command Center
        location in which to create the notification. The resulting
        notificationConfig resource is stored only in this location. Only
        findings that are issued in this location are sent to Pub/Sub.

        If data residency is not enabled, specifying the --location flag
        creates the notification by using Security Command Center API v2, and
        the only valid value for the flag is global.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the notification config resides. Formatted as
          folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the notification config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (ID or number) where the notification config resides.
          Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the Security Command Center API. For more information,
    see Security Command Center API.
    (https://cloud.google.com/security-command-center/docs/reference/rest)

NOTES
    These variants are also available:

        $ gcloud alpha scc notifications create

        $ gcloud beta scc notifications create
```

### gcloud scc notifications delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc notifications delete - delete a Security Command Center
        notification config

SYNOPSIS
    gcloud scc notifications delete NOTIFICATION_CONFIG_ID
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Security Command Center notification config.

    Notification configs that are created with Security Command Center API V2
    and later include a location attribute. If the location attribute is
    included in the resource name of a Notification configs, you must specify
    it when referencing the Notification config. For example, the following
    Notification configs name has location=eu:
    organizations/123/locations/eu/notificationConfigs/test-config.

EXAMPLES
    Delete notification config 'test-config' from organization 123

        $ gcloud scc notifications delete test-config --organization=123 \
            --project=PROJECT_ID

    Delete notification config 'test-config' from folder 456

        $ gcloud scc notifications delete test-config --folder=456 \
            --project=PROJECT_ID

    Delete notification config 'test-config' from project 789

        $ gcloud scc notifications delete test-config --project=789

    Delete notification config 'test-config' with location global from
    organization 123

        $ gcloud scc notifications delete test-config --organization=123 \
            --location=global \
            --project=PROJECT_ID

    Delete notification config 'test-config' with location=eu from organization
    123

        $ gcloud scc notifications delete test-config --organization=123 \
            --location=eu \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NOTIFICATION_CONFIG_ID
        The ID of the notification config. Formatted as
        "organizations/123/notificationConfigs/456" or just "456".

FLAGS
     --location=LOCATION; default="global"
        Required if either data residency is enabled or the notificationConfig
        was created by using the API v2.

        If data residency is enabled, specify the Security Command Center
        location in which the notification is stored.

        If data residency is not enabled, include /locations/``LOCATION'' in
        the full name or specify the --location flag only if the
        notificationConfig was created by using the Security Command Center API
        v2, in which case, the only valid location is global.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the notification config resides. Formatted as
          folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the notification config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (ID or number) where the notification config resides.
          Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the Security Command Center API. For more information,
    see Security Command Center API.
    (https://cloud.google.com/security-command-center/docs/reference/rest)

NOTES
    These variants are also available:

        $ gcloud alpha scc notifications delete

        $ gcloud beta scc notifications delete
```

### gcloud scc notifications describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc notifications describe - describe a Security Command Center
        notification config

SYNOPSIS
    gcloud scc notifications describe NOTIFICATION_CONFIG_ID
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Security Command Center notification config.

    Notification configs that are created with Security Command Center API V2
    and later include a location attribute. If the location attribute is
    included in the resource name of a Notification configs, you must specify
    it when referencing the Notification config. For example, the following
    Notification configs name has location=eu:
    organizations/123/locations/eu/notificationConfigs/test-config.

EXAMPLES
    Describe notification config 'test-config' from organization 123

        $ gcloud scc notifications describe test-config --organization=123 \
            --project=PROJECT_ID

    Describe notification config 'test-config' from folder 456

        $ gcloud scc notifications describe test-config --folder=456 \
            --project=PROJECT_ID

    Describe notification config 'test-config' from project 789

        $ gcloud scc notifications describe test-config --project=789

    Describe notification config 'test-config' from organization 123 and
    location=global

        $ gcloud scc notifications describe test-config --organization=123 \
          --location=global \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NOTIFICATION_CONFIG_ID
        The ID of the notification config. Formatted as
        "organizations/123/notificationConfigs/456" or just "456".

FLAGS
     --location=LOCATION; default="global"
        Required if either data residency is enabled or the notificationConfig
        resources were created by using the API v2.

        If data residency is enabled, specify the Security Command Center
        location in which the notifications are stored.

        If data residency is not enabled, include /locations/``LOCATION'' only
        if the notificationConfig resource was created by using the Security
        Command Center API v2, in which case, the only valid location is
        global.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the notification config resides. Formatted as
          folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the notification config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (ID or number) where the notification config resides.
          Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the Security Command Center API. For more information,
    see Security Command Center API.
    (https://cloud.google.com/security-command-center/docs/reference/rest)

NOTES
    These variants are also available:

        $ gcloud alpha scc notifications describe

        $ gcloud beta scc notifications describe
```

### gcloud scc notifications list

```text
NAME
    gcloud scc notifications list - list Security Command Center notification
        configs

SYNOPSIS
    gcloud scc notifications list [PARENT]
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Security Command Center notification configs.

        Notification Configs that are created with Security Command Center API V2
        and later include a `location` attribute. Include the `--location` flag to
        list Notification Configs with `location` attribute other than `global`.

EXAMPLES
    List notification configs from organization 123

        $ gcloud scc notifications list 123
        $ gcloud scc notifications list organizations/123

    List notification configs from folder 456

        $ gcloud scc notifications list folders/456

    List notification configs from project 789

        $ gcloud scc notifications list projects/789

    List notification configs from organization 123 and location=eu

        $ gcloud scc notifications list 123 --location=eu
        $ gcloud scc notifications list organizations/123 \
            --location=locations/eu

POSITIONAL ARGUMENTS
     Parent resource - parent organization, folder, or project in the Google
     Cloud resource hierarchy to be used for the gcloud scc command. Specify
     the argument as either [RESOURCE_TYPE/RESOURCE_ID] or [RESOURCE_ID], as
     shown in the preceding examples. This represents a Cloud resource.

     [PARENT]
        ID of the parent or fully qualified identifier for the parent.

        To set the parent attribute:
        * provide the argument parent on the command line;
        * Set the parent property in configuration using gcloud config set
          scc/parent if it is not specified in command line.

FLAGS
     --location=LOCATION; default="global"
        Required if either data residency is enabled or the notificationConfig
        resources were created by using the API v2.

        If data residency is enabled, specify the Security Command Center
        location in which the notifications are stored.

        If data residency is not enabled, including /locations/``LOCATION'' in
        the name or the --location flag in the command lists only the
        notificationConfig resources that were created by using the Security
        Command Center API v2 and the only valid location is global.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the notification config resides. Formatted as
          folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the notification config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (ID or number) where the notification config resides.
          Formatted as projects/789 or just 789.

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
    This command uses the Security Command Center API. For more information,
    see Security Command Center API.
    (https://cloud.google.com/security-command-center/docs/reference/rest)

NOTES
    These variants are also available:

        $ gcloud alpha scc notifications list

        $ gcloud beta scc notifications list
```

### gcloud scc notifications update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc notifications update - update a Security Command Center
        notification config

SYNOPSIS
    gcloud scc notifications update NOTIFICATION_CONFIG_ID
        [--[no-]deletion-notifications-enabled] [--description=DESCRIPTION]
        [--filter=FILTER] [--location=LOCATION; default="global"]
        [--pubsub-topic=PUBSUB_TOPIC]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Security Command Center notification config.

    Notification configs that are created with Security Command Center API V2
    and later include a location attribute. If the location attribute is
    included in the resource name of a Notification configs, you must specify
    it when referencing the Notification config. For example, the following
    Notification configs name has location=eu:
    organizations/123/locations/eu/notificationConfigs/test-config.

EXAMPLES
    Update all mutable fields under an organization parent test-config
    (description + pubsub topic + filter):

        $ gcloud scc notifications update scc notifications update \
            test-config --organization=123 --description="New description" \
            --pubsub-topic="projects/22222/topics/newtopic" \
            --project=PROJECT_ID

    Update all mutable fields under a folder parent test-config (description +
    pubsub topic + filter):

        $ gcloud scc notifications update scc notifications update \
            test-config --folder=456 --description="New description" \
            --pubsub-topic="projects/22222/topics/newtopic" \
            --project=PROJECT_ID

    Update all mutable fields under a project parent test-config (description +
    pubsub topic + filter):

        $ gcloud scc notifications update scc notifications update \
            test-config --project=789 --description="New description" \
            --pubsub-topic="projects/22222/topics/newtopic"

    Update test-config's description

        $ gcloud scc notifications update test-config --organization=123 \
            --description="New description" \
            --project=PROJECT_ID

    Update test-config's pubsub-topic

        $ gcloud scc notifications update test-config --organization=123 \
            --pubsub-topic="projects/22222/topics/newtopic" \
            --project=PROJECT_ID

    Update test-config's filter

        $ gcloud scc notifications update test-config --organization=123 \
            --filter='state = \"ACTIVE\"' \
            --project=PROJECT_ID

    Update all mutable fields for test-config with location=global under an
    organization parent (description + pubsub topic + filter):

        $ gcloud scc notifications update scc notifications update \
            test-config --organization=123 --description="New description" \
            --pubsub-topic="projects/22222/topics/newtopic" \
            --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NOTIFICATION_CONFIG_ID
        The ID of the notification config. Formatted as
        "organizations/123/notificationConfigs/456" or just "456".

FLAGS
     --[no-]deletion-notifications-enabled
        Indicates whether the notifications will be sent for deleted findings.
        Use --deletion-notifications-enabled to enable and
        --no-deletion-notifications-enabled to disable.

     --description=DESCRIPTION
        The text that will be used to describe a notification configuration.

     --filter=FILTER
        The filter string which will applied to events of findings of a
        notification configuration.

     --location=LOCATION; default="global"
        Required if either data residency is enabled or the notificationConfig
        was created by using the API v2.

        If data residency is enabled, specify the Security Command Center
        location in which the notification is stored.

        If data residency is not enabled, include /locations/``LOCATION'' in
        the full name or specify the --location flag only if the
        notificationConfig resource was created by using the Security Command
        Center API v2, in which case, the only valid location is global.

     --pubsub-topic=PUBSUB_TOPIC
        The Pub/Sub topic which will receive notifications. Its format is
        "projects/[project_id]/topics/[topic]".

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the notification config resides. Formatted as
          folders/456 or just 456.

       --organization=ORGANIZATION
          Organization where the notification config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (ID or number) where the notification config resides.
          Formatted as projects/789 or just 789.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the Security Command Center API. For more information,
    see Security Command Center API.
    (https://cloud.google.com/security-command-center/docs/reference/rest)

NOTES
    These variants are also available:

        $ gcloud alpha scc notifications update

        $ gcloud beta scc notifications update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud scc notifications update test-config \
    --organization=123 \
    --description="New description" \
    --pubsub-topic="projects/22222/topics/newtopic" \
    --project=PROJECT_ID

gcloud scc notifications update test-config \
    --folder=456 \
    --description="New description" \
    --pubsub-topic="projects/22222/topics/newtopic" \
    --project=PROJECT_ID

gcloud scc notifications update test-config \
    --project=789 \
    --description="New description" \
    --pubsub-topic="projects/22222/topics/newtopic"

gcloud scc notifications update test-config \
    --organization=123 \
    --description="New description" \
    --pubsub-topic="projects/22222/topics/newtopic" \
    --location=global \
    --project=PROJECT_ID
```

### gcloud beta scc notifications create

```text
NAME
    gcloud beta scc notifications create - create a Security Command Center
        notification config

SYNOPSIS
    gcloud beta scc notifications create NOTIFICATION_CONFIG_ID
        --pubsub-topic=PUBSUB_TOPIC [--[no-]deletion-notifications-enabled]
        [--description=DESCRIPTION] [--filter=FILTER]
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta scc notifications delete

```text
NAME
    gcloud beta scc notifications delete - delete a Security Command Center
        notification config

SYNOPSIS
    gcloud beta scc notifications delete NOTIFICATION_CONFIG_ID
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta scc notifications describe

```text
NAME
    gcloud beta scc notifications describe - describe a Security Command Center
        notification config

SYNOPSIS
    gcloud beta scc notifications describe NOTIFICATION_CONFIG_ID
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta scc notifications list

```text
NAME
    gcloud beta scc notifications list - list Security Command Center
        notification configs

SYNOPSIS
    gcloud beta scc notifications list [PARENT]
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta scc notifications update

```text
NAME
    gcloud beta scc notifications update - update a Security Command Center
        notification config

SYNOPSIS
    gcloud beta scc notifications update NOTIFICATION_CONFIG_ID
        [--[no-]deletion-notifications-enabled] [--description=DESCRIPTION]
        [--filter=FILTER] [--location=LOCATION; default="global"]
        [--pubsub-topic=PUBSUB_TOPIC]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc notifications create

```text
NAME
    gcloud alpha scc notifications create - create a Security Command Center
        notification config

SYNOPSIS
    gcloud alpha scc notifications create NOTIFICATION_CONFIG_ID
        --pubsub-topic=PUBSUB_TOPIC [--[no-]deletion-notifications-enabled]
        [--description=DESCRIPTION] [--filter=FILTER]
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc notifications delete

```text
NAME
    gcloud alpha scc notifications delete - delete a Security Command Center
        notification config

SYNOPSIS
    gcloud alpha scc notifications delete NOTIFICATION_CONFIG_ID
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc notifications describe

```text
NAME
    gcloud alpha scc notifications describe - describe a Security Command
        Center notification config

SYNOPSIS
    gcloud alpha scc notifications describe NOTIFICATION_CONFIG_ID
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc notifications list

```text
NAME
    gcloud alpha scc notifications list - list Security Command Center
        notification configs

SYNOPSIS
    gcloud alpha scc notifications list [PARENT]
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc notifications update

```text
NAME
    gcloud alpha scc notifications update - update a Security Command Center
        notification config

SYNOPSIS
    gcloud alpha scc notifications update NOTIFICATION_CONFIG_ID
        [--[no-]deletion-notifications-enabled] [--description=DESCRIPTION]
        [--filter=FILTER] [--location=LOCATION; default="global"]
        [--pubsub-topic=PUBSUB_TOPIC]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc notifications create` | `NOTIFICATION_CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the notification config. |
| `gcloud scc notifications create` | `--pubsub-topic=PUBSUB_TOPIC` | REQUIRED FLAGS | The Pub/Sub topic which will receive notifications. |
| `gcloud scc notifications create` | `--[no-]deletion-notifications-enabled` | OPTIONAL FLAGS | Indicates whether the notifications will be sent for deleted findings. |
| `gcloud scc notifications create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The text that will be used to describe a notification configuration. |
| `gcloud scc notifications create` | `--filter=FILTER` | OPTIONAL FLAGS | Filter to be used for notification config. |
| `gcloud scc notifications create` | `--location=LOCATION` | OPTIONAL FLAGS | If data residency is enabled, specify the Security Command Center location in which to create the notification. Default: "global". |
| `gcloud scc notifications create` | `--folder=FOLDER` | OPTIONAL FLAGS | Folder where the notification config resides. |
| `gcloud scc notifications create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization where the notification config resides. |
| `gcloud scc notifications create` | `--project=PROJECT` | OPTIONAL FLAGS | Project (ID or number) where the notification config resides. |
| `gcloud scc notifications delete` | `NOTIFICATION_CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the notification config. |
| `gcloud scc notifications delete` | `--location=LOCATION` | FLAGS | Required if either data residency is enabled or the notificationConfig was created by using the API v2. Default: "global". |
| `gcloud scc notifications delete` | `--folder=FOLDER` | FLAGS | Folder where the notification config resides. |
| `gcloud scc notifications delete` | `--organization=ORGANIZATION` | FLAGS | Organization where the notification config resides. |
| `gcloud scc notifications delete` | `--project=PROJECT` | FLAGS | Project (ID or number) where the notification config resides. |
| `gcloud scc notifications describe` | `NOTIFICATION_CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the notification config. |
| `gcloud scc notifications describe` | `--location=LOCATION` | FLAGS | Required if either data residency is enabled or the notificationConfig resources were created by using the API v2. Default: "global". |
| `gcloud scc notifications describe` | `--folder=FOLDER` | FLAGS | Folder where the notification config resides. |
| `gcloud scc notifications describe` | `--organization=ORGANIZATION` | FLAGS | Organization where the notification config resides. |
| `gcloud scc notifications describe` | `--project=PROJECT` | FLAGS | Project (ID or number) where the notification config resides. |
| `gcloud scc notifications list` | `[PARENT]` | POSITIONAL ARGUMENTS | ID of the parent or fully qualified identifier for the parent. |
| `gcloud scc notifications list` | `--location=LOCATION` | FLAGS | Required if either data residency is enabled or the notificationConfig resources were created by using the API v2. Default: "global". |
| `gcloud scc notifications list` | `--folder=FOLDER` | FLAGS | Folder where the notification config resides. |
| `gcloud scc notifications list` | `--organization=ORGANIZATION` | FLAGS | Organization where the notification config resides. |
| `gcloud scc notifications list` | `--project=PROJECT` | FLAGS | Project (ID or number) where the notification config resides. |
| `gcloud scc notifications list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc notifications list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc notifications list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc notifications list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc notifications update` | `NOTIFICATION_CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the notification config. |
| `gcloud scc notifications update` | `--[no-]deletion-notifications-enabled` | FLAGS | Indicates whether the notifications will be sent for deleted findings. |
| `gcloud scc notifications update` | `--description=DESCRIPTION` | FLAGS | The text that will be used to describe a notification configuration. |
| `gcloud scc notifications update` | `--filter=FILTER` | FLAGS | The filter string which will applied to events of findings of a notification configuration. |
| `gcloud scc notifications update` | `--location=LOCATION` | FLAGS | Required if either data residency is enabled or the notificationConfig was created by using the API v2. Default: "global". |
| `gcloud scc notifications update` | `--pubsub-topic=PUBSUB_TOPIC` | FLAGS | The Pub/Sub topic which will receive notifications. |
| `gcloud scc notifications update` | `--folder=FOLDER` | FLAGS | Folder where the notification config resides. |
| `gcloud scc notifications update` | `--organization=ORGANIZATION` | FLAGS | Organization where the notification config resides. |
| `gcloud scc notifications update` | `--project=PROJECT` | FLAGS | Project (ID or number) where the notification config resides. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` examples repeat the command (`gcloud scc notifications update scc notifications update test-config ...`); gcloud 593.0.0 fails with "unrecognized arguments: notifications update test-config", so the runnable form gives the command once.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/notifications (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
