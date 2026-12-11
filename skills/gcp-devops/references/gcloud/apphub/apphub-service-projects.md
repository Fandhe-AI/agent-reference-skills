---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/service-projects
---

# gcloud apphub service-projects

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apphub service-projects add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_PROJECT_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub service-projects add - add an Apphub service project

SYNOPSIS
    gcloud apphub service-projects add (SERVICE_PROJECT : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an Apphub service project.

EXAMPLES
    To add the service project SERVICE_PROJECT_ID to the host project
    PROJECT_ID, run:

        $ gcloud apphub service-projects add SERVICE_PROJECT_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     ServiceProjectAttachment resource - The Service Project ID. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service_project on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_PROJECT
          ID of the ServiceProjectAttachment or fully qualified identifier for
          the ServiceProjectAttachment.

          To set the service_project attribute:
          + provide the argument service_project on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the ServiceProjectAttachment.

          To set the location attribute:
          + provide the argument service_project on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + Service project attachments only support global location.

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

        $ gcloud alpha apphub service-projects add
```

### gcloud apphub service-projects describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_PROJECT_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub service-projects describe - describe an Apphub service
        project

SYNOPSIS
    gcloud apphub service-projects describe
        (SERVICE_PROJECT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Apphub service project.

EXAMPLES
    To describe the service project SERVICE_PROJECT_ID attached to the host
    project PROJECT_ID, run:

        $ gcloud apphub service-projects describe SERVICE_PROJECT_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     ServiceProjectAttachment resource - The Service Project ID. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service_project on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_PROJECT
          ID of the ServiceProjectAttachment or fully qualified identifier for
          the ServiceProjectAttachment.

          To set the service_project attribute:
          + provide the argument service_project on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the ServiceProjectAttachment.

          To set the location attribute:
          + provide the argument service_project on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + Service project attachments only support global location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub service-projects describe
```

### gcloud apphub service-projects detach

Adapted (not in the official docs): in this help text, the `detach` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub service-projects detach - detach an Apphub service project

SYNOPSIS
    gcloud apphub service-projects detach [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Detach an Apphub service project.

EXAMPLES
    To detach the service project PROJECT_ID, run:

        $ gcloud apphub service-projects detach --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub service-projects detach
```

### gcloud apphub service-projects list

```text
NAME
    gcloud apphub service-projects list - list Apphub service projects

SYNOPSIS
    gcloud apphub service-projects list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Apphub service projects.

EXAMPLES
    To list all service projects attached to the host project my-host-project,
    run:

        $ gcloud apphub service-projects list --project=my-host-project

FLAGS
     Location resource - Location. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * Service project attachments only support global location with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * Service project attachments only support global location.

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

        $ gcloud alpha apphub service-projects list
```

### gcloud apphub service-projects lookup

```text
NAME
    gcloud apphub service-projects lookup - lookup an Apphub service project

SYNOPSIS
    gcloud apphub service-projects lookup [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lookup an Apphub service project.

EXAMPLES
    To lookup the service project my-service-project, run:

        $ gcloud apphub service-projects lookup --project=my-service-project

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub service-projects lookup
```

### gcloud apphub service-projects remove

Adapted (not in the official docs): in this help text, the `remove` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_PROJECT_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub service-projects remove - remove an Apphub service project

SYNOPSIS
    gcloud apphub service-projects remove
        (SERVICE_PROJECT : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an Apphub service project.

EXAMPLES
    To remove the service project SERVICE_PROJECT_ID from the host project
    PROJECT_ID, run:

        $ gcloud apphub service-projects remove SERVICE_PROJECT_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     ServiceProjectAttachment resource - The Service Project ID. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service_project on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_PROJECT
          ID of the ServiceProjectAttachment or fully qualified identifier for
          the ServiceProjectAttachment.

          To set the service_project attribute:
          + provide the argument service_project on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the ServiceProjectAttachment.

          To set the location attribute:
          + provide the argument service_project on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + Service project attachments only support global location.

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

        $ gcloud alpha apphub service-projects remove
```

### gcloud alpha apphub service-projects add

```text
NAME
    gcloud alpha apphub service-projects add - add an Apphub service project

SYNOPSIS
    gcloud alpha apphub service-projects add
        (SERVICE_PROJECT : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub service-projects describe

```text
NAME
    gcloud alpha apphub service-projects describe - describe an Apphub service
        project

SYNOPSIS
    gcloud alpha apphub service-projects describe
        (SERVICE_PROJECT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub service-projects detach

```text
NAME
    gcloud alpha apphub service-projects detach - detach an Apphub service
        project

SYNOPSIS
    gcloud alpha apphub service-projects detach [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub service-projects list

```text
NAME
    gcloud alpha apphub service-projects list - list Apphub service projects

SYNOPSIS
    gcloud alpha apphub service-projects list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub service-projects lookup

```text
NAME
    gcloud alpha apphub service-projects lookup - lookup an Apphub service
        project

SYNOPSIS
    gcloud alpha apphub service-projects lookup [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apphub service-projects remove

```text
NAME
    gcloud alpha apphub service-projects remove - remove an Apphub service
        project

SYNOPSIS
    gcloud alpha apphub service-projects remove
        (SERVICE_PROJECT : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apphub service-projects add` | `SERVICE_PROJECT` | POSITIONAL ARGUMENTS | ID of the ServiceProjectAttachment or fully qualified identifier for the ServiceProjectAttachment. |
| `gcloud apphub service-projects add` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the ServiceProjectAttachment. |
| `gcloud apphub service-projects add` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apphub service-projects describe` | `SERVICE_PROJECT` | POSITIONAL ARGUMENTS | ID of the ServiceProjectAttachment or fully qualified identifier for the ServiceProjectAttachment. |
| `gcloud apphub service-projects describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the ServiceProjectAttachment. |
| `gcloud apphub service-projects list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apphub service-projects list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apphub service-projects list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apphub service-projects list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apphub service-projects list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apphub service-projects list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apphub service-projects remove` | `SERVICE_PROJECT` | POSITIONAL ARGUMENTS | ID of the ServiceProjectAttachment or fully qualified identifier for the ServiceProjectAttachment. |
| `gcloud apphub service-projects remove` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the ServiceProjectAttachment. |
| `gcloud apphub service-projects remove` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add` / `detach` / `remove` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_PROJECT_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/service-projects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
