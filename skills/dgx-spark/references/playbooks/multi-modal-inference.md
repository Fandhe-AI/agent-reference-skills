# Multi-modal Inference

Set up multi-modal (text/image/audio) inference with TensorRT on DGX Spark, testing text-to-image and vision-language pipelines across BF16/FP16/FP8/FP4 precisions.

## Signature / Usage

```bash
docker run --gpus all --ipc=host --ulimit memlock=-1 \
  --ulimit stack=67108864 -it --rm \
  -v $HOME/.cache/huggingface:/root/.cache/huggingface \
  nvcr.io/nvidia/pytorch:26.03-py3
```

Inside the container, clone TensorRT and install the demo dependencies:

```bash
git clone https://github.com/NVIDIA/TensorRT.git -b main --single-branch && cd TensorRT
export TRT_OSSPATH=/workspace/TensorRT/
cd $TRT_OSSPATH/demo/Diffusion
```

```bash
apt update
apt install -y libgl1 libglu1-mesa libglib2.0-0t64 libxrender1 libxext6 libx11-6 libxrandr2 libxss1 libxcomposite1 libxdamage1 libxfixes3 libxcb1
```

```bash
python3 setup.py flux
```

The FLUX.1-dev and FLUX.1-dev-onnx repositories need approved access on Hugging Face. Export a token from that account, then run Flux.1 Dev (BF16):

```bash
export HF_TOKEN=<YOUR_HUGGING_FACE_TOKEN>
```

```bash
python3 demo_txt2img_flux.py "a beautiful photograph of Mt. Fuji during cherry blossom" \
  --hf-token=$HF_TOKEN --download-onnx-models --bf16
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| FLUX.1-dev / FLUX.1-dev-onnx / FLUX.1 Schnell | model | text-to-image diffusion models |
| SDXL (xl-1.0) | model | text-to-image diffusion model |

## Notes

- Requires Blackwell GPU, Docker with NVIDIA Container Runtime, HuggingFace token, min 48GB VRAM for FP16 Flux.1 Schnell
- Uses `nvidia-modelopt` for quantization across precision levels
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-multi-modal-inference/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Fine-Tune FLUX.2 Klein for Custom Image Generation](./flux-finetuning.md)
- [TRT-LLM for Inference](./trt-llm.md)
