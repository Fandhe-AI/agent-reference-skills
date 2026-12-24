---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-access-config
---

# gcloud compute instances add-access-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances add-access-config

Adapted (not in the official docs): in this help text, the `add-access-config` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances add-access-config - create a Compute Engine
        virtual machine access configuration

SYNOPSIS
    gcloud compute instances add-access-config INSTANCE_NAME
        [--access-config-name=ACCESS_CONFIG_NAME; default="external-nat"]
        [--address=ADDRESS]
        [--network-interface=NETWORK_INTERFACE; default="nic0"]
        [--network-tier=NETWORK_TIER] [--zone=ZONE]
        [--public-ptr | --no-public-ptr]
        [--public-ptr-domain=PUBLIC_PTR_DOMAIN | --no-public-ptr-domain]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances add-access-config is used to create access
    configurations for network interfaces of Compute Engine virtual machines.
    This allows you to assign a public, external IP to a virtual machine.

EXAMPLES
    To assign an public, externally accessible IP to a virtual machine named
    example-instance in zone us-central1-a, run:

        $ gcloud compute instances add-access-config example-instance \
            --zone=us-central1-a \
            --project=PROJECT_ID

    To assign the specific, reserved public IP address 123.456.789.123 to the
    virtual machine, run:

        $ gcloud compute instances add-access-config example-instance \
            --zone=us-central1-a --address=123.456.789.123 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --access-config-name=ACCESS_CONFIG_NAME; default="external-nat"
        Specifies the name of the new access configuration. external-nat is
        used as the default if this flag is not provided. Since ONE_TO_ONE_NAT
        is currently the only access-config type, it is not recommended that
        you change this value.

     --address=ADDRESS
        Specifies the external IP address of the new access configuration. If
        this is not specified, then the service will choose an available
        ephemeral IP address. If an explicit IP address is given, then that IP
        address must be reserved by the project and not be in use by another
        resource.

     --network-interface=NETWORK_INTERFACE; default="nic0"
        Specifies the name of the network interface which contains the access
        configuration. If this is not provided, then "nic0" is used as the
        default.

     --network-tier=NETWORK_TIER
        Specifies the network tier of the access configuration. NETWORK_TIER
        must be one of: PREMIUM, STANDARD. The default value is PREMIUM.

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

     At most one of these can be specified:

       --public-ptr
          Creates a DNS PTR record for the external IP in the access
          configuration. This option can only be specified for the default
          network-interface, "nic0".

       --no-public-ptr
          If provided, no DNS PTR record is created for the external IP in the
          access configuration. Mutually exclusive with public-ptr-domain.

     At most one of these can be specified:

       --public-ptr-domain=PUBLIC_PTR_DOMAIN
          Fully qualified domain name (FQDN) assigned as the custom DNS PTR
          record for reverse DNS resolution of the external IP address in the
          access configuration. The domain string must be a valid DNS name (for
          example, mail.example.com.). Must be specified with --public-ptr.
          This option can only be specified for the default network interface
          (nic0) and is mutually exclusive with --no-public-ptr.

       --no-public-ptr-domain
          If both this flag and --public-ptr are specified, creates a DNS PTR
          record for the external IP in the access configuration with the PTR
          domain name being the DNS name of the instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances add-access-config

        $ gcloud beta compute instances add-access-config
```

### gcloud beta compute instances add-access-config

```text
NAME
    gcloud beta compute instances add-access-config - create a Compute Engine
        virtual machine access configuration

SYNOPSIS
    gcloud beta compute instances add-access-config INSTANCE_NAME
        [--access-config-name=ACCESS_CONFIG_NAME; default="external-nat"]
        [--address=ADDRESS]
        [--network-interface=NETWORK_INTERFACE; default="nic0"]
        [--network-tier=NETWORK_TIER] [--zone=ZONE]
        [--public-ptr | --no-public-ptr]
        [--public-ptr-domain=PUBLIC_PTR_DOMAIN | --no-public-ptr-domain]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances add-access-config

```text
NAME
    gcloud alpha compute instances add-access-config - create a Compute Engine
        virtual machine access configuration

SYNOPSIS
    gcloud alpha compute instances add-access-config INSTANCE_NAME
        [--access-config-name=ACCESS_CONFIG_NAME; default="external-nat"]
        [--address=ADDRESS]
        [--network-interface=NETWORK_INTERFACE; default="nic0"]
        [--network-tier=NETWORK_TIER] [--zone=ZONE]
        [--public-dns | --no-public-dns] [--public-ptr | --no-public-ptr]
        [--public-ptr-domain=PUBLIC_PTR_DOMAIN | --no-public-ptr-domain]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances add-access-config` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances add-access-config` | `--access-config-name=ACCESS_CONFIG_NAME` | FLAGS | Specifies the name of the new access configuration. external-nat is used as the default if this flag is not provided. Default: "external-nat". |
| `gcloud compute instances add-access-config` | `--address=ADDRESS` | FLAGS | Specifies the external IP address of the new access configuration. |
| `gcloud compute instances add-access-config` | `--network-interface=NETWORK_INTERFACE` | FLAGS | Specifies the name of the network interface which contains the access configuration. Default: "nic0". |
| `gcloud compute instances add-access-config` | `--network-tier=NETWORK_TIER` | FLAGS | Specifies the network tier of the access configuration. |
| `gcloud compute instances add-access-config` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |
| `gcloud compute instances add-access-config` | `--public-ptr` | FLAGS | Creates a DNS PTR record for the external IP in the access configuration. |
| `gcloud compute instances add-access-config` | `--no-public-ptr` | FLAGS | If provided, no DNS PTR record is created for the external IP in the access configuration. |
| `gcloud compute instances add-access-config` | `--public-ptr-domain=PUBLIC_PTR_DOMAIN` | FLAGS | Fully qualified domain name (FQDN) assigned as the custom DNS PTR record for reverse DNS resolution of the external IP address in the access configuration. |
| `gcloud compute instances add-access-config` | `--no-public-ptr-domain` | FLAGS | If both this flag and --public-ptr are specified, creates a DNS PTR record for the external IP in the access configuration with the PTR domain name being the DNS name of the instance. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-access-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, only the description of `--public-ptr-domain` differs: it now says that the value must be a valid DNS name and that the flag must be specified with `--public-ptr`; both versions say that it is mutually exclusive with `--no-public-ptr` and only for the default network interface (`nic0`).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-access-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
