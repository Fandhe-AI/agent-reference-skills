---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/peerings/create
---

# gcloud compute networks peerings create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks peerings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PEER_NETWORK`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks peerings create - create a Compute Engine network
        peering

SYNOPSIS
    gcloud compute networks peerings create NAME --network=NETWORK
        --peer-network=PEER_NETWORK [--async] [--auto-create-routes]
        [--export-custom-routes] [--export-subnet-routes-with-public-ip]
        [--import-custom-routes] [--import-subnet-routes-with-public-ip]
        [--peer-project=PEER_PROJECT] [--stack-type=STACK_TYPE]
        [--update-strategy=UPDATE_STRATEGY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks peerings create is used to create peerings between
    virtual networks. Each side of a peering association is set up
    independently. Peering will be active only when the configuration from both
    sides matches.

EXAMPLES
    To create a network peering with the name 'peering-name' between the
    network 'local-network' and the network 'PEER_NETWORK' which exports and
    imports custom routes and subnet routes with public IPs, run:

        $ gcloud compute networks peerings create peering-name \
            --network=local-network --peer-network=PEER_NETWORK \
            --export-custom-routes --import-custom-routes \
            --export-subnet-routes-with-public-ip \
            --import-subnet-routes-with-public-ip \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the peering.

REQUIRED FLAGS
     --network=NETWORK
        The name of the network in the current project to be peered with the
        peer network.

     --peer-network=PEER_NETWORK
        The name of the network to be peered with the current network.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --auto-create-routes
        (DEPRECATED) If set, will automatically create routes for the network
        peering. Flag auto-create-routes is deprecated. Peer network subnet
        routes are always created in a network when peered.

        Flag --auto-create-routes is deprecated and will be removed in a future
        release.

     --export-custom-routes
        Export custom routes (specifically static routes and dynamic BGP
        routes) from the local VPC network to the peered network. When this
        boolean flag is provided, the local network shares its custom routes
        across the peering connection. Use --no-export-custom-routes to
        explicitly disable this route propagation.

     --export-subnet-routes-with-public-ip
        If set, the network will export subnet routes with addresses in the
        public IP ranges to peer network. Use
        --no-export-subnet-routes-with-public-ip to disable it.

     --import-custom-routes
        Import custom routes (including static routes and dynamic routes
        learned via Cloud Router) into the local VPC network from the specified
        peer network. When enabled, eligible custom routes exported by the peer
        are integrated into the local network's routing table. Automatically
        created subnet routes are always exchanged between peered networks and
        are not affected by this setting. Use --no-import-custom-routes to
        explicitly disable this behavior.

     --import-subnet-routes-with-public-ip
        If set, the network will import subnet routes with addresses in the
        public IP ranges from peer network. Use
        --no-import-subnet-routes-with-public-ip to disable it.

     --peer-project=PEER_PROJECT
        The name of the project for the peer network. If not specified,
        defaults to current project.

     --stack-type=STACK_TYPE
        Stack type of the peering. If not specified, defaults to IPV4_ONLY.

        STACK_TYPE must be one of:

            IPV4_ONLY
               Only IPv4 traffic and routes will be exchanged across this peering.

            IPV4_IPV6
               IPv4 traffic and routes will be exchanged across this peering.
               IPv6 traffic and routes will be exchanged if the matching peering
               configuration also has stack_type set to IPV4_IPV6.

     --update-strategy=UPDATE_STRATEGY
        Update strategy of the peering. If not specified, defaults to
        INDEPENDENT.

        UPDATE_STRATEGY must be one of:

        INDEPENDENT Updates and deletes to the peering connection can be
        performed by either network admin.

        CONSENSUS Updates and deletes to the peering connection must be agreed
        upon by both network admins.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks peerings create

        $ gcloud beta compute networks peerings create
```

### gcloud beta compute networks peerings create

```text
NAME
    gcloud beta compute networks peerings create - create a Compute Engine
        network peering

SYNOPSIS
    gcloud beta compute networks peerings create NAME --network=NETWORK
        --peer-network=PEER_NETWORK [--async] [--auto-create-routes]
        [--export-custom-routes] [--export-subnet-routes-with-public-ip]
        [--import-custom-routes] [--import-subnet-routes-with-public-ip]
        [--peer-project=PEER_PROJECT] [--stack-type=STACK_TYPE]
        [--update-strategy=UPDATE_STRATEGY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks peerings create

```text
NAME
    gcloud alpha compute networks peerings create - create a Compute Engine
        network peering

SYNOPSIS
    gcloud alpha compute networks peerings create NAME --network=NETWORK
        --peer-network=PEER_NETWORK [--async] [--auto-create-routes]
        [--export-custom-routes] [--export-subnet-routes-with-public-ip]
        [--import-custom-routes] [--import-subnet-routes-with-public-ip]
        [--peer-project=PEER_PROJECT] [--stack-type=STACK_TYPE]
        [--update-strategy=UPDATE_STRATEGY] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute networks peerings create` | `NAME` | POSITIONAL ARGUMENTS | The name of the peering. |
| `gcloud compute networks peerings create` | `--network=NETWORK` | REQUIRED FLAGS | The name of the network in the current project to be peered with the peer network. |
| `gcloud compute networks peerings create` | `--peer-network=PEER_NETWORK` | REQUIRED FLAGS | The name of the network to be peered with the current network. |
| `gcloud compute networks peerings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute networks peerings create` | `--auto-create-routes` | OPTIONAL FLAGS | (DEPRECATED) If set, will automatically create routes for the network peering. |
| `gcloud compute networks peerings create` | `--export-custom-routes` | OPTIONAL FLAGS | Export custom routes (specifically static routes and dynamic BGP routes) from the local VPC network to the peered network. |
| `gcloud compute networks peerings create` | `--export-subnet-routes-with-public-ip` | OPTIONAL FLAGS | If set, the network will export subnet routes with addresses in the public IP ranges to peer network. |
| `gcloud compute networks peerings create` | `--import-custom-routes` | OPTIONAL FLAGS | Import custom routes (including static routes and dynamic routes learned via Cloud Router) into the local VPC network from the specified peer network. |
| `gcloud compute networks peerings create` | `--import-subnet-routes-with-public-ip` | OPTIONAL FLAGS | If set, the network will import subnet routes with addresses in the public IP ranges from peer network. |
| `gcloud compute networks peerings create` | `--peer-project=PEER_PROJECT` | OPTIONAL FLAGS | The name of the project for the peer network. |
| `gcloud compute networks peerings create` | `--stack-type=STACK_TYPE` | OPTIONAL FLAGS | Stack type of the peering. |
| `gcloud compute networks peerings create` | `--update-strategy=UPDATE_STRATEGY` | OPTIONAL FLAGS | Update strategy of the peering. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`peer-network`) are written as placeholders (`PEER_NETWORK`), also in their descriptions.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute networks peerings create --auto-create-routes`: "Flag --auto-create-routes is deprecated and will be removed in a future release.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/peerings/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
