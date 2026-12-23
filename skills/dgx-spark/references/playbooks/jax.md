# Optimized JAX

Set up and optimize JAX (NumPy-style GPU code via `jit`/`grad`/`vmap`/`pmap` and the XLA compiler) on DGX Spark's Blackwell architecture using a marimo notebook walkthrough.

## Signature / Usage

Adapted (not in the official docs): the official path `nvidia/playbook-jax/assets` does not exist in the repository; the assets are in `nvidia/jax/assets`.

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/jax/assets
```

```bash
docker build -t jax-playbook .
```

```bash
docker run --gpus all --rm -it \
    --shm-size=1g --ulimit memlock=-1 --ulimit stack=67108864 \
    -p 8080:8080 \
    jax-playbook
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| nvcr.io/nvidia/cuda:13.0.1-ubuntu24.04 | container | base image for the custom `jax-playbook` image |
| marimo | tool | interactive notebook environment used for the tutorial |

## Notes

- Requires ARM64 + Blackwell GPU, Docker with NVIDIA Container Toolkit, port 8080 free
- Tutorial progresses from a NumPy SOM baseline to iteratively optimized JAX implementations
- Duration: 2-3 hours
- Adapted from the official docs: `cd .../nvidia/playbook-jax/assets` was changed to `cd .../nvidia/jax/assets`, because at commit c2de3ce `nvidia/playbook-jax/` contains only `README.md`.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-jax/README.md (commit c2de3ce, 2026-12-18)

## Related

- [CUDA-X Data Science](./cuda-x-data-science.md)
