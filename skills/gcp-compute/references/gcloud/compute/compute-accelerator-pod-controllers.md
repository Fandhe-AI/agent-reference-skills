---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/accelerator-pod-controllers
---

# gcloud compute accelerator-pod-controllers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute accelerator-pod-controllers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`, `RESERVATION_BLOCK_ID`, `RESERVATION_ID`, `RESERVATION_SUB_BLOCK_ID`, `SUBNETWORK_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute accelerator-pod-controllers create - create a Google
        Compute Engine accelerator pod controller

SYNOPSIS
    gcloud alpha compute accelerator-pod-controllers create
        (ACCELERATOR_POD_CONTROLLER : --zone=ZONE) --target=TARGET [--async]
        [--description=DESCRIPTION] [--endpoint-mode=ENDPOINT_MODE]
        [--management-interface=[KEY=VALUE,...]]
        [--management-interfaces-file=MANAGEMENT_INTERFACES_FILE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an accelerator pod controller named my-apc in zone
    us-east5-staginga with target reservation sub-block:

        $ gcloud alpha compute accelerator-pod-controllers create my-apc \
            --zone=us-east5-staginga \
            --target=projects/PROJECT_ID/zones/us-east5-staginga/reservations/RESERVATION_ID/reservationBlocks/RESERVATION_BLOCK_ID/reservationSubBlocks/RESERVATION_SUB_BLOCK_ID \
            --project=PROJECT_ID

    To create an accelerator pod controller with a switch monitoring management
    interface:

        $ gcloud alpha compute accelerator-pod-controllers create my-apc \
            --zone=us-east5-staginga \
            --target=projects/PROJECT_ID/zones/us-east5-staginga/reservations/RESERVATION_ID/reservationBlocks/RESERVATION_BLOCK_ID/reservationSubBlocks/RESERVATION_SUB_BLOCK_ID \
            --management-interface=key=gnmi-nvswitch-0,type=TYPE_NVLINK_SWITCH_MONITORING,network=projects/PROJECT_ID/global/networks/NETWORK_ID,subnetwork=projects/PROJECT_ID/regions/us-east5/subnetworks/SUBNETWORK_ID,ipv4-address=10.0.0.1 \
            --project=PROJECT_ID
```

### gcloud alpha compute accelerator-pod-controllers delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ACCELERATOR_POD_CONTROLLER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute accelerator-pod-controllers delete - delete a Google
        Compute Engine accelerator pod controller

SYNOPSIS
    gcloud alpha compute accelerator-pod-controllers delete
        (ACCELERATOR_POD_CONTROLLER : --zone=ZONE) [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an accelerator pod controller named ACCELERATOR_POD_CONTROLLER_ID in zone
    us-east5-staginga:

        $ gcloud alpha compute accelerator-pod-controllers delete ACCELERATOR_POD_CONTROLLER_ID \
            --zone=us-east5-staginga \
            --project=PROJECT_ID
```

### gcloud alpha compute accelerator-pod-controllers describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ACCELERATOR_POD_CONTROLLER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute accelerator-pod-controllers describe - describe a
        Google Compute Engine accelerator pod controller

SYNOPSIS
    gcloud alpha compute accelerator-pod-controllers describe
        (ACCELERATOR_POD_CONTROLLER : --zone=ZONE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an accelerator pod controller named ACCELERATOR_POD_CONTROLLER_ID in zone
    us-east5-staginga:

        $ gcloud alpha compute accelerator-pod-controllers describe ACCELERATOR_POD_CONTROLLER_ID \
            --zone=us-east5-staginga \
            --project=PROJECT_ID
```

### gcloud alpha compute accelerator-pod-controllers list

```text
NAME
    gcloud alpha compute accelerator-pod-controllers list - list Google Compute
        Engine accelerator pod controllers

SYNOPSIS
    gcloud alpha compute accelerator-pod-controllers list [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list accelerator pod controllers in zone us-east5-staginga:

        $ gcloud alpha compute accelerator-pod-controllers list \
            --zone=us-east5-staginga
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute accelerator-pod-controllers create` | `ACCELERATOR_POD_CONTROLLER` | POSITIONAL ARGUMENTS | ID of the accelerator pod controller or fully qualified identifier for the accelerator pod controller. |
| `gcloud alpha compute accelerator-pod-controllers create` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud alpha compute accelerator-pod-controllers create` | `--target=TARGET` | REQUIRED FLAGS | The target accelerator domain this controller manages (e.g. a Reservation Sub-block URI). |
| `gcloud alpha compute accelerator-pod-controllers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha compute accelerator-pod-controllers create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of this resource. |
| `gcloud alpha compute accelerator-pod-controllers create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha compute accelerator-pod-controllers create` | `--management-interface=[KEY=VALUE,...]` | OPTIONAL FLAGS | Management interface configuration for the accelerator pod controller. |
| `gcloud alpha compute accelerator-pod-controllers create` | `--management-interfaces-file=MANAGEMENT_INTERFACES_FILE` | OPTIONAL FLAGS | Path to a YAML or JSON file containing management interface configurations. |
| `gcloud alpha compute accelerator-pod-controllers delete` | `ACCELERATOR_POD_CONTROLLER` | POSITIONAL ARGUMENTS | ID of the accelerator pod controller or fully qualified identifier for the accelerator pod controller. |
| `gcloud alpha compute accelerator-pod-controllers delete` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud alpha compute accelerator-pod-controllers delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha compute accelerator-pod-controllers describe` | `ACCELERATOR_POD_CONTROLLER` | POSITIONAL ARGUMENTS | ID of the accelerator pod controller or fully qualified identifier for the accelerator pod controller. |
| `gcloud alpha compute accelerator-pod-controllers describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud alpha compute accelerator-pod-controllers list` | `--zone=ZONE` | FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud alpha compute accelerator-pod-controllers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute accelerator-pod-controllers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute accelerator-pod-controllers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute accelerator-pod-controllers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute accelerator-pod-controllers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ACCELERATOR_POD_CONTROLLER_ID`, `NETWORK_ID`, `RESERVATION_BLOCK_ID`, `RESERVATION_ID`, `RESERVATION_SUB_BLOCK_ID`, `SUBNETWORK_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/accelerator-pod-controllers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
