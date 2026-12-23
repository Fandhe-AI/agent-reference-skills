# NVFP4 Quantization

Quantize a model (DeepSeek-R1-Distill-Llama-8B) to NVFP4, a 4-bit floating-point format for Blackwell GPUs, using TensorRT Model Optimizer for ~3.5x memory reduction versus FP16.

## Signature / Usage

Create the output directory and export a Hugging Face token:

```bash
mkdir -p ./output_models
chmod 755 ./output_models
```

```bash
## Get a token from: https://huggingface.co/settings/tokens
export HF_TOKEN="your_token_here"
```

DGX Spark:

Adapted (not in the official docs): shell variables are double-quoted in the commands on this page, and `-e HF_TOKEN` passes the exported value without putting the token on the command line.

```bash
docker run --rm -it --gpus all --ipc=host --ulimit memlock=-1 --ulimit stack=67108864 \
  -v "./output_models:/workspace/output_models" \
  -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \
  -e HF_TOKEN \
  nvcr.io/nvidia/tensorrt-llm/release:spark-single-gpu-dev \
  bash -c "
    git clone -b 0.41.0 --single-branch https://github.com/NVIDIA/Model-Optimizer.git /app/Model-Optimizer && \
    cd /app/Model-Optimizer && pip install -e '.[dev]' && \
    export ROOT_SAVE_PATH='/workspace/output_models' && \
    /app/Model-Optimizer/examples/llm_ptq/scripts/huggingface_example.sh \
    --model 'deepseek-ai/DeepSeek-R1-Distill-Llama-8B' \
    --quant nvfp4 \
    --tp 1 \
    --tasks quant \
    --calib_dataset cnn_dailymail
  "
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| DeepSeek-R1-Distill-Llama-8B | model | quantization target from HuggingFace |
| TensorRT Model-Optimizer (0.41.0 on DGX Spark; 0.47.0 on DGX Station) | tool | performs NVFP4 conversion |

## Notes

- Requires Blackwell GPU, Docker with NVIDIA Container Toolkit, HuggingFace token
- Output model can be served via OpenAI-compatible API after quantization
- Duration: 45-90 minutes
- The DGX Station command also passes `--calib_dataset cnn_dailymail` and installs Model Optimizer with `.[hf]`
- Model Optimizer 0.41.0 has the quantization script under `examples/llm_ptq/`; the `examples/hf_ptq/` path used for DGX Station exists only from 0.47.0
- 0.41.0 keeps the container's PyTorch and Transformers versions; newer releases such as 0.47.0 replace them during `pip install`, after which the container's TensorRT-LLM fails to load after export
- The DGX Spark command adds `--tasks quant --calib_dataset cnn_dailymail` (drops `--export_fmt hf`) to avoid needing the gated `nvidia/Nemotron-Post-Training-Dataset-v2`; remove the flag if your `HF_TOKEN` has access
- On a 64 GB DGX Spark, Model Optimizer may offload part of the model to CPU when little GPU memory is free at launch; quantization and export still complete with 0.41.0
- Adapted from the official docs: shell variables in the commands were double-quoted to prevent word splitting and globbing, and the token value was dropped from `docker run`: `-e HF_TOKEN` alone passes the exported variable through.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nvfp4-quantization/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [TRT-LLM for Inference](./trt-llm.md)
