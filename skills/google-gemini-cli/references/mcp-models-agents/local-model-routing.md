---
source: https://geminicli.com/docs/core/local-model-routing
---

# Manual local model routing setup (experimental)

Manual steps to serve a Gemma model through the LiteRT-LM runtime and enable it for routing decisions in `settings.json`, for when `gemini gemma setup` cannot be used.

## Signature / Usage

Using a Gemma model for routing decisions requires that an implementation of a Gemma model be running locally on your machine, served behind an HTTP endpoint and accessed via the Gemini API.

### Download the LiteRT-LM runtime

The [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) runtime offers pre-built binaries for locally-serving models.

- **Windows:** download [lit.windows_x86_64.exe](https://github.com/google-ai-edge/LiteRT-LM/releases/download/v0.9.0-alpha03/lit.windows_x86_64.exe). Using GPU on Windows requires the DirectXShaderCompiler: download the [dxc zip from the latest release](https://github.com/microsoft/DirectXShaderCompiler/releases/download/v1.8.2505.1/dxc_2025_07_14.zip), unzip it, and copy `dxil.dll` and `dxcompiler.dll` from the architecture-appropriate `bin\` directory into the same location as `lit.windows_x86_64.exe`. (Optional) Test starting the runtime: `.\lit.windows_x86_64.exe serve --verbose`
- **Linux:** download [lit.linux_x86_64](https://github.com/google-ai-edge/LiteRT-LM/releases/download/v0.9.0-alpha03/lit.linux_x86_64), make it executable with `chmod a+x lit.linux_x86_64`. (Optional) Test starting the runtime: `./lit.linux_x86_64 serve --verbose`
- **MacOS:** download [lit-macos-arm64](https://github.com/google-ai-edge/LiteRT-LM/releases/download/v0.9.0-alpha03/lit.macos_arm64), make it executable with `chmod a+x lit.macos_arm64`. (Optional) Test starting the runtime: `./lit.macos_arm64 serve --verbose`

### Download the Gemma model

Before using Gemma, download the model (and agree to the Terms of Service) via the LiteRT-LM runtime. Linux example:

```bash
$ ./lit.linux_x86_64 pull gemma3-1b-gpu-custom

[Legal] The model you are about to download is governed by
the Gemma Terms of Use and Prohibited Use Policy. Please review these terms and ensure you agree before continuing.

Full Terms: https://ai.google.dev/gemma/terms
Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy

Do you accept these terms? (Y/N): Y

Terms accepted.
Downloading model 'gemma3-1b-gpu-custom' ...
Downloading... 968.6 MB
Download complete.
```

### Start the LiteRT-LM runtime

Using the command appropriate to your system, start the runtime. This document uses port `9379`. Example command for MacOS: `./lit.macos_arm64 serve --port=9379 --verbose`

### (Optional) Verify model serving

Send a quick prompt to the model via HTTP to validate successful model serving. This causes the runtime to download the model and run it once; you should see a short joke in the server output.

Linux/MacOS:

```bash
$ curl "http://localhost:9379/v1beta/models/gemma3-1b-gpu-custom:generateContent" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{"contents":[{"role":"user","parts":[{"text":"Tell me a joke."}]}]}'
```

Windows (PowerShell):

```
# Run this in PowerShell to send a request to the server

$uri = "http://localhost:9379/v1beta/models/gemma3-1b-gpu-custom:generateContent"
$body = @{contents = @( @{
  role = "user"
  parts = @( @{ text = "Tell me a joke." } )
})} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri $uri -Method Post -Body $body -ContentType "application/json"
```

### Configuration

To use a local Gemma model for routing, explicitly enable it in your `settings.json`. Use the port you started your LiteRT-LM runtime on.

```json
{
  "experimental": {
    "gemmaModelRouter": {
      "enabled": true,
      "classifier": {
        "host": "http://localhost:9379",
        "model": "gemma3-1b-gpu-custom"
      }
    }
  }
}
```

## Options / Props

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `enabled` | boolean | Yes | Must be `true` to enable the feature. |
| `classifier` | object | Yes | The configuration for the local model endpoint. It includes the host and model specifiers. |
| `classifier.host` | string | Yes | The URL to the local model server. Should be `http://localhost:<port>`. |
| `classifier.model` | string | Yes | The model name to use for decisions. Must be `"gemma3-1b-gpu-custom"`. |

## Notes

- You will need to restart after configuration changes for local model routing to take effect.
- The official page recommends the automated `gemini gemma setup` instead of these manual steps.
- MacOS can be configured to only allow binaries from "App Store & Known Developers". If you encounter an error when running the binary, visit `System Settings -> Privacy & Security`, scroll to `Security`, and click `"Allow Anyway"` for `"lit.macos_arm64"`, or run `xattr -d com.apple.quarantine lit.macos_arm64` from the command line.
- The Windows and MacOS model-download transcripts on the official page are the same as the Linux one apart from the binary name (the MacOS transcript shows `./lit.lit.macos_arm64`, as printed in the source) and minor wording in the legal notice.
- The runtime download links pin LiteRT-LM v0.9.0-alpha03 as written in the source; they are not independently verified here.
- Local routing is for Gemini CLI routing only; the Gemini API and Google GenAI SDK are covered by the google-gemini-api skill.
- Source: https://geminicli.com/docs/core/local-model-routing (v0.72.1, retrieved 2026-12-07)

## Related

- [gemini gemma (automated setup)](./gemma-setup.md)
- [Model routing](./model-routing.md)
