---
source: https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/reset
---

# gcloud org-policies reset

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud org-policies reset

Adapted (not in the official docs): in this help text, the `reset` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud org-policies reset - reset the policy to the default for the
        constraint

SYNOPSIS
    gcloud org-policies reset CONSTRAINT
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--update-mask=UPDATE_MASK]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resets the policy to the default for the constraint.

EXAMPLES
    To reset the policy associated with the constraint 'gcp.resourceLocations'
    and the Project 'PROJECT_ID', run:

        $ gcloud org-policies reset gcp.resourceLocations \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CONSTRAINT
        Name of the org policy constraint. The list of available constraints
        can be found here:
        https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

OPTIONAL FLAGS
     --update-mask=UPDATE_MASK
        Field mask used to specify the fields to be overwritten in the policy
        by the set. The fields specified in the update_mask are relative to the
        policy, not the full request. The update-mask flag can be empty, or
        have values policy.spec, policy.dry_run_spec or *. If the policy does
        not contain the dry_run_spec and update-mask flag is not provided, then
        it defaults to policy.spec.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud org-policies reset` | `CONSTRAINT` | POSITIONAL ARGUMENTS | Name of the org policy constraint. |
| `gcloud org-policies reset` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud org-policies reset` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud org-policies reset` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud org-policies reset` | `--update-mask=UPDATE_MASK` | OPTIONAL FLAGS | Field mask used to specify the fields to be overwritten in the policy by the set. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reset` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/reset (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
