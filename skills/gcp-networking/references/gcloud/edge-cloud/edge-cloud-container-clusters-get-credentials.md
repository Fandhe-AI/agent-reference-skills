---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/container/clusters/get-credentials
---

# gcloud edge-cloud container clusters get-credentials

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cloud container clusters get-credentials

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud container clusters get-credentials - get credentials of
        an edge-container cluster

SYNOPSIS
    gcloud edge-cloud container clusters get-credentials
        (CLUSTER : --location=LOCATION)
        [--auth-provider-cmd-path=AUTH_PROVIDER_CMD_PATH]
        [--offline-credential] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Fetch credentials for a running Edge Container cluster. This command
    updates a kubeconfig file with appropriate credentials and endpoint
    information to point kubectl at a specific Edge Container cluster. By
    default, credentials are written to HOME/.kube/config. You can provide an
    alternate path by setting the KUBECONFIG environment variable. If
    KUBECONFIG contains multiple paths, the first one is used. This command
    enables switching to a specific cluster, when working with multiple
    clusters. It can also be used to access a previously created cluster from a
    new workstation. The command will configure kubectl to automatically
    refresh its credentials using the same identity as the gcloud command-line
    tool. See https://cloud.google.com/kubernetes-engine/docs/kubectl for
    kubectl documentation.

EXAMPLES
    To get credentials of a cluster named my-cluster managed in location
    us-west1, run:

        $ gcloud edge-cloud container clusters get-credentials my-cluster \
            --location=us-west1

POSITIONAL ARGUMENTS
     Cluster resource - Edge Container cluster to get credentials. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the cluster.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --auth-provider-cmd-path=AUTH_PROVIDER_CMD_PATH
        Path to the gcloud executable for the auth provider field in
        kubeconfig.

     --offline-credential
        Once specified, an offline credential will be generated for the
        cluster.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud container clusters get-credentials
```

### gcloud alpha edge-cloud container clusters get-credentials

```text
NAME
    gcloud alpha edge-cloud container clusters get-credentials - get
        credentials of an edge-container cluster

SYNOPSIS
    gcloud alpha edge-cloud container clusters get-credentials
        (CLUSTER : --location=LOCATION)
        [--auth-provider-cmd-path=AUTH_PROVIDER_CMD_PATH]
        [--offline-credential] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cloud container clusters get-credentials` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud edge-cloud container clusters get-credentials` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the cluster. |
| `gcloud edge-cloud container clusters get-credentials` | `--auth-provider-cmd-path=AUTH_PROVIDER_CMD_PATH` | FLAGS | Path to the gcloud executable for the auth provider field in kubeconfig. |
| `gcloud edge-cloud container clusters get-credentials` | `--offline-credential` | FLAGS | Once specified, an offline credential will be generated for the cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the help puts the `gcloud edge-cloud container clusters get-credentials` example on the same line as the sentence before it ("... run:        $ gcloud edge-cloud container clusters get-credentials ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/container/clusters/get-credentials (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
