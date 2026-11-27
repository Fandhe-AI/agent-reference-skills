---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-tags
---

# gcloud compute instances add-tags

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances add-tags

Adapted (not in the official docs): in this help text, the `add-tags` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances add-tags - add tags to Compute Engine virtual
        machine instances

SYNOPSIS
    gcloud compute instances add-tags INSTANCE_NAME --tags=TAG,[TAG,...]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances add-tags is used to add tags to Compute Engine
    virtual machine instances.

    Tags can be used to identify the instances when adding network firewall
    rules. Tags can also be used to get firewall rules that already exist to be
    applied to the instance. See gcloud compute firewall-rules create(1) for
    more details.

    To list instances with their respective status and tags, run:

        $ gcloud compute instances list \
            --format="table(name,status,tags.list())"

    To list instances tagged with a specific tag, tag1, run:

        $ gcloud compute instances list --filter='tags:tag1'

EXAMPLES
    To add tags tag-1 and tag-2 to an instance named test-instance, run:

        $ gcloud compute instances add-tags test-instance --tags=tag-1,tag-2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to set tags on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     --tags=TAG,[TAG,...]
        Specifies strings to be attached to the instance for later identifying
        the instance when adding network firewall rules. Multiple tags can be
        attached by repeating this flag.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the instance to set tags on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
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

        $ gcloud alpha compute instances add-tags

        $ gcloud beta compute instances add-tags
```

### gcloud beta compute instances add-tags

```text
NAME
    gcloud beta compute instances add-tags - add tags to Compute Engine virtual
        machine instances

SYNOPSIS
    gcloud beta compute instances add-tags INSTANCE_NAME --tags=TAG,[TAG,...]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances add-tags

```text
NAME
    gcloud alpha compute instances add-tags - add tags to Compute Engine
        virtual machine instances

SYNOPSIS
    gcloud alpha compute instances add-tags INSTANCE_NAME --tags=TAG,[TAG,...]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-tags` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-tags (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
