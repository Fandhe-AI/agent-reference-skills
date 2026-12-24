---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/start-iap-tunnel
---

# gcloud compute start-iap-tunnel

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute start-iap-tunnel

Adapted (not in the official docs): in this help text, the `start-iap-tunnel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute start-iap-tunnel - starts an IAP TCP forwarding tunnel

SYNOPSIS
    gcloud compute start-iap-tunnel INSTANCE_NAME INSTANCE_PORT
        [--iap-tunnel-disable-connection-check]
        [--local-host-port=LOCAL_HOST_PORT; default="localhost:0"]
        [--zone=ZONE]
        [--network=NETWORK --region=REGION : --dest-group=DEST_GROUP]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Starts a tunnel to Cloud Identity-Aware Proxy for TCP forwarding through
    which another process can create a connection (eg. SSH, RDP) to a Google
    Compute Engine instance.

    To learn more, see the IAP for TCP forwarding documentation
    (https://cloud.google.com/iap/docs/tcp-forwarding-overview).

    If the --region and --network flags are provided, then an IP address or
    FQDN must be supplied instead of an instance name. This is most useful for
    connecting to on-prem resources.

EXAMPLES
    To open a tunnel to the instances's RDP port on an arbitrary local port,
    run:

        $ gcloud compute start-iap-tunnel INSTANCE_NAME_ID 3389 \
            --project=PROJECT_ID

    To open a tunnel to the instance's RDP port on a specific local port, run:

        $ gcloud compute start-iap-tunnel INSTANCE_NAME_ID 3389 \
            --local-host-port=localhost:3333 \
            --project=PROJECT_ID

    To use the IP address or FQDN of your remote VM (eg, for on-prem), you must
    also specify the --region and --network flags:

        $ gcloud compute start-iap-tunnel 10.1.2.3 3389 \
            --region=us-central1 --network=default \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

     INSTANCE_PORT
        The name or number of the instance's port to connect to.

FLAGS
     --iap-tunnel-disable-connection-check
        If set, it disables the immediate verification of the IAP TCP
        forwarding tunnel connection. By default, the command performs an
        initial test connection to verify the tunnel to the destination
        instance and port before accepting local connections; setting this flag
        skips that initial check.

     --local-host-port=LOCAL_HOST_PORT; default="localhost:0"
        LOCAL_HOST:LOCAL_PORT on which gcloud should bind and listen for
        connections that should be tunneled.

        LOCAL_PORT may be omitted, in which case it is treated as 0 and an
        arbitrary unused local port is chosen. The colon also may be omitted in
        that case.

        If LOCAL_PORT is 0, an arbitrary unused local port is chosen.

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

     --network=NETWORK
        Configures the VPC network to use when connecting via IP address or
        FQDN.

     --region=REGION
        Configures the region to use when connecting via IP address or FQDN.

     --dest-group=DEST_GROUP
        Configures the destination group to use when connecting via IP address
        or FQDN.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute start-iap-tunnel

        $ gcloud beta compute start-iap-tunnel
```

### gcloud beta compute start-iap-tunnel

```text
NAME
    gcloud beta compute start-iap-tunnel - starts an IAP TCP forwarding tunnel

SYNOPSIS
    gcloud beta compute start-iap-tunnel INSTANCE_NAME INSTANCE_PORT
        [--iap-tunnel-disable-connection-check]
        [--local-host-port=LOCAL_HOST_PORT; default="localhost:0"]
        [--zone=ZONE]
        [--network=NETWORK --region=REGION : --dest-group=DEST_GROUP]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute start-iap-tunnel

```text
NAME
    gcloud alpha compute start-iap-tunnel - starts an IAP TCP forwarding tunnel

SYNOPSIS
    gcloud alpha compute start-iap-tunnel INSTANCE_NAME INSTANCE_PORT
        [--iap-tunnel-disable-connection-check]
        [--local-host-port=LOCAL_HOST_PORT; default="localhost:0"]
        [--zone=ZONE]
        [--region=REGION : [--network=NETWORK : --dest-group=DEST_GROUP]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute start-iap-tunnel` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute start-iap-tunnel` | `INSTANCE_PORT` | POSITIONAL ARGUMENTS | The name or number of the instance's port to connect to. |
| `gcloud compute start-iap-tunnel` | `--iap-tunnel-disable-connection-check` | FLAGS | If set, it disables the immediate verification of the IAP TCP forwarding tunnel connection. |
| `gcloud compute start-iap-tunnel` | `--local-host-port=LOCAL_HOST_PORT` | FLAGS | LOCAL\_HOST:LOCAL\_PORT on which gcloud should bind and listen for connections that should be tunneled. Default: "localhost:0". |
| `gcloud compute start-iap-tunnel` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |
| `gcloud compute start-iap-tunnel` | `--network=NETWORK` | FLAGS | Configures the VPC network to use when connecting via IP address or FQDN. |
| `gcloud compute start-iap-tunnel` | `--region=REGION` | FLAGS | Configures the region to use when connecting via IP address or FQDN. |
| `gcloud compute start-iap-tunnel` | `--dest-group=DEST_GROUP` | FLAGS | Configures the destination group to use when connecting via IP address or FQDN. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `start-iap-tunnel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/start-iap-tunnel (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
