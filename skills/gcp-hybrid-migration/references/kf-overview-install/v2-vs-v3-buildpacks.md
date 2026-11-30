---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/v2-vs-v3-buildpacks
---

# V2 vs V3 buildpacks in Kf

A buildpack converts source code into an executable and delivers a simple, reliable and repeatable way to create containers. Kf (2.11 documentation) supports both V2 and V3 buildpacks, and the Stack you choose at push time decides which one the build pipeline uses.

## Signature / Usage

### View Stacks

When pushing an App, the build pipeline determines the buildpack from the selected Stack (the `--stack` flag or the manifest). Target a Space, then list the Stacks (the output shows both V2 and V3 Stacks):

```bash
kf target -s myspace
```

```bash
kf stacks
```

### Configure Stacks

The Stack configuration is updated by editing the `kfsystem` Custom Resource:

```bash
kubectl edit kfsystem kfsystem
```

The examples show only the entries they add. In `kubectl edit`, the list you save is the whole list, so keep the stacks and buildpacks that are already in `spaceStacksV3`, `spaceBuildpacksV2` and `spaceStacksV2` (for example `org.cloudfoundry.stacks.cflinuxfs3`, as [customizing-buildpacks.md](./customizing-buildpacks.md) does) and add the new entries to them.

This example sets the Google Cloud buildpacks as a V3 Stack:

```yaml
spec:
  kf:
    config:
      spaceStacksV3:
      - name: google
        description: Google buildpacks (https://github.com/GoogleCloudPlatform/buildpacks)
        buildImage: gcr.io/buildpacks/builder:v1
        runImage: gcr.io/buildpacks/gcp/run:v1
```

Push with the new Stack:

```bash
kf push myapp --stack google
```

This example configures the Ruby V2 buildpack and sets the build pipeline defaults to V2 Stacks:

```yaml
spec:
  kf:
    config:
      spaceDefaultToV3Stack: false
      spaceBuildpacksV2:
      - name: ruby_buildpack
        url: https://github.com/cloudfoundry/ruby-buildpack
      spaceStacksV2:
      - name: cflinuxfs3
        image: cloudfoundry/cflinuxfs3@sha256:5219e9e30000e43e5da17906581127b38fa6417f297f522e332a801e737928f5
```

### V2 to V3 buildpack migration (experimental)

Option 1: build Apps made with standard V2 buildpacks with the `kf-v2-to-v3-shim` stack, which detects the runtime with the wrapped V2 buildpacks:

```bash
kf push myapp --stack kf-v2-to-v3-shim
```

Option 2: wrap a custom V2 buildpack as a V3 buildpack (it can then be used anywhere V3 buildpacks are available, for example to create a builder):

Adapted (not in the official docs): the image `gcr.io/your-project/v2-go-buildpack` is replaced by an Artifact Registry path (`LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE`).

```bash
kf wrap-v2-buildpack LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/v2-go-buildpack https://github.com/cloudfoundry/go-buildpack --publish
```

## Options / Props

### V2 vs V3

| | V2 buildpacks | V3 buildpacks |
|---|---|---|
| Source | Legacy buildpack superseded by V3; lifecycle binaries and buildpacks are downloaded from their git URLs; Kf runs each with the `lifecycle` CLI | CNCF project with a spec, the `pack` CLI and a growing community; Google Cloud also has its own buildpacks |
| Pros | Ready out of the box without pipeline or code changes | Google supported builder and run image; works with Google Cloud products like Cloud Build; growing community and buildpack registry |
| Cons | Weaker performance and reliability (more IO in the Kf build pipeline); fewer community resources; Kf only supports OSS git repos | May require code or process updates (for example the Java buildpack requires source code while the V2 buildpack requires a jar file); newer, may need additional validation with community buildpacks |

### V3 images

| Image | Purpose |
|-------|---------|
| Builder image | Used while source code is built into a runnable container; has the `detect` scripts and other utilities. Stored in a container registry that the Kf build pipeline can access |
| Run image | The base image the container is built on, which runs when the App executes |

### Buildpacks supported by the `kf-v2-to-v3-shim` stack

| Buildpack | Git Repository |
|-----------|----------------|
| `java_buildpack` | https://github.com/cloudfoundry/java-buildpack |
| `dotnet_core_buildpack` | https://github.com/cloudfoundry/dotnet-core-buildpack |
| `nodejs_buildpack` | https://github.com/cloudfoundry/nodejs-buildpack |
| `go_buildpack` | https://github.com/cloudfoundry/go-buildpack |
| `python_buildpack` | https://github.com/cloudfoundry/python-buildpack |
| `binary_buildpack` | https://github.com/cloudfoundry/binary-buildpack |
| `nginx_buildpack` | https://github.com/cloudfoundry/nginx-buildpack |

## Notes

- The V2 to V3 migration feature is currently experimental and subject to change. The V3 buildpacks in the shim stack do not contain the V2 buildpack binaries; the V2 buildpack is downloaded from its git repository at App build time (`kf push`), and V3 detection delegates to the downloaded V2 detection script.
- `kf wrap-v2-buildpack` uses the `go`, `git`, `pack` and `unzip` CLIs transparently; the source recommends Cloud Shell Editor so each is on the path with the correct version.
- Known issues (features that do not yet work with Kf): private container registries for V3 builder images; V3 caching; V2 buildpacks that require git credentials.
- The source also shows the full `kf stacks` output table (V2 `cflinuxfs3`; V3 `kf-v2-to-v3-shim`, `google`, `org.cloudfoundry.stacks.cflinuxfs3`), omitted here. The YAML examples are shown as indented blocks in the source and are reproduced dedented.
- Adapted from the official docs: the source publishes the wrapped buildpack with `kf wrap-v2-buildpack gcr.io/your-project/v2-go-buildpack https://github.com/cloudfoundry/go-buildpack --publish`, but "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr). A `gcr.io` path works only through an Artifact Registry gcr.io repository (Artifact Registry Create-on-push Writer: "Create gcr.io repositories when you push to `gcr.io` URLs.", https://docs.cloud.google.com/artifact-registry/docs/access-control, `gcp-devops`). The example uses the Artifact Registry Docker path `LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE` (https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling, `gcp-devops`). Not confirmed: the `kf wrap-v2-buildpack` CLI reference was not checked; the command is otherwise the source's.
- Adapted from the official docs: the source shows the `spaceStacksV3`, `spaceBuildpacksV2` and `spaceStacksV2` examples without saying that the saved list replaces the existing one; the text says to keep the existing entries, as the customizing buildpacks example keeps `org.cloudfoundry.stacks.cflinuxfs3` (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/customizing-buildpacks).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/v2-vs-v3-buildpacks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [buildpacks-getting-started.md](./buildpacks-getting-started.md)
- [customizing-buildpacks.md](./customizing-buildpacks.md)
