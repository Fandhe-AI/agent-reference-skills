# Optional Skills Catalog

Official optional skills ship under `optional-skills/` in hermes-agent but are not active by default; install them explicitly.

## Signature / Usage

```bash
hermes skills install official/<category>/<skill>
hermes skills install official/blockchain/solana
hermes skills install official/mlops/flash-attention

hermes skills uninstall <skill-name>
```

## Options / Props

Skill names link to the official page of each skill. Descriptions are the short ones from the official catalog list.

### autonomous-ai-agents

| Skill | Description | Install |
|---|---|---|
| [`agent-merge-conflict-arbiter`](https://hermesagent.com/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-agent-merge-conflict-arbiter) | Neutral arbiter for merge conflicts between two agents. | `hermes skills install official/autonomous-ai-agents/agent-merge-conflict-arbiter` |
| [`antigravity-cli`](https://hermesagent.com/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-antigravity-cli) | Operate the Antigravity CLI (agy): plugins, auth, sandbox. | `hermes skills install official/autonomous-ai-agents/antigravity-cli` |
| [`blackbox`](https://hermesagent.com/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-blackbox) | Delegate coding tasks to the Blackbox AI multi-model CLI. | `hermes skills install official/autonomous-ai-agents/blackbox` |
| [`dynamic-workflow`](https://hermesagent.com/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-dynamic-workflow) | Plan-in-code fan-outs, adversarial verification, waves. | `hermes skills install official/autonomous-ai-agents/dynamic-workflow` |
| [`grok`](https://hermesagent.com/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-grok) | Delegate coding to xAI Grok Build CLI (features, PRs). | `hermes skills install official/autonomous-ai-agents/grok` |
| [`opencode`](https://hermesagent.com/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-opencode) | Delegate coding to OpenCode CLI (features, PR review). | `hermes skills install official/autonomous-ai-agents/opencode` |
| [`openhands`](https://hermesagent.com/docs/user-guide/skills/optional/autonomous-ai-agents/autonomous-ai-agents-openhands) | Delegate coding to OpenHands CLI (model-agnostic, LiteLLM). | `hermes skills install official/autonomous-ai-agents/openhands` |

### blockchain

| Skill | Description | Install |
|---|---|---|
| [`evm`](https://hermesagent.com/docs/user-guide/skills/optional/blockchain/blockchain-evm) | Read-only EVM client: wallets, tokens, gas across 8 chains. | `hermes skills install official/blockchain/evm` |
| [`hyperliquid`](https://hermesagent.com/docs/user-guide/skills/optional/blockchain/blockchain-hyperliquid) | Hyperliquid market data, account history, trade review. | `hermes skills install official/blockchain/hyperliquid` |
| [`solana`](https://hermesagent.com/docs/user-guide/skills/optional/blockchain/blockchain-solana) | Query Solana wallets, tokens, txs, and NFTs in USD. | `hermes skills install official/blockchain/solana` |

### communication

| Skill | Description | Install |
|---|---|---|
| [`one-three-one-rule`](https://hermesagent.com/docs/user-guide/skills/optional/communication/communication-one-three-one-rule) | 1-3-1 decision briefs: problem, three options, one pick. | `hermes skills install official/communication/one-three-one-rule` |

### creative

| Skill | Description | Install |
|---|---|---|
| [`ai-presenter-video`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-ai-presenter-video) | Make a verified AI presenter video from script + image. | `hermes skills install official/creative/ai-presenter-video` |
| [`anatomy`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-anatomy) | Explain an idea as an interactive isometric machine figure. | `hermes skills install official/creative/anatomy` |
| [`archify`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-archify) | Validated interactive HTML diagrams, upstream-maintained. | `hermes skills install official/creative/archify` |
| [`ascii-art`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-ascii-art) | ASCII art: pyfiglet, cowsay, boxes, image-to-ascii. | `hermes skills install official/creative/ascii-art` |
| [`auteur`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-auteur) | Design and build cinematic, award-level web pages. | `hermes skills install official/creative/auteur` |
| [`baoyu-article-illustrator`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-baoyu-article-illustrator) | Article illustrations: type × style × palette consistency. | `hermes skills install official/creative/baoyu-article-illustrator` |
| [`baoyu-comic`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-baoyu-comic) | Knowledge comics (知识漫画): educational, biography, tutorial. | `hermes skills install official/creative/baoyu-comic` |
| [`brag`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-brag) | Project launch video via Hyperframes, upstream-maintained. | `hermes skills install official/creative/brag` |
| [`brag-slim`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-brag-slim) | Launch video from a project or URL, upstream-maintained. | `hermes skills install official/creative/brag-slim` |
| [`comfyui`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-comfyui) | Generate images, video, and audio via diffusion workflows. | `hermes skills install official/creative/comfyui` |
| [`concept-diagrams`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-concept-diagrams) | Generate flat, minimal educational SVG visuals as HTML. | `hermes skills install official/creative/concept-diagrams` |
| [`creative-ideation`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-creative-ideation) | Generate ideas via named methods from creative practice. | `hermes skills install official/creative/creative-ideation` |
| [`design-md`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-design-md) | Author/validate/export Google's DESIGN.md token spec files. | `hermes skills install official/creative/design-md` |
| [`draw-your-font`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-draw-your-font) | Turn a handwriting photo into an installable TTF font. | `hermes skills install official/creative/draw-your-font` |
| [`dream-loop`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-dream-loop) | Build stunning 3D scenes via a concept-art fidelity loop. | `hermes skills install official/creative/dream-loop` |
| [`excalidraw`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-excalidraw) | Hand-drawn Excalidraw JSON diagrams (arch, flow, seq). | `hermes skills install official/creative/excalidraw` |
| [`heartmula`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-heartmula) | HeartMuLa: Suno-like song generation from lyrics + tags. | `hermes skills install official/creative/heartmula` |
| [`hyperframes`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-hyperframes) | Render MP4/WebM videos from HTML compositions. | `hermes skills install official/creative/hyperframes` |
| [`impeccable`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-impeccable) | Frontend design guidance, upstream-maintained (impeccable). | `hermes skills install official/creative/impeccable` |
| [`ip-as-logo`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-ip-as-logo) | Design minimal cute IP mascot marks readable at 32px. | `hermes skills install official/creative/ip-as-logo` |
| [`kanban-video-orchestrator`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-kanban-video-orchestrator) | Plan and run multi-agent video production pipelines. | `hermes skills install official/creative/kanban-video-orchestrator` |
| [`meme-generation`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-meme-generation) | Create meme PNGs from templates with Pillow text overlay. | `hermes skills install official/creative/meme-generation` |
| [`mono-color`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-mono-color) | Generate one- or two-ink editorial print poster images. | `hermes skills install official/creative/mono-color` |
| [`pixel-art`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-pixel-art) | Pixel art w/ era palettes (NES, Game Boy, PICO-8). | `hermes skills install official/creative/pixel-art` |
| [`pretext`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-pretext) | Build creative browser demos with DOM-free text layout. | `hermes skills install official/creative/pretext` |
| [`simple-english`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-simple-english) | Rewrite text to ASD-STE100 Simplified Technical English. | `hermes skills install official/creative/simple-english` |
| [`sketch`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-sketch) | Throwaway HTML mockups: 2-3 design variants to compare. | `hermes skills install official/creative/sketch` |
| [`social-media-content-calendar`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-social-media-content-calendar) | Plan multi-platform social campaigns: briefs to posting. | `hermes skills install official/creative/social-media-content-calendar` |
| [`system-atlas`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-system-atlas) | Build explorable isometric architecture atlases as HTML. | `hermes skills install official/creative/system-atlas` |
| [`tldraw-offline`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-tldraw-offline) | Drive and script tldraw offline canvases with an agent. | `hermes skills install official/creative/tldraw-offline` |
| [`unreal-mcp`](https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-unreal-mcp) | Automate Unreal Engine editor scenes, actors, and renders. | `hermes skills install official/creative/unreal-mcp` |

### data-science

| Skill | Description | Install |
|---|---|---|
| [`jupyter-notebook`](https://hermesagent.com/docs/user-guide/skills/optional/data-science/data-science-jupyter-notebook) | Iterative Python via live Jupyter kernel (hamelnb). | `hermes skills install official/data-science/jupyter-notebook` |

### devops

| Skill | Description | Install |
|---|---|---|
| [`actual-setup`](https://hermesagent.com/docs/user-guide/skills/optional/devops/devops-actual-setup) | Set up Actual Computer (actual.inc) inference in Hermes. | `hermes skills install official/devops/actual-setup` |
| [`docker-management`](https://hermesagent.com/docs/user-guide/skills/optional/devops/devops-docker-management) | Manage Docker containers, images, volumes, and Compose. | `hermes skills install official/devops/docker-management` |
| [`hermes-s6-container-supervision`](https://hermesagent.com/docs/user-guide/skills/optional/devops/devops-hermes-s6-container-supervision) | Modify or debug s6 services in the Hermes Docker image. | `hermes skills install official/devops/hermes-s6-container-supervision` |
| [`inference-sh-cli`](https://hermesagent.com/docs/user-guide/skills/optional/devops/devops-inference-sh-cli) | Run 150+ AI apps (image, video, LLM) via inference.sh CLI. | `hermes skills install official/devops/inference-sh-cli` |
| [`pinggy-tunnel`](https://hermesagent.com/docs/user-guide/skills/optional/devops/devops-pinggy-tunnel) | Zero-install localhost tunnels over SSH via Pinggy. | `hermes skills install official/devops/pinggy-tunnel` |
| [`setup-wizard-generator`](https://hermesagent.com/docs/user-guide/skills/optional/devops/devops-setup-wizard-generator) | Generate a bash wizard guiding a human through manual setup. | `hermes skills install official/devops/setup-wizard-generator` |
| [`watchers`](https://hermesagent.com/docs/user-guide/skills/optional/devops/devops-watchers) | Poll RSS, JSON APIs, and GitHub with watermark dedup. | `hermes skills install official/devops/watchers` |

### dogfood

| Skill | Description | Install |
|---|---|---|
| [`adversarial-ux-test`](https://hermesagent.com/docs/user-guide/skills/optional/dogfood/dogfood-adversarial-ux-test) | Roleplay a hostile user to find and triage UX pain points. | `hermes skills install official/dogfood/adversarial-ux-test` |

### email

| Skill | Description | Install |
|---|---|---|
| [`agentmail`](https://hermesagent.com/docs/user-guide/skills/optional/email/email-agentmail) | Use when an agent needs AgentMail CLI email inboxes. | `hermes skills install official/email/agentmail` |

### finance

| Skill | Description | Install |
|---|---|---|
| [`3-statement-model`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-3-statement-model) | Build integrated IS/BS/CF financial workbooks in Excel. | `hermes skills install official/finance/3-statement-model` |
| [`comps-analysis`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-comps-analysis) | Build comparable-company valuation workbooks in Excel. | `hermes skills install official/finance/comps-analysis` |
| [`dcf-model`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-dcf-model) | Build discounted cash flow valuation workbooks in Excel. | `hermes skills install official/finance/dcf-model` |
| [`excel-author`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-excel-author) | Build auditable financial workbooks headless via openpyxl. | `hermes skills install official/finance/excel-author` |
| [`lbo-model`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-lbo-model) | Build leveraged buyout workbooks with IRR/MOIC in Excel. | `hermes skills install official/finance/lbo-model` |
| [`merger-model`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-merger-model) | Build M&A accretion/dilution workbooks in Excel. | `hermes skills install official/finance/merger-model` |
| [`polymarket`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-polymarket) | Query Polymarket: markets, prices, orderbooks, history. | `hermes skills install official/finance/polymarket` |
| [`pptx-author`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-pptx-author) | Build PowerPoint decks headless with python-pptx. | `hermes skills install official/finance/pptx-author` |
| [`stocks`](https://hermesagent.com/docs/user-guide/skills/optional/finance/finance-stocks) | Stock quotes, history, search, compare, crypto via Yahoo. | `hermes skills install official/finance/stocks` |

### gaming

| Skill | Description | Install |
|---|---|---|
| [`minecraft-modpack-server`](https://hermesagent.com/docs/user-guide/skills/optional/gaming/gaming-minecraft-modpack-server) | Host modded Minecraft servers (CurseForge, Modrinth). | `hermes skills install official/gaming/minecraft-modpack-server` |
| [`pokemon-player`](https://hermesagent.com/docs/user-guide/skills/optional/gaming/gaming-pokemon-player) | Play Pokemon via headless emulator + RAM reads. | `hermes skills install official/gaming/pokemon-player` |

### health

| Skill | Description | Install |
|---|---|---|
| [`fitness-nutrition`](https://hermesagent.com/docs/user-guide/skills/optional/health/health-fitness-nutrition) | Workout planning, macros, and body metrics via wger/USDA. | `hermes skills install official/health/fitness-nutrition` |
| [`neuroskill-bci`](https://hermesagent.com/docs/user-guide/skills/optional/health/health-neuroskill-bci) | Use live BCI cognitive and mood state from NeuroSkill. | `hermes skills install official/health/neuroskill-bci` |

### mcp

| Skill | Description | Install |
|---|---|---|
| [`fastmcp`](https://hermesagent.com/docs/user-guide/skills/optional/mcp/mcp-fastmcp) | Build, test, and deploy Python MCP servers. | `hermes skills install official/mcp/fastmcp` |
| [`mcp-oauth-remote-gateway`](https://hermesagent.com/docs/user-guide/skills/optional/mcp/mcp-mcp-oauth-remote-gateway) | Manual OAuth for remote MCP servers on headless gateways. | `hermes skills install official/mcp/mcp-oauth-remote-gateway` |
| [`mcporter`](https://hermesagent.com/docs/user-guide/skills/optional/mcp/mcp-mcporter) | List, auth, and call MCP servers/tools from the terminal. | `hermes skills install official/mcp/mcporter` |

### media

| Skill | Description | Install |
|---|---|---|
| [`gif-search`](https://hermesagent.com/docs/user-guide/skills/optional/media/media-gif-search) | Search/download GIFs from Tenor via curl + jq. | `hermes skills install official/media/gif-search` |
| [`songsee`](https://hermesagent.com/docs/user-guide/skills/optional/media/media-songsee) | Audio spectrograms/features (mel, chroma, MFCC) via CLI. | `hermes skills install official/media/songsee` |

### mlops

| Skill | Description | Install |
|---|---|---|
| [`accelerate`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-accelerate) | Run PyTorch training across GPUs with minimal changes. | `hermes skills install official/mlops/accelerate` |
| [`axolotl`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-training-axolotl) | Axolotl: YAML LLM fine-tuning (LoRA, DPO, GRPO). | `hermes skills install official/mlops/axolotl` |
| [`chroma`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-chroma) | Embedding database for RAG and semantic search. | `hermes skills install official/mlops/chroma` |
| [`dspy`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-research-dspy) | DSPy: declarative LM programs, auto-optimize prompts, RAG. | `hermes skills install official/mlops/dspy` |
| [`evaluating-llms-harness`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-evaluation-evaluating-llms-harness) | lm-eval-harness: benchmark LLMs (MMLU, GSM8K, etc.). | `hermes skills install official/mlops/evaluating-llms-harness` |
| [`faiss`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-faiss) | Fast vector similarity search at billion scale. | `hermes skills install official/mlops/faiss` |
| [`flash-attention`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-flash-attention) | Speed up long-sequence transformer training and inference. | `hermes skills install official/mlops/flash-attention` |
| [`lambda-labs`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-lambda-labs) | On-demand GPU cloud instances for ML training. | `hermes skills install official/mlops/lambda-labs` |
| [`llama-cpp`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-inference-llama-cpp) | llama.cpp local GGUF inference + HF Hub model discovery. | `hermes skills install official/mlops/llama-cpp` |
| [`modal`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-modal) | Serverless GPU cloud for ML jobs and model APIs. | `hermes skills install official/mlops/modal` |
| [`nemo-curator`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-nemo-curator) | Curate LLM training data: dedupe, filter, PII redaction. | `hermes skills install official/mlops/nemo-curator` |
| [`obliteratus`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-obliteratus) | OBLITERATUS: abliterate LLM refusals (diff-in-means). | `hermes skills install official/mlops/obliteratus` |
| [`peft`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-peft) | Fine-tune large LLMs with LoRA on limited GPU memory. | `hermes skills install official/mlops/peft` |
| [`pytorch-fsdp`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-pytorch-fsdp) | Fully sharded data-parallel training for large models. | `hermes skills install official/mlops/pytorch-fsdp` |
| [`pytorch-lightning`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-pytorch-lightning) | Clean training loops with built-in distributed support. | `hermes skills install official/mlops/pytorch-lightning` |
| [`saelens`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-saelens) | Train sparse autoencoders to interpret model features. | `hermes skills install official/mlops/saelens` |
| [`segment-anything-model`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-models-segment-anything-model) | SAM: zero-shot image segmentation via points, boxes, masks. | `hermes skills install official/mlops/segment-anything-model` |
| [`serving-llms-vllm`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-inference-serving-llms-vllm) | vLLM: high-throughput LLM serving, OpenAI API, quantization. | `hermes skills install official/mlops/serving-llms-vllm` |
| [`simpo`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-simpo) | Reference-free preference alignment, simpler than DPO. | `hermes skills install official/mlops/simpo` |
| [`slime`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-slime) | RL post-training for LLMs with Megatron and SGLang. | `hermes skills install official/mlops/slime` |
| [`tensorrt-llm`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-tensorrt-llm) | High-throughput LLM inference on NVIDIA GPUs. | `hermes skills install official/mlops/tensorrt-llm` |
| [`torchtitan`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-torchtitan) | Pretrain LLMs at scale with PyTorch 4D parallelism. | `hermes skills install official/mlops/torchtitan` |
| [`unsloth`](https://hermesagent.com/docs/user-guide/skills/optional/mlops/mlops-training-unsloth) | Unsloth: 2-5x faster LoRA/QLoRA fine-tuning, less VRAM. | `hermes skills install official/mlops/unsloth` |

### payments

| Skill | Description | Install |
|---|---|---|
| [`stripe-link-cli`](https://hermesagent.com/docs/user-guide/skills/optional/payments/payments-stripe-link-cli) | Agent payments via Stripe Link — cards, SPT, approvals. | `hermes skills install official/payments/stripe-link-cli` |
| [`stripe-projects`](https://hermesagent.com/docs/user-guide/skills/optional/payments/payments-stripe-projects) | Provision SaaS services + sync creds via Stripe Projects. | `hermes skills install official/payments/stripe-projects` |

### productivity

| Skill | Description | Install |
|---|---|---|
| [`box`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-box) | Box manages cloud files, sharing, search, and metadata. | `hermes skills install official/productivity/box` |
| [`canvas`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-canvas) | Fetch Canvas LMS courses and assignments via API token. | `hermes skills install official/productivity/canvas` |
| [`decision-questionnaire`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-decision-questionnaire) | Turn an unanswerable decision into a questionnaire doc. | `hermes skills install official/productivity/decision-questionnaire` |
| [`google-workspace`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-google-workspace) | Gmail, Calendar, Drive, Docs, Sheets via gws CLI or Python. | `hermes skills install official/productivity/google-workspace` |
| [`here-now`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-here-now) | Publish sites to &#123;slug&#125;.here.now and store files in Drives. | `hermes skills install official/productivity/here-now` |
| [`live-dashboard`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-live-dashboard) | Build self-updating dashboards from live sources. | `hermes skills install official/productivity/live-dashboard` |
| [`memento-flashcards`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-memento-flashcards) | Spaced-repetition flashcards: create, review, quiz, export. | `hermes skills install official/productivity/memento-flashcards` |
| [`property-listings`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-property-listings) | Present property and rental listings as desktop cards. | `hermes skills install official/productivity/property-listings` |
| [`shop`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-shop) | Shop catalog search, checkout, order tracking, returns. | `hermes skills install official/productivity/shop` |
| [`siyuan`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-siyuan) | Query and edit a SiYuan knowledge base via its API. | `hermes skills install official/productivity/siyuan` |
| [`telephony`](https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-telephony) | Provision Twilio numbers, SMS/MMS, and AI outbound calls. | `hermes skills install official/productivity/telephony` |

### research

| Skill | Description | Install |
|---|---|---|
| [`bioinformatics`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-bioinformatics) | Gateway to 400+ genomics and computational biology skills. | `hermes skills install official/research/bioinformatics` |
| [`blogwatcher`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-blogwatcher) | Monitor blogs and RSS/Atom feeds via blogwatcher-cli tool. | `hermes skills install official/research/blogwatcher` |
| [`darwinian-evolver`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-darwinian-evolver) | Evolve prompts/regex/SQL/code with Imbue's evolution loop. | `hermes skills install official/research/darwinian-evolver` |
| [`domain-intel`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-domain-intel) | Passive recon of subdomains, SSL certs, WHOIS, and DNS. | `hermes skills install official/research/domain-intel` |
| [`drug-discovery`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-drug-discovery) | Drug discovery: ChEMBL search, drug-likeness, interactions. | `hermes skills install official/research/drug-discovery` |
| [`gitnexus-explorer`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-gitnexus-explorer) | Serve an interactive codebase knowledge graph web UI. | `hermes skills install official/research/gitnexus-explorer` |
| [`llm-wiki`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-llm-wiki) | Karpathy's LLM Wiki: build/query interlinked markdown KB. | `hermes skills install official/research/llm-wiki` |
| [`osint-investigation`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-osint-investigation) | Follow the money via public records and sanctions data. | `hermes skills install official/research/osint-investigation` |
| [`parallel-cli`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-parallel-cli) | Agent-native web search, deep research, and enrichment. | `hermes skills install official/research/parallel-cli` |
| [`qmd`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-qmd) | Hybrid local search over notes, docs, and transcripts. | `hermes skills install official/research/qmd` |
| [`research-paper-writing`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-research-paper-writing) | Write ML papers for NeurIPS/ICML/ICLR: design→submit. | `hermes skills install official/research/research-paper-writing` |
| [`rss-feeds`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-rss-feeds) | Read RSS, Atom, JSON feeds; discover feeds behind a page. | `hermes skills install official/research/rss-feeds` |
| [`scrapling`](https://hermesagent.com/docs/user-guide/skills/optional/research/research-scrapling) | Scrape sites with stealth browsing and Cloudflare bypass. | `hermes skills install official/research/scrapling` |

### security

| Skill | Description | Install |
|---|---|---|
| [`1password`](https://hermesagent.com/docs/user-guide/skills/optional/security/security-1password) | Set up op CLI, sign in, and read or inject secrets. | `hermes skills install official/security/1password` |
| [`godmode`](https://hermesagent.com/docs/user-guide/skills/optional/security/security-godmode) | Jailbreak LLMs: Parseltongue, GODMODE, ULTRAPLINIAN. | `hermes skills install official/security/godmode` |
| [`oss-forensics`](https://hermesagent.com/docs/user-guide/skills/optional/security/security-oss-forensics) | GitHub supply-chain forensics: recovery, IOCs, reporting. | `hermes skills install official/security/oss-forensics` |
| [`sherlock`](https://hermesagent.com/docs/user-guide/skills/optional/security/security-sherlock) | Find accounts for a username across 400+ platforms. | `hermes skills install official/security/sherlock` |
| [`unbroker`](https://hermesagent.com/docs/user-guide/skills/optional/security/security-unbroker) | Remove your info from data-broker sites, by name or phone. | `hermes skills install official/security/unbroker` |
| [`web-pentest`](https://hermesagent.com/docs/user-guide/skills/optional/security/security-web-pentest) | Authorized web pentest: recon, proof-based exploits, report. | `hermes skills install official/security/web-pentest` |

### smart-home

| Skill | Description | Install |
|---|---|---|
| [`openhue`](https://hermesagent.com/docs/user-guide/skills/optional/smart-home/smart-home-openhue) | Control Philips Hue lights, scenes, rooms via OpenHue CLI. | `hermes skills install official/smart-home/openhue` |

### social-media

| Skill | Description | Install |
|---|---|---|
| [`reddit-reading`](https://hermesagent.com/docs/user-guide/skills/optional/social-media/social-media-reddit-reading) | Read Reddit: subreddits, search, threads, users. No browser. | `hermes skills install official/social-media/reddit-reading` |

### software-development

| Skill | Description | Install |
|---|---|---|
| [`ast-grep`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-ast-grep) | AST-aware structural code search and rewrite via ast-grep. | `hermes skills install official/software-development/ast-grep` |
| [`code-wiki`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-code-wiki) | Generate wiki docs + Mermaid diagrams for any codebase. | `hermes skills install official/software-development/code-wiki` |
| [`grill-me`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-grill-me) | Adversarial plan interview before implementation. | `hermes skills install official/software-development/grill-me` |
| [`hermes-agent-skill-authoring`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-hermes-agent-skill-authoring) | Author in-repo SKILL.md files: frontmatter and structure. | `hermes skills install official/software-development/hermes-agent-skill-authoring` |
| [`inspecting-hermes-desktop-dom`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-inspecting-hermes-desktop-dom) | Read the live Hermes desktop DOM/CSS over CDP. | `hermes skills install official/software-development/inspecting-hermes-desktop-dom` |
| [`node-inspect-debugger`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-node-inspect-debugger) | Debug Node.js via --inspect + Chrome DevTools Protocol CLI. | `hermes skills install official/software-development/node-inspect-debugger` |
| [`pr-lens`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-pr-lens) | Draw code changes as animated architecture/data-flow SVGs. | `hermes skills install official/software-development/pr-lens` |
| [`python-debugpy`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-python-debugpy) | Debug Python: pdb REPL + debugpy remote (DAP). | `hermes skills install official/software-development/python-debugpy` |
| [`rest-graphql-debug`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-rest-graphql-debug) | Debug REST/GraphQL APIs: status codes, auth, schemas, repro. | `hermes skills install official/software-development/rest-graphql-debug` |
| [`subagent-driven-development`](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-subagent-driven-development) | Execute plans via delegate_task subagents (2-stage review). | `hermes skills install official/software-development/subagent-driven-development` |

### web-development

| Skill | Description | Install |
|---|---|---|
| [`cloudflare-temporary-deploy`](https://hermesagent.com/docs/user-guide/skills/optional/web-development/web-development-cloudflare-temporary-deploy) | Deploy a Worker live, no account, via wrangler --temporary. | `hermes skills install official/web-development/cloudflare-temporary-deploy` |
| [`har-derived-api-client`](https://hermesagent.com/docs/user-guide/skills/optional/web-development/web-development-har-derived-api-client) | Record a site's XHR into a HAR, derive an HTTP client. | `hermes skills install official/web-development/har-derived-api-client` |
| [`page-agent`](https://hermesagent.com/docs/user-guide/skills/optional/web-development/web-development-page-agent) | Embed an in-page natural-language GUI copilot in web apps. | `hermes skills install official/web-development/page-agent` |
| [`publish-site`](https://hermesagent.com/docs/user-guide/skills/optional/web-development/web-development-publish-site) | Versioned site deploys to GitHub/Cloudflare/Netlify Pages. | `hermes skills install official/web-development/publish-site` |
| [`scrollcraft`](https://hermesagent.com/docs/user-guide/skills/optional/web-development/web-development-scrollcraft) | Premium scroll-driven landing pages; scroll = timeline. | `hermes skills install official/web-development/scrollcraft` |

## Notes

- The install command in each row is the one stated in the metadata of that skill's official page.
- To contribute a skill: create `optional-skills/<category>/<skill-name>/`, add a `SKILL.md` with standard frontmatter (name, description, version, author), put supporting files in `references/`, `templates/`, or `scripts/`, and open a pull request.
- Source: https://hermesagent.com/docs/reference/optional-skills-catalog (v1.0.8, retrieved 2026-12-24)
- v1.0.3: `google-workspace` moved here from the bundled catalog (path `optional-skills/productivity/google-workspace`; install with `hermes skills install official/productivity/google-workspace`). When signed in to Nous Portal, the hosted Gmail, Google Calendar, Drive, Docs, Sheets, Slides and Tasks connectors need no Google Cloud project or OAuth client; use this skill for your own OAuth client, Contacts, or the `gws` CLI.

### Migration (v0.22 -> v0.23)

Migration (v0.22 -> v0.23): the `migration` category (`openclaw-migration`) and the `yuanbao` category are gone from the catalog; OpenClaw import is now `hermes import-agent openclaw` from the `agent-importers` plugin, and the Yuanbao tools come from the `yuanbao` Hermes Labs plugin. `honcho` (skill) is no longer listed under autonomous-ai-agents. `gif-search` and `songsee` moved here from the bundled catalog (new `media` category). The following v0.22 optional skills are no longer listed: `audiocraft-audio-generation`, `clip`, `guidance`, `huggingface-hub`, `huggingface-tokenizers`, `instructor`, `llava`, `outlines`, `pinecone`, `qdrant`, `stable-diffusion`, `trl-fine-tuning`, `weights-and-biases`, `whisper`, `mpp-agent`, `shopify`, `duckduckgo-search`, `pinecone-research`, `searxng-search`. Moved here from the bundled catalog: `opencode`, `design-md`, `llm-wiki`, `box`, `hermes-agent-skill-authoring`, `inspecting-hermes-desktop-dom`, `node-inspect-debugger`, `python-debugpy`. The example `official/migration/openclaw-migration` is replaced by `official/mcp/fastmcp` in the v0.23 skills guide.

## Related

- [Bundled Skills Catalog](./skills-catalog.md)
- [Skills Hub](./skills-hub.md)
