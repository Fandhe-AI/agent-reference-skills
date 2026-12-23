# Portfolio Optimization

Run a GPU-accelerated Mean-CVaR portfolio optimization workflow using NVIDIA cuOpt (LP/MILP solvers) and cuML (KDE for return distributions) on DGX Spark.

## Signature / Usage

Adapted (not in the official docs): the official path `nvidia/playbook-portfolio-optimization/assets` does not exist in the repository; the assets are in `nvidia/portfolio-optimization/assets`.

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/portfolio-optimization/assets
bash ./setup/start_playbook.sh
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| RAPIDS 25.10 Notebooks | container | includes cuOpt, cuML, cuDF, cuGraph |

## Notes

- Requires min 40GB unified memory, 30GB+ storage, Docker, Git
- Implements real-world constraints: concentration, leverage, turnover, cardinality limits
- Duration: ~20 minutes setup, ~7 minutes notebook processing
- Adapted from the official docs: `cd .../nvidia/playbook-portfolio-optimization/assets` was changed to `cd .../nvidia/portfolio-optimization/assets`, because at commit c2de3ce `nvidia/playbook-portfolio-optimization/` contains only `README.md`.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-portfolio-optimization/README.md (commit c2de3ce, 2026-12-18)

## Related

- [CUDA-X Data Science](./cuda-x-data-science.md)
