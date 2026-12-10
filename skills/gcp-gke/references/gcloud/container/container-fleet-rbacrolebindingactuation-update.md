---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rbacrolebindingactuation/update
---

# gcloud container fleet rbacrolebindingactuation update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet rbacrolebindingactuation update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet rbacrolebindingactuation update - update
        RbacRoleBinding Actuation Feature

SYNOPSIS
    gcloud container fleet rbacrolebindingactuation update
        (--add-allowed-custom-role=ADD_ALLOWED_CUSTOM_ROLE
          | --allowed-custom-roles=[ROLES,...]
          | --remove-allowed-custom-role=REMOVE_ALLOWED_CUSTOM_ROLE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates RbacRoleBinding Actuation Feature in a fleet.

EXAMPLES
    To update the RbacRoleBinding Actuation Feature, run:

        $ gcloud container fleet rbacrolebinding-actuation update \
            --allowed-custom-roles=role1,role2 \
            --project=PROJECT_ID

        $ gcloud container fleet rbacrolebinding-actuation update \
            --add-allowed-custom-role=role1 \
            --project=PROJECT_ID

        $ gcloud container fleet rbacrolebinding-actuation update \
            --remove-allowed-custom-role=role2 \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --add-allowed-custom-role=ADD_ALLOWED_CUSTOM_ROLE
          Add a single custom role to the allowed custom roles list.

       --allowed-custom-roles=[ROLES,...]
          The list of allowed custom roles that can be used in scope
          RBACRoleBindings.

       --remove-allowed-custom-role=REMOVE_ALLOWED_CUSTOM_ROLE
          Remove a single custom role from the allowed custom roles list.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet rbacrolebindingactuation update

        $ gcloud beta container fleet rbacrolebindingactuation update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud container fleet rbacrolebindingactuation update \
    --allowed-custom-roles=role1,role2 \
    --project=PROJECT_ID

gcloud container fleet rbacrolebindingactuation update \
    --add-allowed-custom-role=role1 \
    --project=PROJECT_ID

gcloud container fleet rbacrolebindingactuation update \
    --remove-allowed-custom-role=role2 \
    --project=PROJECT_ID
```

### gcloud beta container fleet rbacrolebindingactuation update

```text
NAME
    gcloud beta container fleet rbacrolebindingactuation update - update
        RbacRoleBinding Actuation Feature

SYNOPSIS
    gcloud beta container fleet rbacrolebindingactuation update
        (--add-allowed-custom-role=ADD_ALLOWED_CUSTOM_ROLE
          | --allowed-custom-roles=[ROLES,...]
          | --remove-allowed-custom-role=REMOVE_ALLOWED_CUSTOM_ROLE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet rbacrolebindingactuation update

```text
NAME
    gcloud alpha container fleet rbacrolebindingactuation update - update
        RbacRoleBinding Actuation Feature

SYNOPSIS
    gcloud alpha container fleet rbacrolebindingactuation update
        (--add-allowed-custom-role=ADD_ALLOWED_CUSTOM_ROLE
          | --allowed-custom-roles=[ROLES,...]
          | --remove-allowed-custom-role=REMOVE_ALLOWED_CUSTOM_ROLE)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet rbacrolebindingactuation update` | `--add-allowed-custom-role=ADD_ALLOWED_CUSTOM_ROLE` | REQUIRED FLAGS | Add a single custom role to the allowed custom roles list. |
| `gcloud container fleet rbacrolebindingactuation update` | `--allowed-custom-roles=[ROLES,...]` | REQUIRED FLAGS | The list of allowed custom roles that can be used in scope RBACRoleBindings. |
| `gcloud container fleet rbacrolebindingactuation update` | `--remove-allowed-custom-role=REMOVE_ALLOWED_CUSTOM_ROLE` | REQUIRED FLAGS | Remove a single custom role from the allowed custom roles list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples run `gcloud container fleet rbacrolebinding-actuation update`, but the command group is `rbacrolebindingactuation` (no hyphen; gcloud 593.0.0: "Invalid choice: 'rbacrolebinding-actuation'"); the runnable form uses `gcloud container fleet rbacrolebindingactuation update`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rbacrolebindingactuation/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
