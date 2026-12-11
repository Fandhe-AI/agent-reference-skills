---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/custom-modules/etd
---

# gcloud scc custom-modules etd

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha scc custom-modules etd create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc custom-modules etd create - create an Event Threat
        Detection custom module

SYNOPSIS
    gcloud alpha scc custom-modules etd create
        --custom-config-from-file=PATH_TO_FILE --display-name=DISPLAY_NAME
        --enablement-state=ENABLEMENT_STATE --module-type=MODULE_TYPE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an Event Threat Detection custom module for organization 123,
    run:

        $ gcloud alpha scc custom-modules etd create \
            --organization=organizations/123 \
            --display-name="test_display_name" \
            --module-type="CONFIGURABLE_BAD_IP" \
            --enablement-state="ENABLED" \
            --custom-config-from-file=config.json \
            --project=PROJECT_ID

    To create an Event Threat Detection custom module for folder 456, run:

        $ gcloud alpha scc custom-modules etd create --folder=folders/456 \
            --display-name="test_display_name" \
            --module-type="CONFIGURABLE_BAD_IP" \
            --enablement-state="ENABLED" \
            --custom-config-from-file=config.json \
            --project=PROJECT_ID

    To create an Event Threat Detection custom module for project 789, run:

        $ gcloud alpha scc custom-modules etd create \
            --project=PROJECT_ID/789 --display-name="test_display_name" \
            --module-type="CONFIGURABLE_BAD_IP" \
            --enablement-state="ENABLED" \
            --custom-config-from-file=config.json
```

### gcloud alpha scc custom-modules etd delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_MODULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc custom-modules etd delete - delete an Event Threat
        Detection custom module

SYNOPSIS
    gcloud alpha scc custom-modules etd delete CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an Event Threat Detection custom module with ID CUSTOM_MODULE_ID for
    organization 123, run:

        $ gcloud alpha scc custom-modules etd delete CUSTOM_MODULE_ID \
            --organization=organizations/123 \
            --project=PROJECT_ID

    To delete an Event Threat Detection custom module with ID CUSTOM_MODULE_ID for folder
    456, run:

        $ gcloud alpha scc custom-modules etd delete CUSTOM_MODULE_ID \
            --folder=folders/456 \
            --project=PROJECT_ID

    To delete an Event Threat Detection custom module with ID CUSTOM_MODULE_ID for
    project 789, run:

        $ gcloud alpha scc custom-modules etd delete CUSTOM_MODULE_ID \
            --project=PROJECT_ID/789
```

### gcloud alpha scc custom-modules etd get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_MODULE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc custom-modules etd get - get the details of an Event
        Threat Detection custom module

SYNOPSIS
    gcloud alpha scc custom-modules etd get CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of an Event Threat Detection custom module with ID
    123456 for organization 123, run:

        $ gcloud alpha scc custom-modules etd get CUSTOM_MODULE_ID \
            --organization=organizations/123 \
            --project=PROJECT_ID

    To get the details of an Event Threat Detection custom module with ID
    123456 for folder 456, run:

        $ gcloud alpha scc custom-modules etd get CUSTOM_MODULE_ID --folder=folders/456 \
            --project=PROJECT_ID

    To get the details of an Event Threat Detection custom module with ID
    123456 for project 789, run:

        $ gcloud alpha scc custom-modules etd get CUSTOM_MODULE_ID \
            --project=PROJECT_ID/789
```

### gcloud alpha scc custom-modules etd get-effective

```text
NAME
    gcloud alpha scc custom-modules etd get-effective - get the details of a
        Event Threat Detection custom module with effective enablement state

SYNOPSIS
    gcloud alpha scc custom-modules etd get-effective CUSTOM_MODULE
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a Event Threat Detection custom module 123456 with
    its effective enablement state from organization 123, run:

        $ gcloud alpha scc custom-modules etd get-effective 123456 \
            --organization=organizations/123

    To get the details of a Event Threat Detection custom module 123456 with
    its effective enablement state from folder 456, run:

        $ gcloud alpha scc custom-modules etd get-effective 123456 \
            --folder=folders/456

    To get the details of a Event Threat Detection custom module 123456 with
    its effective enablement state from project 789, run:

        $ gcloud alpha scc custom-modules etd get-effective 123456 \
            --project=projects/789
