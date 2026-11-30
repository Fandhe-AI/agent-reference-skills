---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/customizing-buildpacks
---

# Customize stacks and buildpacks in Kf

Kf turns an application's source code into an executable image with buildpacks. Kf (2.11 documentation) supports buildpacks that conform to both V2 and V3 of the Buildpack API specification. Kf stores its global list of buildpacks and stacks in the `config-defaults` ConfigMap in the `kf` Namespace; modify the buildpacks and stacks properties on the `kfsystem` Custom Resource, and the Kf operator updates the ConfigMap.

## Signature / Usage

### Inspect Space configuration, stacks and buildpacks

Each Space reflects the buildpacks in its status field. See the full Space configuration (output shown in the source; it lists `Buildpacks V2`, `Stacks V2` and `Stacks V3` under `Build Config`):

```bash
kf space buildpack-docs
```

List the stacks:

```text
kf stacks
Getting stacks in Space: buildpack-docs
Version  Name                                Build Image                  Run Image                  Description
V2       cflinuxfs3                          cloudfoundry/cflinuxfs3      cloudfoundry/cflinuxfs3
V3       org.cloudfoundry.stacks.cflinuxfs3  cloudfoundry/cnb:cflinuxfs3  cloudfoundry/run:full-cnb  A large Cloud Foundry stack based on Ubuntu 18.04
```

Because V3 build images already have their buildpacks built in, use `kf buildpacks` to get the list:

```bash
kf buildpacks
```

### Use a third-party builder image

A list of published CNB stacks is available from the Buildpack CLI `pack`; `pack suggest-stacks` prints the community stacks (heroku-18, io.buildpacks.stacks.bionic, org.cloudfoundry.stacks.cflinuxfs3, org.cloudfoundry.stacks.tiny):

```bash
pack suggest-stacks
```

To use the stack published by Heroku, edit the `kfsystem` Custom Resource and add an entry to the `spaceStacksV3` list under `spec.kf.config`:

```bash
kubectl edit kfsystem kfsystem
```

Adapted (not in the official docs): the stacks are written as a YAML list under `spec.kf.config`, the form the V2 vs V3 buildpacks page ([v2-vs-v3-buildpacks.md](./v2-vs-v3-buildpacks.md)) uses for the `kfsystem` resource, instead of the `spaceStacksV3: |` string.

```yaml
spec:
  kf:
    config:
      spaceStacksV3:
      - name: org.cloudfoundry.stacks.cflinuxfs3
        description: A large Cloud Foundry stack based on Ubuntu 18.04
        buildImage: cloudfoundry/cnb:cflinuxfs3
        runImage: cloudfoundry/run:full-cnb
      - name: heroku-18
        description: The official Heroku stack based on Ubuntu 18.04
        buildImage: heroku/pack:18-build
        runImage: heroku/pack:18
```

Then run `kf stacks` again; the output lists the `heroku-18` V3 stack with build image `heroku/pack:18-build` and run image `heroku/pack:18`.

### Create your own builder image

