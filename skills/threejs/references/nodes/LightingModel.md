# LightingModel

Abstract base class for implementing lighting models used by node materials. Defines hook methods executed at different points during light evaluation.

## Signature / Usage

```js
class LightingModel {
	constructor() {}
}
```

## Methods

| Method | Description |
|--------|-------------|
| `start(builder)` | Sets up lighting model/context data used later in evaluation |
| `direct(lightData, builder)` | Direct light term; executed for directional/point/spot light nodes |
| `directRectArea(lightData, builder)` | Direct light term for rect area light nodes |
| `indirect(builder)` | Indirect light term |
| `ambientOcclusion(builder)` | Ambient occlusion term; must be called manually from `indirect()` |
| `indirectRadiance(radianceAt, builder)` | Abstract; reflects ambient and hemisphere lights as a distant environment. Called by the light nodes while they are set up |
| `isRequired(lightsNode)` | Whether the model is required for the given lights; by default it is skipped if there are no lights |
| `finish(builder)` | Final tasks, e.g. updating outgoing light |

## Notes

- All methods are abstract; concrete lighting models (e.g. `PhysicalLightingModel`) implement the subset they need.
- Migration (r187 → r188): added `indirectRadiance()` and `isRequired()`.
- Source: https://threejs.org/docs/pages/LightingModel.html (three.js r188, `src/nodes/core/LightingModel.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [PhysicalLightingModel](./PhysicalLightingModel.md)