```

### gcloud alpha scc custom-modules etd list

```text
NAME
    gcloud alpha scc custom-modules etd list - list the details of Event Threat
        Detection custom modules

SYNOPSIS
    gcloud alpha scc custom-modules etd list
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list Event Threat Detection custom modules for organization 123, run:

        $ gcloud alpha scc custom-modules etd list \
            --organization=organizations/123

    To list resident and inherited Event Threat Detection custom modules for
    folder 456, run:

        $ gcloud alpha scc custom-modules etd list --folder=folders/456

    To list resident and inherited Event Threat Detection custom modules for
    project 789, run:

        $ gcloud alpha scc custom-modules etd list --project=projects/789
```

### gcloud alpha scc custom-modules etd list-descendant

```text
NAME
    gcloud alpha scc custom-modules etd list-descendant - list the details of
        resident and descendant Event Threat Detection custom modules

SYNOPSIS
    gcloud alpha scc custom-modules etd list-descendant
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list resident and descendant Event Threat Detection custom modules for
    organization 123, run:

        $ gcloud alpha scc custom-modules etd list-descendant \
            --organization=organizations/123

    To list resident and descendant Event Threat Detection custom modules for
    folder 456, run:

        $ gcloud alpha scc custom-modules etd list-descendant \
            --folder=folders/456

    To list resident and descendant Event Threat Detection custom modules for
    project 789, run:

        $ gcloud alpha scc custom-modules etd list-descendant \
            --project=projects/789
```

### gcloud alpha scc custom-modules etd list-effective

```text
NAME
    gcloud alpha scc custom-modules etd list-effective - list the details of
        Event Threat Detection custom modules with effective enablement states

SYNOPSIS
    gcloud alpha scc custom-modules etd list-effective
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list resident and inherited Event Threat Detection custom modules with
    effective enablement states for organization 123, run:

        $ gcloud alpha scc custom-modules etd list-effective \
            --organization=organizations/123

    To list resident and inherited effective Event Threat Detection custom
    modules with effective enablement states for folder 456, run:

        $ gcloud alpha scc custom-modules etd list-effective \
            --folder=folders/456

    To list resident and inherited effective Event Threat Detection custom
    modules with effective enablement states for project 789, run:

        $ gcloud alpha scc custom-modules etd list-effective \
            --project=projects/789
