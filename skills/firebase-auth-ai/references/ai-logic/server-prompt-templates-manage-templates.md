---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/manage-templates
---

# Manage server prompt templates

Edit, lock, delete, duplicate, and version server prompt templates (Preview) in the Firebase console.

## Signature / Usage

All actions start in the console under **AI Services** > **AI Logic** > [**Prompt templates**](https://console.firebase.google.com/project/_/ailogic/templates?useAutoProject=true).

| Action | Steps |
| --- | --- |
| Edit | Click the template; if it is locked, click the lock icon to unlock; edit and **Save**; lock it again if it was locked; **Close** |
| Lock | Click the template, click the lock icon (top-right), **Close** |
| Delete | At the end of the template's row, open the row control > **Delete**, then confirm with **Delete** |
| Duplicate | At the end of the template's row, open the row control > **Duplicate**, then increment the version in the new template ID |

Your app selects a template version by its template ID.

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

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/manage-templates (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and may change in backwards-incompatible ways.
- You can edit any unlocked template. Avoid editing templates used in production: changes are used by requests from your app nearly immediately and can break the app or change its behavior. Iterate with versioned templates instead.
- **Important:** always lock your template before going to production, and lock templates that code actively uses.
- Locking protects against unintentional edits but does **not** entirely block editing: a project member with the appropriate permissions can always unlock the template.
- **Caution:** deleting a template cannot be undone, and **any request from your app that uses a deleted template will fail**. You can create a new template with the same template ID afterwards.
- Versioning: append a [semantic version](https://semver.org/) to the template ID (for example `my-first-template-v1-0-0`); [use Remote Config](https://firebase.google.com/docs/ai-logic/server-prompt-templates/versioning-with-remote-config) to switch templates and other request values; or, for standard versioning infrastructure, provide templates as files with the [REST API](./server-prompt-templates-advanced-workflows.md).
- If [AI monitoring](https://firebase.google.com/docs/ai-logic/monitoring) is enabled, the **Details** of a trace in the Google Cloud console [Trace Explorer](https://console.cloud.google.com/traces/explorer) shows which requests use server prompt templates (described as coming soon to the Firebase console).

## Related

- [Get started with server prompt templates](./server-prompt-templates-get-started.md)
- [Advanced workflows](./server-prompt-templates-advanced-workflows.md)
