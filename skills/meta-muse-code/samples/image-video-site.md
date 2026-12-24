---
source: https://dev.meta.ai/docs/cookbook/muse-code-image-video-tools
---

# Build a site with the image and video tools

Have Muse Code build a one-page site from one prompt, making its own pictures and a looping hero video with the built-in image and video tools and reusing character sheets so the characters stay on-model.

## Signature / Usage

From the recipe's folder in a clone of the cookbook repository, copy the input pictures into a new project as PNG and start Muse Code:

```bash
mkdir -p pips-tea/assets
python3 -c "from PIL import Image; [Image.open(f'assets/inputs/{n}.webp').save(f'pips-tea/assets/{n}.png') for n in ('pip_sheet', 'wren_sheet', 'snow_set', 'storyboard')]"
cd pips-tea
muse   # then paste the prompt below
```

Paste this prompt:

```text
Build a polished one-page website for Pip's Tea, a tiny tea shop run by the felt hedgehog in assets/pip_sheet.png.

Art direction: cozy, wintry and handmade. Take the palette from the pictures (cream, deep teal, mustard, berry red), pair an elegant serif for headings with a clean sans for text, and use generous space, rounded cards and soft shadows.

Sections:
- A full-bleed hero with a nav, the headline "Tea for snowy mornings.", one line of copy and two buttons, over a looping hero video with a dark gradient so the white text reads
- The chalkboard menu next to a typeset price list
- "Meet the regulars": cards for Pip and Wren, each with a one-line quote
- A story band that uses assets/storyboard.png and links to the short film
- A footer with opening hours

Use your image tool for every new picture, and pass the matching files in assets/ as image_paths so the characters stay on-model:
- a wide hero still of Pip pouring tea in the snowy shop from assets/snow_set.png, with the left third calm and dark enough for white text; it is also the hero video's poster
- a chalkboard menu that reads exactly: PIP'S TEA, Snowmelt Green $3, Ember Chai $4, Honey Oolong $4
- a card of Pip from assets/pip_sheet.png and a card of Wren from assets/wren_sheet.png

Use your video tool for the hero video: a calm 10-second shot of Pip pouring tea for Wren at the counter of the snowy shop that loops well, with assets/pip_sheet.png, assets/wren_sheet.png and assets/snow_set.png as references. Before you write the video prompt, read https://dev.meta.ai/docs/skills/muse-video-2-guide.md, the video generation skill, and follow it.

Look at each image and the video before you use them, and regenerate any where a character is off-model or the text is wrong. Make the page responsive down to 390 px wide and add a gentle CSS snowfall over the hero. Write index.html and styles.css with no frameworks, and keep the images in generated_images/ and the video in generated_videos/. Check the layout at desktop and phone widths before you finish, then tell me how to open the page.
```

The prompt Muse Code then wrote for its video tool in the reference run:

```text
One continuous shot, no cuts, static locked-off camera. Inside the cozy miniature snowy tea shop: Pip from @Image1, a hand-stitched felt hedgehog with brown wool-loop spines, cream face and a mustard-yellow knit scarf, stands behind the wooden counter on the right of frame and gently pours steaming tea from a small copper kettle into a white teacup, a thin steady stream, steam curling upward. Wren from @Image2, a small grey felt sparrow in a red knit beanie with a cream pom-pom, sits on the counter watching the pour, head tilting softly. Snow drifts past the lace-curtained window behind them, warm lamplight glows, hanging lavender sways almost imperceptibly. Calm, slow, seamless motion that loops cleanly from end back to start: the pour, steam and snowfall hold steady throughout. Use @Image4 for the target composition and framing; the left third stays calm, dark and empty. No speech, no music, gentle teashop ambience only. References: Pip is the hedgehog from @Image1; Wren is the sparrow from @Image2; the snowy shop set is @Image3; the composition keyframe is @Image4.
```

## Options / Props

What Muse Code made in the reference run:

| Tool | Asks for | References |
| --- | --- | --- |
| `image_generation` | Wide hero still of Pip pouring tea, with the left third dark for the headline | `snow_set.png`, `pip_sheet.png` |
| `image_generation` | Chalkboard menu with four exact text lines | `snow_set.png` |
| `image_generation` | Pip with a teacup, for the regulars card | `pip_sheet.png` |
| `image_generation` | Wren beside a teacup, for the regulars card | `wren_sheet.png` |
| `video_generation` | 10-second hero loop of Pip pouring tea for Wren | `pip_sheet.png`, `wren_sheet.png`, `snow_set.png`, and the hero still as the composition keyframe |

## Notes

- Needs Muse Code 1.5.0 or later with its image and video tools, and Python 3.10+ with `pillow` to copy the input sheets. The input pictures are in the cookbook repository under `09_muse_image_video/05_muse_code_image_tool/assets/inputs`.
- One run makes 4 images and 10 seconds of video, so check your usage before you repeat it: on a subscription both come out of your usage allowance, and with an API key each video is billed at Muse Video 2's rates (see [Create videos](../references/usage/video-generation.md)). Generation is non-deterministic, so your results will differ.
- Images land in `generated_images/` and videos in `generated_videos/`. Both come back to the model, so it can check them before it uses them.
- What the video prompt does well, according to the recipe: it names each reference and says what it is for, pairs the composition keyframe with the character sheets, asks for one continuous shot of about 10 seconds, and states the sound.
- The prompt has Muse Code read the video generation skill at https://dev.meta.ai/docs/skills/muse-video-2-guide.md before it writes the video prompt; the reference run used a local copy of the same file. To have it follow the image skill too, add https://dev.meta.ai/docs/skills/image-generation.md next to it in the prompt.
- The recipe also shows the Model API request bodies behind these tools and a direct call without Muse Code (`direct_call.py`, `run.sh`). They are out of scope for this skill (meta-model-api).
- Source: https://dev.meta.ai/docs/cookbook/muse-code-image-video-tools (retrieved 2026-12-24)

## Related

- [Generate and edit images](../references/usage/image-generation.md)
- [Create videos](../references/usage/video-generation.md)
- [Bundled skills](./bundled-skills.md)
