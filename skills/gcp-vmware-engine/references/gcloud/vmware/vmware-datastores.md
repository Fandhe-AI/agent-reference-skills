---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/datastores
---

# gcloud vmware datastores

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware datastores create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `VOLUME_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware datastores create - create a datastore

SYNOPSIS
    gcloud vmware datastores create (DATASTORE : --location=LOCATION)
        (--filestore=FILESTORE | --netapp=NETAPP
          | --third-party-nfs-file-share=THIRD_PARTY_NFS_FILE_SHARE
          --third-party-nfs-network=THIRD_PARTY_NFS_NETWORK
          --third-party-nfs-servers=SERVER,[SERVER,...]) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a datastore. Datastore creation is considered finished when the
    datastore is in ACTIVE state. Check the progress of a datastore using
    gcloud vmware datastores list.

EXAMPLES
    To create a datastore named my-datastore in us-west2-a connected to
    filestore instance
    projects/PROJECT_ID/locations/us-west2-a/instances/INSTANCE_ID,
    run:

        $ gcloud vmware datastores create my-datastore \
            --location=us-west2-a --project=PROJECT_ID \
            --filestore=projects/PROJECT_ID/locations/us-west2-a/instances/INSTANCE_ID

    Or:

        $ gcloud vmware datastores create my-datastore \
            --filestore=projects/PROJECT_ID/locations/us-west2-a/instances/INSTANCE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    Or:

        $ gcloud vmware datastores create my-datastore \
            --netapp=projects/PROJECT_ID/locations/us-west2-a/volumes/VOLUME_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    Or:

        $ gcloud vmware datastores create my-datastore \
            --third-party-nfs-network=my-network \
            --third-party-nfs-file-share=my-fileshare \
            --third-party-nfs-servers=10.0.0.1,10.0.0.2 \
            --location=us-west2-a --project=PROJECT_ID

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Datastore resource - datastore. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument datastore on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASTORE
          ID of the datastore or fully qualified identifier for the datastore.

          To set the datastore attribute:
          + provide the argument datastore on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument datastore on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --filestore=FILESTORE
          Google Filestore instance to be used as datastore.

       --netapp=NETAPP
          Google NetApp volume to be used as datastore.

       Or at least one of these can be specified:

         --third-party-nfs-file-share=THIRD_PARTY_NFS_FILE_SHARE
            Mount folder name of NFS.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --third-party-nfs-network=THIRD_PARTY_NFS_NETWORK
            Network name of NFS's VPC.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --third-party-nfs-servers=SERVER,[SERVER,...]
            Comma-separated list of server IP addresses of the NFS file
            service.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Text describing the datastore.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware datastores delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASTORE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware datastores delete - delete a datastore

SYNOPSIS
    gcloud vmware datastores delete (DATASTORE : --location=LOCATION) [--async]
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a datastore.

EXAMPLES
    To delete a datastore named DATASTORE_ID in location us-west2-a, run:

        $ gcloud vmware datastores delete DATASTORE_ID \
            --location=us-west2-a --project=PROJECT_ID

    Or:

        $ gcloud vmware datastores delete DATASTORE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Datastore resource - datastore. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument datastore on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASTORE
          ID of the datastore or fully qualified identifier for the datastore.

          To set the datastore attribute:
          + provide the argument datastore on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument datastore on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --etag=ETAG
        Etag of the datastore.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware datastores describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASTORE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware datastores describe - describe a datastore

SYNOPSIS
    gcloud vmware datastores describe (DATASTORE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a datastore.

EXAMPLES
    To describe a datastore named DATASTORE_ID in location us-west2-a, run:

        $ gcloud vmware datastores describe DATASTORE_ID \
            --location=us-west2-a --project=PROJECT_ID

    Or:

        $ gcloud vmware datastores describe DATASTORE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Datastore resource - datastore. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument datastore on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASTORE
          ID of the datastore or fully qualified identifier for the datastore.

          To set the datastore attribute:
          + provide the argument datastore on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument datastore on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware datastores list

```text
NAME
    gcloud vmware datastores list - list datastores

SYNOPSIS
    gcloud vmware datastores list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List datastores.

EXAMPLES
    To list datastores in location us-west2-a, run:

        $ gcloud vmware datastores list --location=us-west2-a \
            --project=my-project

    Or:

        $ gcloud vmware datastores list

    In the second example, the project and location are taken from gcloud
    properties core/project and compute/zone.

FLAGS
     Location resource - location. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property compute/zone with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property compute/zone.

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

### gcloud vmware datastores update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASTORE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware datastores update - update a datastore

SYNOPSIS
    gcloud vmware datastores update (DATASTORE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a datastore.

EXAMPLES
    To update a datastore named DATASTORE_ID in location us-west2-a with a new
    description, run:

        $ gcloud vmware datastores update DATASTORE_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --description="new description"

    Or:

        $ gcloud vmware datastores update DATASTORE_ID \
            --description="new description" \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Datastore resource - datastore. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument datastore on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASTORE
          ID of the datastore or fully qualified identifier for the datastore.

          To set the datastore attribute:
          + provide the argument datastore on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument datastore on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        New description for the datastore.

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
| `gcloud vmware datastores create` | `DATASTORE` | POSITIONAL ARGUMENTS | ID of the datastore or fully qualified identifier for the datastore. |
| `gcloud vmware datastores create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware datastores create` | `--filestore=FILESTORE` | REQUIRED FLAGS | Google Filestore instance to be used as datastore. |
| `gcloud vmware datastores create` | `--netapp=NETAPP` | REQUIRED FLAGS | Google NetApp volume to be used as datastore. |
| `gcloud vmware datastores create` | `--third-party-nfs-file-share=THIRD_PARTY_NFS_FILE_SHARE` | REQUIRED FLAGS | Mount folder name of NFS. |
| `gcloud vmware datastores create` | `--third-party-nfs-network=THIRD_PARTY_NFS_NETWORK` | REQUIRED FLAGS | Network name of NFS's VPC. |
| `gcloud vmware datastores create` | `--third-party-nfs-servers=SERVER,[SERVER,...]` | REQUIRED FLAGS | Comma-separated list of server IP addresses of the NFS file service. |
| `gcloud vmware datastores create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware datastores create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text describing the datastore. |
| `gcloud vmware datastores delete` | `DATASTORE` | POSITIONAL ARGUMENTS | ID of the datastore or fully qualified identifier for the datastore. |
| `gcloud vmware datastores delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware datastores delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware datastores delete` | `--etag=ETAG` | FLAGS | Etag of the datastore. |
| `gcloud vmware datastores describe` | `DATASTORE` | POSITIONAL ARGUMENTS | ID of the datastore or fully qualified identifier for the datastore. |
| `gcloud vmware datastores describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware datastores list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud vmware datastores list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware datastores list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware datastores list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware datastores list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware datastores list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware datastores update` | `DATASTORE` | POSITIONAL ARGUMENTS | ID of the datastore or fully qualified identifier for the datastore. |
| `gcloud vmware datastores update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware datastores update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware datastores update` | `--description=DESCRIPTION` | FLAGS | New description for the datastore. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATASTORE_ID`, `INSTANCE_ID`, `VOLUME_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/datastores (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
