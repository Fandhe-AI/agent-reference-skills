---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/blocks
---

# gcloud compute reservations blocks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute reservations blocks describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESERVATION_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations blocks describe - describe a Compute Engine
        reservation block

SYNOPSIS
    gcloud compute reservations blocks describe RESERVATION
        --block-name=BLOCK_NAME
        [--full-view=FULL_VIEW; default="BLOCK_VIEW_UNSPECIFIED"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Compute Engine reservation block.

EXAMPLES
    To describe a reservation block in reservation RESERVATION_ID in my-zone
    with block name my-reservation-block-0001, run:

        $ gcloud compute reservations blocks describe RESERVATION_ID \
            --zone=my-zone --block-name=my-reservation-block-0001 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        Name or URI of the existing Compute Engine reservation that contains
        the reservation block that you want to describe.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

OPTIONAL FLAGS
     --full-view=FULL_VIEW; default="BLOCK_VIEW_UNSPECIFIED"
        The view type for the reservation block. FULL_VIEW must be one of:

         BLOCK_VIEW_BASIC
            Basic default view of the reservation block.
         BLOCK_VIEW_FULL
            Full detailed view of the reservation block.

     --zone=ZONE
        Zone of the reservation to describe. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations blocks describe

        $ gcloud beta compute reservations blocks describe
```

### gcloud compute reservations blocks list

```text
NAME
    gcloud compute reservations blocks list - list Compute Engine reservation
        blocks

SYNOPSIS
    gcloud compute reservations blocks list RESERVATION [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute reservations blocks list displays all Compute Engine
    reservation blocks in a densely deployed reservation.

EXAMPLES
    To list all reservation blocks in a densely deployed reservation in table
    form, run:

        $ gcloud compute reservations blocks list my-reservation \
            --zone=us-central1-a --project=my-project

    To list the URIs of all reservation blocks in a densely deployed
    reservation, run:

        $ gcloud compute reservations blocks list my-reservation \
            --zone=us-central1-a --project=my-project --uri

POSITIONAL ARGUMENTS
     RESERVATION
        Name or URI of the existing Compute Engine reservation that contains
        the reservation blocks that you want to list.

FLAGS
     --zone=ZONE
        Zone of the reservation to operate on. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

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

        $ gcloud alpha compute reservations blocks list

        $ gcloud beta compute reservations blocks list
```

### gcloud compute reservations blocks perform-maintenance

Adapted (not in the official docs): in this help text, the `perform-maintenance` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESERVATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations blocks perform-maintenance - perform
        maintenance on a reservation block within a reservation

SYNOPSIS
    gcloud compute reservations blocks perform-maintenance RESERVATION
        --block-name=BLOCK_NAME [--scope=SCOPE] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Perform maintenance on a reservation block within a reservation.

EXAMPLES
    To perform maintenance on a reservation block in reservation RESERVATION_ID
    in my-zone with block name my-reservation-block-0001 with scope all, run:

        $ gcloud compute reservations blocks perform-maintenance \
            RESERVATION_ID --zone=my-zone \
            --block-name=my-reservation-block-0001 --scope=all \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        Name or URI of the existing Compute Engine reservation that contains
        the reservation block on which you want to perform maintenance.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

OPTIONAL FLAGS
     --scope=SCOPE
        The maintenance scope to set for the reservation block. SCOPE must be
        one of:

         all
            Perform maintenance on all hosts in the reservation block.
         running
            Perform maintenance only on the hosts in the reservation block that
            have running VMs.
         unused
            Perform maintenance only on the hosts in the reservation block that
            don't have running VMs.

     --zone=ZONE
        Zone of the reservation to perform-maintenance. If not specified and
        the compute/zone property isn't set, you might be prompted to select a
        zone (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations blocks perform-maintenance

        $ gcloud beta compute reservations blocks perform-maintenance
```

### gcloud compute reservations blocks set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations blocks set-iam-policy - set the IAM policy for
        a Compute Engine reservation block

SYNOPSIS
    gcloud compute reservations blocks set-iam-policy
        (RESERVATION_BLOCK : --reservation=RESERVATION --zone=ZONE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given reservation block as defined in a JSON or
    YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Reservation block resource - The reservation block to set the IAM policy
     for. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument reservation_block on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESERVATION_BLOCK
          ID of the reservation block or fully qualified identifier for the
          reservation block.

          To set the reservation_block attribute:
          + provide the argument reservation_block on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --reservation=RESERVATION
          The name of the Google Compute Engine reservation.

          To set the reservation attribute:
          + provide the argument reservation_block on the command line with a
            fully specified name;
          + provide the argument --reservation on the command line.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument reservation_block on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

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
    This variant is also available:

        $ gcloud beta compute reservations blocks set-iam-policy
```

### gcloud beta compute reservations blocks describe

```text
NAME
    gcloud beta compute reservations blocks describe - describe a Compute
        Engine reservation block

SYNOPSIS
    gcloud beta compute reservations blocks describe RESERVATION
        --block-name=BLOCK_NAME
        [--full-view=FULL_VIEW; default="BLOCK_VIEW_UNSPECIFIED"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations blocks list

```text
NAME
    gcloud beta compute reservations blocks list - list Compute Engine
        reservation blocks

SYNOPSIS
    gcloud beta compute reservations blocks list RESERVATION [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations blocks perform-maintenance

```text
NAME
    gcloud beta compute reservations blocks perform-maintenance - perform
        maintenance on a reservation block within a reservation

SYNOPSIS
    gcloud beta compute reservations blocks perform-maintenance RESERVATION
        --block-name=BLOCK_NAME [--scope=SCOPE] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations blocks set-iam-policy

```text
NAME
    gcloud beta compute reservations blocks set-iam-policy - set the IAM policy
        for a Compute Engine reservation block

SYNOPSIS
    gcloud beta compute reservations blocks set-iam-policy
        (RESERVATION_BLOCK : --reservation=RESERVATION --zone=ZONE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations blocks test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and the zone is the `ZONE` placeholder (the help writes it in backticks, which a shell runs as a command substitution); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute reservations blocks test-iam-permissions - test IAM
        permissions for a Compute Engine reservation block

SYNOPSIS
    gcloud beta compute reservations blocks test-iam-permissions
        (RESERVATION_BLOCK : --reservation=RESERVATION --zone=ZONE)
        --permissions=[PERMISSIONS,...] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has compute.reservationBlocks.get permission on a
    reservation block, run:

        $ gcloud beta compute reservations blocks test-iam-permissions \
            my-reservation-block --reservation=my-reservation \
            --zone=ZONE --permissions=compute.reservationBlocks.get \
            --project=PROJECT_ID
```

### gcloud alpha compute reservations blocks describe

```text
NAME
    gcloud alpha compute reservations blocks describe - describe a Compute
        Engine reservation block

SYNOPSIS
    gcloud alpha compute reservations blocks describe RESERVATION
        --block-name=BLOCK_NAME
        [--full-view=FULL_VIEW; default="BLOCK_VIEW_UNSPECIFIED"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations blocks list

```text
NAME
    gcloud alpha compute reservations blocks list - list Compute Engine
        reservation blocks

SYNOPSIS
    gcloud alpha compute reservations blocks list RESERVATION [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations blocks perform-maintenance

```text
NAME
    gcloud alpha compute reservations blocks perform-maintenance - perform
        maintenance on a reservation block within a reservation

SYNOPSIS
    gcloud alpha compute reservations blocks perform-maintenance RESERVATION
        --block-name=BLOCK_NAME [--scope=SCOPE] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute reservations blocks describe` | `RESERVATION` | POSITIONAL ARGUMENTS | Name or URI of the existing Compute Engine reservation that contains the reservation block that you want to describe. |
| `gcloud compute reservations blocks describe` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations blocks describe` | `--full-view=FULL_VIEW` | OPTIONAL FLAGS | The view type for the reservation block. Default: "BLOCK\_VIEW\_UNSPECIFIED". |
| `gcloud compute reservations blocks describe` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to describe. |
| `gcloud compute reservations blocks list` | `RESERVATION` | POSITIONAL ARGUMENTS | Name or URI of the existing Compute Engine reservation that contains the reservation blocks that you want to list. |
| `gcloud compute reservations blocks list` | `--zone=ZONE` | FLAGS | Zone of the reservation to operate on. |
| `gcloud compute reservations blocks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute reservations blocks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute reservations blocks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute reservations blocks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute reservations blocks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute reservations blocks perform-maintenance` | `RESERVATION` | POSITIONAL ARGUMENTS | Name or URI of the existing Compute Engine reservation that contains the reservation block on which you want to perform maintenance. |
| `gcloud compute reservations blocks perform-maintenance` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations blocks perform-maintenance` | `--scope=SCOPE` | OPTIONAL FLAGS | The maintenance scope to set for the reservation block. |
| `gcloud compute reservations blocks perform-maintenance` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to perform-maintenance. |
| `gcloud compute reservations blocks set-iam-policy` | `RESERVATION_BLOCK` | POSITIONAL ARGUMENTS | ID of the reservation block or fully qualified identifier for the reservation block. |
| `gcloud compute reservations blocks set-iam-policy` | `--reservation=RESERVATION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine reservation. |
| `gcloud compute reservations blocks set-iam-policy` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute reservations blocks set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta compute reservations blocks test-iam-permissions` | `RESERVATION_BLOCK` | POSITIONAL ARGUMENTS | ID of the reservation block or fully qualified identifier for the reservation block. |
| `gcloud beta compute reservations blocks test-iam-permissions` | `--reservation=RESERVATION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine reservation. |
| `gcloud beta compute reservations blocks test-iam-permissions` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud beta compute reservations blocks test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `perform-maintenance` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RESERVATION_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/blocks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
