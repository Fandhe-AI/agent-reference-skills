---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/applications/workloads
---

# gcloud apphub applications workloads

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apphub applications workloads create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_ID`, `DISCOVERED_WORKLOAD_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub applications workloads create - create an Apphub application
        workload

SYNOPSIS
    gcloud apphub applications workloads create
        (WORKLOAD : --application=APPLICATION --location=LOCATION)
        --discovered-workload=DISCOVERED_WORKLOAD [--async]
        [--business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [--criticality-type=CRITICALITY_TYPE] [--description=DESCRIPTION]
        [--developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [--display-name=DISPLAY_NAME] [--environment-type=ENVIRONMENT_TYPE]
        [--operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Apphub application workload.

EXAMPLES
    To create the Workload my-workload with discovered workload
    DISCOVERED_WORKLOAD_ID in the Application APPLICATION_ID in location us-east1, run:

        $ gcloud apphub applications workloads create my-workload \
            --application=APPLICATION_ID --location=us-east1 \
            --discovered-workload=DISCOVERED_WORKLOAD_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload resource - The Workload resource. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument WORKLOAD on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKLOAD
          ID of the workload or fully qualified identifier for the workload.

          To set the workload attribute:
          + provide the argument WORKLOAD on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --application=APPLICATION
          Name for the application

          To set the application attribute:
          + provide the argument WORKLOAD on the command line with a fully
            specified name;
          + provide the argument --application on the command line.

       --location=LOCATION
          The Cloud location for the workload.

          To set the location attribute:
          + provide the argument WORKLOAD on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     DiscoveredWorkload resource - The discovered workload resource. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --discovered-workload on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --discovered-workload on the command line with a
        fully specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --discovered-workload=DISCOVERED_WORKLOAD
          ID of the discoveredWorkload or fully qualified identifier for the
          discoveredWorkload.

          To set the discovered_workload attribute:
          + provide the argument --discovered-workload on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Business owners of the workload

     --criticality-type=CRITICALITY_TYPE
        Criticality Type of the workload. CRITICALITY_TYPE must be one of:

         HIGH
            High impact
         LOW
            Low impact
         MEDIUM
            Medium impact
         MISSION_CRITICAL
            Mission critical service, application or workload
         TYPE_UNSPECIFIED
            Unspecified criticality type

     --description=DESCRIPTION
        Description of the Workload

     --developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Developer owners of the workload

     --display-name=DISPLAY_NAME
        Human-friendly display name

     --environment-type=ENVIRONMENT_TYPE
        Environment Type of the workload. ENVIRONMENT_TYPE must be one of:

         DEVELOPMENT
            Development environment
         PRODUCTION
            Production environment
         STAGING
            Staging environment
         TEST
            Test environment
         TYPE_UNSPECIFIED
            Unspecified environment type

     --operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Operator owners of the workload

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub applications workloads create
```

### gcloud apphub applications workloads delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_ID`, `WORKLOAD_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub applications workloads delete - delete an Apphub application
        workload

SYNOPSIS
    gcloud apphub applications workloads delete
        (WORKLOAD : --application=APPLICATION --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Apphub application workload.

EXAMPLES
    To delete the Workload WORKLOAD_ID from the Application APPLICATION_ID in location
    us-east1, run:

        $ gcloud apphub applications workloads delete WORKLOAD_ID \
            --application=APPLICATION_ID --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload resource - The Workload ID. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument workload on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKLOAD
          ID of the workload or fully qualified identifier for the workload.

          To set the workload attribute:
          + provide the argument workload on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --application=APPLICATION
          Name for the application

          To set the application attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --application on the command line.

       --location=LOCATION
          The Cloud location for the workload.

          To set the location attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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
    This variant is also available:

        $ gcloud alpha apphub applications workloads delete
```

### gcloud apphub applications workloads describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_ID`, `WORKLOAD_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub applications workloads describe - describe an Apphub
        application workload

SYNOPSIS
    gcloud apphub applications workloads describe
        (WORKLOAD : --application=APPLICATION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Apphub application workload.

EXAMPLES
    To describe the Workload WORKLOAD_ID in the Application APPLICATION_ID in location
    us-east1, run:

        $ gcloud apphub applications workloads describe WORKLOAD_ID \
            --application=APPLICATION_ID --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload resource - The Workload ID. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument workload on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKLOAD
          ID of the workload or fully qualified identifier for the workload.

          To set the workload attribute:
          + provide the argument workload on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --application=APPLICATION
          Name for the application

          To set the application attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --application on the command line.

       --location=LOCATION
          The Cloud location for the workload.

          To set the location attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub applications workloads describe
```

### gcloud apphub applications workloads list

```text
NAME
    gcloud apphub applications workloads list - list Apphub application
        workloads

SYNOPSIS
    gcloud apphub applications workloads list
        (--application=APPLICATION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Apphub application workloads.

EXAMPLES
    To list all Workloads in the Application my-app in location us-east1, run:

        $ gcloud apphub applications workloads list --application=my-app \
            --location=us-east1

REQUIRED FLAGS
     Application resource - The Application ID. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --application on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --application=APPLICATION
          ID of the application or fully qualified identifier for the
          application.

          To set the application attribute:
          + provide the argument --application on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The Cloud location for the application.

          To set the location attribute:
          + provide the argument --application on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    This variant is also available:

        $ gcloud alpha apphub applications workloads list
```

### gcloud apphub applications workloads update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_ID`, `WORKLOAD_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub applications workloads update - update an Apphub application
        workload

SYNOPSIS
    gcloud apphub applications workloads update
        (WORKLOAD : --application=APPLICATION --location=LOCATION) [--async]
        [--business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [--criticality-type=CRITICALITY_TYPE] [--description=DESCRIPTION]
        [--developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [--display-name=DISPLAY_NAME] [--environment-type=ENVIRONMENT_TYPE]
        [--operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Apphub application workload.

EXAMPLES
    To update the Workload WORKLOAD_ID with a new environment prod in the
    Application APPLICATION_ID in location us-east1, run:

        $ gcloud apphub applications workloads update WORKLOAD_ID \
            --environment-type=TEST --application=APPLICATION_ID --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload resource - The Workload ID. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument workload on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKLOAD
          ID of the workload or fully qualified identifier for the workload.

          To set the workload attribute:
          + provide the argument workload on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --application=APPLICATION
          Name for the application

          To set the application attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --application on the command line.

       --location=LOCATION
          The Cloud location for the workload.

          To set the location attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Business owners of the workload

     --criticality-type=CRITICALITY_TYPE
        Criticality Type of the workload. CRITICALITY_TYPE must be one of:

         HIGH
            High impact
         LOW
            Low impact
         MEDIUM
            Medium impact
         MISSION_CRITICAL
            Mission critical service, application or workload
         TYPE_UNSPECIFIED
            Unspecified criticality type

     --description=DESCRIPTION
        Description of the Workload

     --developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Developer owners of the workload

     --display-name=DISPLAY_NAME
        Human-friendly display name

     --environment-type=ENVIRONMENT_TYPE
        Environment Type of the workload. ENVIRONMENT_TYPE must be one of:

         DEVELOPMENT
            Development environment
         PRODUCTION
            Production environment
         STAGING
            Staging environment
         TEST
            Test environment
         TYPE_UNSPECIFIED
            Unspecified environment type

     --operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Operator owners of the workload

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub applications workloads update
```

### gcloud alpha apphub applications workloads create

```text
NAME
    gcloud alpha apphub applications workloads create - create an Apphub
        application workload

SYNOPSIS
    gcloud alpha apphub applications workloads create
        (WORKLOAD : --application=APPLICATION --location=LOCATION)
        --discovered-workload=DISCOVERED_WORKLOAD [--async]
        [--business-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]]
        [--criticality-type=CRITICALITY_TYPE] [--description=DESCRIPTION]
        [--developer-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]]
        [--display-name=DISPLAY_NAME] [--environment-type=ENVIRONMENT_TYPE]
        [--operator-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub applications workloads delete

```text
NAME
    gcloud alpha apphub applications workloads delete - delete an Apphub
        application workload

SYNOPSIS
    gcloud alpha apphub applications workloads delete
        (WORKLOAD : --application=APPLICATION --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub applications workloads describe

```text
NAME
    gcloud alpha apphub applications workloads describe - describe an Apphub
        application workload

SYNOPSIS
    gcloud alpha apphub applications workloads describe
        (WORKLOAD : --application=APPLICATION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub applications workloads list

```text
NAME
    gcloud alpha apphub applications workloads list - list Apphub application
        workloads

SYNOPSIS
    gcloud alpha apphub applications workloads list
        (--application=APPLICATION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub applications workloads update

```text
NAME
    gcloud alpha apphub applications workloads update - update an Apphub
        application workload

SYNOPSIS
    gcloud alpha apphub applications workloads update
        (WORKLOAD : --application=APPLICATION --location=LOCATION) [--async]
        [--business-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]]
        [--criticality-type=CRITICALITY_TYPE] [--description=DESCRIPTION]
        [--developer-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]]
        [--display-name=DISPLAY_NAME] [--environment-type=ENVIRONMENT_TYPE]
        [--operator-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apphub applications workloads create` | `WORKLOAD` | POSITIONAL ARGUMENTS | ID of the workload or fully qualified identifier for the workload. |
| `gcloud apphub applications workloads create` | `--application=APPLICATION` | POSITIONAL ARGUMENTS | Name for the application |
| `gcloud apphub applications workloads create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the workload. |
| `gcloud apphub applications workloads create` | `--discovered-workload=DISCOVERED_WORKLOAD` | REQUIRED FLAGS | ID of the discoveredWorkload or fully qualified identifier for the discoveredWorkload. |
| `gcloud apphub applications workloads create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apphub applications workloads create` | `--business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | OPTIONAL FLAGS | Business owners of the workload |
| `gcloud apphub applications workloads create` | `--criticality-type=CRITICALITY_TYPE` | OPTIONAL FLAGS | Criticality Type of the workload. |
| `gcloud apphub applications workloads create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the Workload |
| `gcloud apphub applications workloads create` | `--developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | OPTIONAL FLAGS | Developer owners of the workload |
| `gcloud apphub applications workloads create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Human-friendly display name |
| `gcloud apphub applications workloads create` | `--environment-type=ENVIRONMENT_TYPE` | OPTIONAL FLAGS | Environment Type of the workload. |
| `gcloud apphub applications workloads create` | `--operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | OPTIONAL FLAGS | Operator owners of the workload |
| `gcloud apphub applications workloads delete` | `WORKLOAD` | POSITIONAL ARGUMENTS | ID of the workload or fully qualified identifier for the workload. |
| `gcloud apphub applications workloads delete` | `--application=APPLICATION` | POSITIONAL ARGUMENTS | Name for the application |
| `gcloud apphub applications workloads delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the workload. |
| `gcloud apphub applications workloads delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apphub applications workloads describe` | `WORKLOAD` | POSITIONAL ARGUMENTS | ID of the workload or fully qualified identifier for the workload. |
| `gcloud apphub applications workloads describe` | `--application=APPLICATION` | POSITIONAL ARGUMENTS | Name for the application |
| `gcloud apphub applications workloads describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the workload. |
| `gcloud apphub applications workloads list` | `--application=APPLICATION` | REQUIRED FLAGS | ID of the application or fully qualified identifier for the application. |
| `gcloud apphub applications workloads list` | `--location=LOCATION` | REQUIRED FLAGS | The Cloud location for the application. |
| `gcloud apphub applications workloads list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apphub applications workloads list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apphub applications workloads list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apphub applications workloads list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apphub applications workloads list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apphub applications workloads update` | `WORKLOAD` | POSITIONAL ARGUMENTS | ID of the workload or fully qualified identifier for the workload. |
| `gcloud apphub applications workloads update` | `--application=APPLICATION` | POSITIONAL ARGUMENTS | Name for the application |
| `gcloud apphub applications workloads update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the workload. |
| `gcloud apphub applications workloads update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apphub applications workloads update` | `--business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | FLAGS | Business owners of the workload |
| `gcloud apphub applications workloads update` | `--criticality-type=CRITICALITY_TYPE` | FLAGS | Criticality Type of the workload. |
| `gcloud apphub applications workloads update` | `--description=DESCRIPTION` | FLAGS | Description of the Workload |
| `gcloud apphub applications workloads update` | `--developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | FLAGS | Developer owners of the workload |
| `gcloud apphub applications workloads update` | `--display-name=DISPLAY_NAME` | FLAGS | Human-friendly display name |
| `gcloud apphub applications workloads update` | `--environment-type=ENVIRONMENT_TYPE` | FLAGS | Environment Type of the workload. |
| `gcloud apphub applications workloads update` | `--operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | FLAGS | Operator owners of the workload |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_ID`, `DISCOVERED_WORKLOAD_ID`, `WORKLOAD_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/applications/workloads (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
