---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/hub/scopes/list-app-operator-bindings
---

# gcloud container hub scopes list-app-operator-bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container hub scopes list-app-operator-bindings

Adapted (not in the official docs): in this help text, the example passes `SCOPE` as the positional argument that the SYNOPSIS gives (the help has `--scope=SCOPE`, which this command does not have); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container hub scopes list-app-operator-bindings - list app
        operator principals corresponding to a fleet scope and their roles
        based on project-level IAM bindings, fleet scope-level IAM bindings,
        and fleet scope RBAC role bindings

SYNOPSIS
    gcloud beta container hub scopes list-app-operator-bindings SCOPE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists app operator principals corresponding to SCOPE
    under PROJECT_ID, their roles, and role details (fleet scope RBAC role,
    fleet scope-level IAM role, project-level IAM role, and log view access):

        $ gcloud beta container hub scopes list-app-operator-bindings \
            SCOPE --project=PROJECT_ID
```

### gcloud alpha container hub scopes list-app-operator-bindings

```text
NAME
    gcloud alpha container hub scopes list-app-operator-bindings - list app
        operator principals corresponding to a fleet scope and their roles
        based on project-level IAM bindings, fleet scope-level IAM bindings,
        and fleet scope RBAC role bindings

SYNOPSIS
    gcloud alpha container hub scopes list-app-operator-bindings SCOPE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container hub scopes list-app-operator-bindings` | `SCOPE` | POSITIONAL ARGUMENTS | ID of the scope or fully qualified identifier for the scope. |
| `gcloud beta container hub scopes list-app-operator-bindings` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container hub scopes list-app-operator-bindings` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container hub scopes list-app-operator-bindings` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container hub scopes list-app-operator-bindings` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container hub scopes list-app-operator-bindings` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the example marked Adapted (see the Corrected line below).
- Text taken verbatim (except the example marked Adapted (see the Corrected line below)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Corrected from the official docs (positional argument): the example in `gcloud beta container hub scopes list-app-operator-bindings --help` passes `--scope=SCOPE`, but the SYNOPSIS and the arguments on this page give `SCOPE` as a positional argument and no `--scope` flag exists; the example here uses `SCOPE --project=PROJECT_ID`.
- Examples are verbatim from `gcloud help`, except the example marked Adapted (see the Corrected line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/hub/scopes/list-app-operator-bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
