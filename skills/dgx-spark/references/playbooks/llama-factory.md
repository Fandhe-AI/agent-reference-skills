# LLaMA Factory

Install LLaMA Factory and fine-tune models (LoRA, QLoRA, full fine-tuning; SFT/RLHF) such as LLaMA, Mistral, and Qwen3 on DGX Spark's Blackwell architecture.

## Signature / Usage

```bash
sudo apt install -y python3-dev
```

```bash
python3 -m venv factoryEnv
source ./factoryEnv/bin/activate
```

```bash
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu130
```

```bash
git clone --depth 1 https://github.com/hiyouga/LLaMA-Factory.git
cd LLaMA-Factory
```

```bash
python -m pip install -e . -r requirements/metrics.txt
python -c "import nltk, jieba, rouge_chinese"
```

```bash
sed -i 's/^warmup_ratio:/warmup_steps:/' examples/train_lora/qwen3_lora_sft.yaml
cat examples/train_lora/qwen3_lora_sft.yaml
```

```bash
hf auth login   # if the model is gated
llamafactory-cli train examples/train_lora/qwen3_lora_sft.yaml
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Qwen3 | model | example model used for LoRA fine-tuning |

## Notes

- `warmup_steps` takes the same fractional value as `warmup_ratio`; `0.1` warms up the learning rate over the first 10% of training steps
- `python3-dev` is needed because PyTorch's Triton compiler builds a native helper on first training (otherwise `fatal error: Python.h`)
- Requires CUDA 12.9+, Python 3 venv, over 50GB storage, HuggingFace Hub access
- Includes checkpoint validation, inference test, and export for production
- Duration: 30-60 minutes setup; 1-7 hours training depending on model/dataset
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-llama-factory/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Fine-tune with PyTorch](./pytorch-fine-tune.md)
- [Unsloth on DGX Spark](./unsloth.md)
