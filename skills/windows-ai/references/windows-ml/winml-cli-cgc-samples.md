# CGC samples with winml-cli: ResNet-50 and YOLO11 (experimental)

Convert a PyTorch or ONNX model to CGIR, benchmark it on the GPU, and check accuracy or output similarity.

## Signature / Usage

### ResNet-50: PyTorch to CGIR

Check devices and EPs, generate the config, then build:

```powershell
winml sys --list-device --list-ep
```

```powershell
winml config -m microsoft/resnet-50 --backend cgc -o .\resnet50-cgir\config.json
```

```powershell
winml build -m microsoft/resnet-50 -c .\resnet50-cgir\config.json -o .\resnet50-cgir\build
```

Measure, then compare accuracy between the source PyTorch model and the CGIR artifact on the same ordered 100 samples:

```powershell
winml perf -m .\resnet50-cgir\build\model.mlir --runtime winml-runtime --output .\resnet50-cgir\perf.json
```

```powershell
winml eval -m microsoft/resnet-50 --runtime pytorch --device cpu --dataset timm/mini-imagenet --split test --samples 100 --no-shuffle -o .\resnet50-cgir\pytorch-eval.json
```

```powershell
winml eval -m .\resnet50-cgir\build\model.mlir --model-id microsoft/resnet-50 --runtime winml-runtime --dataset timm/mini-imagenet --split test --samples 100 --no-shuffle -o .\resnet50-cgir\cgir-eval.json
```

### YOLO11: ONNX to CGIR

Install the exporter and export a static batch-one FP32 ONNX model from `yolo11n.pt` in the current directory:

```powershell
uv pip install "ultralytics==8.4.146"
```

```powershell
yolo export model=yolo11n.pt format=onnx imgsz=640 batch=1 dynamic=False simplify=False opset=17 device=cpu
```

Build the reusable `.mlir` model, benchmark it, and compare raw outputs with the FP32 ONNX model on CPU:

```powershell
winml config -m .\yolo11n.onnx --backend cgc -o .\cgc-config.json
```

```powershell
winml build -m .\yolo11n.onnx -c .\cgc-config.json -o .\model-cgir
```

```powershell
winml perf -m .\model-cgir\model.mlir --runtime winml-runtime -o .\model-cgir\model-perf.json
```

```powershell
winml eval --mode compare -m .\model-cgir\model.mlir --runtime winml-runtime --reference .\yolo11n.onnx --reference-device cpu --samples 10 -o .\model-cgir\tensor-similarity.json
```

## Options / Props

| Item | Behavior |
| --- | --- |
| `winml config --backend cgc` | Writes a config only: exports PyTorch to ONNX, FP16 conversion, no EP compilation stage, `convert.target: "cgir"`. |
| `winml build` | Runs `export`, `quantize` (FP32 to FP16), then CGIR export. Artifacts: `config.json`, `build/model.onnx`, `build/model.mlir`; keep weight sidecars beside `model.mlir`. |
| `--no-quant` | Skips quantization if FP16 loses accuracy. |
| `.mlir` input to `winml perf` | Selects `winml-runtime` automatically. |
| `--model-id` (eval) | Supplies the Hugging Face image processor and label configuration for a local `.mlir`. |

## Notes

- **Experimental**, not supported for production use. Requires Windows 11 version 24H2 or later with a compatible GPU and driver, and the [CGC environment](./winml-cli-cgc-setup.md).
- YOLO11 ONNX also runs through the Windows ML CG EP (`--runtime winml-ort --ep winmlcg`) without keeping a CGIR file. The export produces input `[1, 3, 640, 640]` and raw output `[1, 84, 8400]`.
- The output comparison checks raw similarity, not detection accuracy; inspect absolute errors as well as cosine similarity. Detection mAP isn't validated by the sample.
- Discovery of an EP and GPU doesn't prove the driver supports CGC execution; the benchmark checks it.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/command-line/samples/image-classification-cgc and https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/command-line/samples/object-detection-cgc (retrieved 2026-12-23; page updated 2026-11-20)

## Related

- [CGC setup](./winml-cli-cgc-setup.md)
- [winml build](./winml-cli-cmd-build.md)
- [winml eval](./winml-cli-cmd-eval.md)
