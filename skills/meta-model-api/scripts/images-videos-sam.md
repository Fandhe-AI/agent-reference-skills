---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md
---

# Image, video, and SAM commands

Run the image and video recipes and the SAM scripts of the cookbook.

Do the [setup](./setup.md) first, and start from the cookbook checkout.

## Make a video recipe

```bash
cd 01_multi_shot_story
pip install -r requirements.txt
export MODEL_API_KEY="LLM|..."
./run.sh
```

Start from the `09_muse_image_video/` folder. `run.sh` writes everything to `out/`.

## Replace the end of a take

Story (`01_multi_shot_story/`):

```bash
./run.sh                    # the two sheets and the 30-second take
./run.sh --repair-from 22   # keep 0 to 22 s of the take, regenerate the rest, join the two
```

Explainer (`02_stage_by_stage_explainer/`):

```bash
./run.sh                    # the stages and the 20-second take
./run.sh --repair-from 15   # keep the take's first 15 s, regenerate the last 5 s
```

## Use your own product photo

In `03_single_image_product_ad/`:

```bash
./run.sh                            # the Brightwater can
./run.sh --product my_product.png   # your product
```

## Edit a poster and draw the diff maps

In `04_precise_multi_turn_edit/`:

```bash
./run.sh            # three turns and two diff maps
python3 diff_map.py # redraw the diff maps from out/
```

## Find scene cuts

```bash
ffmpeg -i out/pips_tea_repaired.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'
```

## Set up SAM

```bash
cd 07_sam/01_api_basics
export MODEL_API_KEY="your-model-api-key"
```

Python:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

TypeScript:

```bash
npm install
```

## Segment an image

```bash
python python/01_segment_image.py assets/ducks.jpg \
  --concept duck \
  --output output/python-image
```

```bash
npx tsx typescript/01-segment-image.ts assets/ducks.jpg \
  --concept duck \
  --output output/typescript-image
```

## Segment a video

```bash
python python/02_upload_and_segment_video.py assets/pingpong.mp4 \
  --concept "ping pong ball" \
  --output output/python-video
```

```bash
npx tsx typescript/02-upload-and-segment-video.ts assets/pingpong.mp4 \
  --concept "ping pong ball" \
  --output output/typescript-video
```

## Notes

- Each `./run.sh` without `--repair-from` generates new images and video on your key and overwrites the files in `out/`. Keep a copy of a result you want.
- `--repair-from` needs ffmpeg. It takes whole seconds from 4 to 16 in the explainer.
- `my_product.png` is a placeholder for your own photo. Change the product description and the quoted words in the prompts to match it.
- The SAM installs add `meta_sam_parser` or `@meta-sam/parser`, which are under the SAM License, not MIT. Read it first.
- In the first block, replace the placeholder key, or skip that line if the key is already set.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/02_stage_by_stage_explainer/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/03_single_image_product_ad/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/04_precise_multi_turn_edit/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/README.md (commit a734562; retrieved 2026-12-23)
