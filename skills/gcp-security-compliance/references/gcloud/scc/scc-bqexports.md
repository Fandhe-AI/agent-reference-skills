---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/bqexports
---

# gcloud scc bqexports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc bqexports create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc bqexports create - create a Security Command Center BigQuery
        export

SYNOPSIS
    gcloud scc bqexports create BIG_QUERY_EXPORT --dataset=DATASET
        [--[no-]deletion-notifications-enabled] [--description=DESCRIPTION]
        [--filter=FILTER] [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Security Command Center BigQuery export.

    BigQuery exports that are created with Security Command Center API V2 and
    later include a location attribute. If a location is not specified, the
    default global location is used. For example, the following BigQuery export
    name has location=global attribute:
    organizations/123/locations/global/bigQueryExports/test-bq-export.

EXAMPLES
    To create a BigQuery export test-bq-export given organization 123 with a
    dataset abc in project 234 and filter on category that equals to
    XSS_SCRIPTING, run:

        $ gcloud scc bqexports create test-bq-export --organization=123 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    To create a BigQuery export test-bq-export given folder 456 with a dataset
    abc in project 234 and filter on category that equals to XSS_SCRIPTING,
    run:

        $ gcloud scc bqexports create test-bq-export --folder=456 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    To create a BigQuery export test-bq-export given project 789 with a dataset
    abc in project 234 and filter on category that equals to XSS_SCRIPTING,
    run:

        $ gcloud scc bqexports create test-bq-export --project=789 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\""

    To create a BigQuery export test-bq-export given organization 123 and
    location=global to send findings with category=XSS_SCRIPTING to the
    BigQuery dataset abc in project 234, run:

        $ gcloud scc bqexports create test-bq-export --organization=123 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\"" --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BIG_QUERY_EXPORT
        ID of the BigQuery export e.g. my-bq-export or the full resource name
        of the BigQuery export e.g.
        organizations/123/bigQueryExports/my-bq-export.

REQUIRED FLAGS
     --dataset=DATASET
        The dataset to write findings updates to.

OPTIONAL FLAGS
     --[no-]deletion-notifications-enabled
        Indicates whether the notifications will be sent for deleted findings.
        Use --deletion-notifications-enabled to enable and
        --no-deletion-notifications-enabled to disable.

     --description=DESCRIPTION
        The text that will be used to describe a BigQuery export.

     --filter=FILTER
        The filter string which will applied to findings muted by a BigQuery
        export.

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
          Folder where the BigQuery export resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the BigQuery export resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the BigQuery export resides. Formatted
          as projects/789 or just 789.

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
```

### gcloud scc bqexports delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc bqexports delete - delete a Security Command Center BigQuery
        export

SYNOPSIS
    gcloud scc bqexports delete BIG_QUERY_EXPORT
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Security Command Center BigQuery export.

    BigQuery exports that are created with Security Command Center API V2 and
    later include a location attribute. If the location attribute is included
    in the resource name of a BigQuery export, you must specify it when
    referencing the export. For example, the following BigQuery export name has
    location=eu: organizations/123/locations/eu/bigQueryExports/test-bq-export.

EXAMPLES
    To delete a BigQuery export given organization 123 with id test-bq-export,
    run:

        $ gcloud scc bqexports delete test-bq-export --organization=123 \
            --project=PROJECT_ID

    To delete a BigQuery export given folder 456 with id test-bq-export, run:

        $ gcloud scc bqexports delete test-bq-export --folder=456 \
            --project=PROJECT_ID

    To delete a BigQuery export given project 789 with id test-bq-export, run:

        $ gcloud scc bqexports delete test-bq-export --project=789

    To delete the BigQuery export test-bq-export, with location=global, from
    organization 123, run:

        $ gcloud scc bqexports delete test-bq-export --organization=123 \
            --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BIG_QUERY_EXPORT
        ID of the BigQuery export e.g. my-bq-export or the full resource name
        of the BigQuery export e.g.
        organizations/123/bigQueryExports/my-bq-export.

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
          Folder where the BigQuery export resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the BigQuery export resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the BigQuery export resides. Formatted
          as projects/789 or just 789.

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
```

### gcloud scc bqexports get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc bqexports get - get a Security Command Center BigQuery export

SYNOPSIS
    gcloud scc bqexports get BIG_QUERY_EXPORT
        [--location=LOCATION; default="global"]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get a Security Command Center BigQuery export.

    BigQuery exports that are created with Security Command Center API V2 and
    later include a location attribute. If the location attribute is included
    in the resource name of a BigQuery export, you must specify it when
    referencing the export. For example, the following BigQuery export name has
    location=eu: organizations/123/locations/eu/bigQueryExports/test-bq-export.

EXAMPLES
    To get a BigQuery export under given organization 123 with id
    test-bq-export, run:

        $ gcloud scc bqexports get test-bq-export --organization=123 \
            --project=PROJECT_ID

    To get a BigQuery export under given folder 456 with id test-bq-export,
    run:

        $ gcloud scc bqexports get test-bq-export --folder=456 \
            --project=PROJECT_ID

    To get a BigQuery export under given project 789 with id test-bq-export,
    run:

        $ gcloud scc bqexports get test-bq-export --project=789

    To get a BigQuery export under given organization 123 with id
    test-bq-export, and location=global run:

        $ gcloud scc bqexports get test-bq-export --organization=123 \
            --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BIG_QUERY_EXPORT
        ID of the BigQuery export e.g. my-bq-export or the full resource name
        of the BigQuery export e.g.
        organizations/123/bigQueryExports/my-bq-export.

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
          Folder where the BigQuery export resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the BigQuery export resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the BigQuery export resides. Formatted
          as projects/789 or just 789.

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
```

### gcloud scc bqexports list

Adapted (not in the official docs): in this help text, the `gcloud scc bqexports list` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER`), using the first alternative of each required choice (`--folder=FOLDER`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc bqexports list - list Security Command Center BigQuery exports

SYNOPSIS
    gcloud scc bqexports list
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--location=LOCATION; default="global"] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Security Command Center BigQuery exports.

        BigQuery exports that are created with Security Command Center API V2 and
        later include a `location` attribute. Include the `--location` flag to
        list BigQuery exports with `location` attribute other than `global`.

