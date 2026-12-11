---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/get-credentials
---

# gcloud container fleet memberships get-credentials

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet memberships get-credentials

Adapted (not in the official docs): in this help text, the `get-credentials` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships get-credentials - fetch credentials for
        a fleet-registered cluster to be used in Connect Gateway

SYNOPSIS
    gcloud container fleet memberships get-credentials
        (MEMBERSHIP_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud container fleet memberships get-credentials updates the kubeconfig
    file with the appropriate credentials and endpoint information to send
    kubectl commands to a fleet-registered and -connected cluster through the
    Connect Gateway service.

    It takes a project, passed through by set defaults or flags. By default,
    credentials are written to $HOME/.kube/config. You can provide an alternate
    path by setting the KUBECONFIG environment variable. If KUBECONFIG contains
    multiple paths, the first one is used.

    Upon success, this command will switch the current context to the target
    cluster if other contexts are already present in the kubeconfig file.

    To force the use of Application Default Credentials (ADC) for
    authentication, you can set the
    container/use_application_default_credentials property to true:

        $ gcloud config set container/use_application_default_credentials \
            true

EXAMPLES
    Get the Gateway kubeconfig for a globally registered cluster:

        $ gcloud container fleet memberships get-credentials my-cluster \
            --location=LOCATION
        $ gcloud container fleet memberships get-credentials my-cluster \
            --location=global

    Get the Gateway kubeconfig for a cluster registered in us-central1:

        $ gcloud container fleet memberships get-credentials my-cluster \
            --location=us-central1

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
          specified, attempts to automatically choose the correct region.

          To set the location attribute:
          + provide the argument MEMBERSHIP_NAME on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships get-credentials

        $ gcloud beta container fleet memberships get-credentials
```

### gcloud beta container fleet memberships get-credentials

```text
NAME
    gcloud beta container fleet memberships get-credentials - fetch credentials
        for a fleet-registered cluster to be used in Connect Gateway

SYNOPSIS
    gcloud beta container fleet memberships get-credentials
        (MEMBERSHIP_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships get-credentials

```text
NAME
    gcloud alpha container fleet memberships get-credentials - fetch
        credentials for a fleet-registered cluster to be used in Connect
        Gateway

SYNOPSIS
    gcloud alpha container fleet memberships get-credentials
        (MEMBERSHIP_NAME : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet memberships get-credentials` | `MEMBERSHIP_NAME` | POSITIONAL ARGUMENTS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud container fleet memberships get-credentials` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the membership resource, e.g. us-central1. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/get-credentials (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
