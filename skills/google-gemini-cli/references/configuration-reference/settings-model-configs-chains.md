---
source: https://geminicli.com/docs/reference/configuration
---

# modelConfigs: modelChains

`modelConfigs.modelChains` holds availability policy chains defining fallback behavior for models.

## Signature / Usage

Default value of `modelConfigs.modelChains`:

```json
{
  "preview": [
    {
      "model": "gemini-3-pro-preview",
      "actions": {
        "terminal": "prompt",
        "transient": "prompt",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    },
    {
      "model": "gemini-3-flash-preview",
      "isLastResort": true,
      "maxAttempts": 10,
      "actions": {
        "terminal": "prompt",
        "transient": "prompt",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    }
  ],
  "auto-preview": [
    {
      "model": "gemini-3-pro-preview",
      "maxAttempts": 3,
      "actions": {
        "terminal": "prompt",
        "transient": "silent",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "sticky_retry",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    },
    {
      "model": "gemini-3-flash-preview",
      "isLastResort": true,
      "maxAttempts": 10,
      "actions": {
        "terminal": "prompt",
        "transient": "prompt",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    }
  ],
  "default": [
    {
      "model": "gemini-2.5-pro",
      "actions": {
        "terminal": "prompt",
        "transient": "prompt",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "sticky_retry",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    },
    {
      "model": "gemini-3.5-flash",
      "isLastResort": true,
      "maxAttempts": 10,
      "actions": {
        "terminal": "prompt",
        "transient": "prompt",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    }
  ],
  "auto-default": [
    {
      "model": "gemini-2.5-pro",
      "maxAttempts": 3,
      "actions": {
        "terminal": "prompt",
        "transient": "silent",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "sticky_retry",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    },
    {
      "model": "gemini-3.5-flash",
      "isLastResort": true,
      "maxAttempts": 10,
      "actions": {
        "terminal": "prompt",
        "transient": "prompt",
        "not_found": "prompt",
        "unknown": "prompt"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    }
  ],
  "lite": [
    {
      "model": "gemini-3.1-flash-lite",
      "actions": {
        "terminal": "silent",
        "transient": "silent",
        "not_found": "silent",
        "unknown": "silent"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    },
    {
      "model": "gemini-3.5-flash",
      "actions": {
        "terminal": "silent",
        "transient": "silent",
        "not_found": "silent",
        "unknown": "silent"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    },
    {
      "model": "gemini-2.5-pro",
      "isLastResort": true,
      "actions": {
        "terminal": "silent",
        "transient": "silent",
        "not_found": "silent",
        "unknown": "silent"
      },
      "stateTransitions": {
        "terminal": "terminal",
        "transient": "terminal",
        "not_found": "terminal",
        "unknown": "terminal"
      }
    }
  ]
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `modelConfigs.modelChains` | object | (see the JSON above) | Availability policy chains defining fallback behavior for models. Requires restart: Yes |

## Notes

- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [modelConfigs resolutions](https://geminicli.com/docs/reference/configuration)
- [model](https://geminicli.com/docs/reference/configuration)
