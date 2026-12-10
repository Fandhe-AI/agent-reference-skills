---
source: https://docs.cloud.google.com/sdk/gcloud/reference/docker
---

# gcloud docker

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud docker

```text
NAME
    gcloud docker - enable Docker CLI access to Google Container Registry

SYNOPSIS
    gcloud docker [--authorize-only, -a] [--docker-host=DOCKER_HOST]
        [--server=SERVER,[SERVER,...], -s SERVER,[SERVER,...];
          default="gcr.io,us.gcr.io,
          eu.gcr.io,asia.gcr.io,staging-k8s.gcr.io,marketplace.gcr.io"]
        [GCLOUD_WIDE_FLAG ...] [-- DOCKER_ARGS ...]

DESCRIPTION
    (DEPRECATED) Enable Docker CLI access to Google Container Registry.

    gcloud docker will not be supported for Docker client versions above 18.03.

    As an alternative, use gcloud auth configure-docker to configure docker to
    use gcloud as a credential helper, then use docker as you would for non-GCR
    registries, e.g. docker pull gcr.io/project-id/my-image. Add
    --verbosity=error to silence this warning: gcloud docker --verbosity=error
    -- pull gcr.io/project-id/my-image.

    See:
    https://cloud.google.com/container-registry/docs/support/deprecation-notices#gcloud-docker

    gcloud docker wraps Docker commands so that gcloud can inject the
    appropriate fresh authentication token into requests that interact with the
    Docker registry.

    All Docker-specific flags are passed through to the underlying docker
    command. A full reference of Docker's command line options available after
    -- can be found here:
    https://docs.docker.com/engine/reference/commandline/cli/. You may also run
    gcloud docker -- --help to view the Docker CLI's help directly.

    Detailed documentation on Container Registry can be found here:
    https://cloud.google.com/container-registry/docs/

EXAMPLES
    To pull the image 'gcr.io/google-containers/pause:1.0' from the docker
    registry, run:

        gcloud docker -- pull gcr.io/google-containers/pause:1.0

    Push the image 'gcr.io/example-org/example-image:latest' to our private
    docker registry.

        gcloud docker -- push gcr.io/example-org/example-image:latest

    Configure authentication, then simply use docker:

        gcloud docker --authorize-only
        docker push gcr.io/example-org/example-image:latest

POSITIONAL ARGUMENTS
     [-- DOCKER_ARGS ...]
        Arguments to pass to Docker.

        The '--' argument must be specified between gcloud specific args on the
        left and DOCKER_ARGS on the right.

FLAGS
     --authorize-only, -a
        Configure Docker authorization only; do not launch the Docker
        command-line.

     --docker-host=DOCKER_HOST
        URL to connect to Docker Daemon. Format: tcp://host:port or
        unix:///path/to/socket.

     --server=SERVER,[SERVER,...], -s SERVER,[SERVER,...]; default="gcr.io,us.gcr.io,eu.gcr.io,asia.gcr.io,staging-k8s.gcr.io,marketplace.gcr.io"
        Address of the Google Cloud Registry.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud docker` | `[-- DOCKER_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments to pass to Docker. |
| `gcloud docker` | `--authorize-only, -a` | FLAGS | Configure Docker authorization only; do not launch the Docker command-line. |
| `gcloud docker` | `--docker-host=DOCKER_HOST` | FLAGS | URL to connect to Docker Daemon. |
| `gcloud docker` | `--server=SERVER,[SERVER,...], -s SERVER,[SERVER,...]` | FLAGS | Address of the Google Cloud Registry. Default: "gcr.io,us.gcr.io,eu.gcr.io,asia.gcr.io,staging-k8s.gcr.io,marketplace.gcr.io". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated: the 593.0.0 help marks `gcloud docker` as deprecated (not supported for Docker client versions above 18.03); use `gcloud auth configure-docker` to set gcloud as a Docker credential helper and run `docker` directly. Container Registry (`gcr.io`), which this command targets, is shut down; current registries are in Artifact Registry.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/docker (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
