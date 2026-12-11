---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-resource-policies
---

# gcloud compute instances add-resource-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances add-resource-policies

Adapted (not in the official docs): in this help text, the `add-resource-policies` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances add-resource-policies - add resource policies to
        Compute Engine VM instances

SYNOPSIS
    gcloud compute instances add-resource-policies INSTANCE_NAME
        --resource-policies=[RESOURCE_POLICY,...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances add-resource-policies adds resource policies to
    Compute Engine virtual instances. These policies can define schedules for
    starting and stopping instances, specify how instances are placed across
    physical hardware, or define maintenance window constraints.

EXAMPLES
    To add resource policy pol1 to instance inst1, run this:

        $ gcloud compute instances add-resource-policies inst1 \
            --resource-policies=pol1 \
            --project=PROJECT_ID

    For information on how to create resource policies, see:

        $ gcloud compute resource-policies create --help \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to add resource policies to. For details on valid
        instance names, refer to the criteria documented under the field 'name'
        at: https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     --resource-policies=[RESOURCE_POLICY,...]
        A list of resource policy names to be added to the instance. The
        policies must exist in the same region as the instance.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the instance to add resource policies to. If not specified, you
        might be prompted to select a zone (interactive mode only). gcloud
        attempts to identify the appropriate zone by searching for resources in
        your currently active project. If the zone cannot be determined, gcloud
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

        $ gcloud alpha compute instances add-resource-policies

        $ gcloud beta compute instances add-resource-policies
```

### gcloud beta compute instances add-resource-policies

```text
NAME
    gcloud beta compute instances add-resource-policies - add resource policies
        to Compute Engine VM instances

SYNOPSIS
    gcloud beta compute instances add-resource-policies INSTANCE_NAME
        --resource-policies=[RESOURCE_POLICY,...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances add-resource-policies

```text
NAME
    gcloud alpha compute instances add-resource-policies - add resource
        policies to Compute Engine VM instances

SYNOPSIS
    gcloud alpha compute instances add-resource-policies INSTANCE_NAME
        --resource-policies=[RESOURCE_POLICY,...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances add-resource-policies` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to add resource policies to. |
| `gcloud compute instances add-resource-policies` | `--resource-policies=[RESOURCE_POLICY,...]` | REQUIRED FLAGS | A list of resource policy names to be added to the instance. |
| `gcloud compute instances add-resource-policies` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to add resource policies to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-resource-policies` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-resource-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
