---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/fleet/scopes/remove-app-operator-binding
---

# gcloud container fleet scopes remove-app-operator-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container fleet scopes remove-app-operator-binding

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container fleet scopes remove-app-operator-binding - remove
        project-level and fleet scope-level IAM bindings and delete a fleet
        scope RBAC role binding for an app operator principal

SYNOPSIS
    gcloud beta container fleet scopes remove-app-operator-binding SCOPE
        (--group=GROUP | --user=USER) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command:

        $ gcloud beta container fleet scopes remove-app-operator-binding \
            SCOPE --group=people@example.com --project=PROJECT_ID

    assuming the group already has the view role:
      ▪ removes IAM policy binding: roles/gkehub.scopeViewer from SCOPE
      ▪ removes IAM policy binding: roles/gkehub.scopeViewerProjectLevel from
        PROJECT_ID if the group does not have the view role for any other scope
        under the project
      ▪ removes IAM policy binding: roles/logging.viewAccessor from
        PROJECT_ID condition where bucket corresponds to SCOPE
      ▪ deletes existing fleet scope RBAC role binding: role view for group
        people@example.com.

    ---

    The following command:

        $ gcloud beta container fleet scopes remove-app-operator-binding \
            SCOPE --user=person@example.com --project=PROJECT_ID

    assuming the user already has the edit role:
      ▪ removes IAM policy binding: roles/gkehub.scopeEditor from SCOPE
      ▪ removes IAM policy binding: roles/gkehub.scopeEditorProjectLevel from
        PROJECT_ID if the user does not have the edit/admin role for any other
        scope under the project
      ▪ removes IAM policy binding: roles/logging.viewAccessor from
        PROJECT_ID condition where bucket corresponds to SCOPE
      ▪ deletes existing fleet scope RBAC role binding: role edit for user
        person@example.com.

    ---

    The following command:

        $ gcloud beta container fleet scopes remove-app-operator-binding \
            SCOPE --user=person@example.com --project=PROJECT_ID

    assuming the user already has a custom role:
      ▪ removes IAM policy binding: roles/gkehub.scopeViewer from SCOPE
      ▪ removes IAM policy binding: roles/gkehub.scopeEditorProjectLevel from
        PROJECT_ID if the user does not have the edit/admin role for any other
        scope under the project
      ▪ removes IAM policy binding: roles/logging.viewAccessor from
        PROJECT_ID condition where bucket corresponds to SCOPE
      ▪ deletes existing fleet scope RBAC role binding: role admin for user
        person@example.com.

    ---

    The following command:

        $ gcloud beta container fleet scopes remove-app-operator-binding \
            SCOPE --user=person@example.com --project=PROJECT_ID

    assuming the user already has the admin role:
      ▪ removes IAM policy binding: roles/gkehub.scopeAdmin from SCOPE
      ▪ removes IAM policy binding: roles/gkehub.scopeEditorProjectLevel from
        PROJECT_ID if the user does not have the edit/admin role for any other
        scope under the project
      ▪ removes IAM policy binding: roles/logging.viewAccessor from
        PROJECT_ID condition where bucket corresponds to SCOPE
      ▪ deletes existing fleet scope RBAC role binding: role admin for user
        person@example.com.
```

### gcloud alpha container fleet scopes remove-app-operator-binding

```text
NAME
    gcloud alpha container fleet scopes remove-app-operator-binding - remove
        project-level and fleet scope-level IAM bindings and delete a fleet
        scope RBAC role binding for an app operator principal

SYNOPSIS
    gcloud alpha container fleet scopes remove-app-operator-binding SCOPE
        (--group=GROUP | --user=USER) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container fleet scopes remove-app-operator-binding` | `SCOPE` | POSITIONAL ARGUMENTS | ID of the scope or fully qualified identifier for the scope. |
| `gcloud beta container fleet scopes remove-app-operator-binding` | `--group=GROUP` | REQUIRED FLAGS | Group for the role binding. |
| `gcloud beta container fleet scopes remove-app-operator-binding` | `--user=USER` | REQUIRED FLAGS | User for the role binding. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `people@google.com`, `person@google.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `people@example.com` for `people@google.com`, `person@example.com` for `person@google.com`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/fleet/scopes/remove-app-operator-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
