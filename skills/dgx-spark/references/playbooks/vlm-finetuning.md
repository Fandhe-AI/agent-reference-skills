# Fine-Tune Vision Language Models

Fine-tune Vision-Language Models for image and video understanding with LoRA, GRPO preference optimization, and Streamlit UIs for training and side-by-side base vs fine-tuned inference. Two recipes: Qwen3.5-9B (wildfire detection from satellite imagery, GRPO with LoRA) and InternVL3.5-8B (dangerous driving analysis and structured video metadata, full-model supervised fine-tuning).

## Signature / Usage

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/playbook-vlm-finetuning/assets
```

```bash
docker build -t vlm_demo .
```

`launch.sh` opens a shell inside the container; run everything after it there:

```bash
sh launch.sh
cd /vlm_finetuning
```

Image recipe: download the model and create the dataset directory:

```bash
hf download Qwen/Qwen3.5-9B
```

```bash
mkdir -p ui_image/data
cd ui_image/data
```

On the Kaggle [Wildfire Prediction Dataset](https://www.kaggle.com/datasets/abdelghaniaaba/wildfire-prediction-dataset) page (log in and accept the terms), use **Download Via** > **cURL**, add `--http1.1 -f`, and set the `-o` destination to `wildfire-prediction-dataset.zip`. Run that command in `ui_image/data`, then unzip; the last `cd ..` leaves you in `ui_image`, where `Image_VLM.py` is:

```bash
## Paste and run the curl command from Kaggle, then unzip
unzip -qq wildfire-prediction-dataset.zip
rm wildfire-prediction-dataset.zip
cd ..
```

Start the Streamlit demo (`http://localhost:8501/`):

```bash
streamlit run Image_VLM.py
```

Video recipe: download the model and, after your account has access, the public dataset:

```bash
hf download OpenGVLab/InternVL3_5-8B
```

```bash
hf auth login
hf download empiricearth/nexar_collision_prediction --repo-type dataset \
  --include "train/**" --local-dir /vlm_finetuning/ui_video/nexar_collision_prediction
```

Video recipe: inside the container, start the Streamlit demo to evaluate the base model (`http://localhost:8501/`):

```bash
cd /vlm_finetuning/ui_video
```

```bash
streamlit run Video_VLM.py
```

Stop the demo with `Ctrl+C`, then run the training notebook (`http://localhost:8888`):

```bash
cd /vlm_finetuning/ui_video/train
jupyter notebook video_vlm.ipynb
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| LoRA | image recipe | LoRA configuration for GRPO training (video recipe trains the full model) |
| Steps | 1-1000 | Training steps (about 100 steps can take up to about 2 hours) |
| Batch Size | 2, 4, 8, 16 | Training batch size |
| Learning Rate | 1e-6 to 1e-2 | Training learning rate |
| Optimizer | AdamW / Adafactor | Optimizer choice |
| Format Reward | 2.0 | GRPO reward for proper reasoning format |
| Correctness Reward | 5.0 | GRPO reward for correct answers |
| Number of Generations | default 2 | GRPO generations; must divide the batch size |
| Video Frames | 12 to 16 | Frames per video (video recipe, `ui_video/train/video_vlm.ipynb`) |
| Port 8501 / 8888 | ports | Streamlit / Jupyter (video recipe) |

## Notes

- Requires DGX Spark (DGX OS, 64 GB or 128 GB Unified Memory; use 128 GB for video full-model training), NVIDIA Container Toolkit, Hugging Face access token (used with `hf auth login`); Weights & Biases optional
- The same `vlm_demo` Docker image serves both recipes; stop Streamlit or Jupyter and free memory before switching workflows
- Image recipe: let training finish to export a merged model (**Stop Finetuning** interrupts a run). Move Qwen2.5-VL checkpoints out of `saved_model/` before starting the demo
- Image dataset: Kaggle Wildfire Prediction Dataset (Kaggle login and accepted terms required). Video dataset: Nexar Collision Prediction Dataset (request access on Hugging Face), or your own `dataset/videos/*.mp4` with `metadata.jsonl` (at least two videos)
- Video recipe: move InternVL3-8B checkpoints out of `ui_video/saved_model/` before training InternVL3.5-8B; the notebook resumes the newest complete checkpoint
- GRPO `ImportError: Found an incompatible version of torchao`: rebuild the image with the playbook Dockerfile
- UMA: after stopping Streamlit or Jupyter, list remaining playbook vLLM servers with `docker ps --filter label=com.nvidia.playbook=vlm-finetuning` and stop them
- Rollback: exit the container (the launcher removes it), then `docker rmi vlm_demo` if no longer needed
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-vlm-finetuning/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Live VLM WebUI](./live-vlm-webui.md)
- [PyTorch Fine-Tune](./pytorch-fine-tune.md)
- [vLLM for Inference](./vllm.md)