EXAMPLES
    List BigQuery exports under organization 123:

        $ gcloud scc bqexports list --organization=123

    List BigQuery exports under folder 456:

        $ gcloud scc bqexports list --folder=456

    List BigQuery exports under project 789:

        $ gcloud scc bqexports list --folder=FOLDER --project=789

    List BigQuery exports under organization 123 and location global:

        $ gcloud scc bqexports list --organization=123 --location=global

    List BigQuery exports under organization 123 and location=eu:

        $ gcloud scc bqexports list --organization=123 --location=eu

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER
          Folder where the BigQuery export resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the BigQuery export resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the BigQuery export resides. Formatted
          as projects/789 or just 789.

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
```

### gcloud scc bqexports update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc bqexports update - update a Security Command Center BigQuery
        export

SYNOPSIS
    gcloud scc bqexports update BIG_QUERY_EXPORT [--dataset=DATASET]
        [--[no-]deletion-notifications-enabled] [--description=DESCRIPTION]
        [--filter=FILTER] [--location=LOCATION; default="global"]
        [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Security Command Center BigQuery export.

    BigQuery exports that are created with Security Command Center API V2 and
    later include a location attribute. If the location attribute is included
    in the resource name of a BigQuery export, you must specify it when
    referencing the export. For example, the following BigQuery export name has
    location=eu: organizations/123/locations/eu/bigQueryExports/test-bq-export.

EXAMPLES
    Update a BigQuery export with id test-bq-export under organization 123 with
    a dataset abc in project 234 and a filter on category that equals to
    XSS_SCRIPTING:

        $ gcloud scc bqexports update test-bq-export --organization=123 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    Update a BigQuery export with id test-bq-export under folder 456 with a
    dataset abc in project 234 and a filter on category that equals to
    XSS_SCRIPTING:

        $ gcloud scc bqexports update test-bq-export --folder=456 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\"" \
            --project=PROJECT_ID

    Update a BigQuery export with id test-bq-export under project 789 with a
    dataset abc in project 234 and a filter on category that equals to
    XSS_SCRIPTING:

        $ gcloud scc bqexports update test-bq-export --project=789 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\""

    Update a BigQuery export test-bq-export in organization 123 and
    location=global. This command updates the target dataset to
    projects/234/datasets/abc, the export description to This is a test
    BigQuery export and the export filter to XSS_SCRIPTING:

        $ gcloud scc bqexports update test-bq-export --organization=123 \
            --dataset=projects/234/datasets/abc \
            --description="This is a test BigQuery export" \
            --filter="category=\"XSS_SCRIPTING\"" --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BIG_QUERY_EXPORT
        ID of the BigQuery export e.g. my-bq-export or the full resource name
        of the BigQuery export e.g.
        organizations/123/bigQueryExports/my-bq-export.

FLAGS
     --dataset=DATASET
        The dataset to write findings updates to.

     --[no-]deletion-notifications-enabled
        Indicates whether the notifications will be sent for deleted findings.
        Use --deletion-notifications-enabled to enable and
        --no-deletion-notifications-enabled to disable.

     --description=DESCRIPTION
        The text that will be used to describe a BigQuery export.

     --filter=FILTER
        The filter string which will applied to findings muted by a BigQuery
        export.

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
          Folder where the BigQuery export resides. Formatted as folders/456 or
          just 456.

       --organization=ORGANIZATION
          Organization where the BigQuery export resides. Formatted as
          organizations/123 or just 123.

       --project=PROJECT
          Project (id or number) where the BigQuery export resides. Formatted
          as projects/789 or just 789.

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
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc bqexports create` | `BIG_QUERY_EXPORT` | POSITIONAL ARGUMENTS | ID of the BigQuery export e.g. my-bq-export or the full resource name of the BigQuery export e.g. organizations/123/bigQueryExports/my-bq-export. |
| `gcloud scc bqexports create` | `--dataset=DATASET` | REQUIRED FLAGS | The dataset to write findings updates to. |
| `gcloud scc bqexports create` | `--[no-]deletion-notifications-enabled` | OPTIONAL FLAGS | Indicates whether the notifications will be sent for deleted findings. |
| `gcloud scc bqexports create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The text that will be used to describe a BigQuery export. |
| `gcloud scc bqexports create` | `--filter=FILTER` | OPTIONAL FLAGS | The filter string which will applied to findings muted by a BigQuery export. |
| `gcloud scc bqexports create` | `--location=LOCATION` | OPTIONAL FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc bqexports create` | `--folder=FOLDER` | OPTIONAL FLAGS | Folder where the BigQuery export resides. |
| `gcloud scc bqexports create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization where the BigQuery export resides. |
| `gcloud scc bqexports create` | `--project=PROJECT` | OPTIONAL FLAGS | Project (id or number) where the BigQuery export resides. |
| `gcloud scc bqexports delete` | `BIG_QUERY_EXPORT` | POSITIONAL ARGUMENTS | ID of the BigQuery export e.g. my-bq-export or the full resource name of the BigQuery export e.g. organizations/123/bigQueryExports/my-bq-export. |
| `gcloud scc bqexports delete` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc bqexports delete` | `--folder=FOLDER` | FLAGS | Folder where the BigQuery export resides. |
| `gcloud scc bqexports delete` | `--organization=ORGANIZATION` | FLAGS | Organization where the BigQuery export resides. |
| `gcloud scc bqexports delete` | `--project=PROJECT` | FLAGS | Project (id or number) where the BigQuery export resides. |
| `gcloud scc bqexports get` | `BIG_QUERY_EXPORT` | POSITIONAL ARGUMENTS | ID of the BigQuery export e.g. my-bq-export or the full resource name of the BigQuery export e.g. organizations/123/bigQueryExports/my-bq-export. |
| `gcloud scc bqexports get` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc bqexports get` | `--folder=FOLDER` | FLAGS | Folder where the BigQuery export resides. |
| `gcloud scc bqexports get` | `--organization=ORGANIZATION` | FLAGS | Organization where the BigQuery export resides. |
| `gcloud scc bqexports get` | `--project=PROJECT` | FLAGS | Project (id or number) where the BigQuery export resides. |
| `gcloud scc bqexports list` | `--folder=FOLDER` | REQUIRED FLAGS | Folder where the BigQuery export resides. |
| `gcloud scc bqexports list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization where the BigQuery export resides. |
| `gcloud scc bqexports list` | `--project=PROJECT` | REQUIRED FLAGS | Project (id or number) where the BigQuery export resides. |
| `gcloud scc bqexports list` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc bqexports list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc bqexports list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc bqexports list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc bqexports list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc bqexports update` | `BIG_QUERY_EXPORT` | POSITIONAL ARGUMENTS | ID of the BigQuery export e.g. my-bq-export or the full resource name of the BigQuery export e.g. organizations/123/bigQueryExports/my-bq-export. |
| `gcloud scc bqexports update` | `--dataset=DATASET` | FLAGS | The dataset to write findings updates to. |
| `gcloud scc bqexports update` | `--[no-]deletion-notifications-enabled` | FLAGS | Indicates whether the notifications will be sent for deleted findings. |
| `gcloud scc bqexports update` | `--description=DESCRIPTION` | FLAGS | The text that will be used to describe a BigQuery export. |
| `gcloud scc bqexports update` | `--filter=FILTER` | FLAGS | The filter string which will applied to findings muted by a BigQuery export. |
| `gcloud scc bqexports update` | `--location=LOCATION` | FLAGS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. Default: "global". |
| `gcloud scc bqexports update` | `--update-mask=UPDATE_MASK` | FLAGS | Optional: If left unspecified (default), an update-mask is automatically created using the flags specified in the command and only those values are updated. |
| `gcloud scc bqexports update` | `--folder=FOLDER` | FLAGS | Folder where the BigQuery export resides. |
| `gcloud scc bqexports update` | `--organization=ORGANIZATION` | FLAGS | Organization where the BigQuery export resides. |
| `gcloud scc bqexports update` | `--project=PROJECT` | FLAGS | Project (id or number) where the BigQuery export resides. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `get` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the example of `gcloud scc bqexports list` (added: `--folder=FOLDER`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders. Replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc bqexports list` requires one of 3 alternatives; the example uses the first one listed (`--folder=FOLDER`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/bqexports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
