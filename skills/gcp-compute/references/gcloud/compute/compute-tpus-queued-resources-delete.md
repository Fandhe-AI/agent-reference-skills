---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/queued-resources/delete
---

# gcloud compute tpus queued-resources delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute tpus queued-resources delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`QUEUED_RESOURCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute tpus queued-resources delete - delete a Queued Resource

SYNOPSIS
    gcloud compute tpus queued-resources delete (QUEUED_RESOURCE : --zone=ZONE)
        [--async] [--force] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an existing Queued Resource.

    To get a list of Queued Resources for deletion, run:

        $ gcloud compute tpus queued-resources list

EXAMPLES
    To delete a Queued Resource with ID QUEUED_RESOURCE_ID in zone
    us-central1-b and project PROJECT_ID, run:

        $ gcloud compute tpus queued-resources delete QUEUED_RESOURCE_ID \
            --zone=us-central1-b --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Queued resource resource - The Queued Resource you want to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument queued_resource on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       QUEUED_RESOURCE
          ID of the queued_resource or fully qualified identifier for the
          queued_resource.

          To set the queued_resource attribute:
          + provide the argument queued_resource on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The compute/zone of the Cloud TPU.

          If not specified, will use default compute/zone.

          To set the zone attribute:
          + provide the argument queued_resource on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --force
        If set to true, any nodes in this queued resource will also be deleted.
        Otherwise, the request will only work if the queued resource has no
        nodes.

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

        $ gcloud alpha compute tpus queued-resources delete
```

### gcloud alpha compute tpus queued-resources delete

```text
NAME
    gcloud alpha compute tpus queued-resources delete - delete a Queued
        Resource

SYNOPSIS
    gcloud alpha compute tpus queued-resources delete
        (QUEUED_RESOURCE : --zone=ZONE) [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`QUEUED_RESOURCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/queued-resources/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
