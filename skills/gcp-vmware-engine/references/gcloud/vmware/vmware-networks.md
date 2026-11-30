---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/networks
---

# gcloud vmware networks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware networks create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VMWARE_ENGINE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware networks create - create a Google Cloud VMware Engine network

SYNOPSIS
    gcloud vmware networks create (VMWARE_ENGINE_NETWORK : --location=LOCATION)
        --type=TYPE [--async] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a VMware Engine network. VMware Engine network creation is
    considered finished when the VMware Engine network is in ACTIVE state.
    Check the progress of a VMware Engine network creation using gcloud vmware
    networks list.

EXAMPLES
    To create a VMware Engine network of type STANDARD, run:

        $ gcloud vmware networks create VMWARE_ENGINE_NETWORK_ID --type=STANDARD \
            --location=global --project=PROJECT_ID

    Or:

        $ gcloud vmware networks create VMWARE_ENGINE_NETWORK_ID --type=STANDARD \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project is taken from
    gcloud properties core/project and the location is taken as global.

    To create a VMware Engine network of type LEGACY in the us-west2 region,
    run:

        $ gcloud vmware networks create VMWARE_ENGINE_NETWORK_ID --type=LEGACY \
            --location=us-west2 --project=PROJECT_ID

    Or:

        $ gcloud vmware networks create VMWARE_ENGINE_NETWORK_ID --type=LEGACY \
            --location=us-west2 \
            --project=PROJECT_ID

    In the last example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project. For
    VMware Engine networks of type LEGACY, you must always specify a region as
    the location.

POSITIONAL ARGUMENTS
     VMware Engine network resource - vmware_engine_network. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument vmware_engine_network on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VMWARE_ENGINE_NETWORK
          ID of the VMware Engine network or fully qualified identifier for the
          VMware Engine network.

          To set the vmware-engine-network attribute:
          + provide the argument vmware_engine_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument vmware_engine_network on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default) or a region.

REQUIRED FLAGS
     --type=TYPE
        Type of the VMware Engine network. TYPE must be one of:

         LEGACY
            Network type used by private clouds created in projects without a
            network of type STANDARD. This network type is only used for new
            PCs in existing projects that continue to use LEGACY network. A
            VMware Engine network of type LEGACY is a regional resource.
         STANDARD
            Standard network type used for private cloud connectivity. A VMware
            Engine network of type STANDARD is a global resource.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Text describing the VMware Engine network.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware networks delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VMWARE_ENGINE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware networks delete - delete a Google Cloud VMware Engine network

SYNOPSIS
    gcloud vmware networks delete (VMWARE_ENGINE_NETWORK : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a VMware Engine network.

EXAMPLES
    To delete a network called VMWARE_ENGINE_NETWORK_ID of type STANDARD in project
    PROJECT_ID and region global, run:

        $ gcloud vmware networks delete VMWARE_ENGINE_NETWORK_ID --location=global \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware networks delete VMWARE_ENGINE_NETWORK_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project is taken from
    gcloud properties core/project and the location is taken as global.

    To delete a network called VMWARE_ENGINE_NETWORK_ID of type LEAGACY in project PROJECT_ID
    and region us-west2, run:

        $ gcloud vmware networks delete VMWARE_ENGINE_NETWORK_ID --location=us-west2 \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware networks delete VMWARE_ENGINE_NETWORK_ID --location=us-west2 \
            --project=PROJECT_ID

    In the last example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project. For
    VMware Engine networks of type LEGACY, you must always specify a region as
    the location.

POSITIONAL ARGUMENTS
     VMware Engine network resource - vmware_engine_network. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument vmware_engine_network on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VMWARE_ENGINE_NETWORK
          ID of the VMware Engine network or fully qualified identifier for the
          VMware Engine network.

          To set the vmware-engine-network attribute:
          + provide the argument vmware_engine_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument vmware_engine_network on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default) or a region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware networks describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VMWARE_ENGINE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware networks describe - describe a Google Cloud VMware Engine
        network

SYNOPSIS
    gcloud vmware networks describe
        (VMWARE_ENGINE_NETWORK : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a VMware Engine network.

EXAMPLES
    To get a description of a network called VMWARE_ENGINE_NETWORK_ID of type STANDARD in
    project PROJECT_ID and region global, run:

        $ gcloud vmware networks describe VMWARE_ENGINE_NETWORK_ID --location=global \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware networks describe VMWARE_ENGINE_NETWORK_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project is taken from
    gcloud properties core/project and the location is taken as global.

    To get a description of a network called VMWARE_ENGINE_NETWORK_ID of type LEGACY in
    project PROJECT_ID and region us-west2, run:

        $ gcloud vmware networks describe VMWARE_ENGINE_NETWORK_ID --location=us-west2 \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware networks describe VMWARE_ENGINE_NETWORK_ID --location=us-west2 \
            --project=PROJECT_ID

    In the last example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project. For
    VMware Engine networks of type LEGACY, you must always specify a region as
    the location.

POSITIONAL ARGUMENTS
     VMware Engine network resource - vmware_engine_network. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument vmware_engine_network on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VMWARE_ENGINE_NETWORK
          ID of the VMware Engine network or fully qualified identifier for the
          VMware Engine network.

          To set the vmware-engine-network attribute:
          + provide the argument vmware_engine_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument vmware_engine_network on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default) or a region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware networks list

