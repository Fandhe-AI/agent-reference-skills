# Multi-modal Inference

Set up multi-modal (text/image/audio) inference with TensorRT on DGX Spark, testing text-to-image and vision-language pipelines across BF16/FP16/FP8/FP4 precisions.

## Signature / Usage

```bash
docker run --gpus all --ipc=host --ulimit memlock=-1 \
  --ulimit stack=67108864 -it --rm \
  -v $HOME/.cache/huggingface:/root/.cache/huggingface \
  nvcr.io/nvidia/pytorch:26.03-py3
```

```bash
git clone https://github.com/NVIDIA/TensorRT.git -b main --single-branch && cd TensorRT
export TRT_OSSPATH=/workspace/TensorRT/
cd $TRT_OSSPATH/demo/Diffusion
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
