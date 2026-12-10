---
source: https://docs.cloud.google.com/sdk/gcloud/reference/parametermanager/templates
---

# gcloud parametermanager templates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud parametermanager templates versions

```text
NAME
    gcloud parametermanager templates versions - manage Parameter Manager
        template version resources

SYNOPSIS
    gcloud parametermanager templates versions [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Manage Parameter Manager template version resources.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta parametermanager templates versions
```

### gcloud beta parametermanager templates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates create - create a Parameter Manager
        template

SYNOPSIS
    gcloud beta parametermanager templates create
        (TEMPLATE : --location=LOCATION) [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [--template-format=TEMPLATE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a template my-template in location global run:

        $ gcloud beta parametermanager templates create my-template \
            --location=global \
            --project=PROJECT_ID
```

### gcloud beta parametermanager templates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates delete - delete a single Parameter
        Manager template resource

SYNOPSIS
    gcloud beta parametermanager templates delete
        (TEMPLATE : --location=LOCATION) [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a template TEMPLATE_ID in location global run:

        $ gcloud beta parametermanager templates delete TEMPLATE_ID \
            --location=global \
            --project=PROJECT_ID
```

### gcloud beta parametermanager templates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TEMPLATE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates describe - get a single Parameter
        Manager template

SYNOPSIS
    gcloud beta parametermanager templates describe
        (TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a single template TEMPLATE_ID in location global run:

        $ gcloud beta parametermanager templates describe TEMPLATE_ID \
            --location=global \
            --project=PROJECT_ID
```

### gcloud beta parametermanager templates list

```text
NAME
    gcloud beta parametermanager templates list - list Parameter Manager
        templates

SYNOPSIS
    gcloud beta parametermanager templates list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all templates in location global run:

        $ gcloud beta parametermanager templates list --location=global
```

### gcloud beta parametermanager templates update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TEMPLATE_ID`), also in its description; the `update` example adds a field to change (`--template-format=TEMPLATE_FORMAT`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates update - update the metadata of a
        Parameter Manager template resource

SYNOPSIS
    gcloud beta parametermanager templates update
        (TEMPLATE : --location=LOCATION) [--request-id=REQUEST_ID]
        [--template-format=TEMPLATE_FORMAT]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a template TEMPLATE_ID in location global run:

        $ gcloud beta parametermanager templates update TEMPLATE_ID \
            --location=global \
            --project=PROJECT_ID --template-format=TEMPLATE_FORMAT
```

### gcloud beta parametermanager templates versions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TEMPLATE_ID`, `TEMPLATE_VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates versions create - create a Parameter
        Manager template version

SYNOPSIS
    gcloud beta parametermanager templates versions create
        (TEMPLATE_VERSION : --location=LOCATION --template=TEMPLATE)
        ((--payload-data=PAYLOAD_DATA | --payload-data-from-file=PATH_TO_FILE))
        [--disabled] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a template version TEMPLATE_VERSION_ID of template TEMPLATE_ID in
    location global run:

        $ gcloud beta parametermanager templates versions create \
            TEMPLATE_VERSION_ID --template=TEMPLATE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta parametermanager templates versions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TEMPLATE_ID`, `TEMPLATE_VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates versions delete - delete a single
        Parameter Manager template version

SYNOPSIS
    gcloud beta parametermanager templates versions delete
        (TEMPLATE_VERSION : --location=LOCATION --template=TEMPLATE)
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a template version TEMPLATE_VERSION_ID of template TEMPLATE_ID in
    location global run:

        $ gcloud beta parametermanager templates versions delete \
            TEMPLATE_VERSION_ID --template=TEMPLATE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta parametermanager templates versions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TEMPLATE_ID`, `TEMPLATE_VERSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates versions describe - get a single
        Parameter Manager template version

SYNOPSIS
    gcloud beta parametermanager templates versions describe
        (TEMPLATE_VERSION : --location=LOCATION --template=TEMPLATE)
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a single template version TEMPLATE_VERSION_ID of template
    TEMPLATE_ID in location global run:

        $ gcloud beta parametermanager templates versions describe \
            TEMPLATE_VERSION_ID --template=TEMPLATE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta parametermanager templates versions list

```text
NAME
    gcloud beta parametermanager templates versions list - list Parameter
        Manager template versions

SYNOPSIS
    gcloud beta parametermanager templates versions list
        (--template=TEMPLATE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all template versions of a template my-template in location global
    run:

        $ gcloud beta parametermanager templates versions list \
            --template=my-template --location=global
```

### gcloud beta parametermanager templates versions render

Adapted (not in the official docs): in this help text, the `render` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`, `TEMPLATE_ID`, `TEMPLATE_VERSION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates versions render - render a Parameter
        Manager template version

SYNOPSIS
    gcloud beta parametermanager templates versions render
        (TEMPLATE_VERSION : --template=TEMPLATE)
        (--parameter-version=PARAMETER_VERSION : --parameter=PARAMETER)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a single template version render TEMPLATE_VERSION_ID of a template
    TEMPLATE_ID in location global with parameter version PARAMETER_VERSION_ID of parameter
    PARAMETER_ID run:

        $ gcloud beta parametermanager templates versions render \
            TEMPLATE_VERSION_ID --template=TEMPLATE_ID --location=global \
            --parameter-version=projects/PROJECT_ID/locations/global/parameters/PARAMETER_ID/versions/PARAMETER_VERSION_ID \
            --project=PROJECT_ID
```

### gcloud beta parametermanager templates versions update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TEMPLATE_ID`, `TEMPLATE_VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta parametermanager templates versions update - update the
        properties of a single Parameter Manager template version

SYNOPSIS
    gcloud beta parametermanager templates versions update
        (TEMPLATE_VERSION : --location=LOCATION --template=TEMPLATE)
        [--[no-]disabled] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a template version TEMPLATE_VERSION_ID of template TEMPLATE_ID in
    location global run:

        $ gcloud beta parametermanager templates versions update \
            TEMPLATE_VERSION_ID --template=TEMPLATE_ID --location=global \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta parametermanager templates create` | `TEMPLATE` | POSITIONAL ARGUMENTS | ID of the template or fully qualified identifier for the template. |
| `gcloud beta parametermanager templates create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the template resource. |
| `gcloud beta parametermanager templates create` | `--labels=[LABELS,...]` | FLAGS | Labels as key value pairs. |
| `gcloud beta parametermanager templates create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta parametermanager templates create` | `--template-format=TEMPLATE_FORMAT` | FLAGS | Specifies the format of a Template. |
| `gcloud beta parametermanager templates delete` | `TEMPLATE` | POSITIONAL ARGUMENTS | ID of the template or fully qualified identifier for the template. |
| `gcloud beta parametermanager templates delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the template resource. |
| `gcloud beta parametermanager templates delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta parametermanager templates describe` | `TEMPLATE` | POSITIONAL ARGUMENTS | ID of the template or fully qualified identifier for the template. |
| `gcloud beta parametermanager templates describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the template resource. |
| `gcloud beta parametermanager templates list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta parametermanager templates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta parametermanager templates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta parametermanager templates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta parametermanager templates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta parametermanager templates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta parametermanager templates update` | `TEMPLATE` | POSITIONAL ARGUMENTS | ID of the template or fully qualified identifier for the template. |
| `gcloud beta parametermanager templates update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the template resource. |
| `gcloud beta parametermanager templates update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta parametermanager templates update` | `--template-format=TEMPLATE_FORMAT` | FLAGS | Specifies the format of a Template. |
| `gcloud beta parametermanager templates update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud beta parametermanager templates update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud beta parametermanager templates update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud beta parametermanager templates update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud beta parametermanager templates versions create` | `TEMPLATE_VERSION` | POSITIONAL ARGUMENTS | ID of the templateVersion or fully qualified identifier for the templateVersion. |
| `gcloud beta parametermanager templates versions create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions create` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions create` | `--payload-data=PAYLOAD_DATA` | REQUIRED FLAGS | bytes data for storing payload. |
| `gcloud beta parametermanager templates versions create` | `--payload-data-from-file=PATH_TO_FILE` | REQUIRED FLAGS | bytes data for storing payload. |
| `gcloud beta parametermanager templates versions create` | `--disabled` | OPTIONAL FLAGS | Disabled boolean to determine if a TemplateVersion acts as a metadata only resource (payload is never returned if disabled is true). |
| `gcloud beta parametermanager templates versions create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud beta parametermanager templates versions delete` | `TEMPLATE_VERSION` | POSITIONAL ARGUMENTS | ID of the templateVersion or fully qualified identifier for the templateVersion. |
| `gcloud beta parametermanager templates versions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions delete` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta parametermanager templates versions describe` | `TEMPLATE_VERSION` | POSITIONAL ARGUMENTS | ID of the templateVersion or fully qualified identifier for the templateVersion. |
| `gcloud beta parametermanager templates versions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions describe` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions describe` | `--view=VIEW` | FLAGS | Specifies the view of the TemplateVersion to return. |
| `gcloud beta parametermanager templates versions list` | `--template=TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud beta parametermanager templates versions list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the template resource. |
| `gcloud beta parametermanager templates versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta parametermanager templates versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta parametermanager templates versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta parametermanager templates versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta parametermanager templates versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta parametermanager templates versions render` | `TEMPLATE_VERSION` | POSITIONAL ARGUMENTS | ID of the templateVersion or fully qualified identifier for the templateVersion. |
| `gcloud beta parametermanager templates versions render` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions render` | `--parameter-version=PARAMETER_VERSION` | REQUIRED FLAGS | ID of the parameterVersion or fully qualified identifier for the parameterVersion. |
| `gcloud beta parametermanager templates versions render` | `--parameter=PARAMETER` | REQUIRED FLAGS | The parameter id of the parameterVersion resource. |
| `gcloud beta parametermanager templates versions render` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[parameter-version, template\_version\], provides fallback value for resource location attribute. |
| `gcloud beta parametermanager templates versions update` | `TEMPLATE_VERSION` | POSITIONAL ARGUMENTS | ID of the templateVersion or fully qualified identifier for the templateVersion. |
| `gcloud beta parametermanager templates versions update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions update` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the templateVersion resource. |
| `gcloud beta parametermanager templates versions update` | `--[no-]disabled` | FLAGS | Disabled boolean to determine if a TemplateVersion acts as a metadata only resource (payload is never returned if disabled is true). |
| `gcloud beta parametermanager templates versions update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `render` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PARAMETER_ID`, `PARAMETER_VERSION_ID`, `TEMPLATE_ID`, `TEMPLATE_VERSION_ID`), also in their descriptions.
- Corrected from the official docs (update example): the `gcloud beta parametermanager templates update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--template-format=TEMPLATE_FORMAT`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Incomplete example: the `gcloud beta parametermanager templates versions create` example omits `--payload-data` and `--payload-data-from-file`, one of which the SYNOPSIS requires (gcloud 593.0.0: "Exactly one of (--payload-data | --payload-data-from-file) must be specified."). Add one of them (see REQUIRED FLAGS in the `## Options / Props` table).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/parametermanager/templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
