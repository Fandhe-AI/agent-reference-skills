---
source: https://ai-sdk.dev/docs/ai-sdk-core/skill-uploads
---

# Skill Uploads

`uploadSkill` uploads custom skills to a provider and returns a `ProviderReference` that can be passed to subsequent inference calls. A skill is a bundle of files (e.g. a `SKILL.md` describing the skill's behavior) that providers can load, e.g. in sandboxed container environments.

## Signature / Usage

```ts
import { uploadSkill, generateText } from 'ai';
import {
  anthropic,
  type AnthropicLanguageModelOptions,
} from '@ai-sdk/anthropic';
import { readFileSync } from 'fs';

const { providerReference } = await uploadSkill({
  api: anthropic.skills(),
  files: [
    {
      path: 'my-skill/SKILL.md',
      data: readFileSync('./SKILL.md'),
    },
  ],
  displayTitle: 'My Skill',
});

const { text } = await generateText({
  model: anthropic('claude-sonnet-4-6'),
  tools: {
    code_execution: anthropic.tools.codeExecution_20260120(),
  },
  prompt: 'Use the skill to complete the task.',
  providerOptions: {
    anthropic: {
      container: {
        skills: [{ type: 'custom', providerReference }],
      },
    } satisfies AnthropicLanguageModelOptions,
  },
});
```

Shorthand: pass a provider instance directly to `api` instead of calling `.skills()`:

```ts
const { providerReference } = await uploadSkill({
  api: anthropic, // shorthand for anthropic.skills()
  files: [{ path: 'my-skill/SKILL.md', data: readFileSync('./SKILL.md') }],
  displayTitle: 'My Skill',
});
```

### Skill files

A skill is composed of one or more files, each with a relative `path` and `data`.

File content can be provided as a `Uint8Array` (for example, from `fs.readFileSync`) or as a base64-encoded string. Alternatively, `data` can be provided as a tagged object with either `type: 'text'` or `type: 'data'` to explicitly specify the content format:

```ts
const { providerReference } = await uploadSkill({
  api: openai.skills(),
  files: [
    {
      path: 'my-skill/SKILL.md',
      data: readFileSync('./SKILL.md'), // Uint8Array
    },
    {
      path: 'my-skill/helper.py',
      data: readFileSync('./helper.py'),
    },
    {
      path: 'my-skill/data.json',
      data: {
        type: 'data',
        data: Buffer.from(JSON.stringify({ foo: 'bar' })).toString('base64'),
      },
    },
    {
      path: 'my-skill/README.txt',
      data: {
        type: 'text',
        text: 'This is a skill for demonstrating skill uploads.',
      },
    },
  ],
});
```

### Upload result

`uploadSkill` returns an `UploadSkillResult`:

| Field | Type | Description |
| --- | --- | --- |
| `providerReference` | `ProviderReference` | Maps provider names to provider-specific skill IDs |
| `displayTitle` | `string?` | Human-readable title (if supported and provided) |
| `name` | `string?` | Name inferred by the provider from the skill files |
| `description` | `string?` | Description inferred by the provider from the skill files |
| `latestVersion` | `string?` | Latest version identifier assigned by the provider |
| `providerMetadata` | `object?` | Additional provider-specific metadata (e.g. timestamps) |
| `warnings` | `Warning[]` | Warnings for unsupported options (e.g. `displayTitle` on OpenAI) |

### Provider references

```ts
// Example ProviderReference
{
  anthropic: 'skill_abc123',
}
```

Pass the `providerReference` when referencing the skill during inference. Each provider looks up its own skill ID from the reference. If no entry exists for the current provider, an error is thrown.

### Multi-provider usage

Upload the skill to each provider and merge the references:

```ts
const [openaiUpload, anthropicUpload] = await Promise.all([
  uploadSkill({
    api: openai.skills(),
    files: [{ path: 'my-skill/SKILL.md', data: skillSource }],
  }),
  uploadSkill({
    api: anthropic.skills(),
    files: [{ path: 'my-skill/SKILL.md', data: skillSource }],
    displayTitle: 'My Skill',
  }),
]);

const mergedReference = {
  ...openaiUpload.providerReference,
  ...anthropicUpload.providerReference,
};

// mergedReference: { openai: 'sk_...', anthropic: 'sk_...' }
```

### Using skills in inference calls

How you attach a skill depends on the provider.

Anthropic: pass the `providerReference` inside `container.skills` in `providerOptions` (see the first example above). The same `tools` and `providerOptions` work with `generateText`, `streamText`, or a `ToolLoopAgent`; to reuse the uploaded skill across agent calls, configure it once on the agent:

```ts
import { ToolLoopAgent } from 'ai';

const agent = new ToolLoopAgent({
  model: anthropic('claude-sonnet-4-6'),
  tools: {
    code_execution: anthropic.tools.codeExecution_20260120(),
  },
  providerOptions: {
    anthropic: {
      container: {
        skills: [{ type: 'custom', providerReference }],
      },
    } satisfies AnthropicLanguageModelOptions,
  },
});

const { text } = await agent.generate({
  prompt: 'Use the skill to review my draft.',
});
```

To stream the response, call `await agent.stream({ prompt })` instead and iterate over the result's `textStream`.

OpenAI: pass the `providerReference` inside the `shell` tool's `environment.skills` array:

```ts
await generateText({
  model: openai.responses('gpt-6-astra'),
  tools: {
    shell: openai.tools.shell({
      environment: {
        type: 'containerAuto',
        skills: [{ type: 'skillReference', providerReference }],
      },
    }),
  },
  prompt: '...',
});
```

## Notes

### Supported providers

| Provider | Factory Method |
| --- | --- |
| Anthropic | `anthropic.skills()` |
| OpenAI | `openai.skills()` |

### General notes

- Distance from other skills: "skills" here are provider-side skill bundles uploaded through the AI SDK `uploadSkill` function and referenced by `ProviderReference`. For the Claude Skills API itself see anthropic-api-tools-mcp; for Agent Skills (`SKILL.md`) authored for Claude Code see anthropic-claude-code-extend. This page documents only the AI SDK upload and reference mechanism.
- Source: https://ai-sdk.dev/docs/ai-sdk-core/skill-uploads (ai@7.1.19, retrieved 2026-12-24)

## Related

- [uploadSkill](./upload-skill.md)
- [File Uploads](./file-uploads.md)
