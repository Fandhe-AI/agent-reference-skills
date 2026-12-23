# CUDA-X Data Science

Accelerate pandas and scikit-learn workloads on DGX Spark with zero code changes using NVIDIA cuDF and cuML (RAPIDS) via two demonstration notebooks.

## Signature / Usage

Adapted (not in the official docs): the official path `nvidia/playbook-cuda-x-data-science/assets` does not exist in the repository; the assets are in `nvidia/cuda-x-data-science/assets`.

```bash
conda create -n rapids-test -c rapidsai -c conda-forge -c nvidia  \
  rapids=26.06 python=3.12 'cuda-version=13.0' \
  jupyter hdbscan umap-learn
```

```bash
conda activate rapids-test
```

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/cuda-x-data-science/assets
```

Place the `kaggle.json` file (Kaggle API key) in this assets folder (same directory as the notebooks).

```bash
jupyter notebook cudf_pandas_demo.ipynb
```

```bash
jupyter notebook cuml_sklearn_demo.ipynb
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| cuDF | library | GPU-accelerated dataframe operations, drop-in pandas accelerator |
| cuML | library | GPU-accelerated ML: LinearSVC, UMAP, HDBSCAN |

## Notes

- Requires conda and a Kaggle API key for dataset download
- Demonstrated on datasets up to 8GB
- Duration: 20-30 minutes setup, 2-3 minutes per notebook run
- Adapted from the official docs: `cd .../nvidia/playbook-cuda-x-data-science/assets` was changed to `cd .../nvidia/cuda-x-data-science/assets`, because at commit c2de3ce `nvidia/playbook-cuda-x-data-science/` contains only `README.md`.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-cuda-x-data-science/README.md (commit c2de3ce, 2026-12-18)

## Related

- [DGX Dashboard](./dgx-dashboard-playbook.md)
