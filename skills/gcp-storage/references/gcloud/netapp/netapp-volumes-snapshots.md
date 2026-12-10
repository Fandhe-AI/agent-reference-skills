---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/snapshots
---

# gcloud netapp volumes snapshots

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp volumes snapshots create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes snapshots create - create a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud netapp volumes snapshots create (SNAPSHOT : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--volume=VOLUME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Cloud NetApp Volume Snapshot.

EXAMPLES
    The following command creates a Snapshot named NAME using the required
    arguments:

        $ gcloud netapp volumes snapshots create NAME \
          --location=us-central1 --volume=vol1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Snapshot resource - The Snapshot to create. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the volume attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --volume on the command line.

     This must be specified.

       SNAPSHOT
          ID of the snapshot or fully qualified identifier for the snapshot.

          To set the snapshot attribute:
          + provide the argument snapshot on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the snapshot.

          To set the location attribute:
          + provide the argument snapshot on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description of the Cloud NetApp Snapshot

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Volume resource - The Volume to take a Snapshot of. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property netapp/location.

     --volume=VOLUME
        ID of the volume or fully qualified identifier for the volume.

        To set the volume attribute:
        * provide the argument --volume on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp volumes snapshots create

        $ gcloud beta netapp volumes snapshots create
```

### gcloud netapp volumes snapshots delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes snapshots delete - delete a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud netapp volumes snapshots delete (SNAPSHOT : --location=LOCATION)
        [--async] [--volume=VOLUME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Cloud NetApp Volume Snapshot.

EXAMPLES
    The following command deletes a Snapshot named NAME in the given location
    and volume:

        $ gcloud netapp volumes snapshots delete NAME \
          --location=us-central1 --volume=vol1 \
          --project=PROJECT_ID

    To delete a Snapshot named NAME asynchronously, run the following command:

        $ gcloud netapp volumes snapshots delete NAME \
          --location=us-central1 --volume=vol1 --async \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Snapshot resource - The Snapshot to delete. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the volume attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --volume on the command line.

     This must be specified.

       SNAPSHOT
          ID of the snapshot or fully qualified identifier for the snapshot.

          To set the snapshot attribute:
          + provide the argument snapshot on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the snapshot.

          To set the location attribute:
          + provide the argument snapshot on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Volume resource - The Volume to take a Snapshot of. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property netapp/location.

     --volume=VOLUME
        ID of the volume or fully qualified identifier for the volume.

        To set the volume attribute:
        * provide the argument --volume on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp volumes snapshots delete

        $ gcloud beta netapp volumes snapshots delete
```

### gcloud netapp volumes snapshots describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes snapshots describe - describe a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud netapp volumes snapshots describe (SNAPSHOT : --location=LOCATION)
        [--volume=VOLUME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud NetApp Volume Snapshot.

EXAMPLES
    The following command describes a Snapshot named NAME in the given location
    and volume:

        $ gcloud netapp volumes snapshots describe NAME \
          --location=us-central1 --volume=vol1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Snapshot resource - The Snapshot to describe. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the volume attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --volume on the command line.

     This must be specified.

       SNAPSHOT
          ID of the snapshot or fully qualified identifier for the snapshot.

          To set the snapshot attribute:
          + provide the argument snapshot on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the snapshot.

          To set the location attribute:
          + provide the argument snapshot on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     Volume resource - The Volume to take a Snapshot of. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property netapp/location.

     --volume=VOLUME
        ID of the volume or fully qualified identifier for the volume.

        To set the volume attribute:
        * provide the argument --volume on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp volumes snapshots describe

        $ gcloud beta netapp volumes snapshots describe
```

### gcloud netapp volumes snapshots list

```text
NAME
    gcloud netapp volumes snapshots list - list Cloud NetApp Volume Snapshots

SYNOPSIS
    gcloud netapp volumes snapshots list [--location=LOCATION]
        [--volume=VOLUME] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists Cloud NetApp Volume Snapshots.

EXAMPLES
    The following command lists all Snapshots in the given location and volume:

        $ gcloud netapp volumes snapshots list --location=us-central1 \
          --volume=vol1

FLAGS
     Location resource - The location in which to list Volume Snapshots. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * uses all locations by default. with a fully specified name;
      * set the property netapp/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * uses all locations by default.;
        * set the property netapp/location.

     Volume resource - The Volume to take a Snapshot of. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property netapp/location.

     --volume=VOLUME
        ID of the volume or fully qualified identifier for the volume.

        To set the volume attribute:
        * provide the argument --volume on the command line.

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

        $ gcloud alpha netapp volumes snapshots list

        $ gcloud beta netapp volumes snapshots list
```

### gcloud netapp volumes snapshots update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project and the parent resource flag that a short resource ID needs (`SNAPSHOT_ID --location=LOCATION --volume=VOLUME --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes snapshots update - update a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud netapp volumes snapshots update (SNAPSHOT : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--volume=VOLUME] [--clear-labels | --remove-labels=[KEY,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud NetApp Volume Snapshot and its specified parameters.

EXAMPLES
    The following command updates a Snapshot named NAME and its specified
    parameters:

        $ gcloud netapp volumes snapshots update NAME \
          --location=us-central1 --description="new" \
          --update-labels=key2=val2 --volume=vol1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Snapshot resource - The Snapshot to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the volume attribute:
      * provide the argument snapshot on the command line with a fully
        specified name;
      * provide the argument --volume on the command line.

     This must be specified.

       SNAPSHOT
          ID of the snapshot or fully qualified identifier for the snapshot.

          To set the snapshot attribute:
          + provide the argument snapshot on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the snapshot.

          To set the location attribute:
          + provide the argument snapshot on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description of the Cloud NetApp Snapshot

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Volume resource - The Volume to take a Snapshot of. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --volume on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property netapp/location.

     --volume=VOLUME
        ID of the volume or fully qualified identifier for the volume.

        To set the volume attribute:
        * provide the argument --volume on the command line.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud netapp volumes snapshots update SNAPSHOT_ID --location=LOCATION --volume=VOLUME --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud netapp volumes snapshots update SNAPSHOT_ID --location=LOCATION --volume=VOLUME --project=PROJECT_ID --clear-labels \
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
    These variants are also available:

        $ gcloud alpha netapp volumes snapshots update

        $ gcloud beta netapp volumes snapshots update
```

### gcloud beta netapp volumes snapshots create

```text
NAME
    gcloud beta netapp volumes snapshots create - create a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud beta netapp volumes snapshots create
        (SNAPSHOT : --location=LOCATION) [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--volume=VOLUME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp volumes snapshots delete

```text
NAME
    gcloud beta netapp volumes snapshots delete - delete a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud beta netapp volumes snapshots delete
        (SNAPSHOT : --location=LOCATION) [--async] [--volume=VOLUME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp volumes snapshots describe

```text
NAME
    gcloud beta netapp volumes snapshots describe - describe a Cloud NetApp
        Volume Snapshot

SYNOPSIS
    gcloud beta netapp volumes snapshots describe
        (SNAPSHOT : --location=LOCATION) [--volume=VOLUME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp volumes snapshots list

```text
NAME
    gcloud beta netapp volumes snapshots list - list Cloud NetApp Volume
        Snapshots

SYNOPSIS
    gcloud beta netapp volumes snapshots list [--location=LOCATION]
        [--volume=VOLUME] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp volumes snapshots update

```text
NAME
    gcloud beta netapp volumes snapshots update - update a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud beta netapp volumes snapshots update
        (SNAPSHOT : --location=LOCATION) [--async] [--description=DESCRIPTION]
        [--update-labels=[KEY=VALUE,...]] [--volume=VOLUME]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes snapshots create

```text
NAME
    gcloud alpha netapp volumes snapshots create - creates a Cloud NetApp
        Volume Snapshot

SYNOPSIS
    gcloud alpha netapp volumes snapshots create
        (SNAPSHOT : --location=LOCATION) [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--volume=VOLUME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes snapshots delete

```text
NAME
    gcloud alpha netapp volumes snapshots delete - delete a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud alpha netapp volumes snapshots delete
        (SNAPSHOT : --location=LOCATION) [--async] [--volume=VOLUME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes snapshots describe

```text
NAME
    gcloud alpha netapp volumes snapshots describe - describe a Cloud NetApp
        Volume Snapshot

SYNOPSIS
    gcloud alpha netapp volumes snapshots describe
        (SNAPSHOT : --location=LOCATION) [--volume=VOLUME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes snapshots list

```text
NAME
    gcloud alpha netapp volumes snapshots list - list Cloud NetApp Volume
        Snapshots

SYNOPSIS
    gcloud alpha netapp volumes snapshots list [--location=LOCATION]
        [--volume=VOLUME] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes snapshots update

```text
NAME
    gcloud alpha netapp volumes snapshots update - update a Cloud NetApp Volume
        Snapshot

SYNOPSIS
    gcloud alpha netapp volumes snapshots update
        (SNAPSHOT : --location=LOCATION) [--async] [--description=DESCRIPTION]
        [--update-labels=[KEY=VALUE,...]] [--volume=VOLUME]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp volumes snapshots create` | `SNAPSHOT` | POSITIONAL ARGUMENTS | ID of the snapshot or fully qualified identifier for the snapshot. |
| `gcloud netapp volumes snapshots create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the snapshot. |
| `gcloud netapp volumes snapshots create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp volumes snapshots create` | `--description=DESCRIPTION` | FLAGS | A description of the Cloud NetApp Snapshot |
| `gcloud netapp volumes snapshots create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud netapp volumes snapshots create` | `--volume=VOLUME` | FLAGS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes snapshots delete` | `SNAPSHOT` | POSITIONAL ARGUMENTS | ID of the snapshot or fully qualified identifier for the snapshot. |
| `gcloud netapp volumes snapshots delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the snapshot. |
| `gcloud netapp volumes snapshots delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp volumes snapshots delete` | `--volume=VOLUME` | FLAGS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes snapshots describe` | `SNAPSHOT` | POSITIONAL ARGUMENTS | ID of the snapshot or fully qualified identifier for the snapshot. |
| `gcloud netapp volumes snapshots describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the snapshot. |
| `gcloud netapp volumes snapshots describe` | `--volume=VOLUME` | FLAGS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes snapshots list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud netapp volumes snapshots list` | `--volume=VOLUME` | FLAGS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes snapshots list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud netapp volumes snapshots list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud netapp volumes snapshots list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud netapp volumes snapshots list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud netapp volumes snapshots list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud netapp volumes snapshots update` | `SNAPSHOT` | POSITIONAL ARGUMENTS | ID of the snapshot or fully qualified identifier for the snapshot. |
| `gcloud netapp volumes snapshots update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the snapshot. |
| `gcloud netapp volumes snapshots update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp volumes snapshots update` | `--description=DESCRIPTION` | FLAGS | A description of the Cloud NetApp Snapshot |
| `gcloud netapp volumes snapshots update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud netapp volumes snapshots update` | `--volume=VOLUME` | FLAGS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes snapshots update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud netapp volumes snapshots update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud netapp volumes snapshots update` (added: `SNAPSHOT_ID --location=LOCATION --volume=VOLUME --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values. For `gcloud netapp volumes snapshots update`, the examples also add `--volume=VOLUME`: the SYNOPSIS lists it as optional, but a short resource ID takes its parent from it (POSITIONAL ARGUMENTS).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/snapshots (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
