---
source: https://docs.grok.com/build/agents-window/reference/deeplinks
---

# Deeplinks

Deeplinks share prompts, commands, and rules with others. Clicking one opens Grok Build with the content pre-filled; the user must review and confirm, and deeplinks never trigger automatic execution.

## Signature / Usage

```typescript
const IS_WEB = false; // Set to true for web format

function generatePromptDeeplink(promptText: string): string {
  const baseUrl = IS_WEB
    ? 'https://cursor.com/link/prompt'
    : 'cursor://anysphere.cursor-deeplink/prompt';
  const url = new URL(baseUrl);
  url.searchParams.set('text', promptText);
  return url.toString();
}

const deeplink = generatePromptDeeplink("Create a React component for user authentication");
console.log(deeplink);
```

```python
from urllib.parse import urlencode, urlparse, urlunparse

IS_WEB = False  # Set to True for web format

def generate_prompt_deeplink(prompt_text: str) -> str:
    base_url = "https://cursor.com/link/prompt" if IS_WEB else "cursor://anysphere.cursor-deeplink/prompt"
    params = {"text": prompt_text}
    query_string = urlencode(params)
    return f"{base_url}?{query_string}"

deeplink = generate_prompt_deeplink("Create a React component for user authentication")
print(deeplink)
```

```typescript
const IS_WEB = false; // Set to true for web format

function generateCommandDeeplink(commandName: string, commandContent: string): string {
  const baseUrl = IS_WEB
    ? 'https://cursor.com/link/command'
    : 'cursor://anysphere.cursor-deeplink/command';
  const url = new URL(baseUrl);
  url.searchParams.set('name', commandName);
  url.searchParams.set('text', commandContent);
  return url.toString();
}

const deeplink = generateCommandDeeplink("debug-api", "Add console.log statements to debug API responses");
console.log(deeplink);
```

```typescript
const IS_WEB = false; // Set to true for web format

function generateRuleDeeplink(ruleName: string, ruleContent: string): string {
  const baseUrl = IS_WEB
    ? 'https://cursor.com/link/rule'
    : 'cursor://anysphere.cursor-deeplink/rule';
  const url = new URL(baseUrl);
  url.searchParams.set('name', ruleName);
  url.searchParams.set('text', ruleContent);
  return url.toString();
}

const deeplink = generateRuleDeeplink("typescript-strict", "Always use strict TypeScript types and avoid 'any'");
console.log(deeplink);
```

```text
cursor://anysphere.cursor-deeplink/prompt?text=Hello%20world
```

```text
https://cursor.com/link/prompt?text=Hello%20world
```

## Options / Props

| Kind | Path | Query parameters |
| --- | --- | --- |
| Prompt | `cursor://anysphere.cursor-deeplink/prompt` (web: `https://cursor.com/link/prompt`) | `text` |
| Command | `cursor://anysphere.cursor-deeplink/command` (web: `https://cursor.com/link/command`) | `name`, `text` |
| Rule | `cursor://anysphere.cursor-deeplink/rule` (web: `https://cursor.com/link/rule`) | `name`, `text` |

## Notes

- Grok Build registers the `cursor://` URL scheme and the handler id `anysphere.cursor-deeplink`; both are identifiers claimed with the operating system and were not changed by the rename. A `grok://` link opens nothing. Keep `cursor://anysphere.cursor-deeplink/...` exactly as written.
- Command deeplinks create a command (as in `.cursor/commands`) and rule deeplinks create a rule (as in `.cursor/rules`) with the given name and content; the user confirms before it is added or run.
- Web form: swap the base `cursor://anysphere.cursor-deeplink/` for `https://cursor.com/link/`; web links redirect to cursor.com where the user can open the deeplink or copy it.
- Maximum URL length is 10,000 characters (URL-encoded). Review prompts and commands before sharing so they contain no API keys, passwords, or proprietary code.
- The Python and TypeScript generators for commands and rules follow the same pattern; only the prompt Python generator is reproduced here.
- Source: https://docs.grok.com/build/agents-window/reference/deeplinks (retrieved 2026-12-07)

## Related

- [Plugins reference](./reference-plugins.md)
- [Extension API (vscode.cursor)](./extension-api.md)
