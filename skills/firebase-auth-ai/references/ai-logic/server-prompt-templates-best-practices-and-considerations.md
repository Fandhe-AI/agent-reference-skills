---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/best-practices-and-considerations
---

# Server prompt templates: best practices and considerations

Recommendations for versioning, protecting and validating server prompt templates (Preview), and the features templates do not yet support.

## Signature / Usage

Before you use a template in production:

1. Append a semantic version to the template ID, and control the ID with [Remote Config](./server-prompt-templates-versioning-with-remote-config.md).
2. [Lock the template](./server-prompt-templates-manage-templates.md).
3. Enforce [template-only mode](./server-prompt-templates-template-only-mode.md).
4. Write strong input validation in the template frontmatter, as in the example below.

Input validation can help protect against prompt injection and can help ensure that requests succeed and responses are as expected.

Snippet taken from <https://firebase.google.com/docs/ai-logic/server-prompt-templates/syntax-and-examples>

```text
---
model: 'gemini-4-hydrogen'
input:
  default:
    isVipCustomer: false
  schema:
    customerName: string, the customers name  # string, number, and boolean types are defined like this
    productNames?(array, list of products to include in the invoice): string  # optional fields are marked with a ?
    isVipCustomer?: boolean, whether or not the customer is a VIP
---
```

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/best-practices-and-considerations (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and may change in backwards-incompatible ways.

### Version your templates

- Append a [semantic version](https://semver.org/) to template IDs.
- Use [Remote Config](./server-prompt-templates-versioning-with-remote-config.md) to change the template and other request values easily.

### Protect your template

- Avoid editing templates used in production unless you have thoroughly tested the change.
- Lock your template before going to production, especially templates actively used by code. Locking protects against unintentional edits but does **not** entirely block editing: a project member with the appropriate permissions can always unlock it. See [manage templates](./server-prompt-templates-manage-templates.md).
- With [AI monitoring](./monitoring.md) enabled, the **Details** of a trace in the Google Cloud console [Trace Explorer](https://console.cloud.google.com/traces/explorer) shows which requests use server prompt templates (described as coming soon to the Firebase console).

### Protect usage of the Gemini API

- Write strong input validation for your input variables. See [syntax and examples](./server-prompt-templates-syntax-and-examples.md).
- Enforce [template-only mode](./server-prompt-templates-template-only-mode.md) so that all Gemini API requests through Firebase AI Logic must use a server prompt template.

### Capabilities of Firebase AI Logic not yet supported

Check the [release notes](https://firebase.google.com/support/releases) for updates.

- Bidirectional streaming (Gemini Live API)
- Hybrid or on-device inference
- Constraining the output to a list of enums

With AI monitoring in the Firebase console, the template ID is also not yet populated in any record.

### Dotprompt elements not yet supported

Templates **will likely soon** support:

- The [JSON schema specification](https://json-schema.org/) for input and output schemas in frontmatter. This specification is not supported in non-template requests either; only the [OpenAPI schema specification](https://swagger.io/specification/) is supported.
- Wildcard field definitions with `*`.
- `@key`, or generally iterating over the fields of an object input.
- `@root`, which references the root variable context regardless of the current `this`.

Templates **will likely not** support:

- Partials (reusable template snippets included in other templates).

### Other considerations

- Templates created in the console's guided UI are provisioned in all [supported regions](./locations.md). With the Agent Platform Gemini API (formerly Vertex AI), if you need location restrictions, [set the template's location](./server-prompt-templates-advanced-workflows.md) with the REST API.
- You can [provide a template as a file](./server-prompt-templates-advanced-workflows.md) with the REST API. Templates do **not** support a schema defined in app code and passed into the template.
- A template cannot **directly** interact with other server-side resources in your project (such as a database), except for Cloud Storage for Firebase URLs, which can be provided as input variables.
- The [multi-turn page](./server-prompt-templates-multi-turn-interactions.md) does document function declarations (with their parameter schemas) supplied from client code in `startChat`.

## Related

- [Syntax and examples](./server-prompt-templates-syntax-and-examples.md)
- [Template-only mode](./server-prompt-templates-template-only-mode.md)
- [Manage templates](./server-prompt-templates-manage-templates.md)
