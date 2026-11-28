---
source: https://docs.cloud.google.com/sdk/gcloud/reference/transcoder/templates
---

# gcloud transcoder templates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud transcoder templates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transcoder templates create - create Transcoder job templates

SYNOPSIS
    gcloud transcoder templates create (TEMPLATE_ID : --location=LOCATION)
        (--file=FILE | --json=JSON) [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create Transcoder job templates.

EXAMPLES
    To create a job template with json format configuration:

        $ gcloud transcoder templates create TEMPLATE_ID \
            --json="config: json-format" --location=us-central1 \
            --project=PROJECT_ID

    To create a job template with json format configuration file:

        $ gcloud transcoder templates create TEMPLATE_ID \
            --file="config.json" --location=us-central1 \
            --project=PROJECT_ID

    To create a job template with json format configuration and labels

        $ gcloud transcoder templates create TEMPLATE_ID \
            --file="config.json" --location=us-central1 --labels=key=value \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JobTemplate resource - Transcoder job template id The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument template_id on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TEMPLATE_ID
          ID of the jobTemplate or fully qualified identifier for the
          jobTemplate.

          To set the template_id attribute:
          + provide the argument template_id on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Transcoder location for resources

          To set the location attribute:
          + provide the argument template_id on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property transcoder/location.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --file=FILE
          Path to job template.

       --json=JSON
          Job template in json format.

OPTIONAL FLAGS
     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud transcoder templates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transcoder templates delete - delete transcoder job templates

SYNOPSIS
    gcloud transcoder templates delete (TEMPLATE_ID : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete transcoder job templates.

EXAMPLES
    To delete a transcoder job template:

        $ gcloud transcoder templates delete TEMPLATE_ID \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JobTemplate resource - Transcoder job template id The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument template_id on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TEMPLATE_ID
          ID of the jobTemplate or fully qualified identifier for the
          jobTemplate.

          To set the template_id attribute:
          + provide the argument template_id on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Transcoder location for resources

          To set the location attribute:
          + provide the argument template_id on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property transcoder/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud transcoder templates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transcoder templates describe - describe transcoder job templates

SYNOPSIS
    gcloud transcoder templates describe (TEMPLATE_ID : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe transcoder job templates.

EXAMPLES
    To describe a transcoder job template:

        $ gcloud transcoder templates describe TEMPLATE_ID \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JobTemplate resource - Transcoder job template id The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument template_id on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TEMPLATE_ID
          ID of the jobTemplate or fully qualified identifier for the
          jobTemplate.

          To set the template_id attribute:
          + provide the argument template_id on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Transcoder location for resources

          To set the location attribute:
          + provide the argument template_id on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property transcoder/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud transcoder templates list

```text
NAME
    gcloud transcoder templates list - list transcoder job templates

SYNOPSIS
    gcloud transcoder templates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List transcoder job templates.

EXAMPLES
    To list transcoder job templates in us-central1:

        $ gcloud transcoder templates list --location=us-central1

FLAGS
     Location resource - Transcoder location This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property transcoder/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property transcoder/location.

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
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud transcoder templates create` | `TEMPLATE_ID` | POSITIONAL ARGUMENTS | ID of the jobTemplate or fully qualified identifier for the jobTemplate. |
| `gcloud transcoder templates create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Transcoder location for resources |
| `gcloud transcoder templates create` | `--file=FILE` | REQUIRED FLAGS | Path to job template. |
| `gcloud transcoder templates create` | `--json=JSON` | REQUIRED FLAGS | Job template in json format. |
| `gcloud transcoder templates create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud transcoder templates delete` | `TEMPLATE_ID` | POSITIONAL ARGUMENTS | ID of the jobTemplate or fully qualified identifier for the jobTemplate. |
| `gcloud transcoder templates delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Transcoder location for resources |
| `gcloud transcoder templates describe` | `TEMPLATE_ID` | POSITIONAL ARGUMENTS | ID of the jobTemplate or fully qualified identifier for the jobTemplate. |
| `gcloud transcoder templates describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Transcoder location for resources |
| `gcloud transcoder templates list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud transcoder templates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud transcoder templates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud transcoder templates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud transcoder templates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud transcoder templates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/transcoder/templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
