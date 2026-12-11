---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/muteconfigs
---

# gcloud scc muteconfigs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc muteconfigs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc muteconfigs create - create a Security Command Center mute
        config

SYNOPSIS
    gcloud scc muteconfigs create MUTE_CONFIG [--description=DESCRIPTION]
        [--expiry-time=EXPIRY_TIME] [--filter=FILTER]
        [--location=LOCATION; default="global"] [--type=TYPE; default="static"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Security Command Center mute config.

EXAMPLES
    To create a mute config test-mute-config given organization 123 with a
    filter on category that equals to XSS_SCRIPTING, run:

        $ gcloud scc muteconfigs create test-mute-config \
            --organization=123 --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    To create a mute config test-mute-config given folder 456 with a filter on
    category that equals to XSS_SCRIPTING, run:

        $ gcloud scc muteconfigs create test-mute-config --folder=456 \
            --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    To create a mute config test-mute-config given project 789 with a filter on
    category that equals to XSS_SCRIPTING, run:

        $ gcloud scc muteconfigs create test-mute-config --project=789 \
            --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\""

    To create a mute config test-mute-config given organization 123,
    location=eu with a filter on category that equals to XSS_SCRIPTING, run:

        $ gcloud scc muteconfigs create test-mute-config \
            --organization=123 --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\"" --location=eu \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MUTE_CONFIG
        ID of the mute config or the full resource name of the mute config.

FLAGS
     --description=DESCRIPTION
        The text that will be used to describe a mute configuration.

     --expiry-time=EXPIRY_TIME
        The expiry of the mute config. Only applicable for dynamic configs. If
        the expiry is set, when the config expires, it is removed from all
        findings. See $ gcloud topic datetimes for information on supported
        time formats.

     --filter=FILTER
        The filter string which will applied to findings muted by a mute
        configuration.

     --location=LOCATION; default="global"
        When data residency controls are enabled, this attribute specifies the
        location in which the resource is located and applicable. The location
        attribute can be provided as part of the fully specified resource name
        or with the --location argument on the command line. The default
        location is global.

        NOTE: If you override the endpoint to a regional endpoint
        (https://cloud.google.com/security-command-center/docs/reference/rest/index.html?rep_location=global#regional-service-endpoint)
        you must specify the correct data location
        (https://cloud.google.com/security-command-center/docs/data-residency-support#locations)
        using this flag. The default location on this command is unrelated to
        the default location that is specified when data residency controls are
        enabled for Security Command Center.

        NOTE: If no location is specified, the default location is global AND
        the request will be routed to the SCC V1 API. To use the SCC V2 API -
        please explicitly specify the flag.

     --type=TYPE; default="static"
        The mute configuration type. Immutable after creation. TYPE must be one
        of: static, dynamic.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the mute config resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the mute config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the mute config resides. Formatted as
          projects/789 or just 789.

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
    This variant is also available:

        $ gcloud alpha scc muteconfigs create
```

### gcloud scc muteconfigs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc muteconfigs delete - delete a Security Command Center mute
        config

SYNOPSIS
    gcloud scc muteconfigs delete MUTE_CONFIG
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Security Command Center mute config.

EXAMPLES
    To delete a mute config given organization 123 with id test-mute-config,
    run:

        $ gcloud scc muteconfigs delete test-mute-config --organization=123 \
            --project=PROJECT_ID

    To delete a mute config given folder 456 with id test-mute-config, run:

        $ gcloud scc muteconfigs delete test-mute-config --folder=456 \
            --project=PROJECT_ID

    To delete a mute config given project 789 with id test-mute-config, run:

        $ gcloud scc muteconfigs delete test-mute-config --project=789

    To delete a mute config given organization 123 with id test-mute-config and
    location=eu, run:

        $ gcloud scc muteconfigs delete test-mute-config \
            --organization=123 --location=eu \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MUTE_CONFIG
        ID of the mute config or the full resource name of the mute config.

FLAGS
     --location=LOCATION; default="global"
        When data residency controls are enabled, this attribute specifies the
        location in which the resource is located and applicable. The location
        attribute can be provided as part of the fully specified resource name
        or with the --location argument on the command line. The default
        location is global.

        NOTE: If you override the endpoint to a regional endpoint
        (https://cloud.google.com/security-command-center/docs/reference/rest/index.html?rep_location=global#regional-service-endpoint)
        you must specify the correct data location
        (https://cloud.google.com/security-command-center/docs/data-residency-support#locations)
        using this flag. The default location on this command is unrelated to
        the default location that is specified when data residency controls are
        enabled for Security Command Center.

        NOTE: If no location is specified, the default location is global AND
        the request will be routed to the SCC V1 API. To use the SCC V2 API -
        please explicitly specify the flag.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the mute config resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the mute config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the mute config resides. Formatted as
          projects/789 or just 789.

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
    This variant is also available:

        $ gcloud alpha scc muteconfigs delete
```

### gcloud scc muteconfigs get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc muteconfigs get - get a Security Command Center mute config

SYNOPSIS
    gcloud scc muteconfigs get MUTE_CONFIG
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get a Security Command Center mute config.

EXAMPLES
    To get a mute config given organization 123 with id test-mute-config, run:

        $ gcloud scc muteconfigs get test-mute-config --organization=123 \
            --project=PROJECT_ID

    To get a mute config given folder 456 with id test-mute-config, run:

        $ gcloud scc muteconfigs get test-mute-config --folder=456 \
            --project=PROJECT_ID

    To get a mute config given project 789 with id test-mute-config, run:

        $ gcloud scc muteconfigs get test-mute-config --project=789

    To get a mute config given organization 123 with id test-mute-config and
    location=eu, run:

        $ gcloud scc muteconfigs get test-mute-config --organization=123 \
            --location=eu \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MUTE_CONFIG
        ID of the mute config or the full resource name of the mute config.

FLAGS
     --location=LOCATION; default="global"
        When data residency controls are enabled, this attribute specifies the
        location in which the resource is located and applicable. The location
        attribute can be provided as part of the fully specified resource name
        or with the --location argument on the command line. The default
        location is global.

        NOTE: If you override the endpoint to a regional endpoint
        (https://cloud.google.com/security-command-center/docs/reference/rest/index.html?rep_location=global#regional-service-endpoint)
        you must specify the correct data location
        (https://cloud.google.com/security-command-center/docs/data-residency-support#locations)
        using this flag. The default location on this command is unrelated to
        the default location that is specified when data residency controls are
        enabled for Security Command Center.

        NOTE: If no location is specified, the default location is global AND
        the request will be routed to the SCC V1 API. To use the SCC V2 API -
        please explicitly specify the flag.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the mute config resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the mute config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the mute config resides. Formatted as
          projects/789 or just 789.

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
    This variant is also available:

        $ gcloud alpha scc muteconfigs get
```

### gcloud scc muteconfigs list

Adapted (not in the official docs): in this help text, the `gcloud scc muteconfigs list` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER`), using the first alternative of each required choice (`--folder=FOLDER`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc muteconfigs list - listSecurity Command Center mute configs

SYNOPSIS
    gcloud scc muteconfigs list
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--location=LOCATION; default="global"] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Security Command Center mute configs.

EXAMPLES
    List mute configs under organization 123:

        $ gcloud scc muteconfigs list --organization=123

    List mute configs under folder 456:

        $ gcloud scc muteconfigs list --folder=456

    List mute configs under project 789:

        $ gcloud scc muteconfigs list --folder=FOLDER --project=789

        List mute configs under organization `_123_` and `location=eu`:

        $ gcloud scc muteconfigs list --organization=123 --location=eu

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER
          Folder where the mute config resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the mute config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the mute config resides. Formatted as
          projects/789 or just 789.

FLAGS
     --location=LOCATION; default="global"
        When data residency controls are enabled, this attribute specifies the
        location in which the resource is located and applicable. The location
        attribute can be provided as part of the fully specified resource name
        or with the --location argument on the command line. The default
        location is global.

        NOTE: If you override the endpoint to a regional endpoint
        (https://cloud.google.com/security-command-center/docs/reference/rest/index.html?rep_location=global#regional-service-endpoint)
        you must specify the correct data location
        (https://cloud.google.com/security-command-center/docs/data-residency-support#locations)
        using this flag. The default location on this command is unrelated to
        the default location that is specified when data residency controls are
        enabled for Security Command Center.

        NOTE: If no location is specified, the default location is global AND
        the request will be routed to the SCC V1 API. To use the SCC V2 API -
        please explicitly specify the flag.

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
    This variant is also available:

        $ gcloud alpha scc muteconfigs list
```

### gcloud scc muteconfigs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc muteconfigs update - update a Security Command Center mute
        config

SYNOPSIS
    gcloud scc muteconfigs update MUTE_CONFIG [--description=DESCRIPTION]
        [--expiry-time=EXPIRY_TIME] [--filter=FILTER]
        [--location=LOCATION; default="global"] [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Security Command Center mute config.

EXAMPLES
    Update a mute config with ID=test-mute-config under organization=123 with a
    filter on category that equals to XSS_SCRIPTING:

        $ gcloud scc muteconfigs update test-mute-config \
            --organization=123 --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    Update a mute config with ID=test-mute-config under folder=456 with a
    filter on category that equals to XSS_SCRIPTING:

        $ gcloud scc muteconfigs update test-mute-config --folder=456 \
            --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    Update a mute config with ID=test-mute-config under project=789 with a
    filter on category that equals to XSS_SCRIPTING:

        $ gcloud scc muteconfigs update test-mute-config --project=789 \
            --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\""

    Update a mute config with ID=test-mute-config under organization=123
    location=eu with a filter on category that equals to XSS_SCRIPTING:

        $ gcloud scc muteconfigs update test-mute-config \
            --organization=123 --description="This is a test mute config" \
            --filter="category=\"XSS_SCRIPTING\"" --location=eu \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MUTE_CONFIG
        ID of the mute config or the full resource name of the mute config.

FLAGS
     --description=DESCRIPTION
        The text that will be used to describe a mute configuration.

     --expiry-time=EXPIRY_TIME
        The expiry of the mute config. Only applicable for dynamic configs. If
        the expiry is set, when the config expires, it is removed from all
        findings. See $ gcloud topic datetimes for information on supported
        time formats.

     --filter=FILTER
        The filter string which will applied to findings muted by a mute
        configuration.

     --location=LOCATION; default="global"
        When data residency controls are enabled, this attribute specifies the
        location in which the resource is located and applicable. The location
        attribute can be provided as part of the fully specified resource name
        or with the --location argument on the command line. The default
        location is global.

        NOTE: If you override the endpoint to a regional endpoint
        (https://cloud.google.com/security-command-center/docs/reference/rest/index.html?rep_location=global#regional-service-endpoint)
        you must specify the correct data location
        (https://cloud.google.com/security-command-center/docs/data-residency-support#locations)
        using this flag. The default location on this command is unrelated to
        the default location that is specified when data residency controls are
        enabled for Security Command Center.

        NOTE: If no location is specified, the default location is global AND
        the request will be routed to the SCC V1 API. To use the SCC V2 API -
        please explicitly specify the flag.

     --update-mask=UPDATE_MASK
        Optional: If left unspecified (default), an update-mask is
        automatically created using the flags specified in the command and only
        those values are updated.

     At most one of these can be specified:

       --folder=FOLDER
          Folder where the mute config resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the mute config resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the mute config resides. Formatted as
          projects/789 or just 789.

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
    This variant is also available:

        $ gcloud alpha scc muteconfigs update
```

### gcloud alpha scc muteconfigs create

```text
NAME
    gcloud alpha scc muteconfigs create - create a Security Command Center mute
        config

SYNOPSIS
    gcloud alpha scc muteconfigs create MUTE_CONFIG [--description=DESCRIPTION]
        [--expiry-time=EXPIRY_TIME] [--filter=FILTER]
        [--location=LOCATION; default="global"] [--type=TYPE; default="static"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc muteconfigs delete

```text
NAME
    gcloud alpha scc muteconfigs delete - delete a Security Command Center mute
        config

SYNOPSIS
    gcloud alpha scc muteconfigs delete MUTE_CONFIG
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc muteconfigs get

```text
NAME
    gcloud alpha scc muteconfigs get - get a Security Command Center mute
        config

SYNOPSIS
    gcloud alpha scc muteconfigs get MUTE_CONFIG
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc muteconfigs list

```text
NAME
    gcloud alpha scc muteconfigs list - listSecurity Command Center mute
        configs

SYNOPSIS
    gcloud alpha scc muteconfigs list
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--location=LOCATION; default="global"] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc muteconfigs update

```text
NAME
    gcloud alpha scc muteconfigs update - update a Security Command Center mute
        config

SYNOPSIS
    gcloud alpha scc muteconfigs update MUTE_CONFIG [--description=DESCRIPTION]
        [--expiry-time=EXPIRY_TIME] [--filter=FILTER]
        [--location=LOCATION; default="global"] [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc muteconfigs create` | `MUTE_CONFIG` | POSITIONAL ARGUMENTS | ID of the mute config or the full resource name of the mute config. |
| `gcloud scc muteconfigs create` | `--description=DESCRIPTION` | FLAGS | The text that will be used to describe a mute configuration. |
| `gcloud scc muteconfigs create` | `--expiry-time=EXPIRY_TIME` | FLAGS | The expiry of the mute config. |
| `gcloud scc muteconfigs create` | `--filter=FILTER` | FLAGS | The filter string which will applied to findings muted by a mute configuration. |
| `gcloud scc muteconfigs create` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc muteconfigs create` | `--type=TYPE` | FLAGS | The mute configuration type. Default: "static". |
| `gcloud scc muteconfigs create` | `--folder=FOLDER` | FLAGS | Folder where the mute config resides. |
| `gcloud scc muteconfigs create` | `--organization=ORGANIZATION` | FLAGS | Organization where the mute config resides. |
| `gcloud scc muteconfigs create` | `--project=PROJECT` | FLAGS | Project (id or number) where the mute config resides. |
| `gcloud scc muteconfigs delete` | `MUTE_CONFIG` | POSITIONAL ARGUMENTS | ID of the mute config or the full resource name of the mute config. |
| `gcloud scc muteconfigs delete` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc muteconfigs delete` | `--folder=FOLDER` | FLAGS | Folder where the mute config resides. |
| `gcloud scc muteconfigs delete` | `--organization=ORGANIZATION` | FLAGS | Organization where the mute config resides. |
| `gcloud scc muteconfigs delete` | `--project=PROJECT` | FLAGS | Project (id or number) where the mute config resides. |
| `gcloud scc muteconfigs get` | `MUTE_CONFIG` | POSITIONAL ARGUMENTS | ID of the mute config or the full resource name of the mute config. |
| `gcloud scc muteconfigs get` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc muteconfigs get` | `--folder=FOLDER` | FLAGS | Folder where the mute config resides. |
| `gcloud scc muteconfigs get` | `--organization=ORGANIZATION` | FLAGS | Organization where the mute config resides. |
| `gcloud scc muteconfigs get` | `--project=PROJECT` | FLAGS | Project (id or number) where the mute config resides. |
| `gcloud scc muteconfigs list` | `--folder=FOLDER` | REQUIRED FLAGS | Folder where the mute config resides. |
| `gcloud scc muteconfigs list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization where the mute config resides. |
| `gcloud scc muteconfigs list` | `--project=PROJECT` | REQUIRED FLAGS | Project (id or number) where the mute config resides. |
| `gcloud scc muteconfigs list` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc muteconfigs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc muteconfigs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc muteconfigs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc muteconfigs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc muteconfigs update` | `MUTE_CONFIG` | POSITIONAL ARGUMENTS | ID of the mute config or the full resource name of the mute config. |
| `gcloud scc muteconfigs update` | `--description=DESCRIPTION` | FLAGS | The text that will be used to describe a mute configuration. |
| `gcloud scc muteconfigs update` | `--expiry-time=EXPIRY_TIME` | FLAGS | The expiry of the mute config. |
| `gcloud scc muteconfigs update` | `--filter=FILTER` | FLAGS | The filter string which will applied to findings muted by a mute configuration. |
| `gcloud scc muteconfigs update` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc muteconfigs update` | `--update-mask=UPDATE_MASK` | FLAGS | Optional: If left unspecified (default), an update-mask is automatically created using the flags specified in the command and only those values are updated. |
| `gcloud scc muteconfigs update` | `--folder=FOLDER` | FLAGS | Folder where the mute config resides. |
| `gcloud scc muteconfigs update` | `--organization=ORGANIZATION` | FLAGS | Organization where the mute config resides. |
| `gcloud scc muteconfigs update` | `--project=PROJECT` | FLAGS | Project (id or number) where the mute config resides. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `get` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the example of `gcloud scc muteconfigs list` (added: `--folder=FOLDER`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders. Replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc muteconfigs list` requires one of 3 alternatives; the example uses the first one listed (`--folder=FOLDER`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/muteconfigs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
