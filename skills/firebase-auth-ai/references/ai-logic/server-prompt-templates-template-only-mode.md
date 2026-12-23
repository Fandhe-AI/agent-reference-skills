---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/template-only-mode
---

# Template-only mode

A project-wide setting that requires all Gemini API requests through Firebase AI Logic to use server prompt templates (Preview). Blocked requests get a `403: unauthorized` error.

## Signature / Usage

Requests that use a server prompt template keep working when the mode is enforced, for example:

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

Enforce it in the Firebase console: **AI Services** > **AI Logic** > [**Settings** tab](https://console.firebase.google.com/project/_/ailogic/templates?useAutoProject=true), under **Template mode** set **Enforce template-only mode** to **Enforced**, review the dialog and click **Confirm**. To stop, turn the toggle off on the same tab and confirm.

## Options / Props

| Request | Blocked when enforced |
| --- | --- |
| Firebase AI Logic requests without a server prompt template (Gemini Developer API and Agent Platform Gemini API) | Yes |
| [Capabilities templates do not yet support](./server-prompt-templates-best-practices-and-considerations.md) | Yes |
| REST inference with templates (`templateGenerateContent`, `templateStreamGenerateContent`) | No |
| REST control-plane requests (managing templates and configurations) | No |
| `countTokens` | No |
| Gemini API requests not made through Firebase AI Logic | No |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/template-only-mode (retrieved 2026-12-23)
- **Preview**: server prompt templates are not subject to any SLA or deprecation policy and may change in backwards-incompatible ways.
- The setting applies to all apps registered in the project, and only to the project where it is enforced.
- **Before enforcing:** requests from existing app versions that do not use templates will be blocked, so update all active clients first.
- **Before enforcing:** make sure no app version, including past ones, actively uses a capability that templates do not yet support.
- When you stop enforcement, requests through Firebase AI Logic without templates are allowed again, for the whole project.
- Managing the setting needs the `firebasevertexai.configs.update` permission, included by default in the Owner, Editor, Firebase Admin, and Firebase AI Logic Admin roles.
- With [AI monitoring](./monitoring.md) enabled, the **Details** of a trace in the Google Cloud console [Trace Explorer](https://console.cloud.google.com/traces/explorer) shows which requests use templates (described as coming soon to the Firebase console).

## Related

- [Best practices and considerations](./server-prompt-templates-best-practices-and-considerations.md)
- [Get started with server prompt templates](./server-prompt-templates-get-started.md)
