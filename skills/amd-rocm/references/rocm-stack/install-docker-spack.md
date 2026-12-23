# Install via Docker and Spack

Running ROCm workloads in containers with GPU passthrough, and building ROCm components from source with Spack.

## Signature / Usage

Manual GPU passthrough for an arbitrary ROCm image:

```bash
docker run -it --rm \
    --device /dev/kfd \
    --device /dev/dri \
    --security-opt seccomp=unconfined \
    <image>
```

Restrict to specific GPU render nodes:

```bash
docker run --device /dev/kfd \
    --device /dev/dri/renderD128 \
    --device /dev/dri/renderD129 \
    <image>
```

The `docker-compose.yml` equivalent:

```yaml
services:
  myapp:
    image: <image>
    devices:
      - /dev/kfd
      - /dev/dri
```

## Options / Props

| Method | Use case |
| --- | --- |
| `docker run --device /dev/kfd --device /dev/dri` | Full GPU access inside a container |
| `docker run --device /dev/dri/renderD1xx` | Passthrough limited to specific render nodes |
| Docker Compose `devices:` | Same passthrough, declared for `docker compose up` |
| Spack | Source-based build/install of ROCm components, for environments needing custom builds |
| Infinity Hub | AMD's collection of software containers and deployment guides for HPC and AI applications on Instinct GPUs |

## Notes

- Source: https://rocm.docs.amd.com/en/docs-10.2.0/install/docker-containers.html, https://rocm.docs.amd.com/en/docs-10.2.0/install/spack.html and https://www.amd.com/en/developer/resources/infinity-hub.html
- The "Run ROCm Docker containers" page documents two ways to expose GPUs: the AMD Container Runtime Toolkit (CDI recommended, or amd-container-runtime) and manual `--device` passthrough as shown above; the `--security-opt seccomp=unconfined` option is marked optional (enables memory mapping; recommended for HPC workloads using `numactl`)
- Host prerequisites per that page: on Linux the AMD GPU driver (`amdgpu-dkms`) and Docker Engine. Verify inside a container with `rocminfo` and `amd-smi list`, which enumerate only the GPUs passed into the container
- When GPUs are partitioned (for example MI300X or MI350X in DPX, QPX, or CPX mode), each partition appears as a separate render node; account for this when selecting `/dev/dri/renderD*`
- Images: `rocm/rocm-terminal` (minimal, prerequisites to build HIP applications, no libraries), ROCm dev images on Docker Hub, and AI ecosystem framework images; Dockerfiles live in `ROCm/ROCm-docker`
- `/dev/kfd` (the kernel fusion driver device) and `/dev/dri` (the Direct Rendering Interface device nodes, one set per GPU) are both required for a container to reach the GPU
- Spack: after `git clone https://github.com/spack/spack.git` and `. share/spack/setup-env.sh`, install a component with `spack install <package>@<version>` (for example `spack install rocm-cmake@10.2.0`). Package versions in Spack might lag behind AMD's own channels
- Pre-built images live under the `rocm/` namespace on Docker Hub (e.g. `rocm/rocm-terminal`, framework images such as `rocm/pytorch`)

## Related

- [Install on Linux](./install-linux.md)
- [Install Deep Learning Frameworks](./install-deep-learning-frameworks.md)
