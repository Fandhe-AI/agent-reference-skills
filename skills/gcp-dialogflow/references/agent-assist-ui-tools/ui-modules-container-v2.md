---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules-container-v2
---

# UI Modules Container V2

The container V2 improves on the initial container: it uses a reactive display with dynamic panels and a unified feed of suggestions so the most impactful suggestions and key tools are always accessible to the agent. If you use the companion agent, use the companion agent UI module instead of the container.

## Signature / Usage

### Import and embed

Import the module in your HTML page with the following code:

```html
<script src="https://www.gstatic.com/agent-assist-ui-modules/v2/container.js"></script>
```

Embed the module with the following tag:

```html
<agent-assist-ui-modules-v2>
```

### Localization

To load the container in a specific language, prepend the locale code to the script path. Example for Japanese:

```html
<script src="https://www.gstatic.com/agent-assist-ui-modules/ja/v2/container.js"></script>
```

### Set inputs

Inputs are JavaScript objects or other complex property types which must be assigned on the element instance directly:

```javascript
const el = document.querySelector('agent-assist-ui-modules-v2');
el.propertyName = value;
```

### Types

`BooleanString` (a type expression, not a statement):

```text
"true" | "false"
```

`KnowledgeAssistV2Config`:

```typescript
interface KnowledgeAssistV2Config {
  /** Configuration for how suggested article links are opened. */
  articleLinkConfig?: {
    /** Whether to open the article in a new tab or in a popup window. Defaults to 'blank' (new tab). */
    target?: "blank" | "popup";
    /** Options to configure the popup's size and location. */
    popupWindowOptions?: string;
    /** The field name on the document metadata if a separate article link source is provided. */
    linkMetadataKey?: string;
  };
  /** Whether to show the Copy Answer button on suggestions. */
  showCopyAnswer: boolean;
  /** Whether to show the Paste Answer button on suggestions. */
  showPasteAnswer: boolean;
}
```

## Options / Props

### Attributes

| Property name | Type | Comment |
|---|---|---|
| `features` | string | Comma-separated list of Agent Assist suggestion feature keys to render. Supported list: `AGENT_COACHING`, `CONVERSATION_SUMMARIZATION`, `SMART_REPLY`, `KNOWLEDGE_SEARCH`, `PROACTIVE_GENERATIVE_KNOWLEDGE_ASSIST`. Ignored if `use-configured-features` is set to `true`. |
| `use-configured-features` | BooleanString | Whether to dynamically load the suggestion features configured on the conversation profile instead of hardcoding them in `features`. Defaults to `"false"`. |
| `disabled-features` | string | Comma-separated list of suggestion features to exclude when `use-configured-features` is `"true"`. Example: `"SMART_REPLY,CONVERSATION_SUMMARIZATION"`. |
| `session-id` | string | Optional session ID for non-conversation-based usage, such as with Generative knowledge assist. |
| `show-header` | BooleanString | Whether to show the Agent Assist branding header. Defaults to `"false"`. |
| `show-dark-mode-toggle` | BooleanString | Whether to show the toggle for dark mode versus light mode. Defaults to `"true"`. |
| `namespace` | string | Optional namespace limit. Only needed if implementing multiple UI module instances on a single page. |
| `handoff-summarization-enabled` | BooleanString | Whether to automatically trigger conversation summarization for when an existing conversation is initialized. Defaults to `"false"`. |

### Inputs

| Property name | Type | Comment |
|---|---|---|
| `knowledgeAssistCardConfig` | KnowledgeAssistV2Config | Optional configurations for Generative Knowledge Assist cards, including copying/pasting answers and customizing article link targets. |

## Notes

- Attributes are string-based component properties which can be set in HTML or using `setAttribute()` in JavaScript.
- Unlike V1, you must initialize the UI module connector separately in V2; many of the properties on the V1 container apply only to the connector. See the UI modules page for the connector setup.
- Supported locales: Arabic (`ar`), Chinese (Simplified) (`zh_cn`), Croatian (`hr`), English (Australia) (`en_au`), English (Canada) (`en_ca`), English (United Kingdom) (`en_gb`), Filipino (`fil`), French (`fr`), French (Canada) (`fr_ca`), German (`de`), Hindi (`hi`), Hungarian (`hu`), Italian (`it`), Japanese (`ja`), Korean (`ko`), Malay (`ms`), Norwegian (`no`), Polish (`pl`), Portuguese (Brazil) (`pt_br`), Romanian (`ro`), Russian (`ru`), Spanish (`es`), Swedish (`sv`), Thai (`th`), Turkish (`tr`), Vietnamese (`vi`).
- If no locale is specified, the container defaults to English (`en`), loaded from the root path (the `v2/container.js` script above).
- The source shows `<agent-assist-ui-modules-v2>` as an opening tag only.
- In the inputs snippet, `propertyName` and `value` stand for an input name (such as `knowledgeAssistCardConfig`) and its value.
- The source fences `BooleanString` and `KnowledgeAssistV2Config` as `javascript`; they are TypeScript type declarations.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules-container-v2 (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-modules.md](./ui-modules.md)
- [ui-modules-events-documentation.md](./ui-modules-events-documentation.md)
