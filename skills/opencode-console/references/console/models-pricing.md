---
source: https://opencode.ai/docs/console/models/#pricing
---

# Model pricing, free models and privacy

Console uses pay-as-you-go pricing. Below are the prices **per 1M tokens**, with image models priced per image, video models priced per second, transcription models priced per minute, and speech models priced per 1M characters or per token where noted.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/console/models/#endpoints (selecting a Console model in OpenCode):

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode/gpt-6.1-sol",
}
```

### Free models

- DeepSeek V4.1 Flash 1214 Free is free on OpenCode for a limited time. Its provider follows a zero-retention policy and does not use your data for model training.
- MiMo-V2.6-Flash Free is available on OpenCode for a limited time. The team is using this time to collect feedback.
- Nemotron 3.5 Lightning Free is available on OpenCode for a limited time. The team is using this time to collect feedback and improve the model.
- Nemotron 3.5 Super VL Free is available on OpenCode for a limited time. The team is using this time to collect feedback and improve the model.
- Big Pickle is a stealth model that's free on OpenCode for a limited time. The team is using this time to collect feedback and improve the model.
- Muse Ember 1.1 Free is free on OpenCode for a limited time. It's only available in certain regions.
- Tidepool Alpha Free is a stealth model that's free on OpenCode for a limited time. The team is using this time to collect feedback and improve the model.
- Iceman Free is a stealth model that's free on OpenCode for a limited time. The team is using this time to collect feedback and improve the model.
- Flint 1.1 Free is free on OpenCode for a limited time. The team is using this time to collect feedback and improve the model.
- Hy4 flash Free is free on OpenCode for a limited time. Its provider follows a zero-retention policy and does not use your data for model training.
- SubQ Savant 1.4 Free is free on OpenCode for a limited time, with its own daily request limit. Its provider does not use your data for model training.
- Jev 1.13 Free is available on OpenCode for a limited time.

To hide free models in OpenCode, set `OPENCODE_DISABLE_FREE_MODELS=1`. See [free models](https://opencode.ai/docs/models/#free-models).

[Contact us](mailto:help@anoma.ly) if you have any questions.

### Auto-recharge and budgets

[Auto top-up](../workspace/billing.md#auto-recharge) buys credits when your balance runs low, and [budgets](../workspace/budgets.md) cap monthly spend for the workspace and each member.

### Deprecated models

| Model | Deprecation date |
| --- | --- |
| Claude Sonnet 4.5 | December 7, 2026 |
| Kimi K2.7 Code | December 1, 2026 |
| LongCat-2.0 | November 22, 2026 |
| GLM 5.2 | November 19, 2026 |
| GLM 5.1 | November 19, 2026 |
| Gemini 3.1 Pro | November 17, 2026 |
| Gemini 3 Flash | November 17, 2026 |
| DeepSeek V4 Flash | October 26, 2026 |
| GPT 5.2 Codex | July 23, 2026 |
| GPT 5.1 Codex | July 23, 2026 |
| GPT 5.1 Codex Max | July 23, 2026 |
| GPT 5.1 Codex Mini | July 23, 2026 |
| GPT 5 Codex | July 23, 2026 |
| Claude Opus 4.1 | August 5, 2026 |
| Claude Sonnet 4 | June 15, 2026 |
| Claude Haiku 3.5 | February 16, 2026 |
| Gemini 3 Pro | March 9, 2026 |
| MiniMax M2.5 | August 5, 2026 |
| MiniMax M2.1 | March 15, 2026 |
| GLM 5 | May 14, 2026 |
| GLM 4.7 | March 15, 2026 |
| GLM 4.6 | March 15, 2026 |
| Kimi K2.5 | August 5, 2026 |
| Kimi K2 Thinking | March 6, 2026 |
| Kimi K2 | March 6, 2026 |
| Qwen3 Coder 480B | February 6, 2026 |

### Image pricing

| Model | Price | Notes |
| --- | --- | --- |
| GPT Image 2.5 Sunburst | $1.00 / image | Plus $8 / $30 per 1M input / output tokens, and $2 per 1M cached input tokens. |
| Nano Banana 3 | $1.50 / $7.50 / $30.00 per 1M tokens | Input / text output / image output. About $0.034 per 1K image, $0.050 per 2K, $0.113 per 4K. |
| Nano Banana 2.1 | $1.50 / $7.50 / $30.00 per 1M tokens | Input / text output / image output. About $0.034 per 1K image, $0.050 per 2K, $0.113 per 4K. |
| Grok Imagine Image 2.0 | $0.04 / image | $0.01 per input image; quality and resolution can raise the output price to $0.05–$0.08. |
| Seedream 5.5 | $0.020–$0.035 / image | $0.008 per input image. Output billed by returned pixels; each layer bills as an image. |
| MiniMax H3 Image | $2.30 / $1.50 / $3.80 per 1M tokens | Text input / image input / image output. Reference images bill at the image input rate. |

**Nano Banana 3:** Takes text and images and returns text and images, with a 131,072-token context and up to 65,536 output tokens. Batch requests are billed at half price. Requests are retained for up to 55 days for abuse monitoring, as [Privacy](#privacy) notes, and aren't used to train models. It isn't available in Afghanistan, Belarus, Bouvet Island, China (including Hong Kong and Macau), Cuba, French Polynesia, the French Southern Territories, Guadeloupe, Iran, Martinique, Mayotte, Myanmar, North Korea, Russia, Saint Martin, Sint Maarten, or Svalbard and Jan Mayen.

**Seedream 5.5:** The returned image decides the output price, not the requested resolution. A 1K 1024×1024 image is $0.020; the default 2048×2048 image is $0.035; a 2K 16:9 image at 2048×1152 is $0.020. Output is $0.020 up to 2.60 MP and $0.035 up to 4.62 MP. A reference image costs $0.008, and a layer decomposition bills each returned layer as an output image.

### Video pricing

Grok Imagine Video models charge for the seconds of video they deliver, at the per-second rate for the resolution you asked for when you created the job, plus $0.01 for each input image. A job that fails isn't charged.

| Model | 480p | 720p | 1080p | Input image |
| --- | --- | --- | --- | --- |
| Grok Imagine Video 1.5 | $0.08 / second | $0.14 / second | $0.25 / second | $0.01 / image |
| Grok Imagine Video 1.5 Lite | $0.02 / second | $0.03 / second | $0.14 / second | $0.01 / image |

MiniMax H3 video models charge per second of video at the resolution you asked for, for both generated video and reference video, plus an input image rate for each input image past the first five. Audio input is free, and a failed task isn't charged.

| Model | Output video | Input video | Input image |
| --- | --- | --- | --- |
| MiniMax H3 Video (768P) | $0.08 / second | $0.08 / second | $0.04 / image |
| MiniMax H3 Video (2K) | $0.13 / second | $0.13 / second | $0.04 / image |
| MiniMax H3 Highspeed (480P) | $0.04 / second | $0.04 / second | $0.03 / image |
| MiniMax H3 Highspeed (768P) | $0.06 / second | $0.06 / second | $0.03 / image |
| MiniMax H3 Lite (480P) | $0.025 / second | $0.025 / second | $0.02 / image |
| MiniMax H3 Lite (768P) | $0.04 / second | $0.04 / second | $0.02 / image |

The first five input images in a task are free; additional images bill at the per-image rate shown. Set `resolution` to a supported value: `2K` or `768P` on MiniMax H3 Video, and `480P` or `768P` on MiniMax H3 Highspeed and MiniMax H3 Lite. The field is required.

### Transcription pricing

Transcription models charge for the audio they transcribe, billed per minute from the seconds the provider reports. `gemini-transcribe-1` charges tokens instead.

| Model | Price | Notes |
| --- | --- | --- |
| GPT-Transcribe | $0.0045 / minute | $0.27 per hour. |
| Grok Voice Transcribe 2.0 | $0.0016667 / minute | $0.10 per hour. |
| Voxtral Mini Transcribe 3 | $0.0035 / minute | $0.21 per hour. |
| Voxtral Small Transcribe 3 | $0.004 / minute | $0.24 per hour. |
| Whisper 3 Large | $0.00045 / minute | $0.027 per hour. |
| Whisper Large v3 Turbo | $0.0002 / minute | $0.012 per hour. |
| Gemini Transcribe 1 | $1.25 / $7.50 per 1M tokens | Audio and text input / transcript output. |

### Speech pricing

Speech models charge for the characters of `input` (Unicode code points), shown **per 1M characters**, unless they are billed per token.

| Model | Price | Notes |
| --- | --- | --- |
| Grok Voice TTS 1.0 | $15.00 / 1M characters |  |
| Sonic 3 | $65.00 / 1M characters |  |
| Kokoro 82M | $0.99 / 1M characters |  |
| Voxtral TTS 3 | $13.00 / 1M characters |  |
| Gemini 3.8 Flash TTS | $0.50 / $9.00 per 1M tokens | Input text / audio output. Prices double on January 1, 2027. |
| Gemini 3.8 Flash Lite TTS | $0.50 / $6.00 per 1M tokens | Input text / audio output. Prices double on January 1, 2027. |

### Embedding pricing

Embedding models charge for input tokens only. Prices are **per 1M tokens**.

| Model | Input |
| --- | --- |
| text-embedding-3-small | $0.02 |
| text-embedding-3-large | $0.13 |
| Gemini Embedding 2 | $0.20 |
| Gemini Embedding 001 | $0.15 |
| Codestral Embed | $0.15 |
| Mistral Embed | $0.10 |
| Embed 5 Pro | $0.12 |
| Embed 5 Fast | $0.08 |
| voyage-4 | $0.06 |
| voyage-code-4 | $0.12 |
| Qwen3 Embedding 8B | $0.01 |
| BGE M3 | $0.01 |

### Privacy

All our models are hosted in the US and EU. Our providers follow a zero-retention policy and do not use your data for model training, with the following exceptions:

- Big Pickle: During its free period, collected data may be used to improve the model.
- Muse Ember 1.1: Not used for model training. Data is retained for 30 days.
- Muse Ember 1.1 Free: Not used for model training. Data is retained for 30 days.
- Tidepool Alpha Free: During its free period, collected data is retained and used to improve the model.
- Iceman Free: During its free period, collected data is retained and used to improve the model.
- Flint 1.1 Free: During its free period, collected data may be used to improve the model. Data is retained for 30 days.
- SubQ Savant 1.4 Free: Not used for model training, but requests are retained and may be reviewed by the provider to detect misuse.
- Nemotron 3.5 Lightning Free (NVIDIA free endpoints): Trial use only — do not submit personal or confidential data. Your use is logged for security purposes and to improve NVIDIA products and services. The logged session data for improvement purposes is not linked to your identity or any persistent identifier. For more information about our data processing practices, see our [Privacy Policy](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf). By interacting with this endpoint, you consent to our collection, recording, and use of such information and the [NVIDIA API Trial Terms of Service](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf).
- Nemotron 3.5 Super VL Free (NVIDIA free endpoints): Trial use only — do not submit personal or confidential data. Your use is logged for security purposes and to improve NVIDIA products and services. The logged session data for improvement purposes is not linked to your identity or any persistent identifier. For more information about our data processing practices, see our [Privacy Policy](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf). By interacting with this endpoint, you consent to our collection, recording, and use of such information and the [NVIDIA API Trial Terms of Service](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf).
- OpenAI APIs: Requests are retained for 30 days in accordance with [OpenAI's Data Policies](https://platform.openai.com/docs/guides/your-data).
- Anthropic APIs: Requests are retained for 30 days in accordance with [Anthropic's Data Policies](https://docs.anthropic.com/en/docs/claude-code/data-usage).
- Mistral APIs: Prompts and other inputs are not used for training. Data is retained in accordance with [Mistral's Data Retention Policy](https://docs.mistral.ai/admin/monitor-comply/zero-data-retention).
- Google APIs: Requests are retained for up to 55 days for abuse monitoring in accordance with [Google's Gemini API Terms](https://ai.google.dev/gemini-api/terms).
- xAI APIs: Requests are retained for 30 days in accordance with [xAI's Privacy Policy](https://x.ai/legal/privacy-policy).
- Seedream 5.5: Not eligible for zero data retention.
- Batches: The provider running a batch keeps its requests and results for up to about 30 days, even for models whose regular requests have zero retention. See [Batch API data retention](../api/batches.md).

For subscription models, see [Go privacy](./go-privacy.md).

## Options / Props

| Model | Input | Output | Cached Read | Cached Write |
| --- | --- | --- | --- | --- |
| Big Pickle | Free | Free | Free | - |
| Muse Ember 1.1 Free | Free | Free | Free | - |
| Tidepool Alpha Free | Free | Free | Free | - |
| Iceman Free | Free | Free | Free | - |
| DeepSeek V4.1 Flash 1214 Free | Free | Free | Free | - |
| Flint 1.1 Free | Free | Free | Free | - |
| Hy4 flash Free | Free | Free | Free | - |
| MiMo-V2.6-Flash Free | Free | Free | Free | - |
| Nemotron 3.5 Lightning Free | Free | Free | Free | - |
| Nemotron 3.5 Super VL Free | Free | Free | Free | - |
| SubQ Savant 1.4 Free | Free | Free | Free | - |
| Jev 1.13 Free | Free | Free | - | - |
| Jev 1.16 (50% off) | ~~$0.042~~ $0.021 | Free | - | - |
| Jev 1.14 | $0.042 | Free | - | - |
| Jev 1.13 | $0.042 | Free | - | - |
| Gemini Decision 1 | $0.10 | Free | - | - |
| GPT 6 Luna Decision (≤ 272K tokens) | $0.10 | Free | $0.01 | $0.125 |
| GPT 6 Luna Decision (> 272K tokens) | $0.20 | Free | $0.02 | $0.25 |
| Hy4 | $0.834 | $2.501 | $0.042 | - |
| MiniMax M3.1 Flash | $0.15 | $0.60 | $0.015 | $0.15 |
| MiniMax M3 | $0.30 | $1.20 | $0.06 | - |
| MiniMax M2.7 | $0.30 | $1.20 | $0.06 | - |
| MiniMax M2.5 | $0.30 | $1.20 | $0.06 | - |
| GLM 5.3 Flash | $0.15 | $0.50 | $0.03 | - |
| GLM 5.3 (60% off) | ~~$1.40~~ $0.56 | ~~$4.40~~ $1.76 | ~~$0.26~~ $0.104 | - |
| GLM 5.3 Fast | $2.80 | $8.80 | $0.52 | - |
| Kimi K3.1 Pro | $2.00 | $10.00 | $0.20 | $2.00 |
| Kimi K3.1 Pro Fast | $4.00 | $20.00 | $0.40 | $4.00 |
| Kimi K3 | $3.00 | $15.00 | $0.30 | $3.00 |
| Kimi K2.6 | $0.95 | $4.00 | $0.16 | - |
| Kimi K2.5 | $0.60 | $3.00 | $0.10 | - |
| Mistral Large 4 (50% off) | ~~$1.36~~ $0.68 | ~~$4.18~~ $2.09 | ~~$0.14~~ $0.07 | - |
| Nemotron 3.5 Super VL | $0.15 | $0.50 | $0.02 | - |
| Amazon Ergo 1.0 | $1.10 | $3.30 | $0.033 | $1.375 |
| Qwen3.8 Omni Flash | $0.113 | $0.382 | $0.014 | $0.113 |
| Qwen3.8 Max | $2.00 | $6.00 | $0.25 | $2.50 |
| Qwen3.8 Flash | $0.15 | $0.47 | $0.016 | $0.20 |
| Qwen3.6 Plus | $0.50 | $3.00 | $0.05 | $0.625 |
| Qwen3.5 Plus | $0.20 | $1.20 | $0.02 | $0.25 |
| DeepSeek V4.1 Flash 1214 Ultra Fast | $1.20 | $4.80 | $0.024 | - |
| DeepSeek V4.1 Flash 1214 Fast | $0.60 | $2.40 | $0.012 | - |
| DeepSeek V4.1 Flash 1214 (60% off) | ~~$0.30~~ $0.12 | ~~$1.20~~ $0.48 | ~~$0.006~~ $0.0024 | - |
| DeepSeek V4 Pro | $1.74 | $3.48 | $0.145 | - |
| Claude Fable 5.2 | $8.00 | $40.00 | $0.20 | $10.00 |
| Claude Fable 5.1 | $10.00 | $50.00 | $0.25 | $12.50 |
| Claude Fable 5 | $10.00 | $50.00 | $1.00 | $12.50 |
| Claude Opus 5.6 | $4.00 | $20.00 | $0.20 | $5.00 |
| Claude Opus 5.5 | $4.00 | $20.00 | $0.20 | $5.00 |
| Claude Opus 5 | $5.00 | $25.00 | $0.50 | $6.25 |
| Claude Opus 4.8 | $5.00 | $25.00 | $0.50 | $6.25 |
| Claude Opus 4.7 | $5.00 | $25.00 | $0.50 | $6.25 |
| Claude Opus 4.6 | $5.00 | $25.00 | $0.50 | $6.25 |
| Claude Opus 4.5 | $5.00 | $25.00 | $0.50 | $6.25 |
| Claude Sonnet 5.6 | $2.00 | $10.00 | $0.10 | $2.50 |
| Claude Sonnet 5.5 | $2.00 | $10.00 | $0.10 | $2.50 |
| Claude Sonnet 5 | $2.00 | $10.00 | $0.20 | $2.50 |
| Claude Sonnet 4.6 | $3.00 | $15.00 | $0.30 | $3.75 |
| Claude Haiku 5.5 (≤ 100K tokens) | $0.10 | $0.50 | $0.01 | $0.125 |
| Claude Haiku 5.5 (> 100K tokens) | $0.50 | $2.50 | $0.05 | $0.625 |
| Claude Haiku 4.5 | $1.00 | $5.00 | $0.10 | $1.25 |
| Gemini 4 Neon | $3.00 | $15.00 | $0.15 | - |
| Gemini 4 Carbon | $4.00 | $20.00 | $0.20 | - |
| Gemini 4 Argon | $4.00 | $20.00 | $0.20 | - |
| Gemini Helium | $1.50 | $7.50 | $0.075 | - |
| Gemini 4 Hydrogen | $1.50 | $7.50 | $0.075 | - |
| Gemini 3.8 Flash (50% off) | ~~$1.50~~ $0.75 | ~~$7.50~~ $3.75 | ~~$0.15~~ $0.075 | - |
| Gemini 3.7 Flash (50% off) | ~~$1.50~~ $0.75 | ~~$7.50~~ $3.75 | ~~$0.15~~ $0.075 | - |
| Gemini 3.6 Flash (50% off) | ~~$1.50~~ $0.75 | ~~$7.50~~ $3.75 | ~~$0.15~~ $0.075 | - |
| Gemini 3.5 Flash | $1.50 | $9.00 | $0.15 | - |
| Gemini 3.5 Flash Lite | $0.30 | $2.50 | $0.03 | - |
| Grok 4.7 (≤ 200K tokens) | $2.00 | $6.00 | $0.50 | - |
| Grok 4.7 (> 200K tokens) | $4.00 | $12.00 | $1.00 | - |
| Grok 4.6 (≤ 200K tokens) | $2.00 | $6.00 | $0.50 | - |
| Grok 4.6 (> 200K tokens) | $4.00 | $12.00 | $1.00 | - |
| Grok 4.5 (≤ 200K tokens) | $2.00 | $6.00 | $0.30 | - |
| Grok 4.5 (> 200K tokens) | $4.00 | $12.00 | $0.60 | - |
| Grok Build 0.1 | $1.00 | $2.00 | $0.20 | - |
| Muse Ember 1.1 | $0.07 | $0.35 | $0.002 | - |
| Muse Ember 1.0 (≤ 200K tokens) | $0.10 | $0.50 | $0.004 | - |
| Muse Ember 1.0 (> 200K tokens) | $0.30 | $1.50 | $0.012 | - |
| Muse Wonder 1.0 | $4.00 | $20.00 | $0.20 | - |
| Muse Spark 1.3 | $1.25 | $4.25 | $0.15 | - |
| Muse Spark 1.2 | $1.25 | $4.25 | $0.15 | - |
| GPT 6.3 Astra (≤ 272K tokens) | $8.00 | $40.00 | $0.40 | $10.00 |
| GPT 6.3 Astra (> 272K tokens) | $16.00 | $60.00 | $0.80 | $20.00 |
| GPT 6.2 Astra (≤ 272K tokens) | $8.00 | $40.00 | $0.40 | $10.00 |
| GPT 6.2 Astra (> 272K tokens) | $16.00 | $60.00 | $0.80 | $20.00 |
| GPT 6.2 Sol (≤ 272K tokens) | $2.00 | $10.00 | $0.10 | $2.50 |
| GPT 6.2 Sol (> 272K tokens) | $4.00 | $15.00 | $0.20 | $5.00 |
| GPT 6 Astra (≤ 272K tokens) | $10.00 | $50.00 | $1.00 | $12.50 |
| GPT 6 Astra (> 272K tokens) | $20.00 | $75.00 | $2.00 | $25.00 |
| GPT 6 Sol (≤ 272K tokens) | $2.00 | $10.00 | $0.20 | $2.50 |
| GPT 6 Sol (> 272K tokens) | $4.00 | $15.00 | $0.40 | $5.00 |
| GPT 6.1 Sol (≤ 272K tokens) | $2.00 | $10.00 | $0.10 | $2.50 |
| GPT 6.1 Sol (> 272K tokens) | $4.00 | $15.00 | $0.20 | $5.00 |
| GPT 6 Luna (≤ 272K tokens) | $0.10 | $0.50 | $0.01 | $0.125 |
| GPT 6 Luna (> 272K tokens) | $0.20 | $0.75 | $0.02 | $0.25 |
| GPT 5.6 Sol (≤ 272K tokens) | $4.00 | $20.00 | $0.40 | $5.00 |
| GPT 5.6 Sol (> 272K tokens) | $8.00 | $30.00 | $0.80 | $10.00 |
| GPT 5.6 Terra (≤ 272K tokens) | $2.00 | $12.00 | $0.20 | $2.50 |
| GPT 5.6 Terra (> 272K tokens) | $4.00 | $18.00 | $0.40 | $5.00 |
| GPT 5.6 Luna (≤ 272K tokens) | $0.20 | $1.20 | $0.02 | $0.25 |
| GPT 5.6 Luna (> 272K tokens) | $0.40 | $1.80 | $0.04 | $0.50 |
| GPT 5.5 (≤ 272K tokens) | $5.00 | $30.00 | $0.50 | - |
| GPT 5.5 (> 272K tokens) | $10.00 | $45.00 | $1.00 | - |
| GPT 5.5 Pro | $30.00 | $180.00 | $30.00 | - |
| GPT 5.4 (≤ 272K tokens) | $2.50 | $15.00 | $0.25 | - |
| GPT 5.4 (> 272K tokens) | $5.00 | $22.50 | $0.50 | - |
| GPT 5.4 Pro | $30.00 | $180.00 | $30.00 | - |
| GPT 5.4 Mini | $0.75 | $4.50 | $0.075 | - |
| GPT 5.4 Nano | $0.20 | $1.25 | $0.02 | - |
| GPT 5.3 Codex Spark | $1.75 | $14.00 | $0.175 | - |
| GPT 5.3 Codex | $1.75 | $14.00 | $0.175 | - |
| GPT 5.2 | $1.75 | $14.00 | $0.175 | - |
| GPT 5.2 Codex | $1.75 | $14.00 | $0.175 | - |
| GPT 5.1 | $1.07 | $8.50 | $0.107 | - |
| GPT 5.1 Codex | $1.07 | $8.50 | $0.107 | - |
| GPT 5.1 Codex Max | $1.25 | $10.00 | $0.125 | - |
| GPT 5.1 Codex Mini | $0.25 | $2.00 | $0.025 | - |
| GPT 5 | $1.07 | $8.50 | $0.107 | - |
| GPT 5 Codex | $1.07 | $8.50 | $0.107 | - |
| GPT 5 Nano | $0.05 | $0.40 | $0.005 | - |

**Gemini 3.8 Flash, Gemini 3.7 Flash, and Gemini 3.6 Flash:** The 50% discount applies through December 31, 2026.

**Jev 1.16:** The 50% discount applies through December 31, 2026.

**DeepSeek V4.1 Flash 1214 Ultra Fast:** This ultra-fast version is temporary and only available for a limited time.

**DeepSeek V4.1 Flash 1214 Fast:** This fast version is temporary and only available for a limited time.

**GLM 5.3 Fast:** This fast version is temporary and only available for a limited time.

**Kimi K3.1 Pro Fast:** This fast version is temporary and only available for a limited time.

You may notice [low-cost models](https://opencode.ai/docs/models/), such as Haiku, Nano, or Flash, in your usage history. OpenCode uses these models to generate session titles.

A processing fee of 4.6% + $0.31 is added to each credit purchase to cover payment costs; we don't charge anything beyond that.

## Notes

- Source: https://opencode.ai/docs/console/models/#pricing (anomalyco/opencode tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- Prices are per 1M tokens unless a row says otherwise (image models per image, video models per second, transcription models per minute, speech models per 1M characters). "(≤ N tokens)" / "(> N tokens)" rows are context-size tiers. Struck-through prices (`~~`) are the list price before the stated discount.
- Source oddities kept verbatim: several models in the deprecated table with past dates (GPT 5.2 Codex, GPT 5.1 Codex, GPT 5 Codex, MiniMax M2.5, Kimi K2.5, ...) still appear in the pricing table.
- The `docs.anthropic.com` link in the Anthropic entry is as written in the source.
- The `Privacy Policy` link in the Nemotron entries points to the NVIDIA API Trial Terms of Service PDF, as written in the source.

## Related

- [Model endpoints](./models-endpoints.md)
- [Image, video, audio and embedding models](./models-media-embeddings.md)
- [Go privacy](./go-privacy.md)
- [Billing](../workspace/billing.md)
- [Budgets](../workspace/budgets.md)
