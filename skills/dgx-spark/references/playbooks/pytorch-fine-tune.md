# Fine-tune with PyTorch

Fine-tune 1-70B parameter LLMs locally with PyTorch on DGX Spark using PEFT/LoRA/QLoRA/full-SFT, in single-node or multi-node (Docker Swarm) configurations.

## Signature / Usage

```bash
docker pull nvcr.io/nvidia/pytorch:25.11-py3
```

```bash
docker run --gpus all -it --rm --ipc=host \
  -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \
  -v "${PWD}:/workspace" -w /workspace \
  nvcr.io/nvidia/pytorch:25.11-py3
```

```bash
pip install transformers==4.57.1 peft==0.18.0 datasets trl==0.25.1 bitsandbytes
```

The Llama recipes use gated models. Accept the license and wait for access approval on the model page, using the account that issued the token, then sign in (this does not itself request access):

```bash
hf auth login
```

Adapted (not in the official docs): the official path `nvidia/playbook-pytorch-fine-tune/assets` does not exist in the repository; the assets are in `nvidia/pytorch-fine-tune/assets`.

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/pytorch-fine-tune/assets
```

```bash
## Full fine-tuning on Llama 3.2 3B
python Llama3_3B_full_finetuning.py

## LoRA fine-tuning on Llama 3.1 8B
python Llama3_8B_LoRA_finetuning.py

## QLoRA fine-tuning on Llama 3.1 70B
python Llama3_70B_qLoRA_finetuning.py
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Llama 3.2 3B / Llama 3.1 8B / Llama 3.1 70B | model | example fine-tuning targets |
| Full SFT / LoRA / QLoRA (4-bit) | method | supported fine-tuning approaches |

## Notes

- Multi-node setup requires two DGX Spark devices, Docker Swarm, and NVIDIA Container Toolkit
- Duration: 30-45 minutes setup; fine-tuning time varies by model size
- Adapted from the official docs: `cd .../nvidia/playbook-pytorch-fine-tune/assets` was changed to `cd .../nvidia/pytorch-fine-tune/assets`, because at commit c2de3ce `nvidia/playbook-pytorch-fine-tune/` contains only `README.md`.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-pytorch-fine-tune/README.md (commit c2de3ce, 2026-12-18)

## Related

- [LLaMA Factory](./llama-factory.md)
- [Fine-tune with NeMo](./nemo-fine-tune.md)
- [Connect Two Sparks](./connect-two-sparks.md)
