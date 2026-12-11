---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/remove-bgp-peer
---

# gcloud compute routers remove-bgp-peer

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers remove-bgp-peer

```text
NAME
    gcloud compute routers remove-bgp-peer - remove a BGP peer from a Compute
        Engine router

SYNOPSIS
    gcloud compute routers remove-bgp-peer NAME
        (--peer-name=PEER_NAME | --peer-names=[PEER_NAME,...])
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers remove-bgp-peer removes a BGP peer from a Compute
    Engine router.

POSITIONAL ARGUMENTS
     NAME
        Name of the router to update.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --peer-name=PEER_NAME
          The name of the peer being removed.

       --peer-names=[PEER_NAME,...]
          The list of names for peers being removed.

OPTIONAL FLAGS
     --region=REGION
        Region of the router to update. If not specified, you might be prompted
        to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers remove-bgp-peer

        $ gcloud beta compute routers remove-bgp-peer
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each required choice it uses the first alternative (`--peer-name=PEER_NAME`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute routers remove-bgp-peer NAME_ID \
    --peer-name=PEER_NAME
```

### gcloud beta compute routers remove-bgp-peer

```text
NAME
    gcloud beta compute routers remove-bgp-peer - remove a BGP peer from a
        Compute Engine router

SYNOPSIS
    gcloud beta compute routers remove-bgp-peer NAME
        (--peer-name=PEER_NAME | --peer-names=[PEER_NAME,...])
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers remove-bgp-peer

```text
NAME
    gcloud alpha compute routers remove-bgp-peer - remove a BGP peer from a
        Compute Engine router

SYNOPSIS
    gcloud alpha compute routers remove-bgp-peer NAME
        (--peer-name=PEER_NAME | --peer-names=[PEER_NAME,...])
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers remove-bgp-peer` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to update. |
| `gcloud compute routers remove-bgp-peer` | `--peer-name=PEER_NAME` | REQUIRED FLAGS | The name of the peer being removed. |
| `gcloud compute routers remove-bgp-peer` | `--peer-names=[PEER_NAME,...]` | REQUIRED FLAGS | The list of names for peers being removed. |
| `gcloud compute routers remove-bgp-peer` | `--region=REGION` | OPTIONAL FLAGS | Region of the router to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute routers remove-bgp-peer` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute routers remove-bgp-peer`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/remove-bgp-peer (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
