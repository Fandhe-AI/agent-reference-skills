---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/advanced-workflows
---

# Advanced workflows for server prompt templates

Use the [Firebase AI Logic REST API](https://firebase.google.com/docs/reference/ai-logic/rest) when the console's guided UI is not enough: to set a specific location for a template, or to provide a template as a file.

## Signature / Usage

Create the template with the [`projects.locations.templates.create`](https://firebase.google.com/docs/reference/ai-logic/rest/v1beta/projects.locations.templates/create) endpoint; the same endpoint accepts the contents of a server prompt template file. The app then references the template by its ID.

Snippet taken from <https://firebase.google.com/docs/ai-logic/server-prompt-templates/get-started>

```javascript
// ...

// Initialize the Gemini Developer API backend service.
const ai = getAI(app, { backend: new GoogleAIBackend() });

// Create a `TemplateGenerativeModel` instance.
const model = getTemplateGenerativeModel(ai);

const customerName = 'Jane';

const result = await model.generateContent({
  // Specify your template ID.
  templateId: 'my-first-template-v1-0-0',
  // Provide the values for any input variables required by your template.
  templateVariables: {
    customerName: customerName,
  },
});

const response = result.response;
const text = response.text();
```

## Options / Props

| How the template is created | Provisioned in | Usable with |
| --- | --- | --- |
| Console guided UI | All locations, including `global` | Both Gemini API providers |
| REST API with location `global` | All locations, including `global` | Both Gemini API providers |
| REST API with any other location | Only that location | Agent Platform Gemini API only |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/advanced-workflows (retrieved 2026-12-23)
- **Preview**: server prompt templates are not subject to any SLA or deprecation policy and may change in backwards-incompatible ways.
- With the REST API, using the same template ID overwrites an unlocked template. A locked template cannot be overwritten.
- REST `templateGenerateContent` / `templateStreamGenerateContent` requests must use the endpoint of your provider: [Gemini Developer API](https://firebase.google.com/docs/reference/ai-logic/rest/v1beta/projects.templates) or [Agent Platform Gemini API](https://firebase.google.com/docs/reference/ai-logic/rest/v1beta/projects.locations.templates).

### Set a specific location (Agent Platform Gemini API only)

- Applies if your app has location-based requirements, or if it uses the Agent Platform Gemini API and specifies a [location for accessing a model](https://firebase.google.com/docs/ai-logic/locations?api=vertex).
- A template provisioned in all supported locations works with any available location in your app's request; you don't have to use `global`.
- To restrict a template to one location, create it with the REST API and set that location (for example `europe-west4`) explicitly, not `global`.
- The location where your app accesses the model **must** match the template's location, otherwise the request fails (regional isolation). The official step writes `eu` in parentheses although its example location is `europe-west4`.
- On the client, the location is the optional argument of the `AgentPlatformBackend` constructor (default `global`).
- The console's template list shows only templates provisioned at least in `global`.

## Related

- [Get started with server prompt templates](./server-prompt-templates-get-started.md)
- [Manage templates](./server-prompt-templates-manage-templates.md)
