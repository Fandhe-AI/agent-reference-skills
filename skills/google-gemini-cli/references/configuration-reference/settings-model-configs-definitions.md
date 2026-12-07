---
source: https://geminicli.com/docs/reference/configuration
---

# modelConfigs: modelDefinitions

`modelConfigs.modelDefinitions` is the registry of model metadata, including tier, family, and features.

## Signature / Usage

Default value of `modelConfigs.modelDefinitions`:

```json
{
  "gemini-3.1-flash-lite": {
    "tier": "flash-lite",
    "family": "gemini-3",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": true
    }
  },
  "gemini-3.5-flash-lite": {
    "tier": "flash-lite",
    "family": "gemini-3",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": true
    }
  },
  "gemini-3.1-pro-preview": {
    "tier": "pro",
    "family": "gemini-3",
    "isPreview": true,
    "isVisible": true,
    "features": {
      "thinking": true,
      "multimodalToolUse": true
    }
  },
  "gemini-3.1-pro-preview-customtools": {
    "tier": "pro",
    "family": "gemini-3",
    "isPreview": true,
    "isVisible": false,
    "features": {
      "thinking": true,
      "multimodalToolUse": true
    }
  },
  "gemini-3-pro-preview": {
    "tier": "pro",
    "family": "gemini-3",
    "isPreview": true,
    "isVisible": true,
    "features": {
      "thinking": true,
      "multimodalToolUse": true
    }
  },
  "gemini-3-flash-preview": {
    "tier": "flash",
    "family": "gemini-3",
    "isPreview": true,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": true
    }
  },
  "gemini-3.5-flash": {
    "tier": "flash",
    "family": "gemini-3",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": true
    }
  },
  "gemini-3.8-flash": {
    "tier": "flash",
    "family": "gemini-3",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": true
    }
  },
  "gemini-2.5-pro": {
    "tier": "pro",
    "family": "gemini-2.5",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": false
    }
  },
  "gemini-2.5-flash": {
    "tier": "flash",
    "family": "gemini-2.5",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": false
    }
  },
  "gemini-2.5-flash-lite": {
    "tier": "flash-lite",
    "family": "gemini-2.5",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": false,
      "multimodalToolUse": false
    }
  },
  "gemma-4-31b-it": {
    "displayName": "gemma-4-31b-it",
    "tier": "custom",
    "family": "gemma-4",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": true,
      "multimodalToolUse": false
    }
  },
  "gemma-4-26b-a4b-it": {
    "displayName": "gemma-4-26b-a4b-it",
    "tier": "custom",
    "family": "gemma-4",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": true,
      "multimodalToolUse": false
    }
  },
  "auto": {
    "displayName": "Auto",
    "tier": "auto",
    "isPreview": false,
    "isVisible": true,
    "features": {
      "thinking": true,
      "multimodalToolUse": false
    }
  },
  "pro": {
    "tier": "pro",
    "isPreview": false,
    "isVisible": false,
    "features": {
      "thinking": true,
      "multimodalToolUse": false
    }
  },
  "flash": {
    "tier": "flash",
    "isPreview": false,
    "isVisible": false,
    "features": {
      "thinking": false,
      "multimodalToolUse": false
    }
  },
  "flash-lite": {
    "tier": "flash-lite",
    "isPreview": false,
    "isVisible": false,
    "features": {
      "thinking": false,
      "multimodalToolUse": false
    }
  },
  "auto-gemini-3": {
    "tier": "auto",
    "family": "gemini-3",
    "isPreview": true,
    "isVisible": false
  },
  "auto-gemini-2.5": {
    "tier": "auto",
    "family": "gemini-2.5",
    "isPreview": false,
    "isVisible": false
  }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `modelConfigs.modelDefinitions` | object | (see the JSON above) | Registry of model metadata, including tier, family, and features. Requires restart: Yes |

## Notes

- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [modelConfigs aliases and overrides](./settings-model-configs-aliases.md)
- [modelConfigs resolutions](https://geminicli.com/docs/reference/configuration)
