# AST

## Signature / Usage

Plugins share the adapter's AST, so none resolves references itself. An `InputNode` holds the schemas and the operations, whose parameters, bodies, and responses link to schema nodes.

Every node has a `kind`, and schema nodes also have a `type`. See [AST and node builders](../kit/ast.md).

Snippet taken from https://kubb.dev/docs/5.x/reference/kit/ast#node-tree:

```mermaid
flowchart TD
  input[InputNode]:::core --> schemas["schemas: SchemaNode[]"]
  input --> operations["operations: OperationNode[]"]
  input --> meta["meta: InputMeta"]
  operations --> parameters["parameters: ParameterNode[]"]
  operations --> requestBody["requestBody: RequestBodyNode"]
  operations --> responses["responses: ResponseNode[]"]
  requestBody --> content["content: ContentNode[]"]
  responses --> content
  schemas --> properties["properties: PropertyNode[]"]
  parameters --> schema["schema: SchemaNode"]
  properties --> schema
  content --> schema
```

## Notes

- The 5.x docs have no standalone concept page. This page is the section of the architecture page; the details are in [kit/ast](../kit/ast.md).
- Migration (5.20 → 5.40): most of `ast.http` / `ast.auth` / `ast.server` were removed (v5.23.0, #4687; only `ast.http.isOperation` remains), the macro engine is `ast.macro.apply`, and the schema guards live under `ast.schema` (`ast.schema.narrow`, `ast.schema.is`). See [kit/ast](../kit/ast.md) for the 5.40 helper list and its Migration note.
- Source: https://kubb.dev/docs/5.x/introduction/architecture#ast (`docs/5.x/introduction/architecture.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [kit/ast](../kit/ast.md)
- [architecture](./architecture.md)
- [macros](./macros.md)
- [printers](./printers.md)
- [concepts-plugins](./concepts-plugins.md)
