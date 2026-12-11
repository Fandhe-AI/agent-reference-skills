---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/update
---

# gcloud compute tpus tpu-vm update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute tpus tpu-vm update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`TPU_ID --zone=ZONE --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TPU_ID`), and adds `--zone=ZONE`, which the SYNOPSIS requires, also in its description; the example in the `--detach-disk` description names the project and the existing resources with placeholders (`PROJECT_ID`); the `--attach-disk` example in its description names the project with the `PROJECT_ID` placeholder and is written on one line (the official text breaks the `source=...,mode=...` value across lines, which a shell reads as two arguments); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute tpus tpu-vm update - update a Cloud TPU VM node

SYNOPSIS
    gcloud compute tpus tpu-vm update (TPU : --zone=ZONE)
        [--add-tags=[TAGS,...]] [--async] [--description=DESCRIPTION]
        [--internal-ips] [--update-labels=[KEY=VALUE,...]]
        [--attach-disk=[SOURCE=DATA_DISK,...] | --detach-disk=DATA_DISK]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-tags | --remove-tags=[TAG,...]]
        [--metadata-from-file=[KEY=VALUE,...]
          | --update-metadata=[KEY=VALUE,...] --clear-metadata
          | --remove-metadata=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud TPU VM node.

EXAMPLES
    To modify a TPU VM node with ID TPU_ID in the default user project and
    compute/zone by updating the description to "A new description", run:

        $ gcloud compute tpus tpu-vm update TPU_ID \
            --description="A new description" \
            --project=PROJECT_ID \
            --zone=ZONE

    To modify a TPU VM node with ID TPU_ID in the default user project, network
    and compute/zone (with other defaults supplied by API) by adding labels k0,
    with value value0 and label k1 with value value1 and removing labels with
    key k2, run:

        $ gcloud compute tpus tpu-vm update TPU_ID \
            --update-labels=k0=value0,k1=value1 --remove-labels=k2 \
            --project=PROJECT_ID \
            --zone=ZONE

    Labels can be used to identify the TPU VM node. To list TPU VM nodes with
    the k1:value1 label, run:

        $ gcloud compute tpus tpu-vm list --filter='labels.k1=value1' \
            --project=PROJECT_ID

    To list only the labels when describing a resource, use --format to filter
    the result:

        $ gcloud compute tpus tpu-vm describe my-tpu \
            --format="default(labels)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Tpu resource - Name of the Cloud TPU VM node to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument tpu on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TPU
          ID of the tpu or fully qualified identifier for the tpu.

          To set the tpu attribute:
          + provide the argument tpu on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          Zone of the Cloud TPU.

          If not specified, will use default compute/zone.

          To set the zone attribute:
          + provide the argument tpu on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
     --add-tags=[TAGS,...]
        Tags to add to the TPU Node. Tags are used to identify valid sources or
        targets for network firewalls. See
        https://cloud.google.com/vpc/docs/add-remove-network-tags for more
        details.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Text description of the TPU.

     --internal-ips
        Indicate that the IP addresses for the node should be internal. The
        default is that external IP addresses will be associated with the TPU
        workers.

     --update-labels=[KEY=VALUE,...]
        Resource labels to update that represent user-provided metadata. If a
        label exists, its value is modified. Otherwise, a new label is created.
        See https://cloud.google.com/compute/docs/labeling-resources for
        details.

     At most one of these can be specified:

       --attach-disk=[SOURCE=DATA_DISK,...]
          Attach a data disk to the TPU VM. For example,

              $ gcloud compute tpus tpu-vm update example-tpu \
                  --attach-disk \
                  source=projects/PROJECT_ID/zones/us-central1-c/disks/my-disk,mode=read-only \
                  --zone=us-central1-c

          attaches the disk named
          'projects/PROJECT_ID/zones/us-central1-c/disks/my-disk' to a TPU VM
          named 'example-tpu' in read-only mode in zone us-central1-c.

          The following keys are allowed:

           source
              Specify the full path to an existing disk. Required. The disk
              must be in the same zone.

           mode
              Specify the mode in which to attach this disk. Valid options are
              'read-write', 'read-only'. If not specified, the default is
              'read-write'.

       --detach-disk=DATA_DISK
          Detach a data disk from the TPU VM. For example,

          This flag must be repeated to provide multiple data disks. For
          example:

              $ gcloud compute tpus tpu-vm update example-tpu \
                  --detach-disk=projects/PROJECT_ID/zones/us-central1-c/disks/my-disk --zone=us-central1-c

          detaches the disk named
          'projects/PROJECT_ID/zones/us-central1-c/disks/my-disk' from a TPU VM
          named 'example-tpu' in zone us-central1-c.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud compute tpus tpu-vm update TPU_ID --zone=ZONE --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, 'foo' and
          'baz':

              $ gcloud compute tpus tpu-vm update TPU_ID --zone=ZONE --project=PROJECT_ID --clear-labels \
                  --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --clear-tags
          Remove all tags. If --add-tags is also specified then --clear-tags is
          applied first.

          For example, to remove all tags:

              $ gcloud compute tpus tpu-vm update --clear-tags

          To remove all existing tags and create two new tags, 'foo' and 'bar':

              $ gcloud compute tpus tpu-vm update --clear-tags --add-tags foo,bar

       --remove-tags=[TAG,...]
          List of tags to remove. If a tag does not exist it is silently
          ignored. If --add-tags is also specified then --add-tags is applied
          first.

     At most one of these can be specified:

       --metadata-from-file=[KEY=VALUE,...]
          Same as --metadata except the value for the entry will be read from a
          local file. Example: --metadata-from-file='key1=value1.txt'

       Or at least one of these can be specified:

         --update-metadata=[KEY=VALUE,...]
            List of comma-separated metadata key-value pairs for the Cloud TPU
            VM node. If a key exists, its value is modified. Otherwise, a new
            key-value pair is created.

         At most one of these can be specified:

           --clear-metadata
              Remove all metadata. If --update-metadata is also specified then
              --clear-metadata is applied first.

              For example, to remove all metadata:

                  $ gcloud compute tpus tpu-vm update --clear-metadata

              To remove all existing metadata and create two new metadata
              key-value pairs, 'foo=bar' and 'baz=qux':

                  $ gcloud compute tpus tpu-vm update --clear-metadata \
                      --update-metadata foo=bar,baz=qux

           --remove-metadata=[KEY,...]
              List of comma-separated metadata keys to remove. If a key does
              not exist it is silently ignored. If --update-metadata is also
              specified then --update-metadata is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the tpu/v2 API. The full documentation for this API can
    be found at: https://cloud.google.com/tpu/

NOTES
    This variant is also available:

        $ gcloud alpha compute tpus tpu-vm update
```

### gcloud alpha compute tpus tpu-vm update

```text
NAME
    gcloud alpha compute tpus tpu-vm update - update a Cloud TPU VM node

SYNOPSIS
    gcloud alpha compute tpus tpu-vm update (TPU : --zone=ZONE)
        [--add-tags=[TAGS,...]] [--async] [--description=DESCRIPTION]
        [--internal-ips] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-tags | --remove-tags=[TAG,...]]
        [--metadata-from-file=[KEY=VALUE,...]
          | --update-metadata=[KEY=VALUE,...] --clear-metadata
          | --remove-metadata=[KEY,...]]
        [--worker=[WORKER,...] --attach-disk=[SOURCE=DATA_DISK,...]
          | --detach-disk=DATA_DISK] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute tpus tpu-vm update` | `TPU` | POSITIONAL ARGUMENTS | ID of the tpu or fully qualified identifier for the tpu. |
| `gcloud compute tpus tpu-vm update` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the Cloud TPU. |
| `gcloud compute tpus tpu-vm update` | `--add-tags=[TAGS,...]` | FLAGS | Tags to add to the TPU Node. |
| `gcloud compute tpus tpu-vm update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute tpus tpu-vm update` | `--description=DESCRIPTION` | FLAGS | Text description of the TPU. |
| `gcloud compute tpus tpu-vm update` | `--internal-ips` | FLAGS | Indicate that the IP addresses for the node should be internal. |
| `gcloud compute tpus tpu-vm update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | Resource labels to update that represent user-provided metadata. |
| `gcloud compute tpus tpu-vm update` | `--attach-disk=[SOURCE=DATA_DISK,...]` | FLAGS | Attach a data disk to the TPU VM. |
| `gcloud compute tpus tpu-vm update` | `--detach-disk=DATA_DISK` | FLAGS | Detach a data disk from the TPU VM. |
| `gcloud compute tpus tpu-vm update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud compute tpus tpu-vm update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud compute tpus tpu-vm update` | `--clear-tags` | FLAGS | Remove all tags. |
| `gcloud compute tpus tpu-vm update` | `--remove-tags=[TAG,...]` | FLAGS | List of tags to remove. |
| `gcloud compute tpus tpu-vm update` | `--metadata-from-file=[KEY=VALUE,...]` | FLAGS | Same as --metadata except the value for the entry will be read from a local file. |
| `gcloud compute tpus tpu-vm update` | `--update-metadata=[KEY=VALUE,...]` | FLAGS | List of comma-separated metadata key-value pairs for the Cloud TPU VM node. |
| `gcloud compute tpus tpu-vm update` | `--clear-metadata` | FLAGS | Remove all metadata. |
| `gcloud compute tpus tpu-vm update` | `--remove-metadata=[KEY,...]` | FLAGS | List of comma-separated metadata keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TPU_ID`), also in their descriptions. Examples that omit the `--zone` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud compute tpus tpu-vm update` (added: `TPU_ID --zone=ZONE --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the value examples in the `--attach-disk` and `--detach-disk` flag descriptions name a fixed project (such as `my-project` or `fake-project`) and fixed numeric IDs in full resource names; this page writes the placeholders `PROJECT_ID` there (Adapted). Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
