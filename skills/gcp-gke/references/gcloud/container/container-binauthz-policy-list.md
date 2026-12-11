---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/policy/list
---

# gcloud container binauthz policy list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container binauthz policy list

Adapted (not in the official docs): in this help text, the last `list` example uses the fully qualified platform name `projects/my-project-id/platforms/gke` (the help text has `projects/my-project-id/gke`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container binauthz policy list - list Binary Authorization
        platform policies

SYNOPSIS
    gcloud beta container binauthz policy list PLATFORM_RESOURCE_NAME
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the policies for GKE in the current project:

        $ gcloud beta container binauthz policy list gke

    To list the policies for GKE in a specific project:

        $ gcloud beta container binauthz policy list gke \
          --project=my-project-id

    or

        $ gcloud beta container binauthz policy list \
          projects/my-project-id/platforms/gke
```

### gcloud alpha container binauthz policy list

```text
NAME
    gcloud alpha container binauthz policy list - list Binary Authorization
        platform policies

SYNOPSIS
    gcloud alpha container binauthz policy list PLATFORM_RESOURCE_NAME
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container binauthz policy list` | `PLATFORM_RESOURCE_NAME` | POSITIONAL ARGUMENTS | ID of the platform or fully qualified identifier for the platform. |
| `gcloud beta container binauthz policy list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container binauthz policy list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container binauthz policy list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container binauthz policy list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container binauthz policy list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the last `list` example in `gcloud beta container binauthz policy list --help` names the platform `projects/my-project-id/gke`, which is not a fully qualified platform name; the `evaluate` example of the same group (`projects/PROJECT_ID/platforms/gke/policies/...`) shows the form `projects/<project>/platforms/<platform>`, so the example here uses `projects/my-project-id/platforms/gke`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/policy/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
