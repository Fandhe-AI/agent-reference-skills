---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/code/dev
---

# gcloud code dev

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta code dev

Adapted (not in the official docs): in this help text, the `dev` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta code dev - run a Cloud Run service in a local development
        environment

SYNOPSIS
    gcloud beta code dev [SERVICE_CONFIG] [--[no-]allow-secret-manager]
        [--local-port=LOCAL_PORT] [--secrets=[KEY=VALUE,...]] [--source=SOURCE]
        [--no-stop-cluster]
        [--application-default-credential | --service-account=SERVICE_ACCOUNT]
        [--builder=BUILDER | --dockerfile=DOCKERFILE; default="Dockerfile"]
        [--kube-context=KUBE_CONTEXT | --minikube-profile=MINIKUBE_PROFILE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    If building images using a Dockerfile:

        $ gcloud beta code dev --dockerfile=<path_to_dockerfile> \
            --project=PROJECT_ID

    If the Dockerfile is named Dockerfile and is located in the current
    directory, the --dockerfile flag may be omitted:

        $ gcloud beta code dev \
            --project=PROJECT_ID

    To access Google Cloud Platform services with the current user's
    credentials, login to obtain the application default credentials and invoke
    this command with the --application-default-credential flag.

        $ gcloud auth application-default login
        $ gcloud beta code dev --dockerfile=<path_to_dockerfile> \
            --application-default-credential \
            --project=PROJECT_ID
```

### gcloud alpha code dev

```text
NAME
    gcloud alpha code dev - run a Cloud Run service in a local development
        environment

SYNOPSIS
    gcloud alpha code dev [SERVICE_CONFIG] [--[no-]allow-secret-manager]
        [--cloudsql-instances=[CLOUDSQL_INSTANCE,...]] [--cpu=CPU]
        [--image=IMAGE] [--local-port=LOCAL_PORT] [--memory=MEMORY]
        [--minikube-vm-driver=MINIKUBE_VM_DRIVER; default="docker"]
        [--namespace=NAMESPACE] [--secrets=[KEY=VALUE,...]]
        [--service-name=SERVICE_NAME] [--source=SOURCE] [--no-stop-cluster]
        [--application-default-credential | --service-account=SERVICE_ACCOUNT]
        [--builder=BUILDER | --dockerfile=DOCKERFILE; default="Dockerfile"]
        [--env-vars=[KEY=VALUE,...] | --env-vars-file=FILE_PATH]
        [--kube-context=KUBE_CONTEXT | --minikube-profile=MINIKUBE_PROFILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta code dev` | `[SERVICE_CONFIG]` | POSITIONAL ARGUMENTS | service.yaml filename override. |
| `gcloud beta code dev` | `--[no-]allow-secret-manager` | FLAGS | Suppress warnings if secrets need to be pulled from secret manager. |
| `gcloud beta code dev` | `--local-port=LOCAL_PORT` | FLAGS | Local port to which the service connection is forwarded. |
| `gcloud beta code dev` | `--secrets=[KEY=VALUE,...]` | FLAGS | List of key-value pairs to set as secrets. |
| `gcloud beta code dev` | `--source=SOURCE` | FLAGS | The directory containing the source to build. |
| `gcloud beta code dev` | `--stop-cluster` | FLAGS | If running on minikube, stop the minkube profile at the end of the session. |
| `gcloud beta code dev` | `--application-default-credential` | FLAGS | When connecting to Google Cloud Platform services, use the application default credential. |
| `gcloud beta code dev` | `--service-account=SERVICE_ACCOUNT` | FLAGS | When connecting to Google Cloud Platform services, use a service account key. |
| `gcloud beta code dev` | `--builder=BUILDER` | FLAGS | Build with a given Cloud Native Computing Foundation Buildpack builder. |
| `gcloud beta code dev` | `--dockerfile=DOCKERFILE` | FLAGS | Dockerfile for the service image. Default: "Dockerfile". |
| `gcloud beta code dev` | `--kube-context=KUBE_CONTEXT` | FLAGS | Kubernetes context. |
| `gcloud beta code dev` | `--minikube-profile=MINIKUBE_PROFILE` | FLAGS | Minikube profile. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `dev` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` for `gcloud beta code dev`. The `gcloud auth application-default login` example does not take `--project`: it writes the local ADC file, and `--project` does not select which credentials it overwrites, so check the existing ADC (account and quota project) first. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/code/dev (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