Use the [Buildpack CLI `pack`](https://buildpacks.io/docs/install-pack/) (see its [Working with builders using `create-builder`](https://buildpacks.io/docs/using-pack/working-with-builders/) documentation) to create your own builder image. After it is created, push it to a container registry and add it to the `kfsystem` Custom Resource.

### Set a default stack

Apps get a default stack if one is not supplied in their manifest: the first stack in the V2 or V3 stacks list. Unless overridden, a V2 stack is chosen for compatibility with Cloud Foundry. To force a V3 stack, set `spaceDefaultToV3Stack` in the `kfsystem` Custom Resource (it updates the corresponding field in the `config-defaults` ConfigMap):

```bash
kubectl edit kfsystem kfsystem
```

Adapted (not in the official docs): the field is written under `spec.kf.config` as the boolean `true`, the form the V2 vs V3 buildpacks page ([v2-vs-v3-buildpacks.md](./v2-vs-v3-buildpacks.md)) uses (`spaceDefaultToV3Stack: false`), instead of the string `"true"`.

```yaml
spec:
  kf:
    config:
      spaceDefaultToV3Stack: true
```

## Options / Props

### Default stack resolution

Per-Space override: set `spec.buildConfig.defaultToV3Stack` to `true` or `false`; if unset, the value from the `config-defaults` ConfigMap is used.

| `config-defaults` value for `spaceDefaultToV3Stack` | Space's `spec.buildConfig.defaultToV3Stack` | Default stack |
|---|---|---|
| *unset* | *unset* | V2 |
| `"false"` | *unset* | V2 |
| `"true"` | *unset* | V3 |
| *any* | `false` | V2 |
| *any* | `true` | V3 |

### V2 vs V3 buildpacks

| | V2 buildpacks | V3 buildpacks |
|---|---|---|
| Alternate names | Cloud Foundry buildpacks | Cloud Native buildpacks (CNB), Builder Images |
| Status | Being replaced | Current |
| Ownership | Cloud Foundry | Buildpacks.io |
| Stack | Shared by builder and runtime | Optionally different for builder and runtime |
| Local development | Not possible | Yes, with the `pack` CLI |
| Custom buildpacks | Available at runtime | Must be built into the builder |

### Buildpack lifecycle

| Step | Cloud Foundry | Kf with buildpacks V2 | Kf with buildpacks V3 |
|------|---------------|-----------------------|-----------------------|
| Source location | BITS service | Container registry | Container registry |
| Buildpack location | BOSH/HTTP | HTTP | Container registry |
| Stack location | BOSH | Container registry | Container registry |
| Result | Droplet (App binary without stack) | Image (Droplet on a stack) | Image |
| Runtime | Droplet glued on top of stack and run | Run produced image | Run produced image |

## Notes

- Kf always produces a full, executable image as a result of its build process; Cloud Foundry produces parts of an executable image at build time and the rest at runtime. Kf follows the full-image model so images can be exported, run locally and inspected statically, for better security and auditing with tools like Binary Authorization, and for reproducible App deployments.
- Corrected from the official docs: the source edits the `kfsystem` Custom Resource with `kubectl edit kfsystem kfsystem` followed by `spaceStacksV3: |` (a block scalar string, the form of a ConfigMap value) and `spaceDefaultToV3Stack: "true"` (a string), with no parent keys. The V2 vs V3 buildpacks page (https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/v2-vs-v3-buildpacks, retrieved 2026-11-30; see [v2-vs-v3-buildpacks.md](./v2-vs-v3-buildpacks.md)) writes the same `kfsystem` settings under `spec.kf.config`, with `spaceStacksV3` as a YAML list and `spaceDefaultToV3Stack: false` as a boolean. Both examples here follow that form; the `kfsystem` CRD schema itself was not inspected. The quoted `"true"` / `"false"` values in the Default stack resolution table describe the `config-defaults` ConfigMap, whose values are strings, and are kept.
- The `kubectl edit` command and the edited content are written in one `bash` block in the source; they are split into a `bash` block and a `yaml` block. The `kf stacks` block mixes the command with its output, so it is tagged `text`. The long outputs of `kf space buildpack-docs`, `kf buildpacks` and `pack suggest-stacks` are omitted (`pack suggest-stacks` output was "as of this writing" in the source).
- Third-party builder images (such as `heroku/pack:18-build`) run your source through code you do not control; the Kf security overview ([security-overview.md](./security-overview.md)) says "Assume that any credentials that you provide can be known by the authors and publishers of the buildpacks you use."
- Next step in the source: deploy an application (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-an-app).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/customizing-buildpacks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [v2-vs-v3-buildpacks.md](./v2-vs-v3-buildpacks.md)
- [buildpacks-getting-started.md](./buildpacks-getting-started.md)
