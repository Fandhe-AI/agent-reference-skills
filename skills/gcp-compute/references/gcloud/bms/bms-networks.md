---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/networks
---

# gcloud bms networks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bms networks describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms networks describe - describe a Bare Metal solution network

SYNOPSIS
    gcloud bms networks describe (NETWORK : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Bare Metal Solution network.

EXAMPLES
    To get a description of a network called NETWORK_ID in project PROJECT_ID
    and region us-central1, run:

        $ gcloud bms networks describe NETWORK_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Network resource - network. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK
          ID of the network or fully qualified identifier for the network.

          To set the network attribute:
          + provide the argument network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument network on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms networks describe
```

### gcloud bms networks list

```text
NAME
    gcloud bms networks list - list Bare Metal Solution networks in a project

SYNOPSIS
    gcloud bms networks list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Bare Metal Solution networks in a project.

EXAMPLES
    To list networks in the region us-central1, run:

        $ gcloud bms networks list --region=us-central1

    Or:

    To list all networks in the project, run:

        $ gcloud bms networks list

FLAGS
     Region resource - region. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms networks list
```

### gcloud bms networks list-ip-reservations

```text
NAME
    gcloud bms networks list-ip-reservations - list IP range reservations for
        Bare Metal Solution networks in a project

SYNOPSIS
    gcloud bms networks list-ip-reservations [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List IP range reservations for Bare Metal Solution networks in a project.

EXAMPLES
    To list IP range reservations for networks in the region us-central1, run:

        $ gcloud bms networks list-ip-reservations --region=us-central1

    Or:

    To list all IP range reservations in the project, run:

        $ gcloud bms networks list-ip-reservations

FLAGS
     Region resource - region. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms networks list-ip-reservations
```

### gcloud bms networks rename

Adapted (not in the official docs): in this help text, the `rename` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms networks rename - rename a Bare Metal Solution network

SYNOPSIS
    gcloud bms networks rename (NETWORK : --region=REGION) --new-name=NEW_NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Rename a Bare Metal Solution network.

EXAMPLES
    To rename a network NETWORK_ID to my-new-network-name in region
    us-central1, run:

        $ gcloud bms networks rename NETWORK_ID \
            --new-name=my-new-network-name --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Network resource - network. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK
          ID of the network or fully qualified identifier for the network.

          To set the network attribute:
          + provide the argument network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument network on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

REQUIRED FLAGS
     --new-name=NEW_NAME
        New network name for renaming an already existing network.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms networks rename
```

### gcloud bms networks update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`NETWORK_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms networks update - update a Bare Metal Solution network

SYNOPSIS
    gcloud bms networks update (NETWORK : --region=REGION) [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--add-ip-range-reservation=[PROPERTY=VALUE,...]
          | --clear-ip-range-reservations
          | --remove-ip-range-reservation=[PROPERTY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Bare Metal Solution network.

    This call returns immediately, but the update operation may take several
    minutes to complete. To check if the operation is complete, use the
    describe command for the network.

EXAMPLES
    To update an network called NETWORK_ID in region us-central1 with a new
    label key1=value1, run:

        $ gcloud bms networks update NETWORK_ID --region=us-central1 \
            --update-labels=key1=value1 \
            --project=PROJECT_ID

    To clear all labels, run:

        $ gcloud bms networks update NETWORK_ID --region=us-central1 \
            --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Network resource - network. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK
          ID of the network or fully qualified identifier for the network.

          To set the network attribute:
          + provide the argument network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument network on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --add-ip-range-reservation=[PROPERTY=VALUE,...]
          Add a reservation of a range of IP addresses in the network.

           start_address
              The first address of this reservation block. Must be specified as
              a single IPv4 address, e.g. 10.1.2.2.

           end_address
              The last address of this reservation block, inclusive. I.e., for
              cases when reservations are only single addresses, end_address
              and start_address will be the same. Must be specified as a single
              IPv4 address, e.g. 10.1.2.2.

           note
              A note about this reservation, intended for human consumption.

       --clear-ip-range-reservations
          Removes all IP range reservations in the network.

       --remove-ip-range-reservation=[PROPERTY=VALUE,...]
          Remove a reservation of a range of IP addresses in the network.

           start_address
              The first address of the reservation block to remove.

           end_address
              The last address of the reservation block to remove.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud bms networks update NETWORK_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud bms networks update NETWORK_ID --region=REGION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms networks update
```

### gcloud alpha bms networks describe

```text
NAME
    gcloud alpha bms networks describe - describe a Bare Metal solution network

SYNOPSIS
    gcloud alpha bms networks describe (NETWORK : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms networks list

```text
NAME
    gcloud alpha bms networks list - list Bare Metal Solution networks in a
        project

SYNOPSIS
    gcloud alpha bms networks list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms networks list-ip-reservations

```text
NAME
    gcloud alpha bms networks list-ip-reservations - list IP range reservations
        for Bare Metal Solution networks in a project

SYNOPSIS
    gcloud alpha bms networks list-ip-reservations [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms networks rename

```text
NAME
    gcloud alpha bms networks rename - rename a Bare Metal Solution network

SYNOPSIS
    gcloud alpha bms networks rename (NETWORK : --region=REGION)
        --new-name=NEW_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms networks update

```text
NAME
    gcloud alpha bms networks update - update a Bare Metal Solution network

SYNOPSIS
    gcloud alpha bms networks update (NETWORK : --region=REGION) [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--add-ip-range-reservation=[PROPERTY=VALUE,...]
          | --clear-ip-range-reservations
          | --remove-ip-range-reservation=[PROPERTY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bms networks describe` | `NETWORK` | POSITIONAL ARGUMENTS | ID of the network or fully qualified identifier for the network. |
| `gcloud bms networks describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms networks list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud bms networks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bms networks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bms networks list-ip-reservations` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud bms networks list-ip-reservations` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bms networks list-ip-reservations` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bms networks rename` | `NETWORK` | POSITIONAL ARGUMENTS | ID of the network or fully qualified identifier for the network. |
| `gcloud bms networks rename` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms networks rename` | `--new-name=NEW_NAME` | REQUIRED FLAGS | New network name for renaming an already existing network. |
| `gcloud bms networks update` | `NETWORK` | POSITIONAL ARGUMENTS | ID of the network or fully qualified identifier for the network. |
| `gcloud bms networks update` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms networks update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bms networks update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud bms networks update` | `--add-ip-range-reservation=[PROPERTY=VALUE,...]` | FLAGS | Add a reservation of a range of IP addresses in the network. |
| `gcloud bms networks update` | `--clear-ip-range-reservations` | FLAGS | Removes all IP range reservations in the network. |
| `gcloud bms networks update` | `--remove-ip-range-reservation=[PROPERTY=VALUE,...]` | FLAGS | Remove a reservation of a range of IP addresses in the network. |
| `gcloud bms networks update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud bms networks update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `rename` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud bms networks update` (added: `NETWORK_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/networks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
