---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/get-started
---

# Get started with server prompt templates

Server prompt templates (Preview) keep the prompt, schema, and configuration server-side; the client sends only a template ID and the template's input values. This protects the prompt from client-side exposure and lets you update it without releasing a new app version.

## Signature / Usage

Workflow: create the template in the [Firebase console](https://console.firebase.google.com/project/_/ailogic/templates?useAutoProject=true) (**AI Services** > **AI Logic** > **Prompt templates**), test it there, then call it from your app through a `TemplateGenerativeModel`.

A template is Dotprompt-based. The frontmatter between the triple dashes holds the model name (required) and optionally model configuration, input validation, or schema. The body holds the prompt (required), optionally with system instructions and Handlebars input variables.

```text
---
model: 'gemini-4-hydrogen'
---

{{role "system"}}
All output must be a clearly structured invoice document.
Use a tabular or clearly delineated list format for line items.

{{role "user"}}
Create an example customer invoice for a customer named {{customerName}}.
```

Call the template from the app (`getTemplateGenerativeModel` comes from `firebase/ai`; `app` is your initialized Firebase app):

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

| Request field (`TemplateRequest`) | Description |
| --- | --- |
| `templateId` | ID of the server prompt template |
| `templateVariables` | Key-value map that populates the template's input variables |
| `toolConfig` | Optional. Only retrieval / grounding configs are supported for templates with `generateContent` (unary and streaming) |

| Console identifier | Description |
| --- | --- |
| Template name | Display name, visible only in Firebase interfaces |
| Template ID | Unique within the Firebase project; max 63 characters; lowercase letters, numbers, and hyphens; cannot be changed later. A versioned form such as `my-first-template-v1-0-0` is recommended |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/get-started (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and may change in backwards-incompatible ways. `TemplateGenerativeModel` is marked beta in `@firebase/ai` 3.2.0.
- The [context caching page](./context-caching.md) says that templates do not yet support function calling or chat; this guide links to guidance for both.
- Works with any Gemini model that Firebase AI Logic supports, **except Gemini Live API models**. Some features are [not yet supported](https://firebase.google.com/docs/ai-logic/server-prompt-templates/best-practices-and-considerations).
- For multi-turn interactions (chat and function calling), do this guide first, then follow the [multi-turn guidance](https://firebase.google.com/docs/ai-logic/server-prompt-templates/multi-turn-interactions).
- Prerequisite: the [getting started guide](./get-started.md).
- After creating or updating a template, you may need to wait a couple of minutes for it to propagate before your code can access it.
- The code uses the Gemini Developer API. For the Agent Platform Gemini API, use `AgentPlatformBackend`; if you have location-based requirements, see [advanced workflows](./server-prompt-templates-advanced-workflows.md).

### Permissions

Needed to create and manage templates; all are included in the Owner role by default. Each is prefixed with `firebasevertexai.googleapis.com/promptTemplates.`: `create`, `get`, `update`, `delete`, `list`, `updateLock`.

### Create and test in the console

1. Click **Create new template** and pick a starter template (the guide assumes `Input + System Instructions`); you can change it completely.
2. Click **Save template** before testing. You can edit or delete the template later.
3. Enter values for input variables in **Test input** (for example `{"customerName": "Jane"}`). If several Gemini API providers are enabled, you may be able to choose one; this choice applies only to console test requests.
4. Click **Create formatted test request**, review it, and iterate.
5. Click **Run prompt test**. **Important:** each run might incur costs, depending on your Gemini API provider and pricing plan.
6. Before using the template from your app, [lock it](./server-prompt-templates-manage-templates.md) with the lock icon, then click **Close**.

## Related

- [Manage templates](./server-prompt-templates-manage-templates.md)
- [Advanced workflows](./server-prompt-templates-advanced-workflows.md)
- [Template format, syntax, and examples](https://firebase.google.com/docs/ai-logic/server-prompt-templates/syntax-and-examples)
