# NodeMaterialLoader

A special type of material loader for loading node materials. Extends `MaterialLoader` (inheritance: `Loader` → `MaterialLoader` → `NodeMaterialLoader`).

## Signature / Usage

```js
const loader = new NodeMaterialLoader( manager );
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `nodeMaterials` | Object\<string, NodeMaterial.constructor\> | Dictionary of node material types |
| `nodes` | Object\<string, Node\> | Deserialized node instances keyed by UUID; assigned to the node properties of the parsed material |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `new NodeMaterialLoader(manager)` | NodeMaterialLoader | Constructs a new node material loader. `manager`: a reference to a loading manager |
| `createMaterialFromType(type)` | Material | Creates a node material from the given type (overrides `MaterialLoader#createMaterialFromType`) |
| `parse(json)` | Material | Parses the node material from the given JSON (overrides `MaterialLoader#parse`) |
| `setNodeMaterials(value)` | NodeMaterialLoader | Defines the dictionary of node material types, defined as `<classname,class>` |
| `setNodes(value)` | NodeMaterialLoader | Defines the dictionary of deserialized node instances, defined as `<uuid,node>` |

## Notes

- Source: https://threejs.org/docs/pages/NodeMaterialLoader.html (three.js r188, `src/loaders/nodes/NodeMaterialLoader.js`)

## Related

- [MaterialLoader](./MaterialLoader.md)
- [NodeLoader](./NodeLoader.md)
- [NodeObjectLoader](./NodeObjectLoader.md)
