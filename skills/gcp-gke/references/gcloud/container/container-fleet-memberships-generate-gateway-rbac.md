---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/generate-gateway-rbac
---

# gcloud container fleet memberships generate-gateway-rbac

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet memberships generate-gateway-rbac

Adapted (not in the official docs): in this help text, the `generate-gateway-rbac` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships generate-gateway-rbac - generate RBAC
        policy files for connected clusters by the user

SYNOPSIS
    gcloud container fleet memberships generate-gateway-rbac
        (--anthos-support | --groups=GROUPS | --users=USERS) [--apply]
        [--context=CONTEXT] [--kubeconfig=KUBECONFIG] [--membership=MEMBERSHIP]
        [--rbac-output-file=RBAC_OUTPUT_FILE] [--revoke] [--role=ROLE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud container fleet memberships generate-gateway-rbac generates RBAC
    policies to be used by Connect Gateway API.

    Upon success, this command will write the output RBAC policy to the
    designated local file in dry run mode.

    Override RBAC policy: Y to override previous RBAC policy, N to stop. If
    overriding the --role, Y will clean up the previous RBAC policy and then
    apply the new one.

EXAMPLES
    The current implementation supports multiple modes:

    Dry run mode to generate the RBAC policy file, and write to local
    directory:

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster \
            --users=foo@example.com,test-acct@test-project.iam.gserviceaccount.com \
            --role=clusterrole/cluster-admin --rbac-output-file=./rbac.yaml \
            --project=PROJECT_ID

    Dry run mode to generate the RBAC policy, and print on screen:

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster \
            --users=foo@example.com,test-acct@test-project.iam.gserviceaccount.com \
            --role=clusterrole/cluster-admin \
            --project=PROJECT_ID

    Anthos support mode, generate the RBAC policy file with read-only
    permission for TSE/Eng to debug customers' clusters:

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster --anthos-support \
            --project=PROJECT_ID

    Apply mode, generate the RBAC policy and apply it to the specified cluster:

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster \
            --users=foo@example.com,test-acct@test-project.iam.gserviceaccount.com \
            --role=clusterrole/cluster-admin --context=my-cluster-context \
            --kubeconfig=/home/user/custom_kubeconfig --apply \
            --project=PROJECT_ID

    Revoke mode, revoke the RBAC policy for the specified users:

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster \
            --users=foo@example.com,test-acct@test-project.iam.gserviceaccount.com \
            --role=clusterrole/cluster-admin --context=my-cluster-context \
            --kubeconfig=/home/user/custom_kubeconfig --revoke \
            --project=PROJECT_ID

    The role to be granted to the users can either be cluster-scoped or
    namespace-scoped. To grant a namespace-scoped role to the users in dry run
    mode, run:

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster \
            --users=foo@example.com,test-acct@test-project.iam.gserviceaccount.com \
            --role=role/mynamespace/namespace-reader \
            --project=PROJECT_ID

    The users provided can be using a Google identity (only email) or using
    external identity providers (starting with
    "principal://iam.googleapis.com"):

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster \
            --users=foo@example.com,principal://iam.googleapis.com/locations/global/workforcePools/pool/subject/user \
            --role=clusterrole/cluster-admin --context=my-cluster-context \
            --kubeconfig=/home/user/custom_kubeconfig --apply \
            --project=PROJECT_ID

    The groups can be provided as a Google identity (only email) or an external
    identity (starting with "principalSet://iam.googleapis.com"):

        $ gcloud container fleet memberships generate-gateway-rbac \
            --membership=my-cluster \
            --groups=group@example.com,principalSet://iam.googleapis.com/locations/global/workforcePools/pool/group/ExampleGroup \
            --role=clusterrole/cluster-admin --context=my-cluster-context \
            --kubeconfig=/home/user/custom_kubeconfig --apply \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --anthos-support
          If specified, this command will generate RBAC policy file for anthos
          support.

       --groups=GROUPS
          Group email address or third-party IAM group principal.

       --users=USERS
          User's email address, service account email address, or third-party
          IAM subject principal.

OPTIONAL FLAGS
     --apply
        If specified, this command will generate RBAC policy and apply to the
        specified cluster.

     --context=CONTEXT
        The cluster context as it appears in the kubeconfig file. You can get
        this value from the command line by running command: kubectl config
        current-context.

     --kubeconfig=KUBECONFIG
        The kubeconfig file containing an entry for the cluster. Defaults to
        $KUBECONFIG if it is set in the environment, otherwise defaults to
        $HOME/.kube/config.

     --membership=MEMBERSHIP
        Membership name to assign RBAC policy with.

     --rbac-output-file=RBAC_OUTPUT_FILE
        If specified, this command will execute in dry run mode and write to
        the file specified with this flag: the generated RBAC policy will not
        be applied to Kubernetes clusters,instead it will be written to the
        designated local file.

     --revoke
        If specified, this command will revoke the RBAC policy for the
        specified users.

     --role=ROLE
        Namespace scoped role or cluster role.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships generate-gateway-rbac

        $ gcloud beta container fleet memberships generate-gateway-rbac
```

### gcloud beta container fleet memberships generate-gateway-rbac

```text
NAME
    gcloud beta container fleet memberships generate-gateway-rbac - generate
        RBAC policy files for connected clusters by the user

SYNOPSIS
    gcloud beta container fleet memberships generate-gateway-rbac
        (--anthos-support | --groups=GROUPS | --users=USERS) [--apply]
        [--context=CONTEXT] [--kubeconfig=KUBECONFIG] [--membership=MEMBERSHIP]
        [--rbac-output-file=RBAC_OUTPUT_FILE] [--revoke] [--role=ROLE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships generate-gateway-rbac

```text
NAME
    gcloud alpha container fleet memberships generate-gateway-rbac - generate
        RBAC policy files for connected clusters by the user

SYNOPSIS
    gcloud alpha container fleet memberships generate-gateway-rbac
        (--anthos-support | --groups=GROUPS | --users=USERS) [--apply]
        [--context=CONTEXT] [--kubeconfig=KUBECONFIG] [--membership=MEMBERSHIP]
        [--rbac-output-file=RBAC_OUTPUT_FILE] [--revoke] [--role=ROLE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet memberships generate-gateway-rbac` | `--anthos-support` | REQUIRED FLAGS | If specified, this command will generate RBAC policy file for anthos support. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--groups=GROUPS` | REQUIRED FLAGS | Group email address or third-party IAM group principal. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--users=USERS` | REQUIRED FLAGS | User's email address, service account email address, or third-party IAM subject principal. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--apply` | OPTIONAL FLAGS | If specified, this command will generate RBAC policy and apply to the specified cluster. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--context=CONTEXT` | OPTIONAL FLAGS | The cluster context as it appears in the kubeconfig file. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--kubeconfig=KUBECONFIG` | OPTIONAL FLAGS | The kubeconfig file containing an entry for the cluster. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--membership=MEMBERSHIP` | OPTIONAL FLAGS | Membership name to assign RBAC policy with. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--rbac-output-file=RBAC_OUTPUT_FILE` | OPTIONAL FLAGS | If specified, this command will execute in dry run mode and write to the file specified with this flag: the generated RBAC policy will not be applied to Kubernetes clusters,instead it will be written to the designated local file. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--revoke` | OPTIONAL FLAGS | If specified, this command will revoke the RBAC policy for the specified users. |
| `gcloud container fleet memberships generate-gateway-rbac` | `--role=ROLE` | OPTIONAL FLAGS | Namespace scoped role or cluster role. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `generate-gateway-rbac` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/generate-gateway-rbac (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
