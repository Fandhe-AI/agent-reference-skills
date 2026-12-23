# Multi-modal Inference

Set up multi-modal (text/image/audio) inference with TensorRT on DGX Spark, testing text-to-image and vision-language pipelines across BF16/FP16/FP8/FP4 precisions.

## Signature / Usage

Adapted (not in the official docs): shell variables are double-quoted in the commands on this page.

```bash
docker run --gpus all --ipc=host --ulimit memlock=-1 \
  --ulimit stack=67108864 -it --rm \
  -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \
  nvcr.io/nvidia/pytorch:26.03-py3
```

Inside the container, clone TensorRT and install the demo dependencies:

```bash
git clone https://github.com/NVIDIA/TensorRT.git -b main --single-branch && cd TensorRT
export TRT_OSSPATH=/workspace/TensorRT/
cd "$TRT_OSSPATH/demo/Diffusion"
```

```bash
apt update
apt install -y libgl1 libglu1-mesa libglib2.0-0t64 libxrender1 libxext6 libx11-6 libxrandr2 libxss1 libxcomposite1 libxdamage1 libxfixes3 libxcb1
```

```bash
python3 setup.py flux
```

The FLUX.1-dev and FLUX.1-dev-onnx repositories need approved access on Hugging Face. Export a token from that account:

Adapted (not in the official docs): the `HF_TOKEN` placeholder is quoted, because the shell reads a bare `<...>` as a redirection.

```bash
export HF_TOKEN="<YOUR_HUGGINGFACE_TOKEN>"
```

Then run one of the `demo_txt2img_flux.py` commands (BF16, FP8, or FP4) in Step 5 of the playbook, which pass the token with the `--hf-token` option.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| FLUX.1-dev / FLUX.1-dev-onnx / FLUX.1 Schnell | model | text-to-image diffusion models |
| SDXL (xl-1.0) | model | text-to-image diffusion model |

## Notes

- Requires Blackwell GPU, Docker with NVIDIA Container Runtime, HuggingFace token, min 48GB VRAM for FP16 Flux.1 Schnell
- Uses `nvidia-modelopt` for quantization across precision levels
- Adapted from the official docs: shell variables in the commands were double-quoted to prevent word splitting and globbing.
- Adapted from the official docs: the `HF_TOKEN` placeholder was quoted.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-multi-modal-inference/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Fine-Tune FLUX.2 Klein for Custom Image Generation](./flux-finetuning.md)
- [TRT-LLM for Inference](./trt-llm.md)
