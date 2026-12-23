---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/15_glimmer_api_agent/README.md
---

# Get the cookbook and set the key

Clone the cookbook at the pinned commit, set `MODEL_API_KEY`, and install what each recipe needs.

## Clone the cookbook

```bash
git clone https://github.com/meta-models/meta-model-cookbook.git
```

Adapted (not in the source): check out the commit this skill was written from.

```bash
cd meta-model-cookbook
git checkout a734562c09ab810319e6d0f8eb132d208de42923
```

## Set the key

```bash
export MODEL_API_KEY="<your Model API key>"
```

The recipes listed on this page read `MODEL_API_KEY` from the environment.

## Install per recipe

| Recipe | Command |
| --- | --- |
| `01_api_fundamentals/`, `05_muse_image/` | `pip install openai` |
| `06_muse_voice/01_voice_api_fundamentals/` | `pip install websockets requests` |
| `07_sam/01_api_basics/` | See [Image, video, and SAM commands](./images-videos-sam.md) |
| `09_muse_image_video/01_*/` to `04_*/`, `10_muse_realtime_voice/01_*/` | `pip install -r requirements.txt` in the recipe folder |

## Notes

- Replace the placeholder in quotes with your own key, and keep it out of files that you commit. A key typed on the command line can stay in the shell history.
- Read a script before you run it. The recipes call the live API on your key.
- Use a virtual environment, as the SAM recipe does, so that the installs stay separate.
- The notebook commands of `01_api_fundamentals/README.md` are left out: they refer to a `private/` directory that is not in the public repository, and one of them opens Jupyter on every network interface (`--ip 0.0.0.0`).
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/15_glimmer_api_agent/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/01_image_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/README.md (commit a734562; retrieved 2026-12-23)
