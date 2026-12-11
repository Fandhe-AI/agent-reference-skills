---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/glossaries/terms
---

# gcloud dataplex glossaries terms

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex glossaries terms create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex glossaries terms create - creates a glossary term

SYNOPSIS
    gcloud dataplex glossaries terms create
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        --parent=PARENT [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    A glossary term holds a rich text description that can be attached to
    entries or specific columns to enrich them.

EXAMPLES
    To create a glossary term test-term in glossary test-glossary in project
    PROJECT_ID in location us-central1, with description test description,
    displayName displayName and parent
    projects/PROJECT_ID/locations/us-central1/glossaries/test-glossary/categories/test-category
    , run:

        $ gcloud dataplex glossaries terms create test-term \
            --glossary=test-glossary --location=us-central1 \
            --project=PROJECT_ID \
            --parent='projects/PROJECT_ID/locations/us-central1/glossaries/test-glossary/categories/test-category' \
            --description='test description' --display-name='displayName'

POSITIONAL ARGUMENTS
     Glossary term resource - Arguments and flags that define the Dataplex
     Glossary Term you want to create. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument glossary_term on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GLOSSARY_TERM
          ID of the glossary term or fully qualified identifier for the
          glossary term.

          To set the glossary_term attribute:
          + provide the argument glossary_term on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --glossary=GLOSSARY
          The name of glossary term to use.

          To set the glossary attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --glossary on the command line.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     --parent=PARENT
        Immediate parent of the created glossary term.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the glossary term.

     --display-name=DISPLAY_NAME
        Display name of the glossary term.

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

NOTES
    This variant is also available:

        $ gcloud alpha dataplex glossaries terms create
```

### gcloud dataplex glossaries terms delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex glossaries terms delete - deletes a glossary term

SYNOPSIS
    gcloud dataplex glossaries terms delete
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a glossary term.

EXAMPLES
    To delete the glossary term test-term in glossary test-glossary in project
    PROJECT_ID in location us-central1, run:

        $ gcloud dataplex glossaries terms delete test-term \
          --glossary=test-glossary --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Glossary term resource - Arguments and flags that define the glossary term
     you want to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument glossary_term on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GLOSSARY_TERM
          ID of the glossary term or fully qualified identifier for the
          glossary term.

          To set the glossary_term attribute:
          + provide the argument glossary_term on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --glossary=GLOSSARY
          Identifier of the Dataplex Glossary resource.

          To set the glossary attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --glossary on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex glossaries terms delete
```

### gcloud dataplex glossaries terms describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex glossaries terms describe - describes a glossary term

SYNOPSIS
    gcloud dataplex glossaries terms describe
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a glossary term.

EXAMPLES
    To describe the glossary term test-term in glossary test-glossary in
    project PROJECT_ID in loaction us-central1, run:

        $ gcloud dataplex glossaries terms describe test-term \
            --glossary=test-glossary --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Glossary term resource - Arguments and flags that define the glossary term
     you want to describe. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument glossary_term on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GLOSSARY_TERM
          ID of the glossary term or fully qualified identifier for the
          glossary term.

          To set the glossary_term attribute:
          + provide the argument glossary_term on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --glossary=GLOSSARY
          Identifier of the Dataplex Glossary resource.

          To set the glossary attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --glossary on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex glossaries terms describe
```

### gcloud dataplex glossaries terms list

```text
NAME
    gcloud dataplex glossaries terms list - list glossary terms

SYNOPSIS
    gcloud dataplex glossaries terms list
        (--glossary=GLOSSARY : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List glossary terms.

EXAMPLES
    To list glossary terms in glossary test-glossary in project test-project in
    location us-central1, run :

        $ gcloud dataplex glossaries terms list --glossary=test-glossary \
             --location=us-central1 --project=test-project

REQUIRED FLAGS
     Glossary resource - Arguments and flags that define the glossary in which
     to list glossary terms. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --glossary on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --glossary=GLOSSARY
          ID of the glossary or fully qualified identifier for the glossary.

          To set the glossary attribute:
          + provide the argument --glossary on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument --glossary on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex glossaries terms list
```

### gcloud dataplex glossaries terms update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex glossaries terms update - updates a glossary term

SYNOPSIS
    gcloud dataplex glossaries terms update
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--parent=PARENT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a glossary term.

EXAMPLES
    To update display name, desciption and labels of glossary term test-term in
    glossary test-glossary in project PROJECT_ID in location us-central1,
    run:

        $ gcloud dataplex glossaries terms update test-term \
            --location=us-central1 --project=PROJECT_ID \
            --glossary=test-glossary --description='updated description' \
            --display-name='updated displayName' \
            --labels=key1=value1,key2=value2

    To update parent of glossary term test-term in glossary test-glossary in
    project PROJECT_ID in location us-central1, run:

        $ gcloud dataplex glossaries terms update test-term \
            --location=us-central1 --project=PROJECT_ID \
            --glossary=test-glossary \
            --parent='projects/PROJECT_ID/locations/us-central1/glossaries/updated-glossary'

POSITIONAL ARGUMENTS
     Glossary term resource - Arguments and flags that define the Dataplex
     Glossary Term you want to update. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument glossary_term on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GLOSSARY_TERM
          ID of the glossary term or fully qualified identifier for the
          glossary term.

          To set the glossary_term attribute:
          + provide the argument glossary_term on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --glossary=GLOSSARY
          The name of glossary term to use.

          To set the glossary attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --glossary on the command line.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument glossary_term on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --description=DESCRIPTION
        Description of the glossary term.

     --display-name=DISPLAY_NAME
        Display name of the glossary term.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --parent=PARENT
        Immediate parent of the created glossary term.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex glossaries terms update
```

### gcloud alpha dataplex glossaries terms create

```text
NAME
    gcloud alpha dataplex glossaries terms create - creates a glossary term

SYNOPSIS
    gcloud alpha dataplex glossaries terms create
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        --parent=PARENT [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex glossaries terms delete

```text
NAME
    gcloud alpha dataplex glossaries terms delete - deletes a glossary term

SYNOPSIS
    gcloud alpha dataplex glossaries terms delete
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex glossaries terms describe

```text
NAME
    gcloud alpha dataplex glossaries terms describe - describes a glossary term

SYNOPSIS
    gcloud alpha dataplex glossaries terms describe
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex glossaries terms list

```text
NAME
    gcloud alpha dataplex glossaries terms list - list glossary terms

SYNOPSIS
    gcloud alpha dataplex glossaries terms list
        (--glossary=GLOSSARY : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex glossaries terms update

```text
NAME
    gcloud alpha dataplex glossaries terms update - updates a glossary term

SYNOPSIS
    gcloud alpha dataplex glossaries terms update
        (GLOSSARY_TERM : --glossary=GLOSSARY --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--parent=PARENT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex glossaries terms create` | `GLOSSARY_TERM` | POSITIONAL ARGUMENTS | ID of the glossary term or fully qualified identifier for the glossary term. |
| `gcloud dataplex glossaries terms create` | `--glossary=GLOSSARY` | POSITIONAL ARGUMENTS | The name of glossary term to use. |
| `gcloud dataplex glossaries terms create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex glossaries terms create` | `--parent=PARENT` | REQUIRED FLAGS | Immediate parent of the created glossary term. |
| `gcloud dataplex glossaries terms create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the glossary term. |
| `gcloud dataplex glossaries terms create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the glossary term. |
| `gcloud dataplex glossaries terms create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex glossaries terms delete` | `GLOSSARY_TERM` | POSITIONAL ARGUMENTS | ID of the glossary term or fully qualified identifier for the glossary term. |
| `gcloud dataplex glossaries terms delete` | `--glossary=GLOSSARY` | POSITIONAL ARGUMENTS | Identifier of the Dataplex Glossary resource. |
| `gcloud dataplex glossaries terms delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex glossaries terms describe` | `GLOSSARY_TERM` | POSITIONAL ARGUMENTS | ID of the glossary term or fully qualified identifier for the glossary term. |
| `gcloud dataplex glossaries terms describe` | `--glossary=GLOSSARY` | POSITIONAL ARGUMENTS | Identifier of the Dataplex Glossary resource. |
| `gcloud dataplex glossaries terms describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex glossaries terms list` | `--glossary=GLOSSARY` | REQUIRED FLAGS | ID of the glossary or fully qualified identifier for the glossary. |
| `gcloud dataplex glossaries terms list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the Dataplex resource. |
| `gcloud dataplex glossaries terms list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex glossaries terms list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex glossaries terms list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex glossaries terms list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex glossaries terms list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dataplex glossaries terms update` | `GLOSSARY_TERM` | POSITIONAL ARGUMENTS | ID of the glossary term or fully qualified identifier for the glossary term. |
| `gcloud dataplex glossaries terms update` | `--glossary=GLOSSARY` | POSITIONAL ARGUMENTS | The name of glossary term to use. |
| `gcloud dataplex glossaries terms update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex glossaries terms update` | `--description=DESCRIPTION` | FLAGS | Description of the glossary term. |
| `gcloud dataplex glossaries terms update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the glossary term. |
| `gcloud dataplex glossaries terms update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex glossaries terms update` | `--parent=PARENT` | FLAGS | Immediate parent of the created glossary term. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/glossaries/terms (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
