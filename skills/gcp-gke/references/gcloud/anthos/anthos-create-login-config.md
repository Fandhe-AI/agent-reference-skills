---
source: https://docs.cloud.google.com/sdk/gcloud/reference/anthos/create-login-config
---

# gcloud anthos create-login-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud anthos create-login-config

Adapted (not in the official docs): in this help text, the `create-login-config` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud anthos create-login-config - generates a login configuration file

SYNOPSIS
    gcloud anthos create-login-config --kubeconfig=KUBECONFIG
        [--merge-from=MERGE_FROM] [--output=OUTPUT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Generates the file containing configuration information developers will use
    to authenticate to an AWS Anthos cluster.

EXAMPLES
    To generate the default login config file (kubectl-anthos-config.yaml)
    using the kubeconfig file 'my-kube-config.yaml':

        $ gcloud anthos create-login-config \
            --kubeconfig 'my-kube-config.yaml' \
            --project=PROJECT_ID

    To generate a config named 'myconfg.yaml' the --kubeconfig file
    'my-kube-config.yaml':

        $ gcloud anthos create-login-config \
            --kubeconfig 'my-kube-config.yaml' --output 'myconfg.yaml' \
            --project=PROJECT_ID

REQUIRED FLAGS
     --kubeconfig=KUBECONFIG
        Specifies the input kubeconfig file to access user cluster for login
        configuration data.

OPTIONAL FLAGS
     --merge-from=MERGE_FROM
        Specifies the file path of an existing login configuration file to
        merge with.

     --output=OUTPUT
        Destination to write login configuration file. Defaults to
        "kubectl-anthos-config.yaml".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha anthos create-login-config

        $ gcloud beta anthos create-login-config
```

### gcloud beta anthos create-login-config

```text
NAME
    gcloud beta anthos create-login-config - generates a login configuration
        file

SYNOPSIS
    gcloud beta anthos create-login-config --kubeconfig=KUBECONFIG
        [--merge-from=MERGE_FROM] [--output=OUTPUT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos create-login-config

```text
NAME
    gcloud alpha anthos create-login-config - generates a login configuration
        file

SYNOPSIS
    gcloud alpha anthos create-login-config --kubeconfig=KUBECONFIG
        [--merge-from=MERGE_FROM] [--output=OUTPUT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud anthos create-login-config` | `--kubeconfig=KUBECONFIG` | REQUIRED FLAGS | Specifies the input kubeconfig file to access user cluster for login configuration data. |
| `gcloud anthos create-login-config` | `--merge-from=MERGE_FROM` | OPTIONAL FLAGS | Specifies the file path of an existing login configuration file to merge with. |
| `gcloud anthos create-login-config` | `--output=OUTPUT` | OPTIONAL FLAGS | Destination to write login configuration file. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-login-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/anthos/create-login-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
