---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-connectivity/spokes/create
---

# gcloud network-connectivity spokes create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha network-connectivity spokes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HUB_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-connectivity spokes create - create a new spoke

SYNOPSIS
    gcloud alpha network-connectivity spokes create (SPOKE : --region=REGION)
        --hub=HUB
        (--interconnect-attachment=[INTERCONNECT_ATTACHMENT,...]
          | --router-appliance=[instance=INSTANCE],[ip=IP]
          | --vpn-tunnel=[VPN_TUNNEL,...]) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Create a spoke with name my-spoke attach to hub
    https://www.googleapis.com/networkconnectivity/v1/projects/PROJECT_ID/locations/global/hubs/HUB_ID
    in region us-central1.

        $ gcloud alpha network-connectivity spokes create my-spoke \
            --hub="https://www.googleapis.com/networkconnectivity/v1/projects/PROJECT_ID/locations/global/hubs/HUB_ID" --region=us-central1 \
            --project=PROJECT_ID
```

Adapted (not in the official docs): runnable form of the example above: the SYNOPSIS requires one of `--interconnect-attachment`, `--router-appliance` or `--vpn-tunnel`, which the official example omits, so `--vpn-tunnel=VPN_TUNNEL` is added (Notes); replace it with the connection type of your spoke.

```bash
gcloud alpha network-connectivity spokes create my-spoke \
    --hub="https://www.googleapis.com/networkconnectivity/v1/projects/PROJECT_ID/locations/global/hubs/HUB_ID" \
    --region=us-central1 \
    --vpn-tunnel=VPN_TUNNEL \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha network-connectivity spokes create` | `SPOKE` | POSITIONAL ARGUMENTS | ID of the spoke or fully qualified identifier for the spoke. |
| `gcloud alpha network-connectivity spokes create` | `--region=REGION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-connectivity spokes create` | `--hub=HUB` | REQUIRED FLAGS | Hub that spoke will attach to. |
| `gcloud alpha network-connectivity spokes create` | `--interconnect-attachment=[INTERCONNECT_ATTACHMENT,...]` | REQUIRED FLAGS | Interconnect attachment that this spoke links to. |
| `gcloud alpha network-connectivity spokes create` | `--router-appliance=[instance=INSTANCE],[ip=IP]` | REQUIRED FLAGS | Router appliance instance(s) that this spoke links to. |
| `gcloud alpha network-connectivity spokes create` | `--vpn-tunnel=[VPN_TUNNEL,...]` | REQUIRED FLAGS | VPN tunnel that this spoke links to. |
| `gcloud alpha network-connectivity spokes create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-connectivity spokes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the spoke to be created. |
| `gcloud alpha network-connectivity spokes create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`HUB_ID`, `PROJECT_ID`), also in their descriptions.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example passes `--hub` and `--region` but none of `--interconnect-attachment`, `--router-appliance` and `--vpn-tunnel`, one of which the SYNOPSIS requires (REQUIRED FLAGS group), so the command fails as written; the runnable form adds `--vpn-tunnel=VPN_TUNNEL` as a placeholder, and you can use `--interconnect-attachment` or `--router-appliance` instead.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-connectivity/spokes/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
