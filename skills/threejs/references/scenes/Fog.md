# Fog

Defines range fog that smoothly grows denser from no fog at `near` to full fog at `far`. Assigned to `Scene.fog`.

## Signature / Usage

```js
const scene = new THREE.Scene();
scene.fog = new THREE.Fog(0xcccccc, 10, 15);
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | `Color \| number` | — | The fog color |
| `near` | `number` | `1` | Distance from the camera at which fog begins |
| `far` | `number` | `1000` | Distance at which fog reaches full density; objects farther away are rendered entirely in the fog color |
| `name` | `string` | `''` | Optional name for the fog instance |
| `isFog` | `boolean` (readonly) | `true` | Type-testing flag |

## Methods

- `clone()` — Returns a new `Fog` with copied values.
- `toJSON(meta)` — Serializes the fog to JSON.

## Notes

- Fog smoothly grows denser between `near` and `far`. The distance is measured as depth along the camera's view direction.
- For faster density falloff, use `FogExp2` instead.
- Source: https://threejs.org/docs/pages/Fog.html (three.js r188, `src/scenes/Fog.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [FogExp2](./FogExp2.md)
- [Scene](./Scene.md)