```

### gcloud alpha scc custom-modules etd update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_MODULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc custom-modules etd update - update an Event Threat
        Detection custom module

SYNOPSIS
    gcloud alpha scc custom-modules etd update CUSTOM_MODULE
        [--custom-config-from-file=PATH_TO_FILE]
        [--enablement-state=ENABLEMENT_STATE] [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update an Event Threat Detection custom module with ID CUSTOM_MODULE_ID for
    organization 123, run:

        $ gcloud alpha scc custom-modules etd update CUSTOM_MODULE_ID \
            --organization=organizations/123 --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.json \
            --project=PROJECT_ID

    To update an Event Threat Detection custom module with ID CUSTOM_MODULE_ID for folder
    456, run:

        $ gcloud alpha scc custom-modules etd update CUSTOM_MODULE_ID \
            --folder=folders/456 --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.json \
            --project=PROJECT_ID

    To update an Event Threat Detection custom module with ID CUSTOM_MODULE_ID for
    project 789, run:

        $ gcloud alpha scc custom-modules etd update CUSTOM_MODULE_ID \
            --project=PROJECT_ID/789 --enablement-state="ENABLED" \
            --custom-config-from-file=custom_config.json
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha scc custom-modules etd create` | `--custom-config-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a JSON file that contains the configuration for the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Sets the display name of the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd create` | `--enablement-state=ENABLEMENT_STATE` | REQUIRED FLAGS | Sets the enablement state of the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd create` | `--module-type=MODULE_TYPE` | REQUIRED FLAGS | Sets the module type of the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd create` | `--folder=FOLDER` | OPTIONAL FLAGS | Folder where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd create` | `--project=PROJECT` | OPTIONAL FLAGS | ID or number of the project where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd delete` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd delete` | `--folder=FOLDER` | FLAGS | Folder where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd delete` | `--organization=ORGANIZATION` | FLAGS | Organization where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd delete` | `--project=PROJECT` | FLAGS | ID or number of the project where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd get` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd get` | `--folder=FOLDER` | FLAGS | Folder from which to get the custom module details. |
| `gcloud alpha scc custom-modules etd get` | `--organization=ORGANIZATION` | FLAGS | Organization from which to get the custom module details. |
| `gcloud alpha scc custom-modules etd get` | `--project=PROJECT` | FLAGS | ID or number of the project from which to get the custom module details. |
| `gcloud alpha scc custom-modules etd get-effective` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the effective Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd get-effective` | `--folder=FOLDER` | FLAGS | Folder from which to get the custom module details. |
| `gcloud alpha scc custom-modules etd get-effective` | `--organization=ORGANIZATION` | FLAGS | Organization from which to get the custom module details. |
| `gcloud alpha scc custom-modules etd get-effective` | `--project=PROJECT` | FLAGS | ID or number of the project from which to get the custom module details. |
| `gcloud alpha scc custom-modules etd list` | `--folder=FOLDER` | REQUIRED FLAGS | Folder for listing the Event Threat Detection custom modules created at the current folder level and inherited modules from CRM ancestors. |
| `gcloud alpha scc custom-modules etd list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization for listing the Event Threat Detection custom modules created at the organization level. |
| `gcloud alpha scc custom-modules etd list` | `--project=PROJECT` | REQUIRED FLAGS | ID or number of the project for listing the Event Threat Detections custom modules created at current project level and inherited modules from CRM ancestors. |
| `gcloud alpha scc custom-modules etd list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha scc custom-modules etd list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha scc custom-modules etd list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha scc custom-modules etd list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha scc custom-modules etd list-descendant` | `--folder=FOLDER` | REQUIRED FLAGS | Folder for listing the Event Threat Detection custom modules created at the current folder level and its child resources. |
| `gcloud alpha scc custom-modules etd list-descendant` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization for listing the Event Threat Detection custom modules created at the organization level and its child resources. |
| `gcloud alpha scc custom-modules etd list-descendant` | `--project=PROJECT` | REQUIRED FLAGS | ID or number of the project for listing the Event Threat Detection custom modules at current project level. |
| `gcloud alpha scc custom-modules etd list-descendant` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha scc custom-modules etd list-descendant` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha scc custom-modules etd list-descendant` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha scc custom-modules etd list-descendant` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha scc custom-modules etd list-effective` | `--folder=FOLDER` | REQUIRED FLAGS | Folder for listing the effective Event Threat Detection custom modules created at the current folder level and inherited modules from CRM ancestors. |
| `gcloud alpha scc custom-modules etd list-effective` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization for listing the effective Event Threat Detection custom modules created at the organization level. |
| `gcloud alpha scc custom-modules etd list-effective` | `--project=PROJECT` | REQUIRED FLAGS | ID or number of the project for listing the effective Event Threat Detection custom modules for the current project level and inherited modules from CRM ancestors. |
| `gcloud alpha scc custom-modules etd list-effective` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha scc custom-modules etd list-effective` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha scc custom-modules etd list-effective` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha scc custom-modules etd list-effective` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha scc custom-modules etd update` | `CUSTOM_MODULE` | POSITIONAL ARGUMENTS | ID or the full resource name of the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd update` | `--custom-config-from-file=PATH_TO_FILE` | FLAGS | Path to a JSON file that contains the configuration for the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd update` | `--enablement-state=ENABLEMENT_STATE` | FLAGS | Sets the enablement state of the Event Threat Detection custom module. |
| `gcloud alpha scc custom-modules etd update` | `--update-mask=UPDATE_MASK` | FLAGS | Optional: If left unspecified (default), an update mask is automatically created using the flags specified in the command and only those values are updated. |
| `gcloud alpha scc custom-modules etd update` | `--folder=FOLDER` | FLAGS | Folder where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd update` | `--organization=ORGANIZATION` | FLAGS | Organization where the Event Threat Detection custom module resides. |
| `gcloud alpha scc custom-modules etd update` | `--project=PROJECT` | FLAGS | ID or number of the project where the Event Threat Detection custom module resides. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `get` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`CUSTOM_MODULE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/custom-modules/etd (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
