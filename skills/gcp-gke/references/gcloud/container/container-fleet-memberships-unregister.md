---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/unregister
---

# gcloud container fleet memberships unregister

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet memberships unregister

Adapted (not in the official docs): in this help text, the `unregister` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MEMBERSHIP_NAME_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships unregister - unregister a cluster from a
        fleet

SYNOPSIS
    gcloud container fleet memberships unregister
        (MEMBERSHIP_NAME : --location=LOCATION)
        (--gke-cluster=LOCATION/CLUSTER_NAME | --gke-uri=GKE_URI
          | [--context=CONTEXT : --kubeconfig=KUBECONFIG])
        [--uninstall-connect-agent] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command unregisters a cluster with the fleet by:

        1. Deleting the Fleet Membership resource for this cluster (a.k.a
           `gcloud container fleet memberships delete`).
        2. Removing the corresponding in-cluster Kubernetes Resources that make the
           cluster exclusive to one fleet (a.k.a `kubectl delete memberships
           membership`).
        3. [Optional for GKE cluster] Uninstalling the Connect agent from this
           cluster (a.k.a `kubectl delete on the gke-connect namespace`).

    The unregister command makes additional internal checks to ensure that all
    three steps can be safely done to properly clean-up in-Fleet and in-cluster
    resources.

    To unregister a GKE cluster use --gke-cluster or --gke-uri flag (no
    --kubeconfig flag is required).

    To unregister a third-party cluster use --context flag (with an optional
    --kubeconfig`s flag).

    To only delete the Fleet Membership resource, consider using the command:
    gcloud container fleet memberships delete. This command is intended to
    delete stale Fleet Membership resources as doing so on a fully registered
    cluster will skip some of the steps above and orphan in-cluster resources
    and agent connections to Google.

EXAMPLES
    Unregister a third-party cluster referenced from a specific kubeconfig
    file:

        $ gcloud container fleet memberships unregister MEMBERSHIP_NAME_ID \
            --context=my-cluster-context \
            --kubeconfig=/home/user/custom_kubeconfig \
            --project=PROJECT_ID \
            --location=LOCATION

    Unregister a third-party cluster referenced from the default kubeconfig
    file:

        $ gcloud container fleet memberships unregister MEMBERSHIP_NAME_ID \
            --context=my-cluster-context \
            --project=PROJECT_ID \
            --location=LOCATION

    Unregister a GKE cluster referenced from a GKE URI:

        $ gcloud container fleet memberships unregister MEMBERSHIP_NAME_ID \
            --gke-uri=my-cluster-gke-uri \
            --project=PROJECT_ID \
            --location=LOCATION

    Unregister a GKE cluster referenced from a GKE Cluster location and name:

        $ gcloud container fleet memberships unregister MEMBERSHIP_NAME_ID \
            --gke-cluster=my-cluster-region-or-zone/my-cluster \
            --project=PROJECT_ID \
            --location=LOCATION

    Unregister a GKE cluster and uninstall Connect agent:

        $ gcloud container fleet memberships unregister MEMBERSHIP_NAME_ID \
            --gke-cluster=my-cluster-region-or-zone/my-cluster \
            --uninstall-connect-agent \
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
          The location of the membership resource, e.g. us-central1. If not
          specified, defaults to global.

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
     --uninstall-connect-agent
        If set to True for a GKE cluster, Connect agent will be uninstalled
        from the cluster. No-op for third-party clusters, where Connect agent
        will always be uninstalled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships unregister

        $ gcloud beta container fleet memberships unregister
```

### gcloud beta container fleet memberships unregister

```text
NAME
    gcloud beta container fleet memberships unregister - unregister a cluster
        from a fleet

SYNOPSIS
    gcloud beta container fleet memberships unregister
        (MEMBERSHIP_NAME : --location=LOCATION)
        (--gke-cluster=LOCATION/CLUSTER_NAME | --gke-uri=GKE_URI
          | [--context=CONTEXT : --kubeconfig=KUBECONFIG])
        [--uninstall-connect-agent] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships unregister

```text
NAME
    gcloud alpha container fleet memberships unregister - unregister a cluster
        from a fleet

SYNOPSIS
    gcloud alpha container fleet memberships unregister
        (MEMBERSHIP_NAME : --location=LOCATION)
        (--gke-cluster=LOCATION/CLUSTER_NAME | --gke-uri=GKE_URI
          | [--context=CONTEXT : --kubeconfig=KUBECONFIG])
        [--uninstall-connect-agent] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet memberships unregister` | `MEMBERSHIP_NAME` | POSITIONAL ARGUMENTS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud container fleet memberships unregister` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the membership resource, e.g. us-central1. |
| `gcloud container fleet memberships unregister` | `--gke-cluster=LOCATION/CLUSTER_NAME` | REQUIRED FLAGS | The location/name of the GKE cluster. |
| `gcloud container fleet memberships unregister` | `--gke-uri=GKE_URI` | REQUIRED FLAGS | The URI of a GKE cluster that you want to register to Hub; for example, 'https://container.googleapis.com/v1/projects/my-project/locations/us-central1-a/clusters/my-cluster'. |
| `gcloud container fleet memberships unregister` | `--context=CONTEXT` | REQUIRED FLAGS | The cluster context as it appears in the kubeconfig file. |
| `gcloud container fleet memberships unregister` | `--kubeconfig=KUBECONFIG` | REQUIRED FLAGS | The kubeconfig file containing an entry for the cluster. |
| `gcloud container fleet memberships unregister` | `--uninstall-connect-agent` | OPTIONAL FLAGS | If set to True for a GKE cluster, Connect agent will be uninstalled from the cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `unregister` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MEMBERSHIP_NAME_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/unregister (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
