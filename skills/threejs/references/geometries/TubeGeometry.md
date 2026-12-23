# TubeGeometry

Creates a tube geometry by sweeping a circle along a 3D `Curve` path.

## Signature / Usage

```js
class CustomSinCurve extends THREE.Curve {
    constructor( scale = 1 ) {
        super();
        this.scale = scale;
    }
    getPoint( t, optionalTarget = new THREE.Vector3() ) {
        const tx = t * 3 - 1.5;
        const ty = Math.sin( 2 * Math.PI * t );
        const tz = 0;
        return optionalTarget.set( tx, ty, tz ).multiplyScalar( this.scale );
    }
}

const path = new CustomSinCurve( 10 );
const geometry = new THREE.TubeGeometry( path, 20, 2, 8, false );
const material = new THREE.MeshBasicMaterial( { color: 0x00ff00 } );
const mesh = new THREE.Mesh( geometry, material );
scene.add( mesh );
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `path` | Curve | `QuadraticBezierCurve3` | A 3D curve defining the tube's path |
| `tubularSegments` | number | `64` | Number of segments along the tube |
| `radius` | number | `1` | Radius of the tube |
| `radialSegments` | number | `8` | Number of segments making up the cross-section |
| `closed` | boolean | `false` | Whether the tube ends are connected |

### Properties

| Name | Type | Description |
|------|------|-------------|
| `.tangents` | Vector3[] (readonly) | Tangents of the Frenet frames along the path |
| `.normals` | Vector3[] (readonly) | Normals of the Frenet frames along the path |
| `.binormals` | Vector3[] (readonly) | Binormals of the Frenet frames along the path |

## Notes

- Requires a custom `Curve` subclass that implements `getPoint( t )`.
- `.parameters` holds the constructor arguments; modifying it after instantiation does not update the geometry.
- Use `TubeGeometry.fromJSON( data )` to deserialize.
- Inherits from `BufferGeometry`.
- Source: https://threejs.org/docs/pages/TubeGeometry.html (three.js r188, `src/geometries/TubeGeometry.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [TorusKnotGeometry](./TorusKnotGeometry.md)
- [LatheGeometry](./LatheGeometry.md)
