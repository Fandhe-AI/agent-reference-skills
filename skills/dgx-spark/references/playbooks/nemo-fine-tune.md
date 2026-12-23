# Fine-tune with NeMo

Fine-tune 1-70B parameter language and vision-language models locally using NVIDIA NeMo AutoModel, supporting PEFT/LoRA/QLoRA/SFT with FP8 precision and full HuggingFace compatibility.

## Signature / Usage

```bash
docker pull nvcr.io/nvidia/nemo-automodel:26.08

AUTOMODEL_COMMIT=3b5663a6fdf0fee03abbe82e431ca3a7ba6dd8e2
git clone https://github.com/NVIDIA-NeMo/Automodel.git "$HOME/Automodel"
git -C "$HOME/Automodel" checkout --detach "$AUTOMODEL_COMMIT"
git -C "$HOME/Automodel" rev-parse HEAD
```

```bash
docker run \
  --gpus all \
  --ipc=host \
  --memory=64g \
  --memory-swap=64g \
  --ulimit memlock=-1 \
  -it --ulimit stack=67108864 \
  -e PYTHONDONTWRITEBYTECODE=1 \
  -v "$HOME/Automodel:/opt/Automodel" \
  -w /opt/Automodel \
  --entrypoint /usr/bin/bash \
  --rm nvcr.io/nvidia/nemo-automodel:26.08
```

Llama 3.1 8B is a gated model. On its [model page](https://huggingface.co/meta-llama/Llama-3.1-8B), accept the license and wait for access approval with the same Hugging Face account that issued the token. Then, inside the container, export the token:

Adapted (not in the official docs): the `HF_TOKEN` placeholder is quoted, because the shell reads a bare `<...>` as a redirection.

```bash
export HF_TOKEN="<YOUR_HUGGINGFACE_TOKEN>"
```

Run the LoRA recipe:

```bash
cd /opt/Automodel
automodel examples/llm_finetune/llama3_1/llama3_1_8b_squad_peft_rtx_spark.yaml \
--nproc-per-node 1 \
--step_scheduler.max_steps 20 \
--checkpoint.checkpoint_dir checkpoints/llama3_1_8b_lora
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `llama3_1/llama3_1_8b_squad_peft_rtx_spark.yaml` | recipe | Llama 3.1 8B LoRA |
| `llama3_3/llama_3_3_70b_instruct_squad_peft_qlora_rtx_spark.yaml` | recipe | Llama 3.3 70B QLoRA (4-bit) |
| `qwen/qwen3_8b_squad_rtx_spark.yaml` | recipe | Qwen3 8B LoRA |
| `--checkpoint.checkpoint_dir` | path | checkpoint directory; give every run its own |

## Notes

- Requires Blackwell GPU, CUDA 12.0+, Python 3.10+, min 32GB system RAM, Docker/Podman
- Exporting `HF_TOKEN` does not request or grant gated-model access; request it on each model's page first (for example Llama-3.1-8B and Llama-3.3-70B-Instruct)
- NeMo AutoModel does not overwrite a completed checkpoint. Runs that share a checkpoint directory fail with `FileExistsError: Checkpoint directory ... already holds a published checkpoint` when the later run saves an already saved step. To repeat an example from the start, remove its directory first
- Publish with `hf upload my-cool-model checkpoints/llama3_1_8b_lora/LATEST/model` (the token needs Write permission)
- Duration: 45-90 minutes for setup and initial fine-tuning
- Adapted from the official docs: the `HF_TOKEN` placeholder was quoted.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nemo-fine-tune/README.md (commit c2de3ce, 2026-12-18)

## Related

- [LLaMA Factory](./llama-factory.md)
- [Fine-tune with PyTorch](./pytorch-fine-tune.md)
