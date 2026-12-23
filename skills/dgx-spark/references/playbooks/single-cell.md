# Single-cell RNA Sequencing

Run an end-to-end GPU-accelerated single-cell RNA-seq (scRNA-seq) workflow using RAPIDS-singlecell (Scanpy-compatible API) for preprocessing, clustering, batch correction, and differential expression.

## Signature / Usage

Adapted (not in the official docs): the official path `nvidia/playbook-single-cell/assets` does not exist in the repository; the assets are in `nvidia/single-cell/assets`.

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/single-cell/assets
bash ./setup/start_playbook.sh
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| RAPIDS 25.10 Notebooks | container | includes RAPIDS-singlecell, cuDF, cuML, cuGraph |

## Notes

- Requires min 40GB unified memory, 30GB+ storage, Docker
- Runs on sparse count matrices directly on GPU
- Duration: ~15 minutes (2-3 minutes notebook processing)
- Adapted from the official docs: `cd .../nvidia/playbook-single-cell/assets` was changed to `cd .../nvidia/single-cell/assets`, because at commit c2de3ce `nvidia/playbook-single-cell/` contains only `README.md`.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-single-cell/README.md (commit c2de3ce, 2026-12-18)

## Related

- [CUDA-X Data Science](./cuda-x-data-science.md)
- [Portfolio Optimization](./portfolio-optimization.md)
