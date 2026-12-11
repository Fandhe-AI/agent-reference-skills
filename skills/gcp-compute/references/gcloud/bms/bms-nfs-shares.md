---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/nfs-shares
---

# gcloud bms nfs-shares

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bms nfs-shares create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK`, `NETWORK_2`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms nfs-shares create - create a Bare Metal Solution NFS share

SYNOPSIS
    gcloud bms nfs-shares create (NFS_SHARE : --region=REGION)
        --allowed-client=[PROPERTY=VALUE,...] --size-gib=SIZE_GIB
        --storage-type=STORAGE_TYPE [--async] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Bare Metal Solution NFS share.

EXAMPLES
    To create an NFS share called my-share in region us-central1, with
    requested size of 256 Gib, SSD storage and 2 allowed clients, run:

        $ gcloud bms nfs-shares create my-share --region=us-central1 \
            --size-gib=256 --storage-type=SSD \
            --allowed-client=network=NETWORK,network-project-id=some-other-project,cidr=10.130.240.24/29,mount-permissions=READ_ONLY,allow-dev=yes,allow-suid=no,enable-root-squash=yes \
            --allowed-client=network=NETWORK_2,cidr=10.130.240.26/28,mount-permissions=READ_WRITE,allow-dev=yes,allow-suid=yes,enable-root-squash=no \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nfs share resource - nfs_share. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument nfs_share on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NFS_SHARE
          ID of the nfs_share or fully qualified identifier for the nfs_share.

          To set the nfs_share attribute:
          + provide the argument nfs_share on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument nfs_share on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

REQUIRED FLAGS
     --allowed-client=[PROPERTY=VALUE,...]
        Adds an allowed client to the NFS share. This flag can be repeated to
        specify multiple allowed clients.

         network
            The name of the network to allow.

         network-project-id
            The project ID of the allowed client network. If not present, the
            project ID of the NFS share will be used.

         cidr
            The subnet of IP addresses permitted to access the NFS share.

         mount-permissions
            The mount permissions for the allowed client. MOUNT_PERMISSIONS
            must be one of: READ_ONLY, READ_WRITE.

         allow-dev
            If yes, allows creation of devices.

         allow-suid
            If yes, allows SUID.

         enable-root-squash
            If yes, enables root squashing which is a special mapping of the
            remote superuser (root) identity when using identity authentication
            .

     --size-gib=SIZE_GIB
        The requested size of the NFS share in GiB

     --storage-type=STORAGE_TYPE
        Specifies the storage type of the underlying volume which will be
        created for the NFS share. STORAGE_TYPE must be one of:

         HDD
            The storage type of the underlying volume will be HDD
         SSD
            The storage type of the underlying volume will be SSD

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

        $ gcloud alpha bms nfs-shares create
```

### gcloud bms nfs-shares delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NFS_SHARE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms nfs-shares delete - delete a Bare Metal Solution NFS share

