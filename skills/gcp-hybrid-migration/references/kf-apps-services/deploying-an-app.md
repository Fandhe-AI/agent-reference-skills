---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-an-app
---

# Deploying an app with kf push (Kf 2.11)

When you push an app with `kf push`, Kf uses three lifecycles to turn source code into something that handles traffic: source code upload, build and run. The Kf CLI packages the directory into a source container, the build is a Tekton `TaskRun`, and the run lifecycle creates a Kubernetes Deployment.

## Signature / Usage

### Ignore files during push

Create a `.kfignore` (or `.cfignore`) text file in the base directory of the app (next to the manifest file) with a newline delimited list of files and directories that must not be published in the source container. Kf supports [gitignore](https://git-scm.com/docs/gitignore) style syntax.

```text
bin
.idea
```

This tells the Kf CLI not to include anything in the `bin` or `.idea` directories.

## Options / Props

### Lifecycles

| Lifecycle | What happens |
|---|---|
| Source code upload | `kf push` packages the current directory (or `--path/-p`) into a container (the source container) and publishes it to the container registry configured for the Space. The CLI then creates an `App` type in Kubernetes with the source image and the configuration from the App manifest and push flags. |
| Build | Handled by a Tekton `TaskRun`; the Tekton Task depends on the push flags. Kf tracks each `TaskRun` as a Build. If a Build succeeds, the resulting container image is deployed by the Run lifecycle. |
| Run | Takes a container image and creates a Kubernetes Deployment. It also creates Istio Virtual Services and Kubernetes Secrets. |

### Tekton Tasks used for builds

| Task |
|---|
| `buildpackv2` |
| `buildpackv3` |
| `kaniko` |

### Push timeout environment variables

| Variable | Description |
|---|---|
| `KF_STARTUP_TIMEOUT` | Parsed as a golang style duration (for example `15m`, `1h`) to time out the CLI while pushing apps. |
| `CF_STARTUP_TIMEOUT` | Same as `KF_STARTUP_TIMEOUT`. |

## Notes

- If neither push timeout variable is set, the push timeout defaults to 15 minutes.
- More information about build and run is on the Kf "Build runtime" page of the 2.11 documentation: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/build-runtime (outside this category).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-an-app (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manifest.md](./manifest.md)
- [app-runtime.md](./app-runtime.md)
- [../kf-overview-install/quickstart.md](../kf-overview-install/quickstart.md)
