---
source: https://firebase.google.com/docs/ai-logic/hybrid/web/configuration-options
---

# Hybrid inference configuration (Web)

Options for hybrid and on-device inference: the inference mode, the cloud fallback model, per-side model parameters, and finding out where a request ran. Complete the [getting started guide](./hybrid-web-get-started.md) first.

## Signature / Usage

### Set the inference mode

```javascript
const model = getGenerativeModel(ai, { mode: InferenceMode.PREFER_ON_DEVICE });
```

### Override the default cloud-hosted model

The default is `gemini-3.5-flash-lite` (since JS SDK v13.0.0). It is the fallback in `PREFER_ON_DEVICE` mode and the default in `ONLY_IN_CLOUD` and `PREFER_IN_CLOUD` modes.

```javascript
const model = getGenerativeModel(ai, {
  mode: InferenceMode.INFERENCE_MODE,
  inCloudParams: {
    model: "GEMINI_MODEL_NAME"
  }
});
```

### Configure the cloud-hosted model

```javascript
const model = getGenerativeModel(ai, {
  mode: InferenceMode.INFERENCE_MODE,
  inCloudParams: {
    model: "GEMINI_MODEL_NAME",
    generationConfig: {
      maxOutputTokens: 200,
      stopSequences: ["red"]
    }
  }
});
```

### Configure the on-device model

On-device inference uses Chrome's [Prompt API](https://developer.chrome.com/docs/extensions/ai/prompt-api).

```javascript
const model = getGenerativeModel(ai, {
  mode: InferenceMode.INFERENCE_MODE,
  onDeviceParams: {
    createOptions: {
      expectedInputs: [{ type: "text", languages: ["en"] }],
      expectedOutputs: [{ type: "text", languages: ["en"] }],
      initialPrompts: [
        { role: "system", content: [{ type: "text", value: "You are a helpful and concise assistant." }] }
      ]
    }
  }
});
```

### Find out where inference ran

```javascript
// ...

console.log('You used: ' + result.response.inferenceSource);

console.log(result.response.text());
```

## Options / Props

| Parameter | Description |
| --- | --- |
| `mode` | `InferenceMode.PREFER_ON_DEVICE`, `ONLY_ON_DEVICE`, `PREFER_IN_CLOUD`, or `ONLY_IN_CLOUD`; behavior is tabulated in [getting started](./hybrid-web-get-started.md) |
| `inCloudParams` | Cloud model name and [parameters](./model-parameters.md) |
| `onDeviceParams` | On-device options, such as `createOptions`; see the [Prompt API session parameters](https://github.com/webmachinelearning/prompt-api?tab=readme-ov-file#configuration-of-per-session-parameters) |

| `inferenceSource` value | Meaning |
| --- | --- |
| `InferenceSource.ON_DEVICE` (`"on_device"`) | The on-device model answered |
| `InferenceSource.IN_CLOUD` (`"in_cloud"`) | The cloud-hosted model answered |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/hybrid/web/configuration-options (retrieved 2026-12-23)
- `INFERENCE_MODE` and `GEMINI_MODEL_NAME` in the snippets are placeholders; replace them with a real mode and [model name](./models.md).
- Cloud and on-device models offer different configuration options. The configuration lasts for the lifetime of the `GenerativeModel` instance; create a new instance for a different one.
- `inferenceSource` is available from JS SDK v12.5.0 and is mainly useful with `PREFER_ON_DEVICE` and `PREFER_IN_CLOUD`. The string values are from `ai-public.d.ts` in `@firebase/ai` 3.2.0.
- **Downloading the on-device model can take several minutes.** If it was not downloaded before the first on-device request, the request starts the download in the background, which can significantly delay the response.
- Before implementing, review the features not yet supported, listed in [getting started](./hybrid-web-get-started.md).

## Related

- [Hybrid and on-device inference](./hybrid-web-get-started.md)
- [Structured output with hybrid inference](./hybrid-web-generate-structured-output.md)
- [Model parameters](./model-parameters.md)
