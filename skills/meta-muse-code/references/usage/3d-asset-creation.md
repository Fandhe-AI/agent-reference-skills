---
source: https://dev.meta.ai/docs/muse-code/asset-generation
---

# Create 3D assets

Create a textured 3D object for a game, scene or visualization from a description or reference image. Muse Code prepares an image of the object, generates the 3D model and saves the files in your project.

## Signature / Usage

```bash
cd /path/to/your/project
muse
```

From a description:

```text
Create a textured 3D model of a small brass lantern for my browser game.
Give it a rounded handle, a square base and weathered metal surfaces.
Make the whole lantern visible in the reference image.
```

From your image (paste or drop it into the composer, then refer to its label):

```text
Create a 3D model of the object in [Image #1]. Keep its shape,
proportions, colours and materials. Use it as a prop in this project.
```

Using the generated files:

```text
Load the generated lantern GLB into my existing Three.js scene.
Place it beside the player, scale it to fit the scene, and keep the
original generated files unchanged.
```

## Notes

- 3D asset creation is built into Muse Code and included in every subscription plan; it counts towards your subscription allowance. No plugin or separate 3D service is needed. It isn't available with pay-as-you-go API keys or as a public Meta Model API endpoint.
- Muse Code first creates a reference image with Muse Image 2, then uses it to generate the 3D asset. The reference image determines appearance, so correct it before requesting another model. Ask for one asset per object.
- With your own image, Muse Code prepares a new render first (changes view, background and lighting while aiming to preserve the object); the 3D model is generated from that prepared image. Review it before using the model. If the render changes a part or loses a detail that matters, describe the difference and ask Muse Code to correct the reference image first.
- A useful reference: one object, centred and fully visible with space around edges; a three-quarter view showing front, one side and top; a plain background without other objects; soft, even lighting without strong shadows or reflections.
- The 3D tool accepts images prepared by the image tool in the current run. If you resume a session, ask for a fresh reference image. Copying an earlier generated image to a new path doesn't make it eligible.
- The 3D tool works with Muse Wonder, Muse Spark and Muse Ember; Muse Wonder Full is not required. Ask for Nano for quick iteration, or Pro for higher quality if your plan includes it. For low-poly, say so and include the number of faces you want.
- Output is saved in a new folder under `generated_models/`; Muse Code returns the path to the primary model file and companion files. GLB is the default format. Keep the folder together so companion textures remain available. There is no built-in 3D viewer. Models have a normalised size rather than real-world dimensions, so set the final scale in the scene.
- Source: https://dev.meta.ai/docs/muse-code/asset-generation (retrieved 2026-12-24)

## Related

- [3d-asset-limits-recovery.md](./3d-asset-limits-recovery.md)
- [images-and-reasoning.md](./images-and-reasoning.md)
