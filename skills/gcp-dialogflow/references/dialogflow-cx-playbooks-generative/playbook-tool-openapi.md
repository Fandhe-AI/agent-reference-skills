---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool
---

# Playbook OpenAPI tools

An OpenAPI tool connects a playbook to an external API from an OpenAPI schema in YAML or JSON format. By default the agent calls the API on your behalf; alternatively, OpenAPI tools can be executed on the client side (see [playbook-tool-function.md](./playbook-tool-function.md)). Test the tool with the Test tool feature on the tool page, or in the example view when you add a tool invocation to an example.

## Signature / Usage

### Example YAML schema

```yaml
openapi: 3.0.0
info:
  title: Simple Pets API
  version: 1.0.0
servers:
  - url: 'https://api.pet-service-example.com/v1'
paths:
  /pets/{petId}:
    get:
      summary: Return a pet by ID.
      operationId: getPet
      parameters:
        - in: path
          name: petId
          required: true
          description: Pet id
          schema:
            type: integer
      responses:
        200:
          description: OK
  /pets:
    get:
      summary: List all pets
      operationId: listPets
      parameters:
        - name: petName
          in: query
          required: false
          description: Pet name
          schema:
            type: string
        - name: label
          in: query
          description: Pet label
          style: form
          explode: true
          required: false
          schema:
            type: array
            items:
              type: string
        - name: X-OWNER
          in: header
          description: Optional pet owner provided in the HTTP header
          required: false
          schema:
            type: string
        - name: X-SESSION
          in: header
          description: Dialogflow session id
          required: false
          schema:
            $ref: "@dialogflow/sessionId"
      responses:
        '200':
          description: An array of pets
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/Pet'
    post:
      summary: Create a new pet
      operationId: createPet
      requestBody:
        description: Pet to add to the store
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Pet'
      responses:
        '201':
          description: Pet created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Pet'
components:
  schemas:
    Pet:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          format: int64
        name:
          type: string
        owner:
          type: string
        label:
          type: array
          items:
            type: string
```

The internal schema reference `@dialogflow/sessionId` can be used as a parameter schema type (see the `X-SESSION` header above): with it, the Dialogflow CX session ID of the current conversation is supplied as the parameter value.

## Notes

### OpenAPI tool limitations

- The supported parameter types are `path`, `query` and `header`; the `cookie` parameter type isn't supported.
- Parameters defined by the OpenAPI schema support the data types `string`, `number`, `integer`, `boolean` and `array`; the `object` type isn't supported.
- You can't specify query parameters in the console example editor.
- The request and response bodies must be empty or use the `application/json` format.
- `$ref` targets (release notes, December 14, 2026): schema parsing for OpenAPI tools, playbooks and agent import or restore rejects non-HTTP(S) external and relative targets (`file:`, `classpath:`, relative paths, other URI schemes, malformed URIs, invalid `@dialogflow/` references, external OpenAPI 3.0 `discriminator.mapping` values) and references resolving to loopback, link-local, private, multicast or other restricted network ranges. Use in-document `#/` references instead of external ones (or supported `@dialogflow/` references on OpenAPI tools).

### Schema generation

- When you provide a schema, click **Use Gemini** to create it with generative AI. Provide a request URL, an HTTP method (such as GET or POST), sample input, sample output and a text prompt describing the tool. You can edit the generated schema and add URLs and methods manually.

### Other notes

- The source also shows the same API as a JSON schema; omitted here because it repeats the YAML example.
- The source repeats the `X-SESSION` entry as a separate `@dialogflow/sessionId` snippet; it is left out because it repeats the entry in the schema above, and in the source it indents `in: header` and the following keys by 3 spaces under `- name: X-SESSION`, which is not valid YAML.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 14, 2026; retrieved 2026-12-24)

## Related

- [playbook-tool.md](./playbook-tool.md)
- [playbook-tool-openapi-auth.md](./playbook-tool-openapi-auth.md)
- [playbook-tool-function.md](./playbook-tool-function.md)
- [playbook-example.md](./playbook-example.md)
