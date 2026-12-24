---
source: https://dev.meta.ai/docs/muse-code/interactive#generate-images
---

# Generate and edit images

Ask Muse Code for an image, such as a hero image for a landing page or a sprite for a game, and it makes one with [Muse Image 2](https://dev.meta.ai/docs/muse-image). Point it at images in your project, or attach them, and it edits or combines them instead. Requires Muse Code 1.5.0 or later.

## Signature / Usage

Ask in plain language. Snippet taken from https://dev.meta.ai/docs/cookbook/muse-code-image-video-tools (part of a longer prompt):

```text
Use your image tool for every new picture, and pass the matching files in assets/ as image_paths so the characters stay on-model:
- a wide hero still of Pip pouring tea in the snowy shop from assets/snow_set.png, with the left third calm and dark enough for white text; it is also the hero video's poster
- a chalkboard menu that reads exactly: PIP'S TEA, Snowmelt Green $3, Ember Chai $4, Honey Oolong $4
- a card of Pip from assets/pip_sheet.png and a card of Wren from assets/wren_sheet.png
```

## Options / Props

| What you want | What Muse Code does by default |
| --- | --- |
| A picture, such as a hero image or a sprite | Generates it with Muse Image 2 |
| A change to existing images, or a combination of them | Edits or combines the images you point it at or attach |
| A poster, infographic, diagram, chart or slide, where the words and numbers must be exact | Builds the image in code, such as HTML or SVG rendered to PNG, and can place a generated picture inside that layout |

## Notes

- Each result is saved under `generated_images/`. Muse Code sees the image itself, so it can check the result before using the file in your code.
- Either way, it checks the result against your request and fixes it before handing it back. To get the other approach (generated or built in code), say so in your request.
- On a subscription, images come out of your [usage allowance](https://dev.meta.ai/docs/muse-code/subscriptions).
- Changelog 1.5.0 adds that generated images show inline in the terminal as they arrive, in Ghostty, Kitty, iTerm2 and WezTerm.
- This page covers making and editing images. Attaching an image as input and its `[Image #N]` label are in [images-and-reasoning.md](./images-and-reasoning.md); turning an image into a video is in [video-generation.md](./video-generation.md).
- The Muse Image API itself is not covered by this skill (meta-model-api).
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [images-and-reasoning.md](./images-and-reasoning.md)
- [video-generation.md](./video-generation.md)
- [3d-asset-creation.md](./3d-asset-creation.md)
- [Build a site with the image and video tools](../../samples/image-video-site.md)
