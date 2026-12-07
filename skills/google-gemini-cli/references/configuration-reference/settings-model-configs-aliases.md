---
source: https://geminicli.com/docs/reference/configuration
---

# modelConfigs: aliases and overrides

The `modelConfigs` category defines named model-config presets (aliases), custom aliases and overrides. This page covers `aliases`, `customAliases`, `customOverrides` and `overrides`.

## Signature / Usage

Default value of `modelConfigs.aliases`:

```json
{
  "base": {
    "modelConfig": {
      "generateContentConfig": {
        "temperature": 0,
        "topP": 1
      }
    }
  },
  "chat-base": {
    "extends": "base",
    "modelConfig": {
      "generateContentConfig": {
        "thinkingConfig": {
          "includeThoughts": true
        },
        "temperature": 1,
        "topP": 0.95,
        "topK": 64
      }
    }
  },
  "chat-base-2.5": {
    "extends": "chat-base",
    "modelConfig": {
      "generateContentConfig": {
        "thinkingConfig": {
          "thinkingBudget": 8192
        }
      }
    }
  },
  "chat-base-3": {
    "extends": "chat-base",
    "modelConfig": {
      "generateContentConfig": {
        "thinkingConfig": {
          "thinkingLevel": "HIGH"
        }
      }
    }
  },
  "gemini-3-pro-preview": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3-pro-preview"
    }
  },
  "gemini-3-flash-preview": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3-flash-preview"
    }
  },
  "gemini-3.1-pro-preview": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3.1-pro-preview"
    }
  },
  "gemini-3.1-pro-preview-customtools": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3.1-pro-preview-customtools"
    }
  },
  "gemini-3.1-flash-lite-preview": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3.1-flash-lite-preview"
    }
  },
  "gemini-2.5-pro": {
    "extends": "chat-base-2.5",
    "modelConfig": {
      "model": "gemini-2.5-pro"
    }
  },
  "gemini-2.5-flash": {
    "extends": "chat-base-2.5",
    "modelConfig": {
      "model": "gemini-2.5-flash"
    }
  },
  "gemini-2.5-flash-lite": {
    "extends": "chat-base-2.5",
    "modelConfig": {
      "model": "gemini-2.5-flash-lite"
    }
  },
  "gemini-3.1-flash-lite": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3.1-flash-lite"
    }
  },
  "gemini-3.5-flash-lite": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3.5-flash-lite"
    }
  },
  "gemini-3.5-flash": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3.5-flash"
    }
  },
  "gemini-3.8-flash": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemini-3.8-flash"
    }
  },
  "gemma-4-31b-it": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemma-4-31b-it"
    }
  },
  "gemma-4-26b-a4b-it": {
    "extends": "chat-base-3",
    "modelConfig": {
      "model": "gemma-4-26b-a4b-it"
    }
  },
  "gemini-2.5-flash-base": {
    "extends": "base",
    "modelConfig": {
      "model": "gemini-2.5-flash"
    }
  },
  "gemini-3-flash-base": {
    "extends": "base",
    "modelConfig": {
      "model": "gemini-3-flash-preview"
    }
  },
  "gemini-3.5-flash-base": {
    "extends": "base",
    "modelConfig": {
      "model": "gemini-3.5-flash"
    }
  },
  "classifier": {
    "extends": "base",
    "modelConfig": {
      "model": "flash-lite",
      "generateContentConfig": {
        "maxOutputTokens": 1024,
        "thinkingConfig": {
          "thinkingBudget": 512
        }
      }
    }
  },
  "prompt-completion": {
    "extends": "base",
    "modelConfig": {
      "model": "flash-lite",
      "generateContentConfig": {
        "temperature": 0.3,
        "maxOutputTokens": 16000,
        "thinkingConfig": {
          "thinkingBudget": 0
        }
      }
    }
  },
  "fast-ack-helper": {
    "extends": "base",
    "modelConfig": {
      "model": "flash-lite",
      "generateContentConfig": {
        "temperature": 0.2,
        "maxOutputTokens": 120,
        "thinkingConfig": {
          "thinkingBudget": 0
        }
      }
    }
  },
  "edit-corrector": {
    "extends": "base",
    "modelConfig": {
      "model": "flash-lite",
      "generateContentConfig": {
        "thinkingConfig": {
          "thinkingBudget": 0
        }
      }
    }
  },
  "summarizer-default": {
    "extends": "base",
    "modelConfig": {
      "model": "flash-lite",
      "generateContentConfig": {
        "maxOutputTokens": 2000
      }
    }
  },
  "summarizer-shell": {
    "extends": "base",
    "modelConfig": {
      "model": "flash-lite",
      "generateContentConfig": {
        "maxOutputTokens": 2000
      }
    }
  },
  "web-search": {
    "extends": "gemini-3-flash-base",
    "modelConfig": {
      "generateContentConfig": {
        "tools": [
          {
            "googleSearch": {}
          }
        ]
      }
    }
  },
  "web-fetch": {
    "extends": "gemini-3-flash-base",
    "modelConfig": {
      "generateContentConfig": {
        "tools": [
          {
            "urlContext": {}
          }
        ]
      }
    }
  },
  "web-fetch-fallback": {
    "extends": "gemini-3-flash-base",
    "modelConfig": {}
  },
  "loop-detection": {
    "extends": "gemini-3-flash-base",
    "modelConfig": {}
  },
  "loop-detection-double-check": {
    "extends": "base",
    "modelConfig": {
      "model": "gemini-3-pro-preview"
    }
  },
  "llm-edit-fixer": {
    "extends": "gemini-3-flash-base",
    "modelConfig": {}
  },
  "next-speaker-checker": {
    "extends": "gemini-3-flash-base",
    "modelConfig": {}
  },
  "context-snapshotter": {
    "extends": "gemini-3-flash-base",
    "modelConfig": {
      "generateContentConfig": {
        "thinkingConfig": {
          "thinkingLevel": "HIGH"
        },
        "temperature": 1,
        "topP": 0.95,
        "topK": 64
      }
    }
  },
  "chat-compression-3-pro": {
    "modelConfig": {
      "model": "gemini-3-pro-preview"
    }
  },
  "chat-compression-3-flash": {
    "modelConfig": {
      "model": "gemini-3-flash-preview"
    }
  },
  "chat-compression-3.1-flash-lite": {
    "modelConfig": {
      "model": "gemini-3.1-flash-lite"
    }
  },
  "chat-compression-2.5-pro": {
    "modelConfig": {
      "model": "gemini-2.5-pro"
    }
  },
  "chat-compression-2.5-flash": {
    "modelConfig": {
      "model": "gemini-2.5-flash"
    }
  },
  "chat-compression-2.5-flash-lite": {
    "modelConfig": {
      "model": "gemini-2.5-flash-lite"
    }
  },
  "chat-compression-default": {
    "modelConfig": {
      "model": "gemini-3-pro-preview"
    }
  },
  "agent-history-provider-summarizer": {
    "modelConfig": {
      "model": "gemini-3-flash-preview"
    }
  }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `modelConfigs.aliases` | object | (see the JSON above) | Named presets for model configs. Can be used in place of a model name and can inherit from other aliases using an `extends` property. |
| `modelConfigs.customAliases` | object | `{}` | Custom named presets for model configs. These are merged with (and override) the built-in aliases. |
| `modelConfigs.customOverrides` | array | `[]` | Custom model config overrides. These are merged with (and added to) the built-in overrides. |
| `modelConfigs.overrides` | array | `[]` | Apply specific configuration overrides based on matches, with a primary key of model (or alias). The most specific match will be used. |

## Notes

- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [modelConfigs model definitions](./settings-model-configs-definitions.md)
- [modelConfigs resolutions and chains](https://geminicli.com/docs/reference/configuration)
- [model](https://geminicli.com/docs/reference/configuration)
