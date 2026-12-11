---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/register
---

# gcloud container fleet memberships register

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet memberships register

Adapted (not in the official docs): in this help text, the `register` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships register - register a cluster with a
        fleet

SYNOPSIS
    gcloud container fleet memberships register
        (MEMBERSHIP_NAME : --location=LOCATION)
        (--gke-cluster=LOCATION/CLUSTER_NAME | --gke-uri=GKE_URI
          | [--context=CONTEXT : --kubeconfig=KUBECONFIG])
        [--install-connect-agent] [--internal-ip]
        [--manifest-output-file=MANIFEST_OUTPUT_FILE] [--proxy=PROXY]
        [--read-only]
        [--service-account-key-file=SERVICE_ACCOUNT_KEY_FILE
          | [--enable-workload-identity : --has-private-issuer
          | --public-issuer-url=PUBLIC_ISSUER_URL]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command registers a cluster with the fleet by:

        1. Creating a Fleet Membership resource corresponding to the cluster.
        2. Adding in-cluster Kubernetes Resources that make the cluster exclusive
           to one fleet.
        3. Installing the Connect agent into this cluster (optional for GKE).

    A successful registration implies that the cluster is now exclusive to a
    single Fleet. If the cluster is already registered to another Fleet, the
    registration will not be successful.

    To register a GKE cluster, use --gke-cluster or --gke-uri flag (no
    --kubeconfig flag is required). Connect agent will not be installed by
    default for GKE clusters. To install it, specify --install-connect-agent.
    The default value for --location is the same as the cluster's region or
    zone, can be specified as global.

    Anthos clusters on VMware, bare metal, AWS, and Azure are registered with a
    fleet when the clusters are created. To register Amazon EKS clusters, see
    Attach your EKS cluster
    (https://cloud.google.com/anthos/clusters/docs/multi-cloud/attached/eks/how-to/attach-cluster).
    To regiser Microsoft Azure clusters, see Attach your AKS cluster
    (https://cloud.google.com/anthos/clusters/docs/multi-cloud/attached/aks/how-to/attach-cluster).

    To register a third-party cluster, use --context flag (with an optional
    --kubeconfig flag). Connect agent will always be installed for these
    clusters.

    If Connect agent is to be installed, its authentication needs to be
    configured by --enable-workload-identity or --service-account-key-file. For
    the latter case, the corresponding service account must have been granted
    gkehub.connect permissions. For more information about Connect agent, go
    to:
    https://cloud.google.com/anthos/multicluster-management/connect/overview/

    Rerunning this command against the same cluster with the same
    MEMBERSHIP_NAME and target fleet is successful, and will upgrade the
    Connect agent if it is supposed to be installed and a newer version is
    available. Rerunning with --enable-workload-identity ensures that Workload
    Identity is enabled on the cluster.

EXAMPLES
    Register a non-GKE cluster referenced from a specific kubeconfig file, and
    install the Connect agent:

        $ gcloud container fleet memberships register my-cluster \
            --context=my-cluster-context \
            --kubeconfig=/home/user/custom_kubeconfig \
            --service-account-key-file=/tmp/keyfile.json \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a non-GKE cluster referenced from the default kubeconfig file, and
    install the Connect agent:

        $ gcloud container fleet memberships register my-cluster \
            --context=my-cluster-context \
            --service-account-key-file=/tmp/keyfile.json \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a non-GKE cluster, and install a specific version of the Connect
    agent:

        $ gcloud container fleet memberships register my-cluster \
            --context=my-cluster-context \
            --version=gkeconnect_20190802_02_00 \
            --service-account-key-file=/tmp/keyfile.json \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a non-GKE cluster and output a manifest that can be used to
    install the Connect agent by kubectl:

        $ gcloud container fleet memberships register my-cluster \
            --context=my-cluster-context \
            --manifest-output-file=/tmp/manifest.yaml \
            --service-account-key-file=/tmp/keyfile.json \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a GKE cluster referenced from a GKE URI:

        $ gcloud container fleet memberships register my-cluster \
            --gke-uri=my-cluster-gke-uri \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a GKE cluster referenced from a GKE URI, and install the Connect
    agent using service account key file:

        $ gcloud container fleet memberships register my-cluster \
            --gke-uri=my-cluster-gke-uri --install-connect-agent \
            --service-account-key-file=/tmp/keyfile.json \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a GKE cluster and output a manifest that can be used to install
    the Connect agent by kubectl:

        $ gcloud container fleet memberships register my-cluster \
            --gke-uri=my-cluster-gke-uri --enable-workload-identity \
            --install-connect-agent \
            --manifest-output-file=/tmp/manifest.yaml \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a GKE cluster first, and install the Connect agent later.

        $ gcloud container fleet memberships register my-cluster \
            --gke-cluster=my-cluster-region-or-zone/my-cluster \
            --project=PROJECT_ID \
            --location=LOCATION

        $ gcloud container fleet memberships register my-cluster \
            --gke-cluster=my-cluster-region-or-zone/my-cluster \
            --install-connect-agent --enable-workload-identity \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a GKE cluster, and install a specific version of the Connect
    agent:

        $ gcloud container fleet memberships register my-cluster \
            --gke-cluster=my-cluster-region-or-zone/my-cluster \
            --install-connect-agent --version=20220819-00-00 \
            --service-account-key-file=/tmp/keyfile.json \
            --project=PROJECT_ID \
            --location=LOCATION

    Register a GKE cluster and output a manifest that can be used to install
    the Connect agent:

        $ gcloud container fleet memberships register my-cluster \
            --gke-uri=my-cluster-gke-uri --install-connect-agent \
            --manifest-output-file=/tmp/manifest.yaml \
            --service-account-key-file=/tmp/keyfile.json \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Membership resource - The group of arguments defining a membership. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument MEMBERSHIP_NAME on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MEMBERSHIP_NAME
          ID of the membership or fully qualified identifier for the
          membership.

          To set the membership attribute:
          + provide the argument MEMBERSHIP_NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the membership resource, e.g. us-central1. If not
          specified, defaults to global. Not supported for GKE clusters, whose
          membership location will be the location of the cluster.

          To set the location attribute:
          + provide the argument MEMBERSHIP_NAME on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

REQUIRED FLAGS
     Cluster identifier.

     Exactly one of these must be specified:

       --gke-cluster=LOCATION/CLUSTER_NAME
          The location/name of the GKE cluster. The location can be a zone or a
          region for e.g us-central1-a/my-cluster.

       --gke-uri=GKE_URI
          The URI of a GKE cluster that you want to register to Hub; for
          example,
          'https://container.googleapis.com/v1/projects/my-project/locations/us-central1-a/clusters/my-cluster'.
          To obtain the URI, you can run 'gcloud container clusters list
          --uri'. Note that this should only be provided if the cluster being
          registered is a GKE cluster. The service will validate the provided
          URI to confirm that it maps to a valid GKE cluster."

       Or at least one of these can be specified:

         Non-GKE cluster identifier.

         --context=CONTEXT
            The cluster context as it appears in the kubeconfig file. You can
            get this value from the command line by running command: kubectl
            config current-context.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --kubeconfig=KUBECONFIG
            The kubeconfig file containing an entry for the cluster. Defaults
            to $KUBECONFIG if it is set in the environment, otherwise defaults
            to $HOME/.kube/config.

OPTIONAL FLAGS
     --install-connect-agent
        If set to True for a GKE cluster, Connect agent will be installed in
        the cluster. No-op for Non-GKE clusters, where Connect agent will
        always be installed unless --no-install-connect-agent is specified.

     --internal-ip
        Whether to use the internal IP address of the cluster endpoint.

     --manifest-output-file=MANIFEST_OUTPUT_FILE
        The full path of the file into which the Connect agent installation
        manifest should be stored. If this option is provided, then the
        manifest will be written to this file and will not be deployed into the
        cluster by gcloud, and it will need to be deployed manually.

     --proxy=PROXY
        The proxy address in the format of http[s]://{hostname}. The proxy must
        support the HTTP CONNECT method in order for this connection to
        succeed.

     --read-only
        Register the cluster with a READ_ONLY membership type. A READ_ONLY
        membership supports only read-only features i.e. can view cluster
        information but no mutating operations.

     At most one of these can be specified:

       --service-account-key-file=SERVICE_ACCOUNT_KEY_FILE
          The JSON file of a Google Cloud service account private key. This
          service account key is stored as a secret named creds-gcp in
          gke-connect namespace. To update the creds-gcp secret in gke-connect
          namespace with a new service account key file, run the following
          command:

          kubectl delete secret creds-gcp -n gke-connect

          kubectl create secret generic creds-gcp -n gke-connect
          --from-file=creds-gcp.json=/path/to/file

       Or at least one of these can be specified:

         Workload Identity

         --enable-workload-identity
            Enable Workload Identity when registering the cluster with a fleet.
            Ensure that GKE Workload Identity is enabled on your GKE cluster,
            it is a requirement for using Workload Identity with memberships.
            Refer to the Enable GKE Workload Identity section in
            https://cloud.google.com/kubernetes-engine/docs/how-to/workload-identity#enable
            --service_account_key_file flag should not be set if this is set.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         At most one of these can be specified:

           --has-private-issuer
              Set to true for clusters where no publicly-routable OIDC
              discovery endpoint for the Kubernetes service account token
              issuer exists.

              When set to true, the gcloud command-line tool will read the
              private issuer URL and JSON Web Key Set (JWKS) (public keys) for
              validating service account tokens from the cluster's API server
              and upload both when creating the Membership. Google Cloud
              Platform will then use the JWKS, instead of a public OIDC
              endpoint, to validate service account tokens issued by this
              cluster. Note the JWKS establishes the uniqueness of issuers in
              this configuration, but issuer claims in tokens are still
              compared to the issuer URL associated with the Membership when
              validating tokens.

              Note the cluster's OIDC discovery endpoints (KUBE-API-ADDRESS
              (https://)/.well-known/openid-configuration and KUBE-API-ADDRESS
              (https://)/openid/v1/jwks) must still be network-accessible to
              the gcloud client running this command.

           --public-issuer-url=PUBLIC_ISSUER_URL
              Skip auto-discovery and register the cluster with this issuer
              URL. Use this option when the OpenID Provider Configuration and
              associated JSON Web Key Set for validating the cluster's service
              account JWTs are served at a public endpoint different from the
              cluster API server. Requires --enable-workload-identity.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships register

        $ gcloud beta container fleet memberships register
```

### gcloud beta container fleet memberships register

```text
NAME
    gcloud beta container fleet memberships register - register a cluster with
        a fleet

SYNOPSIS
    gcloud beta container fleet memberships register
        (MEMBERSHIP_NAME : --location=LOCATION)
        (--gke-cluster=LOCATION/CLUSTER_NAME | --gke-uri=GKE_URI
          | [--context=CONTEXT : --kubeconfig=KUBECONFIG])
        [--install-connect-agent] [--internal-ip]
        [--manifest-output-file=MANIFEST_OUTPUT_FILE] [--proxy=PROXY]
        [--read-only]
        [--service-account-key-file=SERVICE_ACCOUNT_KEY_FILE
          | [--enable-workload-identity : --has-private-issuer
          | --public-issuer-url=PUBLIC_ISSUER_URL]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships register

```text
NAME
    gcloud alpha container fleet memberships register - register a cluster with
        a fleet

SYNOPSIS
    gcloud alpha container fleet memberships register
        (MEMBERSHIP_NAME : --location=LOCATION)
        (--gke-cluster=LOCATION/CLUSTER_NAME | --gke-uri=GKE_URI
          | [--context=CONTEXT : --kubeconfig=KUBECONFIG])
        [--install-connect-agent] [--internal-ip]
        [--manifest-output-file=MANIFEST_OUTPUT_FILE] [--proxy=PROXY]
        [--read-only]
        [--service-account-key-file=SERVICE_ACCOUNT_KEY_FILE
          | [--enable-workload-identity : --has-private-issuer
          | --public-issuer-url=PUBLIC_ISSUER_URL]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet memberships register` | `MEMBERSHIP_NAME` | POSITIONAL ARGUMENTS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud container fleet memberships register` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the membership resource, e.g. us-central1. |
| `gcloud container fleet memberships register` | `--gke-cluster=LOCATION/CLUSTER_NAME` | REQUIRED FLAGS | The location/name of the GKE cluster. |
| `gcloud container fleet memberships register` | `--gke-uri=GKE_URI` | REQUIRED FLAGS | The URI of a GKE cluster that you want to register to Hub; for example, 'https://container.googleapis.com/v1/projects/my-project/locations/us-central1-a/clusters/my-cluster'. |
| `gcloud container fleet memberships register` | `--context=CONTEXT` | REQUIRED FLAGS | The cluster context as it appears in the kubeconfig file. |
| `gcloud container fleet memberships register` | `--kubeconfig=KUBECONFIG` | REQUIRED FLAGS | The kubeconfig file containing an entry for the cluster. |
| `gcloud container fleet memberships register` | `--install-connect-agent` | OPTIONAL FLAGS | If set to True for a GKE cluster, Connect agent will be installed in the cluster. |
| `gcloud container fleet memberships register` | `--internal-ip` | OPTIONAL FLAGS | Whether to use the internal IP address of the cluster endpoint. |
| `gcloud container fleet memberships register` | `--manifest-output-file=MANIFEST_OUTPUT_FILE` | OPTIONAL FLAGS | The full path of the file into which the Connect agent installation manifest should be stored. |
| `gcloud container fleet memberships register` | `--proxy=PROXY` | OPTIONAL FLAGS | The proxy address in the format of http\[s\]://{hostname}. |
| `gcloud container fleet memberships register` | `--read-only` | OPTIONAL FLAGS | Register the cluster with a READ\_ONLY membership type. |
| `gcloud container fleet memberships register` | `--service-account-key-file=SERVICE_ACCOUNT_KEY_FILE` | OPTIONAL FLAGS | The JSON file of a Google Cloud service account private key. |
| `gcloud container fleet memberships register` | `--enable-workload-identity` | OPTIONAL FLAGS | Enable Workload Identity when registering the cluster with a fleet. |
| `gcloud container fleet memberships register` | `--has-private-issuer` | OPTIONAL FLAGS | Set to true for clusters where no publicly-routable OIDC discovery endpoint for the Kubernetes service account token issuer exists. |
| `gcloud container fleet memberships register` | `--public-issuer-url=PUBLIC_ISSUER_URL` | OPTIONAL FLAGS | Skip auto-discovery and register the cluster with this issuer URL. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `register` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/register (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
