---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/move
---

# gcloud compute org-security-policies move

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute org-security-policies move

Adapted (not in the official docs): in this help text, the `move` example names the existing resources with placeholders (`SECURITY_POLICY_ID`, `FOLDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies move - move a Compute Engine
        organization security policy

SYNOPSIS
    gcloud compute org-security-policies move SECURITY_POLICY [--folder=FOLDER]
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies move is used to move is used to move
    organization security policies to new parent nodes.

EXAMPLES
    To move an organization security policy under folder with ID SECURITY_POLICY_ID to
    folder FOLDER_ID, run:

        $ gcloud compute org-security-policies move SECURITY_POLICY_ID \
            --folder=FOLDER_ID

POSITIONAL ARGUMENTS
     SECURITY_POLICY
        Short name or numeric ID of the organization security policy to move.
        This positional argument can be specified as either a user-defined
        short name (for example, my-org-policy, which requires --organization)
        or a system-generated numeric ID (for example, 1234567890).

FLAGS
     --folder=FOLDER
        Folder to which the organization security policy is to be moved.

     --organization=ORGANIZATION
        Organization in which the organization security policy is to be moved.
        Must be set if SECURITY_POLICY is the short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies move

        $ gcloud beta compute org-security-policies move
```

### gcloud beta compute org-security-policies move

```text
NAME
    gcloud beta compute org-security-policies move - move a Compute Engine
        organization security policy

SYNOPSIS
    gcloud beta compute org-security-policies move SECURITY_POLICY
        [--folder=FOLDER] [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies move

```text
NAME
    gcloud alpha compute org-security-policies move - move a Compute Engine
        organization security policy

SYNOPSIS
    gcloud alpha compute org-security-policies move SECURITY_POLICY
        [--folder=FOLDER] [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute org-security-policies move` | `SECURITY_POLICY` | POSITIONAL ARGUMENTS | Short name or numeric ID of the organization security policy to move. |
| `gcloud compute org-security-policies move` | `--folder=FOLDER` | FLAGS | Folder to which the organization security policy is to be moved. |
| `gcloud compute org-security-policies move` | `--organization=ORGANIZATION` | FLAGS | Organization in which the organization security policy is to be moved. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that name resources): the `move` example in `gcloud help` names a security policy and a folder with valid-looking IDs, so a copied command could act on resources with those IDs; the example here uses the placeholders `SECURITY_POLICY_ID` and `FOLDER_ID` (also in its description). The command takes `--organization` or `--folder`, so no `--project` is added.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/move (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
