---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/rollout-plans
---

# gcloud compute rollout-plans

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute rollout-plans create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute rollout-plans create - create a Google Compute Engine
        rollout plan

SYNOPSIS
    gcloud compute rollout-plans create NAME --waves-from-file=WAVES_FROM_FILE
        [--description=DESCRIPTION]
        [--location-scope=LOCATION_SCOPE; default="ZONAL"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Google Compute Engine rollout plan.

EXAMPLES
    To create a rollout plan named NAME_ID from a wave definition file
    named waves.json, run:

        $ gcloud compute rollout-plans create NAME_ID \
            --description="rollout plan description" \
            --location-scope=ZONAL --waves-from-file=waves.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Rollout plan resource - Name of the rollout plan to create. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the rollout plan or fully qualified identifier for the rollout
          plan.

          To set the name attribute:
          + provide the argument name on the command line.

REQUIRED FLAGS
     --waves-from-file=WAVES_FROM_FILE
        Path to a YAML or JSON file containing the wave definitions for the
        rollout plan.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional description of this rollout plan.

     --location-scope=LOCATION_SCOPE; default="ZONAL"
        The location scope of the rollout plan. LOCATION_SCOPE must be one of:
        ZONAL, REGIONAL.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute rollout-plans create

        $ gcloud beta compute rollout-plans create
```

### gcloud compute rollout-plans delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute rollout-plans delete - delete a Google Compute Engine
        rollout plan

SYNOPSIS
    gcloud compute rollout-plans delete NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Google Compute Engine rollout plan.

EXAMPLES
    To delete a rollout plan named 'NAME_ID', run:

        $ gcloud compute rollout-plans delete NAME_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Rollout plan resource - Name of the rollout plan to delete. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the rollout plan or fully qualified identifier for the rollout
          plan.

          To set the name attribute:
          + provide the argument name on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute rollout-plans delete

        $ gcloud beta compute rollout-plans delete
```

### gcloud compute rollout-plans describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROLLOUT_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute rollout-plans describe - describe a rollout plan

SYNOPSIS
    gcloud compute rollout-plans describe ROLLOUT_PLAN [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a rollout plan.

EXAMPLES
    To retrieve a single rollout plan and print its properties, run the
    following command:

        $ gcloud compute rollout-plans describe ROLLOUT_PLAN_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Rollout Plan resource - Name of the rollout plan you want to inspect. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument rollout_plan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROLLOUT_PLAN
          ID of the Rollout Plan or fully qualified identifier for the Rollout
          Plan.

          To set the rollout_plan attribute:
          + provide the argument rollout_plan on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute rollout-plans describe

        $ gcloud beta compute rollout-plans describe
```

### gcloud compute rollout-plans list

```text
NAME
    gcloud compute rollout-plans list - list Google Compute Engine Rollout
        Plans

SYNOPSIS
    gcloud compute rollout-plans list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Google Compute Engine Rollout Plans in a project.

EXAMPLES
    To list all rollout plans in your project, run:

        $ gcloud compute rollout-plans list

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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute rollout-plans list

        $ gcloud beta compute rollout-plans list
```

### gcloud beta compute rollout-plans create

```text
NAME
    gcloud beta compute rollout-plans create - create a Google Compute Engine
        rollout plan

SYNOPSIS
    gcloud beta compute rollout-plans create NAME
        --waves-from-file=WAVES_FROM_FILE [--description=DESCRIPTION]
        [--location-scope=LOCATION_SCOPE; default="ZONAL"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute rollout-plans delete

```text
NAME
    gcloud beta compute rollout-plans delete - delete a Google Compute Engine
        rollout plan

SYNOPSIS
    gcloud beta compute rollout-plans delete NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute rollout-plans describe

```text
NAME
    gcloud beta compute rollout-plans describe - describe a rollout plan

SYNOPSIS
    gcloud beta compute rollout-plans describe ROLLOUT_PLAN
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute rollout-plans list

```text
NAME
    gcloud beta compute rollout-plans list - list Google Compute Engine Rollout
        Plans

SYNOPSIS
    gcloud beta compute rollout-plans list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute rollout-plans create

```text
NAME
    gcloud alpha compute rollout-plans create - create a Google Compute Engine
        rollout plan

SYNOPSIS
    gcloud alpha compute rollout-plans create NAME
        --waves-from-file=WAVES_FROM_FILE [--description=DESCRIPTION]
        [--location-scope=LOCATION_SCOPE; default="ZONAL"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute rollout-plans delete

```text
NAME
    gcloud alpha compute rollout-plans delete - delete a Google Compute Engine
        rollout plan

SYNOPSIS
    gcloud alpha compute rollout-plans delete NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute rollout-plans describe

```text
NAME
    gcloud alpha compute rollout-plans describe - describe a rollout plan

SYNOPSIS
    gcloud alpha compute rollout-plans describe ROLLOUT_PLAN
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute rollout-plans list

```text
NAME
    gcloud alpha compute rollout-plans list - list Google Compute Engine
        Rollout Plans

SYNOPSIS
    gcloud alpha compute rollout-plans list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute rollout-plans create` | `NAME` | POSITIONAL ARGUMENTS | ID of the rollout plan or fully qualified identifier for the rollout plan. |
| `gcloud compute rollout-plans create` | `--waves-from-file=WAVES_FROM_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file containing the wave definitions for the rollout plan. |
| `gcloud compute rollout-plans create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of this rollout plan. |
| `gcloud compute rollout-plans create` | `--location-scope=LOCATION_SCOPE` | OPTIONAL FLAGS | The location scope of the rollout plan. Default: "ZONAL". |
| `gcloud compute rollout-plans delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the rollout plan or fully qualified identifier for the rollout plan. |
| `gcloud compute rollout-plans describe` | `ROLLOUT_PLAN` | POSITIONAL ARGUMENTS | ID of the Rollout Plan or fully qualified identifier for the Rollout Plan. |
| `gcloud compute rollout-plans list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute rollout-plans list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute rollout-plans list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute rollout-plans list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute rollout-plans list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that a `create` example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/rollout-plans (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
