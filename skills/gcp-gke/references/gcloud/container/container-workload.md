---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/workload
---

# gcloud container workload

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container workload profiles manifests create

```text
NAME
    gcloud container workload profiles manifests create - generate optimized
        Kubernetes manifests for a given workload profile

SYNOPSIS
    gcloud container workload profiles manifests create
        --cluster-version=CLUSTER_VERSION --workload=WORKLOAD
        [--options=[KEY=VALUE,...]] [--output=OUTPUT; default="all"]
        [--output-path=OUTPUT_PATH] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Generate optimized Kubernetes manifests for a given workload profile.

REQUIRED FLAGS
     --cluster-version=CLUSTER_VERSION
        The GKE version to generate the manifest for.

     --workload=WORKLOAD
        The name of the optimization set to generate the manifest for. This
        specifies the workload, workload version, and workload characterization
        to optimize for (e.g., "redis-7-caching").

OPTIONAL FLAGS
     --options=[KEY=VALUE,...]
        Additional key-value pair options for generating the manifest. For
        example, to specify allowed machine types:
        --options=machineType=type1,type2

     --output=OUTPUT; default="all"
        The output to display. Default is all. OUTPUT must be one of: manifest,
        all.

     --output-path=OUTPUT_PATH
        The path to save the output to. If not specified, output to the
        terminal.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud container workload profiles manifests create \
    --cluster-version=CLUSTER_VERSION \
    --workload=WORKLOAD \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container workload profiles manifests create` | `--cluster-version=CLUSTER_VERSION` | REQUIRED FLAGS | The GKE version to generate the manifest for. |
| `gcloud container workload profiles manifests create` | `--workload=WORKLOAD` | REQUIRED FLAGS | The name of the optimization set to generate the manifest for. |
| `gcloud container workload profiles manifests create` | `--options=[KEY=VALUE,...]` | OPTIONAL FLAGS | Additional key-value pair options for generating the manifest. |
| `gcloud container workload profiles manifests create` | `--output=OUTPUT` | OPTIONAL FLAGS | The output to display. Default: "all". |
| `gcloud container workload profiles manifests create` | `--output-path=OUTPUT_PATH` | OPTIONAL FLAGS | The path to save the output to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud container workload profiles manifests create` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud container workload profiles manifests create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/workload (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
