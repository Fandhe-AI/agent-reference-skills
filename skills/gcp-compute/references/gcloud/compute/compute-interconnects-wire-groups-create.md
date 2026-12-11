---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/create
---

# gcloud compute interconnects wire-groups create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects wire-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects wire-groups create - create a Compute Engine
        wire group

SYNOPSIS
    gcloud compute interconnects wire-groups create NAME
        --bandwidth-allocation=BANDWIDTH_ALLOCATION
        --bandwidth-unmetered=BANDWIDTH_UNMETERED
        --cross-site-network=CROSS_SITE_NETWORK [--admin-enabled]
        [--description=DESCRIPTION] [--fault-response=FAULT_RESPONSE]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects wire-groups create is used to create wire
    groups. A wire group represents a group of redundant wires between
    interconnects in two different metros. Each WireGroup belongs to a
    CrossSiteNetwork.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To create a wire group, run:

        $ gcloud compute interconnects wire-groups create example-wg \
            --cross-site-network=example-csn --bandwidth-unmetered=1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the wire group to create.

REQUIRED FLAGS
     --bandwidth-allocation=BANDWIDTH_ALLOCATION
        The bandwidth allocation for the wire group. BANDWIDTH_ALLOCATION must
        be one of:

         ALLOCATE_PER_WIRE
            Configures a separate unmetered bandwidth allocation (and
            associated charges) for each wire in the group.
         SHARED_WITH_WIRE_GROUP
            Configures one unmetered bandwidth allocation for the wire group.
            The unmetered bandwidth is divided equally across each wire in the
            group, but dynamic throttling reallocates unused unmetered
            bandwidth from unused or underused wires to other wires in the
            group.

     --bandwidth-unmetered=BANDWIDTH_UNMETERED
        The amount of unmetered bandwidth to assign to the wire group.

     --cross-site-network=CROSS_SITE_NETWORK
        Name of the crossSiteNetwork to operate on.

OPTIONAL FLAGS
     --admin-enabled
        Administrative status of the wire group. If not provided on creation,
        defaults to enabled. When this is enabled, the wire group is
        operational and will carry traffic. Use --no-admin-enabled to disable
        it.

     --description=DESCRIPTION
        An optional, textual description for the wire group.

     --fault-response=FAULT_RESPONSE
        The fault response for the wire group. FAULT_RESPONSE must be one of:

         DISABLE_PORT
            Disable port
         NONE
            None

     --validate-only
        Validate the new configuration, but don't update it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects wire-groups create

        $ gcloud beta compute interconnects wire-groups create
```

### gcloud beta compute interconnects wire-groups create

```text
NAME
    gcloud beta compute interconnects wire-groups create - create a Compute
        Engine wire group

SYNOPSIS
    gcloud beta compute interconnects wire-groups create NAME
        --bandwidth-allocation=BANDWIDTH_ALLOCATION
        --bandwidth-unmetered=BANDWIDTH_UNMETERED
        --cross-site-network=CROSS_SITE_NETWORK [--admin-enabled]
        [--description=DESCRIPTION] [--fault-response=FAULT_RESPONSE]
        [--type=TYPE] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects wire-groups create

```text
NAME
    gcloud alpha compute interconnects wire-groups create - create a Compute
        Engine wire group

SYNOPSIS
    gcloud alpha compute interconnects wire-groups create NAME
        --bandwidth-allocation=BANDWIDTH_ALLOCATION
        --bandwidth-unmetered=BANDWIDTH_UNMETERED
        --cross-site-network=CROSS_SITE_NETWORK [--admin-enabled]
        [--bandwidth-metered=BANDWIDTH_METERED] [--description=DESCRIPTION]
        [--fault-response=FAULT_RESPONSE] [--flow-management=FLOW_MANAGEMENT]
        [--network-service-class=NETWORK_SERVICE_CLASS] [--type=TYPE]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects wire-groups create` | `NAME` | POSITIONAL ARGUMENTS | Name of the wire group to create. |
| `gcloud compute interconnects wire-groups create` | `--bandwidth-allocation=BANDWIDTH_ALLOCATION` | REQUIRED FLAGS | The bandwidth allocation for the wire group. |
| `gcloud compute interconnects wire-groups create` | `--bandwidth-unmetered=BANDWIDTH_UNMETERED` | REQUIRED FLAGS | The amount of unmetered bandwidth to assign to the wire group. |
| `gcloud compute interconnects wire-groups create` | `--cross-site-network=CROSS_SITE_NETWORK` | REQUIRED FLAGS | Name of the crossSiteNetwork to operate on. |
| `gcloud compute interconnects wire-groups create` | `--admin-enabled` | OPTIONAL FLAGS | Administrative status of the wire group. |
| `gcloud compute interconnects wire-groups create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the wire group. |
| `gcloud compute interconnects wire-groups create` | `--fault-response=FAULT_RESPONSE` | OPTIONAL FLAGS | The fault response for the wire group. |
| `gcloud compute interconnects wire-groups create` | `--validate-only` | OPTIONAL FLAGS | Validate the new configuration, but don't update it. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Incomplete example: the `gcloud compute interconnects wire-groups create` example omits `--bandwidth-allocation`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --bandwidth-allocation: Must be specified."). Add the required flag (see FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
