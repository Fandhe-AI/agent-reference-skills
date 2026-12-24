---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/peerings/update
---

# gcloud compute networks peerings update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks peerings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks peerings update - update a Compute Engine network
        peering

SYNOPSIS
    gcloud compute networks peerings update NAME --network=NETWORK
        [--export-custom-routes] [--export-subnet-routes-with-public-ip]
        [--import-custom-routes] [--import-subnet-routes-with-public-ip]
        [--stack-type=STACK_TYPE] [--update-strategy=UPDATE_STRATEGY]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the peering named peering-name to both export and import custom
    routes, run:

        $ gcloud compute networks peerings update peering-name \
            --export-custom-routes --import-custom-routes \
            --project=PROJECT_ID

    To update the peering named peering-name to both export and import subnet
    routes with public ip, run:

        $ gcloud compute networks peerings update peering-name \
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

OPTIONAL FLAGS
     --export-custom-routes
        Export custom routes (including static routes and dynamic routes
        learned via Cloud Router) from the local VPC network to the peered
        network. When provided, the local network shares its custom routes with
        the peer network. Use --no-export-custom-routes to explicitly disable
        this behavior and stop exporting custom routes.

     --export-subnet-routes-with-public-ip
        If set, the network will export subnet routes with addresses in the
        public IP ranges to peer network. Use
        --no-export-subnet-routes-with-public-ip to disable it.

     --import-custom-routes
        Import custom routes (consisting of static routes and dynamic BGP
        routes) into the local network from the peered VPC network. Specify
        this flag to enable custom route import, or use
        --no-import-custom-routes to disable it and prevent these routes from
        being imported.

     --import-subnet-routes-with-public-ip
        If set, the network will import subnet routes with addresses in the
        public IP ranges from peer network. Use
        --no-import-subnet-routes-with-public-ip to disable it.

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

        $ gcloud alpha compute networks peerings update

        $ gcloud beta compute networks peerings update
```

### gcloud beta compute networks peerings update

```text
NAME
    gcloud beta compute networks peerings update - update a Compute Engine
        network peering

SYNOPSIS
    gcloud beta compute networks peerings update NAME --network=NETWORK
        [--export-custom-routes] [--export-subnet-routes-with-public-ip]
        [--import-custom-routes] [--import-subnet-routes-with-public-ip]
        [--stack-type=STACK_TYPE] [--update-strategy=UPDATE_STRATEGY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks peerings update

```text
NAME
    gcloud alpha compute networks peerings update - update a Compute Engine
        network peering

SYNOPSIS
    gcloud alpha compute networks peerings update NAME --network=NETWORK
        [--export-custom-routes] [--export-subnet-routes-with-public-ip]
        [--import-custom-routes] [--import-subnet-routes-with-public-ip]
        [--stack-type=STACK_TYPE] [--update-strategy=UPDATE_STRATEGY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute networks peerings update` | `NAME` | POSITIONAL ARGUMENTS | The name of the peering. |
| `gcloud compute networks peerings update` | `--network=NETWORK` | REQUIRED FLAGS | The name of the network in the current project to be peered with the peer network. |
| `gcloud compute networks peerings update` | `--export-custom-routes` | OPTIONAL FLAGS | Export custom routes (including static routes and dynamic routes learned via Cloud Router) from the local VPC network to the peered network. |
| `gcloud compute networks peerings update` | `--export-subnet-routes-with-public-ip` | OPTIONAL FLAGS | If set, the network will export subnet routes with addresses in the public IP ranges to peer network. |
| `gcloud compute networks peerings update` | `--import-custom-routes` | OPTIONAL FLAGS | Import custom routes (consisting of static routes and dynamic BGP routes) into the local network from the peered VPC network. |
| `gcloud compute networks peerings update` | `--import-subnet-routes-with-public-ip` | OPTIONAL FLAGS | If set, the network will import subnet routes with addresses in the public IP ranges from peer network. |
| `gcloud compute networks peerings update` | `--stack-type=STACK_TYPE` | OPTIONAL FLAGS | Stack type of the peering. |
| `gcloud compute networks peerings update` | `--update-strategy=UPDATE_STRATEGY` | OPTIONAL FLAGS | Update strategy of the peering. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Incomplete example: both `gcloud compute networks peerings update` examples omit `--network`, which the SYNOPSIS requires (it is listed under REQUIRED FLAGS). Add `--network=NETWORK`, the network that contains the peering, before running them.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/peerings/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
