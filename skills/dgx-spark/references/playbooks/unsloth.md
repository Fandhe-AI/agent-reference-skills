# Unsloth on DGX Spark

Run optimized fine-tuning with Unsloth (custom kernels, up to 2x faster training, reduced memory via LoRA/QLoRA) on DGX Spark, exporting to GGUF, Ollama, or vLLM formats.

## Signature / Usage

```bash
docker pull nvcr.io/nvidia/pytorch:25.11-py3
```

```bash
docker run --gpus all --ulimit memlock=-1 -it --ulimit stack=67108864 --entrypoint /usr/bin/bash --rm nvcr.io/nvidia/pytorch:25.11-py3
```

```bash
pip install transformers peft hf_transfer "datasets==4.3.0" "trl==0.26.1"
pip install --no-deps unsloth unsloth_zoo bitsandbytes
```

Adapted (not in the official docs): the script URL is pinned to commit c2de3ce instead of `main`, `curl -O` was changed to `curl -fsSLO` so that an HTTP error is not saved as the script, and an inspect step was added before running it.

```bash
curl -fsSLO https://raw.githubusercontent.com/NVIDIA/dgx-spark-playbooks/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/playbook-unsloth/assets/test_unsloth.py
```

```bash
less test_unsloth.py
```

```bash
python test_unsloth.py
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| unsloth/Meta-Llama-3.1-8B-bnb-4bit | model | test model, customizable |

## Notes

- Requires Blackwell GPU and CUDA 13.0 or later (`nvcc --version`, for example 13.0 or 13.5); training runs inside the pinned PyTorch container
- Supports 4-bit and 16-bit dynamic quantization, compatible with LLaMA/Mistral/Qwen/DeepSeek
- Adapted from the official docs: `curl -O` was changed to `curl -fsSLO`, and a `less` inspect step was added between downloading `test_unsloth.py` and running it. The URL was pinned to commit c2de3ce instead of the mutable `main` branch.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-unsloth/README.md (commit c2de3ce, 2026-12-18)

## Related

- [LLaMA Factory](./llama-factory.md)
- [Fine-tune with PyTorch](./pytorch-fine-tune.md)
