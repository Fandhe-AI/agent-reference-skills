---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/packages/rollouts
---

# gcloud container fleet packages rollouts

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet packages rollouts abort

Adapted (not in the official docs): in this help text, the `abort` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROLLOUT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages rollouts abort - abort Rollout resource

SYNOPSIS
    gcloud container fleet packages rollouts abort
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Abort Rollout resource.

EXAMPLES
    To abort Rollout ROLLOUT_ID for cert-manager-app in us-central1, run:

        $ gcloud container fleet packages rollouts abort ROLLOUT_ID \
             --fleet-package=cert-manager-app --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Rollout resource - The rollout to abort. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument rollout on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       ROLLOUT
          ID of the rollout or fully qualified identifier for the rollout.

          To set the rollout attribute:
          + provide the argument rollout on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --fleet-package=FLEET_PACKAGE
          Fleet Package name.

          To set the fleet-package attribute:
          + provide the argument rollout on the command line with a fully
            specified name;
          + provide the argument --fleet-package on the command line.

       --location=LOCATION
          Google Cloud zone or region for the rollout.

          To set the location attribute:
          + provide the argument rollout on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property config_delivery/location.

FLAGS
     --reason=REASON
        Reason for aborting rollout.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages rollouts abort

        $ gcloud beta container fleet packages rollouts abort
```

### gcloud container fleet packages rollouts describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages rollouts describe - describe Rollout
        resource

SYNOPSIS
    gcloud container fleet packages rollouts describe NAME
        --fleet-package=FLEET_PACKAGE [--less] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe Rollout resource.

EXAMPLES
    To view Rollout NAME_ID for cert-manager-app in us-central1, run:

        $ gcloud container fleet packages rollouts describe NAME_ID \
             --fleet-package=cert-manager-app --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Resource name.

REQUIRED FLAGS
     --fleet-package=FLEET_PACKAGE
        Parent Fleet Package of the Rollout.

OPTIONAL FLAGS
     --less
        Show less verbose output.

     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages rollouts describe

        $ gcloud beta container fleet packages rollouts describe
```

### gcloud container fleet packages rollouts list

```text
NAME
    gcloud container fleet packages rollouts list - list Rollouts of a Fleet
        Package

SYNOPSIS
    gcloud container fleet packages rollouts list --fleet-package=FLEET_PACKAGE
        [--less] [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Rollouts of a Fleet Package.

EXAMPLES
    To list all Rollouts for Fleet Package cert-manager-app in us-central1,
    run:

        $ gcloud container fleet packages rollouts list \
             --fleet-package=cert-manager-app --location=us-central1

REQUIRED FLAGS
     --fleet-package=FLEET_PACKAGE
        Parent Fleet Package of the Rollout.

FLAGS
     --less
        Show less verbose output.

     --location=LOCATION
        Google Cloud zone or region.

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
    These variants are also available:

        $ gcloud alpha container fleet packages rollouts list

        $ gcloud beta container fleet packages rollouts list
```

### gcloud container fleet packages rollouts resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROLLOUT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages rollouts resume - resume suspended Rollout

SYNOPSIS
    gcloud container fleet packages rollouts resume
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resume suspended Rollout.

EXAMPLES
    To resume Rollout ROLLOUT_ID for cert-manager-app in us-central1, run:

        $ gcloud container fleet packages rollouts resume ROLLOUT_ID \
             --fleet-package=cert-manager-app --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Rollout resource - The rollout to resume. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument rollout on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       ROLLOUT
          ID of the rollout or fully qualified identifier for the rollout.

          To set the rollout attribute:
          + provide the argument rollout on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --fleet-package=FLEET_PACKAGE
          Fleet Package name.

          To set the fleet-package attribute:
          + provide the argument rollout on the command line with a fully
            specified name;
          + provide the argument --fleet-package on the command line.

       --location=LOCATION
          Google Cloud zone or region for the rollout.

          To set the location attribute:
          + provide the argument rollout on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property config_delivery/location.

FLAGS
     --reason=REASON
        Reason for resuming rollout.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages rollouts resume

        $ gcloud beta container fleet packages rollouts resume
```

### gcloud container fleet packages rollouts suspend

Adapted (not in the official docs): in this help text, the `suspend` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ROLLOUT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages rollouts suspend - suspend in-progress
        Rollout

SYNOPSIS
    gcloud container fleet packages rollouts suspend
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Suspend in-progress Rollout.

EXAMPLES
    To suspend Rollout ROLLOUT_ID for cert-manager-app in us-central1, run:

        $ gcloud container fleet packages rollouts suspend ROLLOUT_ID \
             --fleet-package=cert-manager-app --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Rollout resource - The rollout to suspend. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument rollout on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       ROLLOUT
          ID of the rollout or fully qualified identifier for the rollout.

          To set the rollout attribute:
          + provide the argument rollout on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --fleet-package=FLEET_PACKAGE
          Fleet Package name.

          To set the fleet-package attribute:
          + provide the argument rollout on the command line with a fully
            specified name;
          + provide the argument --fleet-package on the command line.

       --location=LOCATION
          Google Cloud zone or region for the rollout.

          To set the location attribute:
          + provide the argument rollout on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property config_delivery/location.

FLAGS
     --reason=REASON
        Reason for suspending rollout.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages rollouts suspend

        $ gcloud beta container fleet packages rollouts suspend
```

