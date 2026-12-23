# Comfy UI

Install and run ComfyUI, a node-based web UI for diffusion image generation (SDXL, Flux), leveraging the DGX Spark unified memory architecture.

## Signature / Usage

```bash
python3 -m venv comfyui-env
source comfyui-env/bin/activate
```

```bash
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu130
```

```bash
git clone --branch v0.48.1 https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI/
pip install -r requirements.txt
```

```bash
wget -P models/diffusion_models/ https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors
wget -P models/text_encoders/ https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors
wget -P models/vae/ https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/vae/ae.safetensors
```

```bash
python main.py --listen 0.0.0.0
```

```bash
curl -I http://localhost:8188
```

Then open `http://<HARDWARE_IP>:8188`, click **Templates** (unless the template window opens automatically), choose **Image**, then **Z-Image-Turbo: Text to Image**, and click **Run**.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| z_image_turbo_bf16.safetensors | diffusion model | used by the starter template |
| qwen_3_4b.safetensors | text encoder | used by the starter template |
| ae.safetensors | VAE | used by the starter template |

## Notes

- `--listen 0.0.0.0` exposes the web UI on every interface (port 8188); use it only on a trusted network
- If the page does not load, allow local network access for the browser (macOS) or set the network profile to Private (Windows)
- Monitor GPU usage with `nvidia-smi` in a separate terminal
- Cleanup: stop with `Ctrl+C`, `deactivate`, `cd ..`, then remove `comfyui-env/` and `ComfyUI/`
- The playbook also has a containerized video generation workflow and DGX Station / WSL2 specific steps, which are not reproduced here
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-comfyui/README.md (commit c2de3ce, 2026-12-18)

## Related

- [DGX Dashboard](./dgx-dashboard-playbook.md)
