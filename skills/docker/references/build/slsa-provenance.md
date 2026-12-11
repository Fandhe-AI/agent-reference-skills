---
source: https://docs.docker.com/build/metadata/attestations/slsa-provenance/
---

# Provenance attestations

Provenance attestations record facts about the build: timestamps, build parameters and environment, version control metadata, source details, and materials (files, scripts) consumed. By default they follow SLSA provenance schema version 1; use `version` to request the older v0.2 schema for tools that require it.

## Signature / Usage

```console
$ docker buildx build --tag <namespace>/<image>:<version> \
    --attest type=provenance,mode=[min,max],version=[v1,v0.2] .
```

Shorthand: `--provenance=true`; with parameters `--provenance=mode=max,version=v0.2`.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `mode` | `min` (default), `max` | Level of detail in the attestation. |
| `version` | `v1` (default), `v0.2` | SLSA provenance schema version. |
| `capture-usage` | `true`, `false` | Include resource usage samples in the attestation (requires `mode=max`). See Capture resource usage below. |

## Notes

### Mode

`min` includes: build timestamps, the frontend used, build materials, source repository and revision, build platform, reproducibility. It excludes values of build arguments, identities of secrets, and rich layer metadata, so it is safe for all builds.

`max` includes everything in `min` plus: the LLB definition of the build, Dockerfile information (including a full base64-encoded copy), and source maps relating build steps to image layers. Prefer `mode=max` when possible for analysis.

Min-mode attestation, SLSA v1, `FROM alpine:latest` (official example):

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "predicateType": "https://slsa.dev/provenance/v1",
  "subject": [
    {
      "name": "pkg:docker/<registry>/<image>@<tag/digest>?platform=<platform>",
      "digest": {
        "sha256": "e8275b2b76280af67e26f068e5d585eb905f8dfd2f1918b3229db98133cb4862"
      }
    }
  ],
  "predicate": {
    "buildDefinition": {
      "buildType": "https://github.com/moby/buildkit/blob/master/docs/attestations/slsa-definitions.md",
      "externalParameters": {
        "configSource": {
          "path": "Dockerfile"
        },
        "request": {
          "frontend": "dockerfile.v0",
          "args": {},
          "locals": [
            {
              "name": "context"
            },
            {
              "name": "dockerfile"
            }
          ]
        }
      },
      "internalParameters": {
        "builderPlatform": "linux/amd64"
      },
      "resolvedDependencies": [
        {
          "uri": "pkg:docker/alpine@latest?platform=linux%2Famd64",
          "digest": {
            "sha256": "8914eb54f968791faf6a8638949e480fef81e697984fba772b3976835194c6d4"
          }
        }
      ]
    },
    "runDetails": {
      "builder": {
        "id": ""
      },
      "metadata": {
        "invocationId": "yirbp1aosi1vqjmi3z6bc75nb",
        "startedOn": "2022-12-08T11:48:59.466513707Z",
        "finishedOn": "2022-12-08T11:49:01.256820297Z",
        "buildkit_reproducible": false,
        "buildkit_completeness": {
          "request": false,
          "resolvedDependencies": false
        },
        "buildkit_metadata": {}
      }
    }
  }
}
```

To generate the older SLSA v0.2 format:

```console
$ docker buildx build --tag <namespace>/<image>:<version> \
    --attest type=provenance,mode=max,version=v0.2 .
```

### Capture resource usage

To include resource usage samples when investigating build performance, set `capture-usage=true` with `mode=max`:

```console
$ docker buildx build --tag <namespace>/<image>:<version> \
    --attest type=provenance,mode=max,capture-usage=true --push .
```

BuildKit records samples for CPU, memory, I/O, and supported network usage. Step samples require Linux with cgroup v2. Pressure metrics require a kernel with `CONFIG_PSI` enabled, and individual fields can be absent when the kernel or cgroup controllers don't provide them.

Step samples appear in `resourceUsage` within the build definition. System samples appear in `runDetails.metadata.buildkit_metadata.sysUsage` for SLSA v1. Build history records capture usage automatically; the option controls its inclusion in exported provenance.

### Inspecting Provenance

All provenance data is under `.Provenance`:

```console
$ docker buildx imagetools inspect <namespace>/<image>:<version> \
    --format "{{ json .Provenance.SLSA }}"
{
  "buildDefinition": {
    "buildType": "https://github.com/moby/buildkit/blob/master/docs/attestations/slsa-definitions.md",
    ...
  },
  ...
}
$ docker buildx imagetools inspect <namespace>/<image>:<version> \
    --format '{{ range .Provenance.SLSA.runDetails.metadata.buildkit_metadata.source.infos }}{{ if eq .filename "Dockerfile" }}{{ .data }}{{ end }}{{ end }}' | base64 -d
FROM alpine:latest
```

The second extracts the full Dockerfile source from SLSA v1 `mode=max` provenance.

### Other notes

- `mode=max` exposes the values of build arguments. If you misuse build arguments to pass credentials or tokens, refactor to secret mounts, which never leak into provenance attestations.
- The max-mode official example additionally includes `internalParameters.buildConfig.llbDefinition`, `buildkit_metadata.source` `infos` (with the base64 Dockerfile `data`), and a `layers` map; those blocks are not reproduced here.
- Migration (SLSA v0.2 → v1 default): the official page previously showed v0.2 output (`predicateType` `https://slsa.dev/provenance/v0.2`, `materials`, `invocation`, `metadata`) and listed `version=v1` as optional; at the 2026-12-10 retrieval the default is v1 (`https://slsa.dev/provenance/v1`, `buildDefinition` / `runDetails`). Inspecting with the v0.2 path `.Provenance.SLSA.metadata["https://mobyproject.org/buildkit@v1#metadata"]` applies only to `version=v0.2` output.
- Source: https://docs.docker.com/build/metadata/attestations/slsa-provenance/ (docker/docs @ ae91be2, retrieved 2026-12-10 JST)

## Related

- [Build attestations](./attestations.md)
- [SBOM attestations](./sbom.md)
- [Build secrets](./secrets.md)
