---
source: https://firebase.google.com/docs/remote-config/templates/server
---

# Manage server templates

Work with versions of the server template (Preview) in the Firebase console.

## Signature / Usage

Example server template:

```json
{
  "parameters": {
    "preamble_prompt": {
      "defaultValue": {
        "value": "You are a helpful assistant who knows everything there is to know about Firebase! "
      },
      "description": "Add this prompt to the user's prompt",
      "valueType": "STRING"
    },
    "model_name": {
      "defaultValue": {
        "value": "gemini-4-hydrogen"
      },
      "valueType": "STRING"
    },
    "generation_config": {
      "defaultValue": {
        "value": "{\"maxOutputTokens\": 2048}"
      },
      "valueType": "JSON"
    }
  },
  "version": {
    "versionNumber": "19",
    "isLegacy": true
  }
}
```

## Options / Props

| Task | Console path (Remote Config, Server selected) |
| --- | --- |
| List versions | Parameters page, clock icon, Change history |
| Compare versions | Change history, context menu of a version, Compare with selected version |
| Roll back | Change history, select the version, confirm |
| Delete a version | Change history, More, Delete |
| Download | Parameters or Conditions page, Menu, Download current config file |
| Publish | Menu, Publish from a file; the file is validated first |

## Notes

- A publish or rollback applies immediately. Running servers use it after their next `load()`.
- Publishing replaces the whole template: parameters missing from the file are deleted.
- Only User in random percentage and custom signal conditions are supported. Remove client-specific conditions before you publish a template that was exported from a client template, because unsupported conditions cause an error during upload.
- `experimentValue`, `rolloutValue`, and `personalizationValue` exist only in client templates.
- Up to 300 versions are stored for server templates, separately from client templates.
- Source: https://firebase.google.com/docs/remote-config/templates/server (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Server environments](./server.md)
- [Parameters and conditions in server templates](./parameters-server.md)
- [Templates and versioning](./templates.md)
