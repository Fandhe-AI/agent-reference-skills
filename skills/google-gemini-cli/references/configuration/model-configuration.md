---
source: https://geminicli.com/docs/cli/generation-settings
---

# Model configuration (modelConfigs)

The Model Configuration system (`ModelConfigService`) gives deterministic control over generative model hyperparameters and behaviors under the `modelConfigs` key. It decouples the requested model identifier from the underlying API configuration through two primitives: aliases and overrides. This is a power-user feature.

## Signature / Usage

```json
"modelConfigs": {
  "customAliases": {
    "base": {
      "modelConfig": {
        "generateContentConfig": { "temperature": 0.0 }
      }
    },
    "chat-base": {
      "extends": "base",
      "modelConfig": {
        "generateContentConfig": { "temperature": 0.7 }
      }
    }
  }
}
```

## Options / Props

### `ModelConfig` object

| Property | Type | Description |
| --- | --- | --- |
| `model` | `string` | The identifier of the model to be called (for example, `gemini-2.5-pro`). |
| `generateContentConfig` | `object` | The configuration object passed to the `@google/genai` SDK. |

### `GenerateContentConfig` (common parameters)

| Property | Type | Description |
| --- | --- | --- |
| `temperature` | `number` | Controls output randomness. Lower values (0.0) are deterministic; higher values (>0.7) are creative. |
| `topP` | `number` | Nucleus sampling probability. |
| `maxOutputTokens` | `number` | Limit on generated response length. |
| `thinkingConfig` | `object` | Configuration for models with reasoning capabilities (for example, `thinkingBudget`, `includeThoughts`). |

## Notes

- Configuration values are passed directly to the model provider with minimal validation. Incorrect settings (for example, incompatible parameter combinations) may result in runtime errors from the API.
- Benefits: precise hyperparameter tuning (`temperature`, `topP`, `thinkingBudget`, and other SDK-level parameters), environment-specific behavior (for example, testing vs. production), and agent-scoped customization.

### Aliases (`customAliases`)

Aliases are named, reusable configuration presets. Define your own aliases (or override system defaults) in the `customAliases` map.

- **Inheritance**: An alias can `extends` another alias (including system defaults like `chat-base`), inheriting its `modelConfig`. Child aliases can overwrite or augment inherited settings.
- **Abstract Aliases**: An alias is not required to specify a concrete `model` if it serves purely as a base for other aliases.

### Overrides (`overrides`)

Overrides are conditional rules that inject configuration based on the runtime context, evaluated dynamically for each model request. They apply when the request context matches the `match` properties:

- `model`: Matches the requested model name or alias.
- `overrideScope`: Matches the distinct scope of the request (typically the agent name, for example, `codebaseInvestigator`).

Example override:

```json
"modelConfigs": {
  "overrides": [
    {
      "match": {
        "overrideScope": "codebaseInvestigator"
      },
      "modelConfig": {
        "generateContentConfig": { "temperature": 0.1 }
      }
    }
  ]
}
```

### Resolution strategy

`ModelConfigService` resolves the final configuration in two steps.

Step 1, alias resolution: the requested model string is looked up in the merged map of system `aliases` and user `customAliases`.

1. If found, the system recursively resolves the `extends` chain.
2. Settings are merged from parent to child (child wins).
3. This results in a base `ResolvedModelConfig`.
4. If not found, the requested string is treated as the raw model name.

Step 2, override application: the `overrides` list is evaluated against the request context (`model` and `overrideScope`).

1. Filtering: all matching overrides are identified.
2. Sorting: matches are prioritized by specificity (the number of matched keys in the `match` object). Specific matches (for example, `model` + `overrideScope`) override broad matches (for example, `model` only). If specificity is equal, the order of definition in the `overrides` array is preserved (last one wins).
3. Merging: the configurations from the sorted overrides are merged sequentially onto the base configuration.

### Practical examples

Deterministic baseline, extending the standard chat configuration but enforcing zero temperature:

```json
"modelConfigs": {
  "customAliases": {
    "precise-mode": {
      "extends": "chat-base",
      "modelConfig": {
        "generateContentConfig": {
          "temperature": 0.0,
          "topP": 1.0
        }
      }
    }
  }
}
```

Agent-specific parameter injection, enforcing an extended thinking budget for `codebaseInvestigator` without altering the global default:

```json
"modelConfigs": {
  "overrides": [
    {
      "match": {
        "overrideScope": "codebaseInvestigator"
      },
      "modelConfig": {
        "generateContentConfig": {
          "thinkingConfig": { "thinkingBudget": 4096 }
        }
      }
    }
  ]
}
```

Experimental model evaluation, routing traffic for a specific alias to a preview model for A/B testing without changing client code:

```json
"modelConfigs": {
  "overrides": [
    {
      "match": {
        "model": "gemini-2.5-pro"
      },
      "modelConfig": {
        "model": "gemini-2.5-pro-experimental-001"
      }
    }
  ]
}
```

- These settings configure Gemini CLI's generation parameters sent through the `@google/genai` SDK; for the Gemini Developer API and SDK themselves see the google-gemini-api skill.
- Source: https://geminicli.com/docs/cli/generation-settings (v0.72.1)

## Related

- [Settings reference tables](./settings-reference.md)
- [Settings command (/settings)](./settings-command.md)
