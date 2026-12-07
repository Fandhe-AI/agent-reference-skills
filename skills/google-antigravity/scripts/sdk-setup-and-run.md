---
source: https://antigravity.google/docs/sdk/quickstart
---

# SDK Setup and Run

Commands to install the Antigravity SDK (`google-antigravity`, Python 3.10+), configure authentication environment variables, run an agent script, and set up local models and optional extras.

## Signature / Usage

### Install from PyPI in a virtual environment

Install from PyPI rather than cloning the repository: platform wheels bundle the compiled local runtime binary.

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install google-antigravity
```

With uv:

```bash
uv add google-antigravity
```

With Poetry:

```bash
poetry add google-antigravity
```

### Install the optional OpenTelemetry extra

```bash
pip install "google-antigravity[otel]"
```

### Set the Gemini Developer API key

```bash
export GEMINI_API_KEY="your_api_key_here"
```

On Windows PowerShell:

```powershell
$env:GEMINI_API_KEY = "your_api_key_here"
```

### Run your first agent

Save the script as `hello_agent.py` (see the quickstart reference), then run it:

```bash
python hello_agent.py
```

### Authenticate with Gemini Enterprise Agent Platform (Standard Mode with ADC)

Create Application Default Credentials:

```bash
gcloud auth application-default login
```

Then set the environment variables:

```bash
export GOOGLE_GENAI_USE_VERTEXAI=True  # Or: export GOOGLE_GENAI_USE_ENTERPRISE=True
export GOOGLE_CLOUD_PROJECT="your-gcp-project"
export GOOGLE_CLOUD_LOCATION="us-central1"
```

### Run the official example scripts

```bash
python3 -m venv .venv
source .venv/bin/activate

# Install the PyPI platform wheel (includes the compiled runtime binary)
pip install google-antigravity
export GEMINI_API_KEY="your_api_key_here"

# Clone the repository and run an example
git clone https://github.com/google-antigravity/antigravity-sdk-python.git
cd antigravity-sdk-python
python3 examples/getting_started/hello_world.py
```

Optional package for filesystem change triggers:

```bash
pip install watchfiles
```

### Run a local on-device model (LiteRT)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the SDK and `litert-lm` (use `litert-lm >= 0.19.1` for on-device vision support):

```bash
pip install google-antigravity litert-lm
```

Import the Gemma 4 26B A4B checkpoint:

```bash
litert-lm import \
  --from-huggingface-repo=litert-community/gemma-4-26B-A4B-it-litert-lm \
  gemma-4-26B-A4B-it-gpu.litertlm \
  gemma4-26b
```

If model download fails with an SSL certificate error:

```bash
pip install certifi
export SSL_CERT_FILE=$(python3 -c "import certifi; print(certifi.where())")
```

### Install the SDK skill for AI coding agents

> **Warning**: These commands install third-party skill content from a repository (`--global` for all projects). Review the repository before installing.

```bash
# List available skills in the repository
npx skills add Google-Antigravity/antigravity-sdk-python --list

# Install the google-antigravity-sdk skill globally
npx skills add Google-Antigravity/antigravity-sdk-python --skill google-antigravity-sdk --global
```

With the Context7 CLI:

```bash
npx ctx7 skills install /Google-Antigravity/antigravity-sdk-python google-antigravity-sdk
```

## Notes

- Prebuilt wheels are published for 6 platform targets; cloning the GitHub repository alone is not enough to run agents because it does not contain the `localharness` binary.
- `GEMINI_API_KEY`, `GOOGLE_CLOUD_PROJECT`, and similar values above are source placeholders; never commit real keys.
- The source does not state which directory `npx skills add` installs the SDK skill into.
- The Antigravity SDK is separate from the Gemini API client libraries (google-gemini-api), the Claude Agent SDK (anthropic-agent-sdk), and the OpenAI Agents SDK (openai-agents).
- Source: https://antigravity.google/docs/sdk/quickstart (retrieved 2026-12-07); https://antigravity.google/docs/sdk/authentication, https://antigravity.google/docs/sdk/examples, https://antigravity.google/docs/sdk/local-models, https://antigravity.google/docs/sdk/lifecycle (retrieved 2026-12-07); `python hello_agent.py` from https://antigravity.google/docs/getting-started (retrieved 2026-12-07)

## Related

- [Install the SDK](../references/get-started/install-sdk.md)
- [SDK quickstart](../references/sdk/quickstart.md)
- [Environment variables](../references/sdk/environment-variables.md)
- [Local models (LiteRT)](../references/sdk/local-models-litert.md)