SYNOPSIS
    gcloud bms nfs-shares delete (NFS_SHARE : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Bare Metal Solution NFS share.

EXAMPLES
    To delete an NFS share called NFS_SHARE_ID in region us-central1, run:

        $ gcloud bms nfs-shares delete NFS_SHARE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nfs share resource - nfs_share. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument nfs_share on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NFS_SHARE
          ID of the nfs_share or fully qualified identifier for the nfs_share.

          To set the nfs_share attribute:
          + provide the argument nfs_share on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument nfs_share on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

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

        $ gcloud alpha bms nfs-shares delete
```

### gcloud bms nfs-shares describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NFS_SHARE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms nfs-shares describe - describe a Bare Metal solution NFS share

SYNOPSIS
    gcloud bms nfs-shares describe (NFS_SHARE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Bare Metal Solution NFS share.

EXAMPLES
    To get a description of an NFS share called NFS_SHARE_ID in project
    PROJECT_ID and region us-central1, run:

        $ gcloud bms nfs-shares describe NFS_SHARE_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Nfs share resource - nfs_share. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument nfs_share on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NFS_SHARE
          ID of the nfs_share or fully qualified identifier for the nfs_share.

          To set the nfs_share attribute:
          + provide the argument nfs_share on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument nfs_share on the command line with a fully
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

        $ gcloud alpha bms nfs-shares describe
```

### gcloud bms nfs-shares list

```text
NAME
    gcloud bms nfs-shares list - list Bare Metal Solution NFS shares in a
        project

SYNOPSIS
    gcloud bms nfs-shares list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Bare Metal Solution NFS shares in a project.

EXAMPLES
    To list NFS shares within the project in the region us-central1, run:

        $ gcloud bms nfs-shares list --region=us-central1

    Or:

    To list all NFS shares in the project, run:

        $ gcloud bms nfs-shares list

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

        $ gcloud alpha bms nfs-shares list
```

### gcloud bms nfs-shares rename

Adapted (not in the official docs): in this help text, the `rename` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NFS_SHARE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms nfs-shares rename - rename a Bare Metal Solution nfs-share

SYNOPSIS
    gcloud bms nfs-shares rename (NFS_SHARE : --region=REGION)
        --new-name=NEW_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Rename a Bare Metal Solution nfs-share.

EXAMPLES
    To rename a nfs-share NFS_SHARE_ID to my-new-nfs-share-name in region
    us-central1, run:

        $ gcloud bms nfs-shares rename NFS_SHARE_ID \
            --new-name=my-new-nfs-share-name --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nfs share resource - nfs_share. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument nfs_share on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NFS_SHARE
          ID of the nfs_share or fully qualified identifier for the nfs_share.

          To set the nfs_share attribute:
          + provide the argument nfs_share on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument nfs_share on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

REQUIRED FLAGS
     --new-name=NEW_NAME
        New nfs-share name for renaming an already existing nfs-share.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms nfs-shares rename
```

### gcloud bms nfs-shares update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`NFS_SHARE_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NFS_SHARE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms nfs-shares update - update a Bare Metal Solution NFS share

SYNOPSIS
    gcloud bms nfs-shares update (NFS_SHARE : --region=REGION) [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--add-allowed-client=[PROPERTY=VALUE,...] | --clear-allowed-clients
          | --remove-allowed-client=[PROPERTY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Bare Metal Solution NFS share.

    This call returns immediately, but the update operation may take several
    minutes to complete. To check if the operation is complete, use the
    describe command for the NFS share.

EXAMPLES
    To update an NFS share called NFS_SHARE_ID in region us-central1 with a new
    label key1=value1, run:

        $ gcloud bms nfs-shares update NFS_SHARE_ID --region=us-central1 \
            --update-labels=key1=value1 \
            --project=PROJECT_ID

    To clear all labels, run:

        $ gcloud bms nfs-shares update NFS_SHARE_ID --region=us-central1 \
            --clear-labels \
            --project=PROJECT_ID

    To remove label key1, run:

        $ gcloud bms nfs-shares update NFS_SHARE_ID --region=us-central1 \
            --remove-labels=key1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nfs share resource - nfs_share. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument nfs_share on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NFS_SHARE
          ID of the nfs_share or fully qualified identifier for the nfs_share.

          To set the nfs_share attribute:
          + provide the argument nfs_share on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument nfs_share on the command line with a fully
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

       --add-allowed-client=[PROPERTY=VALUE,...]
          Adds an allowed client to the NFS share. This flag can be repeated to
          specify multiple allowed clients.

           network
              The name of the network to allow.

           network-project-id
              The project ID of the allowed client network. If not present, the
              project ID of the NFS share will be used.

           cidr
              The subnet of IP addresses permitted to access the NFS share.

           mount-permissions
              The mount permissions for the allowed client. MOUNT_PERMISSIONS
              must be one of: READ_ONLY, READ_WRITE.

           allow-dev
              If yes, allows creation of devices.

           allow-suid
              If yes, allows SUID.

           enable-root-squash
              If yes, enables root squashing which is a special mapping of the
              remote superuser (root) identity when using identity
              authentication .

       --clear-allowed-clients
          Removes all IP range reservations in the network.

       --remove-allowed-client=[PROPERTY=VALUE,...]
          Removes an allowed client for the NFS share given its network name
          and cidr. This flag can be repeated to remove multiple allowed
          clients.

           network
              The name of the network of the allowed client to remove.

           network-project-id
              The project ID of the allowed client network. If not present, the
              project ID of the NFS share will be used.

           cidr
              The subnet of permitted IP addresses of the allowed client to
              remove.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud bms nfs-shares update NFS_SHARE_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud bms nfs-shares update NFS_SHARE_ID --region=REGION --project=PROJECT_ID --clear-labels \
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

        $ gcloud alpha bms nfs-shares update
```

### gcloud alpha bms nfs-shares create

```text
NAME
    gcloud alpha bms nfs-shares create - create a Bare Metal Solution NFS share

SYNOPSIS
    gcloud alpha bms nfs-shares create (NFS_SHARE : --region=REGION)
        --allowed-client=[PROPERTY=VALUE,...] --size-gib=SIZE_GIB
        --storage-type=STORAGE_TYPE [--async] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms nfs-shares delete

```text
NAME
    gcloud alpha bms nfs-shares delete - delete a Bare Metal Solution NFS share

SYNOPSIS
    gcloud alpha bms nfs-shares delete (NFS_SHARE : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms nfs-shares describe

```text
NAME
    gcloud alpha bms nfs-shares describe - describe a Bare Metal solution NFS
        share

SYNOPSIS
    gcloud alpha bms nfs-shares describe (NFS_SHARE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms nfs-shares list

```text
NAME
    gcloud alpha bms nfs-shares list - list Bare Metal Solution NFS shares in a
        project

SYNOPSIS
    gcloud alpha bms nfs-shares list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms nfs-shares rename

```text
NAME
    gcloud alpha bms nfs-shares rename - rename a Bare Metal Solution nfs-share

SYNOPSIS
    gcloud alpha bms nfs-shares rename (NFS_SHARE : --region=REGION)
        --new-name=NEW_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms nfs-shares update

```text
NAME
    gcloud alpha bms nfs-shares update - update a Bare Metal Solution NFS share

SYNOPSIS
    gcloud alpha bms nfs-shares update (NFS_SHARE : --region=REGION) [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--add-allowed-client=[PROPERTY=VALUE,...] | --clear-allowed-clients
          | --remove-allowed-client=[PROPERTY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bms nfs-shares create` | `NFS_SHARE` | POSITIONAL ARGUMENTS | ID of the nfs\_share or fully qualified identifier for the nfs\_share. |
| `gcloud bms nfs-shares create` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms nfs-shares create` | `--allowed-client=[PROPERTY=VALUE,...]` | REQUIRED FLAGS | Adds an allowed client to the NFS share. |
| `gcloud bms nfs-shares create` | `--size-gib=SIZE_GIB` | REQUIRED FLAGS | The requested size of the NFS share in GiB |
| `gcloud bms nfs-shares create` | `--storage-type=STORAGE_TYPE` | REQUIRED FLAGS | Specifies the storage type of the underlying volume which will be created for the NFS share. |
| `gcloud bms nfs-shares create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bms nfs-shares create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud bms nfs-shares delete` | `NFS_SHARE` | POSITIONAL ARGUMENTS | ID of the nfs\_share or fully qualified identifier for the nfs\_share. |
| `gcloud bms nfs-shares delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms nfs-shares delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bms nfs-shares describe` | `NFS_SHARE` | POSITIONAL ARGUMENTS | ID of the nfs\_share or fully qualified identifier for the nfs\_share. |
| `gcloud bms nfs-shares describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms nfs-shares list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud bms nfs-shares list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bms nfs-shares list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bms nfs-shares rename` | `NFS_SHARE` | POSITIONAL ARGUMENTS | ID of the nfs\_share or fully qualified identifier for the nfs\_share. |
| `gcloud bms nfs-shares rename` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms nfs-shares rename` | `--new-name=NEW_NAME` | REQUIRED FLAGS | New nfs-share name for renaming an already existing nfs-share. |
| `gcloud bms nfs-shares update` | `NFS_SHARE` | POSITIONAL ARGUMENTS | ID of the nfs\_share or fully qualified identifier for the nfs\_share. |
| `gcloud bms nfs-shares update` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms nfs-shares update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bms nfs-shares update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud bms nfs-shares update` | `--add-allowed-client=[PROPERTY=VALUE,...]` | FLAGS | Adds an allowed client to the NFS share. |
| `gcloud bms nfs-shares update` | `--clear-allowed-clients` | FLAGS | Removes all IP range reservations in the network. |
| `gcloud bms nfs-shares update` | `--remove-allowed-client=[PROPERTY=VALUE,...]` | FLAGS | Removes an allowed client for the NFS share given its network name and cidr. |
| `gcloud bms nfs-shares update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud bms nfs-shares update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `rename` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--allowed-client=key=value,...` are written as placeholders (`NETWORK`, `NETWORK_2`, `NFS_SHARE_ID`), also in their descriptions. The two `--allowed-client` values of the `create` example name different networks (`my-network` and `my-network2` in `gcloud help`), written as `NETWORK` and `NETWORK_2`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud bms nfs-shares update` (added: `NFS_SHARE_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/nfs-shares (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
