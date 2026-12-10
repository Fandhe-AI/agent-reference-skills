---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/hub/mesh/debug
---

# gcloud container hub mesh debug

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container hub mesh debug bug-report

```text
NAME
    gcloud beta container hub mesh debug bug-report - capture cluster
        information and logs into archive to help diagnose problems

SYNOPSIS
    gcloud beta container hub mesh debug bug-report
        (--membership=MEMBERSHIP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta container hub mesh debug bug-report \
    --membership=MEMBERSHIP \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta container hub mesh debug proxy-config

```text
NAME
    gcloud beta container hub mesh debug proxy-config - retrieve a
        configuration summary for a given Envoy instance

SYNOPSIS
    gcloud beta container hub mesh debug proxy-config POD_NAME_NAMESPACE
        --type=TYPE (--membership=MEMBERSHIP : --location=LOCATION)
        [--fqdn=FQDN] [--output=OUTPUT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To retrieve the type cluster config dump for Pod instance pn.default.

    $gcloud beta container hub mesh debug proxy-config pn.default        --type=cluster
        --project=projectId
        --membership=membershipId
        --location=us-central1
        --ouput=yaml
```

Adapted (not in the official docs): runnable form of the example above (Notes): the command line is joined with trailing backslashes, `$gcloud` is `gcloud`, and `--ouput=yaml` is `--output=yaml`.

```bash
gcloud beta container hub mesh debug proxy-config pn.default \
    --type=cluster \
    --project=projectId \
    --membership=membershipId \
    --location=us-central1 \
    --output=yaml
```

### gcloud beta container hub mesh debug proxy-status

```text
NAME
    gcloud beta container hub mesh debug proxy-status - retrieve the envoy
        configuration sync status

SYNOPSIS
    gcloud beta container hub mesh debug proxy-status
        (--membership=MEMBERSHIP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Retrieve the configuration sync status of all the proxies with the control
    plane.

        Example: $gcloud beta container hub mesh debug proxy-status --project=projectId --membership=membershipId --location=us-central1
```

Adapted (not in the official docs): runnable form of the example above (Notes): `$gcloud` is `gcloud` (the help has no space after the prompt).

```bash
gcloud beta container hub mesh debug proxy-status \
    --project=projectId \
    --membership=membershipId \
    --location=us-central1
```

### gcloud alpha container hub mesh debug bug-report

```text
NAME
    gcloud alpha container hub mesh debug bug-report - capture cluster
        information and logs into archive to help diagnose problems

SYNOPSIS
    gcloud alpha container hub mesh debug bug-report
        (--membership=MEMBERSHIP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container hub mesh debug proxy-config

```text
NAME
    gcloud alpha container hub mesh debug proxy-config - retrieve a
        configuration summary for a given Envoy instance

SYNOPSIS
    gcloud alpha container hub mesh debug proxy-config POD_NAME_NAMESPACE
        --type=TYPE (--membership=MEMBERSHIP : --location=LOCATION)
        [--fqdn=FQDN] [--output=OUTPUT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container hub mesh debug proxy-status

```text
NAME
    gcloud alpha container hub mesh debug proxy-status - retrieve the envoy
        configuration sync status

SYNOPSIS
    gcloud alpha container hub mesh debug proxy-status
        (--membership=MEMBERSHIP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container hub mesh debug bug-report` | `--membership=MEMBERSHIP` | REQUIRED FLAGS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud beta container hub mesh debug bug-report` | `--location=LOCATION` | REQUIRED FLAGS | Location for the membership. |
| `gcloud beta container hub mesh debug proxy-config` | `POD_NAME_NAMESPACE` | POSITIONAL ARGUMENTS | Pod to check against. |
| `gcloud beta container hub mesh debug proxy-config` | `--type=TYPE` | REQUIRED FLAGS | Proxy configuration type to retrieve. |
| `gcloud beta container hub mesh debug proxy-config` | `--membership=MEMBERSHIP` | REQUIRED FLAGS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud beta container hub mesh debug proxy-config` | `--location=LOCATION` | REQUIRED FLAGS | Location for the membership. |
| `gcloud beta container hub mesh debug proxy-config` | `--fqdn=FQDN` | OPTIONAL FLAGS | Filter clusters by substring of Service FQDN field. |
| `gcloud beta container hub mesh debug proxy-config` | `--output=OUTPUT` | OPTIONAL FLAGS | Return the detailed proxy config. |
| `gcloud beta container hub mesh debug proxy-status` | `--membership=MEMBERSHIP` | REQUIRED FLAGS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud beta container hub mesh debug proxy-status` | `--location=LOCATION` | REQUIRED FLAGS | Location for the membership. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta container hub mesh debug bug-report` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta container hub mesh debug bug-report`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (runnable forms only; the help text above is verbatim): the `proxy-config` example in `gcloud beta container hub mesh debug proxy-config --help` has no trailing backslashes (each flag line would run as a separate command, and the required `--membership` would not reach the first command), glues `$gcloud` and runs `pn.default` into the next flag, and spells the flag `--ouput=yaml`, which the SYNOPSIS does not have (`--output=OUTPUT`); the `proxy-status` example has `$gcloud` without the space after the prompt. The runnable forms after the help text fix these.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/hub/mesh/debug (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
