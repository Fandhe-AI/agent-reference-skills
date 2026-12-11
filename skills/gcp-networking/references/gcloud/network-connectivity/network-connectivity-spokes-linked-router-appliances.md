---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/spokes/linked-router-appliances
---

# gcloud network-connectivity spokes linked-router-appliances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity spokes linked-router-appliances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HUB_ID`, `SPOKE_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity spokes linked-router-appliances create - create
        a new Router appliance spoke

SYNOPSIS
    gcloud network-connectivity spokes linked-router-appliances create
        (SPOKE : --region=REGION) --hub=HUB
        --router-appliance=[instance=INSTANCE],[ip=IP] [--async]
        [--description=DESCRIPTION]
        [--exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]]
        [--exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]] [--group=GROUP]
        [--include-export-ranges=[INCLUDE_EXPORT_RANGES,...]]
        [--include-import-ranges=[INCLUDE_IMPORT_RANGES,...]]
        [--labels=[KEY=VALUE,...]] [--site-to-site-data-transfer]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Router appliance spoke
    (https://cloud.google.com/network-connectivity/docs/network-connectivity-center/how-to/working-with-hubs-spokes#create-ra-spoke).

EXAMPLES
    To create a spoke in region us-central1 that uses data transfer and has two
    router appliance instances, run:

        $ gcloud network-connectivity spokes linked-router-appliances \
            create SPOKE_ID \
            --hub="https://www.googleapis.com/networkconnectivity/v1/projects/PROJECT_ID/locations/global/hubs/HUB_ID" --region=us-central1 \
            --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/PROJECT_ID/zones/us-central1-a/instances/vm1,ip=10.10.0.1 \
            --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/PROJECT_ID/zones/us-central1-a/instances/vm2,ip=10.10.0.2 --site-to-site-data-transfer \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Spoke resource - Name of the spoke to be created. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument spoke on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SPOKE
          ID of the spoke or fully qualified identifier for the spoke.

          To set the spoke attribute:
          + provide the argument spoke on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location Id.

          To set the region attribute:
          + provide the argument spoke on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

REQUIRED FLAGS
     --hub=HUB
        Hub that the spoke will attach to. The hub must already exist.

     --router-appliance=[instance=INSTANCE],[ip=IP]
        Router appliance instance(s) that the spoke provides connectivity to.
        The resources must already exist.

        For example, use --router-appliance=instance=ins_uri_1,ip=10.10.0.1 to
        add a single router appliance instance, or
        --router-appliance=instance=ins_uri_1,ip=10.10.0.1
        --router-appliance=instance=ins_uri_2,ip=10.10.0.2 ... to add multiple
        instances.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the spoke to create.

     --exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]
        Dynamic routes overlapped/encompassed by exclude export ranges are
        excluded during export to hub.

     --exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]
        Hub routes overlapped/encompassed by exclude import ranges are excluded
        during import from hub.

     --group=GROUP
        The group that the spoke will be added to. The group must already
        exist. If unset, the spoke will be added to the ``default`` group.

     --include-export-ranges=[INCLUDE_EXPORT_RANGES,...]
        Dynamic routes fully encompassed by include export ranges are included
        during export to hub. If it's empty, the spoke exports all dynamic
        routes to the hub.

     --include-import-ranges=[INCLUDE_IMPORT_RANGES,...]
        Hub routes fully encompassed by include import ranges are included
        during import from hub. If it's empty, the spoke does not import any
        subnets from the hub. If it's empty and site-to-site-data-transfer is
        true, the spoke imports all IPv4 site-to-site dynamic routes from the
        hub.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --site-to-site-data-transfer
        Whether to enable site-to-site data transfer for this spoke. Data
        transfer is available only in supported locations
        (https://cloud.google.com/network-connectivity/docs/network-connectivity-center/concepts/locations).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity spokes linked-router-appliances \
            create
```

### gcloud network-connectivity spokes linked-router-appliances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SPOKE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity spokes linked-router-appliances update - update
        a Router appliance spoke

SYNOPSIS
    gcloud network-connectivity spokes linked-router-appliances update
        (SPOKE : --region=REGION) [--async] [--description=DESCRIPTION]
        [--exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]]
        [--exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]]
        [--include-export-ranges=[INCLUDE_EXPORT_RANGES,...]]
        [--include-import-ranges=[INCLUDE_IMPORT_RANGES,...]]
        [--router-appliance=[instance=INSTANCE],[ip=IP]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the details of a Router appliance spoke.

EXAMPLES
    To update the description of a Router appliance spoke named SPOKE_ID, run:

        $ gcloud network-connectivity spokes linked-router-appliances \
            update SPOKE_ID --region=us-central1 \
            --description="new spoke description" \
            --project=PROJECT_ID

    To replace the router appliance instances linked to a spoke with two new
    instances, run:

        $ gcloud network-connectivity spokes linked-router-appliances \
            update SPOKE_ID --region=us-central1 \
            --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/PROJECT_ID/zones/us-central1-a/instances/vm1,ip=10.10.0.1 \
            --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/PROJECT_ID/zones/us-central1-a/instances/vm2,ip=10.10.0.2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Spoke resource - Name of the spoke to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument spoke on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SPOKE
          ID of the spoke or fully qualified identifier for the spoke.

          To set the spoke attribute:
          + provide the argument spoke on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location Id.

          To set the region attribute:
          + provide the argument spoke on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        New description of the spoke.

     --exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]
        Dynamic routes overlapped/encompassed by exclude export ranges are
        excluded during export to hub.

     --exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]
        Hub routes overlapped/encompassed by exclude import ranges are excluded
        during import from hub.

     --include-export-ranges=[INCLUDE_EXPORT_RANGES,...]
        Dynamic routes fully encompassed by include export ranges are included
        during export to hub. If it's empty, the spoke exports all dynamic
        routes to the hub.

     --include-import-ranges=[INCLUDE_IMPORT_RANGES,...]
        Hub routes fully encompassed by include import ranges are included
        during import from hub. If it's empty, the spoke does not import any
        subnets from the hub. If it's empty and site-to-site-data-transfer is
        true, the spoke imports all IPv4 site-to-site dynamic routes from the
        hub.

     --router-appliance=[instance=INSTANCE],[ip=IP]
        Router appliance instance(s) with which to replace the set of instances
        already linked to this spoke. Pass this flag multiple times to replace
        with multiple instances. For example, use
        --router-appliance=instance=new_ins_uri,ip=10.10.0.1 for a single
        router appliance instance, or
        --router-appliance=instance=new_ins_uri_1,ip=10.10.0.1
        --router-appliance=instance=new_ins_uri_2,ip=10.10.0.2 ... for multiple
        instances.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud network-connectivity spokes linked-router-appliances \
                update --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-connectivity spokes linked-router-appliances \
                update --clear-labels --update-labels foo=bar,baz=qux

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

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity spokes linked-router-appliances \
            update
```

### gcloud beta network-connectivity spokes linked-router-appliances create

```text
NAME
    gcloud beta network-connectivity spokes linked-router-appliances create -
        create a new Router appliance spoke

SYNOPSIS
    gcloud beta network-connectivity spokes linked-router-appliances create
        (SPOKE : --region=REGION) --hub=HUB
        --router-appliance=[instance=INSTANCE],[ip=IP] [--async]
        [--description=DESCRIPTION]
        [--exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]]
        [--exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]] [--group=GROUP]
        [--include-export-ranges=[INCLUDE_EXPORT_RANGES,...]]
        [--include-import-ranges=[INCLUDE_IMPORT_RANGES,...]]
        [--labels=[KEY=VALUE,...]] [--site-to-site-data-transfer]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity spokes linked-router-appliances update

```text
NAME
    gcloud beta network-connectivity spokes linked-router-appliances update -
        update a Router appliance spoke

SYNOPSIS
    gcloud beta network-connectivity spokes linked-router-appliances update
        (SPOKE : --region=REGION) [--async] [--description=DESCRIPTION]
        [--exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]]
        [--exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]]
        [--include-export-ranges=[INCLUDE_EXPORT_RANGES,...]]
        [--include-import-ranges=[INCLUDE_IMPORT_RANGES,...]]
        [--router-appliance=[instance=INSTANCE],[ip=IP]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity spokes linked-router-appliances create` | `SPOKE` | POSITIONAL ARGUMENTS | ID of the spoke or fully qualified identifier for the spoke. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--region=REGION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--hub=HUB` | REQUIRED FLAGS | Hub that the spoke will attach to. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--router-appliance=[instance=INSTANCE],[ip=IP]` | REQUIRED FLAGS | Router appliance instance(s) that the spoke provides connectivity to. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the spoke to create. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]` | OPTIONAL FLAGS | Dynamic routes overlapped/encompassed by exclude export ranges are excluded during export to hub. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]` | OPTIONAL FLAGS | Hub routes overlapped/encompassed by exclude import ranges are excluded during import from hub. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--group=GROUP` | OPTIONAL FLAGS | The group that the spoke will be added to. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--include-export-ranges=[INCLUDE_EXPORT_RANGES,...]` | OPTIONAL FLAGS | Dynamic routes fully encompassed by include export ranges are included during export to hub. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--include-import-ranges=[INCLUDE_IMPORT_RANGES,...]` | OPTIONAL FLAGS | Hub routes fully encompassed by include import ranges are included during import from hub. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-connectivity spokes linked-router-appliances create` | `--site-to-site-data-transfer` | OPTIONAL FLAGS | Whether to enable site-to-site data transfer for this spoke. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `SPOKE` | POSITIONAL ARGUMENTS | ID of the spoke or fully qualified identifier for the spoke. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--region=REGION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--description=DESCRIPTION` | FLAGS | New description of the spoke. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--exclude-export-ranges=[EXCLUDE_EXPORT_RANGES,...]` | FLAGS | Dynamic routes overlapped/encompassed by exclude export ranges are excluded during export to hub. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--exclude-import-ranges=[EXCLUDE_IMPORT_RANGES,...]` | FLAGS | Hub routes overlapped/encompassed by exclude import ranges are excluded during import from hub. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--include-export-ranges=[INCLUDE_EXPORT_RANGES,...]` | FLAGS | Dynamic routes fully encompassed by include export ranges are included during export to hub. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--include-import-ranges=[INCLUDE_IMPORT_RANGES,...]` | FLAGS | Hub routes fully encompassed by include import ranges are included during import from hub. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--router-appliance=[instance=INSTANCE],[ip=IP]` | FLAGS | Router appliance instance(s) with which to replace the set of instances already linked to this spoke. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-connectivity spokes linked-router-appliances update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`HUB_ID`, `PROJECT_ID`, `SPOKE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/spokes/linked-router-appliances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
