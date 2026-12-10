---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/code/clean-up
---

# gcloud code clean-up

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta code clean-up

Adapted (not in the official docs): in this help text, the `clean-up` examples name the Minikube profile to delete with the `MINIKUBE_PROFILE` placeholder (the command deletes the local environment of the selected profile; `--project` does not select it); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta code clean-up - delete the local development environment

SYNOPSIS
    gcloud beta code clean-up [--minikube-profile=MINIKUBE_PROFILE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
        $ gcloud beta code clean-up --minikube-profile=MINIKUBE_PROFILE

    To clean up a specific profile:

        $ gcloud beta code clean-up --minikube-profile=MINIKUBE_PROFILE
```

### gcloud alpha code clean-up

```text
NAME
    gcloud alpha code clean-up - delete the local development environment

SYNOPSIS
    gcloud alpha code clean-up [--minikube-profile=MINIKUBE_PROFILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta code clean-up` | `--minikube-profile=MINIKUBE_PROFILE` | FLAGS | Minikube profile. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the `clean-up` examples in `gcloud help` run the command without naming a profile, or with the `<profile name>` placeholder; `gcloud code clean-up` deletes the local development environment (Minikube cluster) of the selected `--minikube-profile`, and `--project` does not select it, so the examples here name the profile explicitly with `--minikube-profile=MINIKUBE_PROFILE`. Replace it with the profile you want to delete, and check that profile (for example with `minikube profile list`) before running the command.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/code/clean-up (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
