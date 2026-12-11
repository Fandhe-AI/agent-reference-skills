---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/move
---

# gcloud compute firewall-policies move

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-policies move

Adapted (not in the official docs): in this help text, the `move` example names the existing resources with placeholders (`FIREWALL_POLICY_ID`, `SOURCE_FOLDER_ID`, `FOLDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies move - move a Compute Engine organization
        firewall policy

SYNOPSIS
    gcloud compute firewall-policies move FIREWALL_POLICY [--folder=FOLDER]
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies move is used to move is used to move
    organization firewall policies to new parent nodes.

EXAMPLES
    To move an organization firewall policy under folder with ID ``SOURCE_FOLDER_ID"
    to folder ``FOLDER_ID", run:

        $ gcloud compute firewall-policies move FIREWALL_POLICY_ID --folder=FOLDER_ID

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Short name or ID of the firewall policy to move.

FLAGS
     --folder=FOLDER
        Folder to which the organization firewall policy is to be moved.

     --organization=ORGANIZATION
        Organization in which the organization firewall policy is to be moved.
        Must be set if FIREWALL_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

IAM PERMISSIONS
    To move a firewall policy, the user must have the following permission:
    compute.firewallPolicies.move.

    To find predefined roles that contain those permissions, see the Compute
    Engine IAM roles (https://cloud.google.com/compute/docs/access/iam).

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies move

        $ gcloud beta compute firewall-policies move
```

### gcloud beta compute firewall-policies move

```text
NAME
    gcloud beta compute firewall-policies move - move a Compute Engine
        organization firewall policy

SYNOPSIS
    gcloud beta compute firewall-policies move FIREWALL_POLICY
        [--folder=FOLDER] [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies move

```text
NAME
    gcloud alpha compute firewall-policies move - move a Compute Engine
        organization firewall policy

SYNOPSIS
    gcloud alpha compute firewall-policies move FIREWALL_POLICY
        [--folder=FOLDER] [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute firewall-policies move` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | Short name or ID of the firewall policy to move. |
| `gcloud compute firewall-policies move` | `--folder=FOLDER` | FLAGS | Folder to which the organization firewall policy is to be moved. |
| `gcloud compute firewall-policies move` | `--organization=ORGANIZATION` | FLAGS | Organization in which the organization firewall policy is to be moved. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `move` example in `gcloud help` names the existing resources with fixed numeric IDs (such as `123456789`), so a copied command could act on a resource with the same ID that you can access; the example here writes them as placeholders (`FIREWALL_POLICY_ID`, `SOURCE_FOLDER_ID`, `FOLDER_ID`), also in its description. Replace them with your values, and check the target first with the `describe` command of the same group.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/move (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