```text
NAME
    gcloud vmware networks list - list Google Cloud VMware Engine networks

SYNOPSIS
    gcloud vmware networks list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List VMware Engine networks.

EXAMPLES
    To list VMware Engine networks of type STANDARD in your project, run:

        $ gcloud vmware networks list --location=global --project=my-project

    Or:

        $ gcloud vmware networks list

    In the second example, the project is taken from gcloud properties
    core/project and the location is taken as global.

    To list VMware Engine networks of type LEGACY in the location us-west2 in
    your project, run:

        $ gcloud vmware networks list --location=us-west2 \
            --project=my-project

    Or:

        $ gcloud vmware networks list --location=us-west2

    In the last example, the project is taken from gcloud properties
    core/project. For VMware Engine networks of type LEGACY, you must always
    specify a region as the location.

FLAGS
     Location resource - location. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set location as 'global' (default) or a region with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set location as 'global' (default) or a region.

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

### gcloud vmware networks update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VMWARE_ENGINE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware networks update - update a Google Cloud VMware Engine network

SYNOPSIS
    gcloud vmware networks update (VMWARE_ENGINE_NETWORK : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a VMware Engine network.

EXAMPLES
    To update a network named VMWARE_ENGINE_NETWORK_ID of type STANDARD by changing its
    description to Example description, run:

        $ gcloud vmware networks update VMWARE_ENGINE_NETWORK_ID --location=global \
            --project=PROJECT_ID --description='Example description'

    Or:

        $ gcloud vmware networks update VMWARE_ENGINE_NETWORK_ID \
            --description='Example description' \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project is taken from
    gcloud properties core/project and the location is taken as global.

    To update a network named VMWARE_ENGINE_NETWORK_ID of type LEGACY by changing its
    description to Example description, run:

        $ gcloud vmware networks update VMWARE_ENGINE_NETWORK_ID --location=us-west2 \
            --project=PROJECT_ID --description='Example description'

    Or:

        $ gcloud vmware networks update VMWARE_ENGINE_NETWORK_ID --location=us-west2 \
            --description='Example description' \
            --project=PROJECT_ID

    In the last example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project. For
    VMware Engine networks of type LEGACY, you must always specify a region as
    the location.

POSITIONAL ARGUMENTS
     VMware Engine network resource - vmware_engine_network. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument vmware_engine_network on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VMWARE_ENGINE_NETWORK
          ID of the VMware Engine network or fully qualified identifier for the
          VMware Engine network.

          To set the vmware-engine-network attribute:
          + provide the argument vmware_engine_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument vmware_engine_network on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default) or a region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Text describing the VMware Engine network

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
| `gcloud vmware networks create` | `VMWARE_ENGINE_NETWORK` | POSITIONAL ARGUMENTS | ID of the VMware Engine network or fully qualified identifier for the VMware Engine network. |
| `gcloud vmware networks create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware networks create` | `--type=TYPE` | REQUIRED FLAGS | Type of the VMware Engine network. |
| `gcloud vmware networks create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware networks create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text describing the VMware Engine network. |
| `gcloud vmware networks delete` | `VMWARE_ENGINE_NETWORK` | POSITIONAL ARGUMENTS | ID of the VMware Engine network or fully qualified identifier for the VMware Engine network. |
| `gcloud vmware networks delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware networks delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware networks describe` | `VMWARE_ENGINE_NETWORK` | POSITIONAL ARGUMENTS | ID of the VMware Engine network or fully qualified identifier for the VMware Engine network. |
| `gcloud vmware networks describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware networks list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud vmware networks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware networks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware networks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware networks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware networks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware networks update` | `VMWARE_ENGINE_NETWORK` | POSITIONAL ARGUMENTS | ID of the VMware Engine network or fully qualified identifier for the VMware Engine network. |
| `gcloud vmware networks update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware networks update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware networks update` | `--description=DESCRIPTION` | FLAGS | Text describing the VMware Engine network |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`VMWARE_ENGINE_NETWORK_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/networks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