### gcloud beta container fleet packages rollouts abort

```text
NAME
    gcloud beta container fleet packages rollouts abort - abort Rollout
        resource

SYNOPSIS
    gcloud beta container fleet packages rollouts abort
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages rollouts describe

```text
NAME
    gcloud beta container fleet packages rollouts describe - describe Rollout
        resource

SYNOPSIS
    gcloud beta container fleet packages rollouts describe NAME
        --fleet-package=FLEET_PACKAGE [--less] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages rollouts list

```text
NAME
    gcloud beta container fleet packages rollouts list - list Rollouts of a
        Fleet Package

SYNOPSIS
    gcloud beta container fleet packages rollouts list
        --fleet-package=FLEET_PACKAGE [--less] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages rollouts resume

```text
NAME
    gcloud beta container fleet packages rollouts resume - resume suspended
        Rollout

SYNOPSIS
    gcloud beta container fleet packages rollouts resume
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages rollouts suspend

```text
NAME
    gcloud beta container fleet packages rollouts suspend - suspend in-progress
        Rollout

SYNOPSIS
    gcloud beta container fleet packages rollouts suspend
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages rollouts abort

```text
NAME
    gcloud alpha container fleet packages rollouts abort - abort Rollout
        resource

SYNOPSIS
    gcloud alpha container fleet packages rollouts abort
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages rollouts describe

```text
NAME
    gcloud alpha container fleet packages rollouts describe - describe Rollout
        resource

SYNOPSIS
    gcloud alpha container fleet packages rollouts describe NAME
        --fleet-package=FLEET_PACKAGE [--less] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages rollouts list

```text
NAME
    gcloud alpha container fleet packages rollouts list - list Rollouts of a
        Fleet Package

SYNOPSIS
    gcloud alpha container fleet packages rollouts list
        --fleet-package=FLEET_PACKAGE [--less] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages rollouts resume

```text
NAME
    gcloud alpha container fleet packages rollouts resume - resume suspended
        Rollout

SYNOPSIS
    gcloud alpha container fleet packages rollouts resume
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages rollouts suspend

```text
NAME
    gcloud alpha container fleet packages rollouts suspend - suspend
        in-progress Rollout

SYNOPSIS
    gcloud alpha container fleet packages rollouts suspend
        (ROLLOUT : --fleet-package=FLEET_PACKAGE --location=LOCATION)
        [--reason=REASON] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet packages rollouts abort` | `ROLLOUT` | POSITIONAL ARGUMENTS | ID of the rollout or fully qualified identifier for the rollout. |
| `gcloud container fleet packages rollouts abort` | `--fleet-package=FLEET_PACKAGE` | POSITIONAL ARGUMENTS | Fleet Package name. |
| `gcloud container fleet packages rollouts abort` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud zone or region for the rollout. |
| `gcloud container fleet packages rollouts abort` | `--reason=REASON` | FLAGS | Reason for aborting rollout. |
| `gcloud container fleet packages rollouts describe` | `NAME` | POSITIONAL ARGUMENTS | Resource name. |
| `gcloud container fleet packages rollouts describe` | `--fleet-package=FLEET_PACKAGE` | REQUIRED FLAGS | Parent Fleet Package of the Rollout. |
| `gcloud container fleet packages rollouts describe` | `--less` | OPTIONAL FLAGS | Show less verbose output. |
| `gcloud container fleet packages rollouts describe` | `--location=LOCATION` | OPTIONAL FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages rollouts list` | `--fleet-package=FLEET_PACKAGE` | REQUIRED FLAGS | Parent Fleet Package of the Rollout. |
| `gcloud container fleet packages rollouts list` | `--less` | FLAGS | Show less verbose output. |
| `gcloud container fleet packages rollouts list` | `--location=LOCATION` | FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages rollouts list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container fleet packages rollouts list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container fleet packages rollouts list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container fleet packages rollouts list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container fleet packages rollouts list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container fleet packages rollouts resume` | `ROLLOUT` | POSITIONAL ARGUMENTS | ID of the rollout or fully qualified identifier for the rollout. |
| `gcloud container fleet packages rollouts resume` | `--fleet-package=FLEET_PACKAGE` | POSITIONAL ARGUMENTS | Fleet Package name. |
| `gcloud container fleet packages rollouts resume` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud zone or region for the rollout. |
| `gcloud container fleet packages rollouts resume` | `--reason=REASON` | FLAGS | Reason for resuming rollout. |
| `gcloud container fleet packages rollouts suspend` | `ROLLOUT` | POSITIONAL ARGUMENTS | ID of the rollout or fully qualified identifier for the rollout. |
| `gcloud container fleet packages rollouts suspend` | `--fleet-package=FLEET_PACKAGE` | POSITIONAL ARGUMENTS | Fleet Package name. |
| `gcloud container fleet packages rollouts suspend` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud zone or region for the rollout. |
| `gcloud container fleet packages rollouts suspend` | `--reason=REASON` | FLAGS | Reason for suspending rollout. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `abort` / `resume` / `suspend` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`ROLLOUT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/packages/rollouts (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
