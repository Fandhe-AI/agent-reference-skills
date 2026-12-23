---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/run.py
---

# Storyboard to video with consistent characters

Make a character sheet per character with `muse-image-2.0`, then one 30-second `muse-video-2.0` take that uses the sheets as references.

## Signature / Usage

A sheet prompt: explicit size, four views, no labels.

```python
PIP_SHEET = (
    "Character sheet for a stop-motion animation puppet, photographed in a "
    "studio. Pip, a handmade felt hedgehog puppet about 20 cm (8 inches) "
    "tall, standing upright on two short legs: a round body covered in "
    "layered brown felt spines, a soft cream felt face and belly, small "
    "black bead eyes, a dark brown felt nose on a short pointed snout, "
    "small rounded felt ears, tiny cream felt paws, and a mustard-yellow "
    "knitted scarf wrapped once around the neck with two fringed ends "
    "hanging down the front. Visible stitching and felt fibers, handcrafted "
    "texture. Four views of the same puppet side by side on one sheet, "
    "evenly spaced, at the same scale and in the same soft, even studio "
    "light: a full-body front view, a full-body side view in profile facing "
    "left, a full-body back view, and a close-up head shot of the face. "
    "Plain warm off-white seamless background. No text or labels."
)
```

The story prompt: overall look and sound, the plot, the shots, the lettering, and the references.

```python
STORY = (
    "Stop-motion animation of handmade felt puppets on a miniature set, "
    "with the slightly stepped motion and the tactile felt and knit "
    "textures of real stop-motion. No speech. No music. Only soft natural "
    "sounds: wind, crunching snow, a door bell, a kettle and tea pouring.\n\n"
    "Pip from @Image1, a felt hedgehog puppet in a mustard knitted scarf, "
    "opens a tiny tea shop on a snowy street at dawn. The sign above the "
    'door reads "PIP\'S TEA", and Pip turns the door sign to "OPEN". Pip '
    "spots Wren from @Image2, a felt sparrow puppet in a red bobble hat, on "
    "the frosty window ledge, brings it inside and pours it the first cup "
    "of the day.\n\n"
    "Shot by shot:\n"
    "1. Wide shot of a snowy miniature street at dawn, pink and gold light, "
    "snow falling gently. The tiny tea shop has a green wooden door with a "
    "glass pane, a frosty front window with a snowy ledge, and a painted "
    'wooden sign above the door that reads exactly "PIP\'S TEA". Pip opens '
    "the door from inside and steps onto the doorstep.\n"
    "2. Close shot of the door: a small sign hanging on the door reads "
    '"CLOSED". Pip turns it around so that it reads "OPEN".\n'
    "3. Pip looks along the shopfront and spots Wren, sitting on the frosty "
    "window ledge, fluffed up against the cold.\n"
    "4. Pip gently scoops Wren up in both paws and carries it inside "
    "through the door.\n"
    "5. Inside the warm, cozy tea shop, Wren sits on the wooden counter "
    "next to a tiny teacup. Pip lifts a small teapot and pours steaming tea "
    "into the cup, the first cup of the day. Wren looks up at Pip.\n\n"
    "All lettering is already painted before the first shot and stays "
    "unchanged through every camera move: the sign above the door reads "
    'exactly "PIP\'S TEA" on one line, and the door sign reads exactly '
    '"OPEN" after Pip turns it. The window glass and the walls are blank.\n\n'
    "Pip is about 20 cm (8 inches) tall and Wren about 10 cm (4 inches) "
    "tall. Pip wears the mustard knitted scarf and Wren wears the red "
    "bobble hat in every shot.\n\n"
    "References:\n"
    "@Image1: character sheet of Pip, the felt hedgehog puppet.\n"
    "@Image2: character sheet of Wren, the felt sparrow puppet."
)
```

Upload the sheets once and keep their ids:

```python
def sheet_refs(ids):
    """The two sheets as video references, by file id: Pip is @Image1, Wren @Image2."""
    return [{"file_id": ids["pip_sheet"]}, {"file_id": ids["wren_sheet"]}]


def upload_sheets(pip_sheet, wren_sheet):
    """Upload both sheets once and keep their ids, so the repair can pass the same files."""
    ids = {"pip_sheet": upload(pip_sheet), "wren_sheet": upload(wren_sheet)}
    FILE_IDS.write_text(json.dumps(ids, indent=2) + "\n")
    print(f"uploaded the sheets as {ids['pip_sheet']} and {ids['wren_sheet']}")
    return ids
```

Generate the sheets, then the take:

```python
def sheets_and_take():
    """Steps 1 to 5: the two character sheets, their uploads and the 30-second take."""
    # 1-2. One character sheet per puppet: four views, an explicit size, no labels.
    pip_sheet = image(
        {
            "model": IMAGE_MODEL,
            "prompt": PIP_SHEET,
            "size": "2048x1152",
            "output_format": "png",
        },
        PIP_SHEET_PNG,
    )
    wren_sheet = image(
        {
            "model": IMAGE_MODEL,
            "prompt": WREN_SHEET,
            "size": "2048x1152",
            "output_format": "png",
        },
        WREN_SHEET_PNG,
    )

    # 3-4. Upload both sheets; the video requests pass them by file id.
    ids = upload_sheets(pip_sheet, wren_sheet)

    # 5. The whole story in one 30-second take, from the two sheets.
    video(
        {
            "model": VIDEO_MODEL,
            "prompt": STORY,
            "reference_images": sheet_refs(ids),
            "duration": 30,
            "ratio": "16:9",
        },
        TAKE,
    )
    return ids
```

Run it, then replace the ending if it needs another take:

```bash
./run.sh                    # the two sheets and the 30-second take
./run.sh --repair-from 22   # keep 0 to 22 s of the take, regenerate the rest, join the two
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `size` | `"2048x1152"` for a sheet |
| `output_format` | `"png"` |
| `reference_images` | The sheets by `file_id`; the first is `@Image1`, the second `@Image2` |
| `duration` | `30`, the longest single take |
| `--repair-from SECONDS` | Keeps the take up to that second and regenerates the rest |
| `--ending-gain DB` | Volume change for the new ending; default `-3.4` |

## Notes

- `image()` is on the [generations page](../references/images/generations.md), `upload()` on [Upload a file](../references/files/upload.md), and `video()` on [Create, poll, and download](../references/videos/create-poll-download.md).
- `WREN_SHEET`, the paths, and the imports are omitted.
- `./run.sh` generates new sheets and a new take on every run and overwrites the files in `out/`. `--repair-from` reuses the sheets and the take that are there, and generates them again if any is missing.
- Generation is non-deterministic. Watch and listen to the whole take, and read every sign, before you use it.
- The source reports that one run makes 2 images and 30 seconds of video in about 3 to 5 minutes, and that `--repair-from 22` adds 8 seconds of video. No price is given.
- The steps of the repair are in [Continue a previous video](../references/videos/continue-previous-video.md); it needs ffmpeg.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/run.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Video from reference images](../references/videos/reference-images.md)
- [Continue a previous video](../references/videos/continue-previous-video.md)
- [Images generations endpoint](../references/images/generations.md)
