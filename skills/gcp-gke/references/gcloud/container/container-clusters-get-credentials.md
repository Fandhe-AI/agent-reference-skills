---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/get-credentials
---

# gcloud container clusters get-credentials

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container clusters get-credentials

```text
NAME
    gcloud container clusters get-credentials - fetch credentials for a running
        cluster

SYNOPSIS
    gcloud container clusters get-credentials NAME [--dns-endpoint]
        [--internal-ip]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud container clusters get-credentials updates a kubeconfig file with
    appropriate credentials and endpoint information to point kubectl at a
    specific cluster in Google Kubernetes Engine.

    It takes a project and a zone as parameters, passed through by set defaults
    or flags. By default, credentials are written to HOME/.kube/config. You can
    provide an alternate path by setting the KUBECONFIG environment variable.
    If KUBECONFIG contains multiple paths, the first one is used.

    This command enables switching to a specific cluster, when working with
    multiple clusters. It can also be used to access a previously created
    cluster from a new workstation.

    By default, gcloud container clusters get-credentials will configure
    kubectl to automatically refresh its credentials using the same identity as
    gcloud. If you are running kubectl as part of an application, it is
    recommended to use application default credentials
    (https://cloud.google.com/docs/authentication/production). To configure a
    kubeconfig file to use application default credentials, set the
    container/use_application_default_credentials Cloud SDK property
    (https://cloud.google.com/sdk/docs/properties) to true before running
    gcloud container clusters get-credentials

    See
    https://cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl
    for kubectl usage with Google Kubernetes Engine and
    https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands for
    available kubectl commands.

EXAMPLES
    To switch to working on your cluster 'sample-cluster', run:

        $ gcloud container clusters get-credentials sample-cluster \
            --location=us-central1-f

POSITIONAL ARGUMENTS
     NAME
        Name of the cluster to get credentials for. Overrides the default
        container/cluster property value for this command invocation.

FLAGS
     --dns-endpoint
        Whether to use the DNS-based endpoint for the cluster address.

     --internal-ip
        Whether to use the internal IP address of the cluster endpoint.

     At most one of these can be specified:

       --location=LOCATION
          Compute zone or region (e.g. us-central1-a or us-central1) for the
          cluster. Overrides the default compute/region or compute/zone value
          for this command invocation. Prefer using this flag over the --region
          or --zone flags.

       --region=REGION
          Compute region (e.g. us-central1) for a regional cluster. Overrides
          the default compute/region property value for this command
          invocation.

       --zone=ZONE, -z ZONE
          Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the
          default compute/zone property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container clusters get-credentials

        $ gcloud beta container clusters get-credentials
```

### gcloud beta container clusters get-credentials

```text
NAME
    gcloud beta container clusters get-credentials - fetch credentials for a
        running cluster

SYNOPSIS
    gcloud beta container clusters get-credentials NAME [--dns-endpoint]
        [--internal-ip]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container clusters get-credentials

```text
NAME
    gcloud alpha container clusters get-credentials - fetch credentials for a
        running cluster

SYNOPSIS
    gcloud alpha container clusters get-credentials NAME [--dns-endpoint]
        [--internal-ip]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container clusters get-credentials` | `NAME` | POSITIONAL ARGUMENTS | Name of the cluster to get credentials for. |
| `gcloud container clusters get-credentials` | `--dns-endpoint` | FLAGS | Whether to use the DNS-based endpoint for the cluster address. |
| `gcloud container clusters get-credentials` | `--internal-ip` | FLAGS | Whether to use the internal IP address of the cluster endpoint. |
| `gcloud container clusters get-credentials` | `--location=LOCATION` | FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container clusters get-credentials` | `--region=REGION` | FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container clusters get-credentials` | `--zone=ZONE, -z ZONE` | FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/get-credentials (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
