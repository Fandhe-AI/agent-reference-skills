---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/hcx
---

# gcloud vmware private-clouds hcx

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware private-clouds hcx activationkeys create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HCX_ACTIVATION_KEY_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds hcx activationkeys create - create a Google
        Cloud VMware HCX activation key

SYNOPSIS
    gcloud vmware private-clouds hcx activationkeys create
        (HCX_ACTIVATION_KEY
          : --location=LOCATION --private-cloud=PRIVATE_CLOUD) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a HCX activation key in a VMware Engine private cloud. Successful
    creation of a HCX activation key results in a HCX activation key in
    AVAILABLE state. Check the progress of a HCX activation key using gcloud
    vmware private-clouds hcx activationkeys list.

EXAMPLES
    To create a HCX activation key called key1 in private cloud
    PRIVATE_CLOUD_ID in zone us-west2-a, run:

        $ gcloud vmware private-clouds hcx activationkeys create key1 \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID

        Or:

        $ gcloud vmware private-clouds hcx activationkeys create \
            HCX_ACTIVATION_KEY_ID --private-cloud=PRIVATE_CLOUD_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     HCX activation key resource - hcxactivationkey. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument hcx_activation_key on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HCX_ACTIVATION_KEY
          ID of the HCX activation key or fully qualified identifier for the
          HCX activation key.

          To set the hcx-activation-key attribute:
          + provide the argument hcx_activation_key on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument hcx_activation_key on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument hcx_activation_key on the command line with
            a fully specified name;
          + provide the argument --private-cloud on the command line.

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

### gcloud vmware private-clouds hcx activationkeys describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds hcx activationkeys describe - describe a
        Google Cloud VMware HCX activation key

SYNOPSIS
    gcloud vmware private-clouds hcx activationkeys describe
        (HCX_ACTIVATION_KEY
          : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display data associated with an HCX activation key, such as the key itself,
    its resource name, and when it was created.

EXAMPLES
    To describe a HCX activation key called key1 in private cloud
    my-private-cloud in zone us-west2-a, run:

        $ gcloud vmware private-clouds hcx activationkeys describe key1 \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID

        Or:

        $ gcloud vmware private-clouds hcx activationkeys describe key1 \
            --private-cloud=PRIVATE_CLOUD_ID \
            --project=PROJECT_ID \
            --location=LOCATION

        In the second example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     HCX activation key resource - hcxactivationkey. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument hcx_activation_key on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HCX_ACTIVATION_KEY
          ID of the HCX activation key or fully qualified identifier for the
          HCX activation key.

          To set the hcx-activation-key attribute:
          + provide the argument hcx_activation_key on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument hcx_activation_key on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument hcx_activation_key on the command line with
            a fully specified name;
          + provide the argument --private-cloud on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds hcx activationkeys list

Adapted (not in the official docs): in this help text, the description of the `list` example names the --project / --location flags that the example passes (Notes); the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds hcx activationkeys list - list HCX activation
        keys in a Google Cloud VMware Engine private cloud

SYNOPSIS
    gcloud vmware private-clouds hcx activationkeys list
        (--private-cloud=PRIVATE_CLOUD : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List HCX activation keys in a VMware Engine private cloud.

EXAMPLES
    To list HCX activation keys in the my-private-cloud private cloud run:

        $ gcloud vmware private-clouds hcx activationkeys list \
            --location=us-west2-a --project=my-project \
            --private-cloud=my-private-cloud

        Or:

        $ gcloud vmware private-clouds hcx activationkeys list \
            --private-cloud=my-private-cloud \
            --location=LOCATION

    In the second example, the location is passed with --location. When a flag
    is omitted, the project and location are taken from gcloud properties
    core/project and compute/zone.

REQUIRED FLAGS
     Private cloud resource - private_cloud. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --private-cloud on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --private-cloud=PRIVATE_CLOUD
          ID of the private cloud or fully qualified identifier for the private
          cloud.

          To set the private-cloud attribute:
          + provide the argument --private-cloud on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument --private-cloud on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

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

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vmware private-clouds hcx activationkeys create` | `HCX_ACTIVATION_KEY` | POSITIONAL ARGUMENTS | ID of the HCX activation key or fully qualified identifier for the HCX activation key. |
| `gcloud vmware private-clouds hcx activationkeys create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds hcx activationkeys create` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds hcx activationkeys create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds hcx activationkeys describe` | `HCX_ACTIVATION_KEY` | POSITIONAL ARGUMENTS | ID of the HCX activation key or fully qualified identifier for the HCX activation key. |
| `gcloud vmware private-clouds hcx activationkeys describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds hcx activationkeys describe` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds hcx activationkeys list` | `--private-cloud=PRIVATE_CLOUD` | REQUIRED FLAGS | ID of the private cloud or fully qualified identifier for the private cloud. |
| `gcloud vmware private-clouds hcx activationkeys list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds hcx activationkeys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware private-clouds hcx activationkeys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware private-clouds hcx activationkeys list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware private-clouds hcx activationkeys list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware private-clouds hcx activationkeys list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`HCX_ACTIVATION_KEY_ID`, `PRIVATE_CLOUD_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/hcx (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
