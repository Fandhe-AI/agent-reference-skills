---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Attach images and see reasoning

Reference pasted images by label, and view the agent's reasoning summary.

## Signature / Usage

Paste or drop an image into the composer and Muse Code gives it an `[Image #N]` label the model can see. Refer to an image by its number, such as "what's the error in `[Image #2]`?", and the agent knows which one you mean.

Snippet taken from https://dev.meta.ai/docs/muse-code/asset-generation

```text
Create a 3D model of the object in [Image #1]. Keep its shape,
proportions, colours and materials. Use it as a prop in this project.
```

## Notes

- The labels and their source paths survive resume and fork, and rewind.
- To turn a reference image into a textured model for your project, see the asset-generation pages.
- While the agent works, Muse Code shows a live one-line **reasoning summary** in the status row (on by default). To commit the model's full reasoning into your transcript, turn on `show_reasoning` in settings. It's off by default and independent of the summary line.
- Reasoning effort governs how much reasoning the model produces (`--reasoning-effort` or `/effort`).
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-07)

## Related

- [3d-asset-creation.md](./3d-asset-creation.md)
- [session-model.md](./session-model.md)
