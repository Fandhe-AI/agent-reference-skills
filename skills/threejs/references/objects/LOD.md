# LOD

Level of Detail object. Displays different meshes based on distance from the camera to optimize rendering performance.

Inherits from: EventDispatcher → Object3D → LOD

## Signature / Usage

```js
const lod = new THREE.LOD();

lod.addLevel(highDetailMesh, 0);    // show when distance < 10
lod.addLevel(medDetailMesh, 10);    // show when distance >= 10
lod.addLevel(lowDetailMesh, 50);    // show when distance >= 50

scene.add(lod);

// In animation loop:
lod.update(camera);
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `autoUpdate` | boolean | If `true`, the renderer calls `update()` automatically (default: `true`) |
| `isLOD` | boolean (readonly) | Always `true`; used for type testing |
| `levels` | Array | Array of `{ distance, hysteresis, object }` entries sorted by distance |
| `transition` | boolean | Whether adjacent levels crossfade instead of switching at once (default: `false`) |

## Methods

- `addLevel(object, distance?, hysteresis?): this` — adds an object to display when camera is `distance` or farther away
- `getCurrentLevel(): number` — returns the index of the currently active level
- `getObjectForDistance(distance): Object3D | null` — returns the object of the level that is active at the given distance (the last level whose distance, reduced by `distance * hysteresis` if its object is visible, is less than or equal to it, or the first level if there is none); `null` if no levels are defined
- `getTransitionProgress(): number` — progress of the crossfade from the current level to the next, `0` to `1`; `0` when the current level is drawn alone
- `removeLevel(distance): boolean` — removes the level whose distance value equals the given distance; returns `true` if removed
- `update(camera): void` — updates which level is visible based on camera distance
- `toJSON(): Object` — serializes the LOD to JSON

## Notes

- Levels are sorted in ascending order by distance; the closest (0) shows highest detail.
- If `autoUpdate` is `true`, calling `update()` manually in the render loop is not necessary.
- `hysteresis` (fraction of distance) is a threshold to avoid flickering at LOD boundaries. With `transition`, it is instead the band before the level's distance over which it fades in while the previous level fades out; both levels are visible in the band and their materials blend them with the TSL `lodTransition` or `lodDither()` (see [TSL](../nodes/TSL.md)).
- Migration (r187 → r188): added `transition` and `getTransitionProgress()` (https://github.com/mrdoob/three.js/pull/35956).
- Source: https://threejs.org/docs/pages/LOD.html (three.js r188, `src/objects/LOD.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Mesh.md](./Mesh.md)
