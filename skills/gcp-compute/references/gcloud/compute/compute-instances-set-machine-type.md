---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/set-machine-type
---

# gcloud compute instances set-machine-type

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances set-machine-type

Adapted (not in the official docs): in this help text, the `set-machine-type` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances set-machine-type - set machine type for Compute
        Engine virtual machines

SYNOPSIS
    gcloud compute instances set-machine-type INSTANCE_NAME
        [--machine-type=MACHINE_TYPE] [--zone=ZONE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances set-machine-type lets you change the machine type
    of a virtual machine in the TERMINATED state (that is, a virtual machine
    instance that has been stopped).

    For example, if example-instance is a g1-small virtual machine currently in
    the TERMINATED state, running:

        $ gcloud compute instances set-machine-type example-instance \
            --zone us-central1-b --machine-type n1-standard-4

    will change the machine type to n1-standard-4, so that when you next start
    example-instance, it will be provisioned as an n1-standard-4 instead of a
    g1-small.

    See https://cloud.google.com/compute/docs/machine-types for more
    information on machine types.

EXAMPLES
    To change the machine type of a VM to n1-standard-4, run:

        $ gcloud compute instances set-machine-type example-instance \
            --zone=us-central1-b --machine-type=n1-standard-4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --machine-type=MACHINE_TYPE
        Specifies the machine type used for the instances. To get a list of
        available machine types, run 'gcloud compute machine-types list'.
        Either this flag, --custom-cpu, or --custom-memory must be specified.

     --zone=ZONE
        Zone of the instance to operate on. If not specified, you might be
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

     Custom machine type extensions.

     --custom-cpu=CUSTOM_CPU
        Number of vCPUs required for a custom machine type configuration. Must
        be provided as a whole number (for example, 4) for dedicated cores, or
        as a specific string identifier (micro, small, or medium) when
        configuring shared-core machine families such as E2. Must be specified
        with --custom-memory.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --custom-memory=CUSTOM_MEMORY
        Amount of memory allocated for a custom machine type instance. A size
        unit can be provided (for example, 3072MB or 9GB). If no unit is
        specified, GB is assumed. Must be specified with --custom-cpu.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --custom-extensions
        Enables extended custom machine types for the instance, allowing the
        memory-to-vCPU ratio to exceed standard limitations. Must be specified
        with --custom-cpu and --custom-memory.

     --custom-vm-type=CUSTOM_VM_TYPE
        Base machine series used to construct a custom machine type when
        configuring custom vCPU and memory dimensions. Accepts a string value
        representing the machine family series (for example, n1, n2, e2, or
        n2d). The default is n1. Must be specified with --custom-cpu and
        --custom-memory. For more information, see Custom machine types
        (https://cloud.google.com/compute/docs/general-purpose-machines#custom_machine_types).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances set-machine-type

        $ gcloud beta compute instances set-machine-type
```

### gcloud beta compute instances set-machine-type

```text
NAME
    gcloud beta compute instances set-machine-type - set machine type for
        Compute Engine virtual machines

SYNOPSIS
    gcloud beta compute instances set-machine-type INSTANCE_NAME
        [--machine-type=MACHINE_TYPE] [--zone=ZONE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances set-machine-type

```text
NAME
    gcloud alpha compute instances set-machine-type - set machine type for
        Compute Engine virtual machines

SYNOPSIS
    gcloud alpha compute instances set-machine-type INSTANCE_NAME
        [--machine-type=MACHINE_TYPE] [--zone=ZONE]
        [--custom-cpu=CUSTOM_CPU --custom-memory=CUSTOM_MEMORY
          : --custom-extensions --custom-vm-type=CUSTOM_VM_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances set-machine-type` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances set-machine-type` | `--machine-type=MACHINE_TYPE` | FLAGS | Specifies the machine type used for the instances. |
| `gcloud compute instances set-machine-type` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |
| `gcloud compute instances set-machine-type` | `--custom-cpu=CUSTOM_CPU` | FLAGS | Number of vCPUs required for a custom machine type configuration. |
| `gcloud compute instances set-machine-type` | `--custom-memory=CUSTOM_MEMORY` | FLAGS | Amount of memory allocated for a custom machine type instance. |
| `gcloud compute instances set-machine-type` | `--custom-extensions` | FLAGS | Enables extended custom machine types for the instance, allowing the memory-to-vCPU ratio to exceed standard limitations. |
| `gcloud compute instances set-machine-type` | `--custom-vm-type=CUSTOM_VM_TYPE` | FLAGS | Base machine series used to construct a custom machine type when configuring custom vCPU and memory dimensions. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set-machine-type` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The `$ gcloud` examples inside the flag descriptions and the command descriptions of the help text do not name the project (this page does not add `--project` to them); add `--project` with the ID of the target project (and your resource IDs) when you run one.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/set-machine-type (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
