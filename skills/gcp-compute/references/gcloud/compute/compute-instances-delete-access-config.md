---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/delete-access-config
---

# gcloud compute instances delete-access-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances delete-access-config

Adapted (not in the official docs): in this help text, the `delete-access-config` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances delete-access-config - delete an access
        configuration from a virtual machine network interface

SYNOPSIS
    gcloud compute instances delete-access-config INSTANCE_NAME
        [--access-config-name=ACCESS_CONFIG_NAME; default="external-nat"]
        [--network-interface=NETWORK_INTERFACE; default="nic0"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances delete-access-config is used to delete access
    configurations from network interfaces of Compute Engine virtual machines.
    Access configurations let you assign a public, external IP to a virtual
    machine. The delete-access-config operation removes external IP from the
    instance interface. If there is traffic routed to the external IP, after
    deleting the access config operation, traffic to the external IP will not
    reach the VM anymore.

EXAMPLES
    To remove the externally accessible IP from a virtual machine named
    example-instance in zone us-central1-a, run:

        $ gcloud compute instances delete-access-config example-instance \
            --zone=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --access-config-name=ACCESS_CONFIG_NAME; default="external-nat"
        Specifies the name of the access configuration to delete. external-nat
        is used as the default if this flag is not provided.

     --network-interface=NETWORK_INTERFACE; default="nic0"
        Specifies the name of the network interface from which to delete the
        access configuration. If this is not provided, then nic0 is used as the
        default.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances delete-access-config

        $ gcloud beta compute instances delete-access-config
```

### gcloud beta compute instances delete-access-config

```text
NAME
    gcloud beta compute instances delete-access-config - delete an access
        configuration from a virtual machine network interface

SYNOPSIS
    gcloud beta compute instances delete-access-config INSTANCE_NAME
        [--access-config-name=ACCESS_CONFIG_NAME; default="external-nat"]
        [--network-interface=NETWORK_INTERFACE; default="nic0"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances delete-access-config

```text
NAME
    gcloud alpha compute instances delete-access-config - delete an access
        configuration from a virtual machine network interface

SYNOPSIS
    gcloud alpha compute instances delete-access-config INSTANCE_NAME
        [--access-config-name=ACCESS_CONFIG_NAME; default="external-nat"]
        [--network-interface=NETWORK_INTERFACE; default="nic0"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances delete-access-config` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances delete-access-config` | `--access-config-name=ACCESS_CONFIG_NAME` | FLAGS | Specifies the name of the access configuration to delete. external-nat is used as the default if this flag is not provided. Default: "external-nat". |
| `gcloud compute instances delete-access-config` | `--network-interface=NETWORK_INTERFACE` | FLAGS | Specifies the name of the network interface from which to delete the access configuration. Default: "nic0". |
| `gcloud compute instances delete-access-config` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete-access-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/delete-access-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
