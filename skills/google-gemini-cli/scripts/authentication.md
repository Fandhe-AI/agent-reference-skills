---
source: https://geminicli.com/docs/get-started/authentication/
---

# Authentication

Commands for signing in with Google, a Gemini API key, or Vertex AI, and for persisting environment variables.

## Signature / Usage

### Sign in with Google

Start the CLI, then select **Sign in with Google**.

```bash
gemini
```

### Use a Gemini API key (macOS/Linux)

```bash
# Replace YOUR_GEMINI_API_KEY with the key from AI Studio
export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

### Use a Gemini API key (Windows PowerShell)

```powershell
# Replace YOUR_GEMINI_API_KEY with the key from AI Studio
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

### Set the Vertex AI project and location (macOS/Linux)

```bash
# Replace with your project ID and desired location (for example, us-central1)
export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
export GOOGLE_CLOUD_LOCATION="YOUR_PROJECT_LOCATION"
```

### Set the Vertex AI project and location (Windows PowerShell)

```powershell
# Replace with your project ID and desired location (for example, us-central1)
$env:GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
$env:GOOGLE_CLOUD_LOCATION="YOUR_PROJECT_LOCATION"
```

### Vertex AI with ADC: unset API key variables, then log in

```bash
unset GOOGLE_API_KEY GEMINI_API_KEY
```

```powershell
Remove-Item Env:\GOOGLE_API_KEY, Env:\GEMINI_API_KEY -ErrorAction Ignore
```

```bash
gcloud auth application-default login
```

### Vertex AI with a service account key

```bash
  # Replace /path/to/your/keyfile.json with the actual path
  export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/keyfile.json"
```

```powershell
  # Replace C:\path\to\your\keyfile.json with the actual path
  $env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\your\keyfile.json"
```

### Vertex AI with a Google Cloud API key

```bash
  # Replace YOUR_GOOGLE_API_KEY with your Vertex AI API key
  export GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
```

```powershell
  # Replace YOUR_GOOGLE_API_KEY with your Vertex AI API key
  $env:GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
```

### Set the Google Cloud project for Google account sign-in

```bash
  # Replace YOUR_PROJECT_ID with your actual Google Cloud project ID
  export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
```

```powershell
  # Replace YOUR_PROJECT_ID with your actual Google Cloud project ID
  $env:GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
```

### Persist variables in a shell startup file

> **Warning**: Any process launched from that shell can read API keys or service account paths exported in your shell configuration file.

```bash
  echo 'export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"' >> ~/.bashrc
  source ~/.bashrc
```

```powershell
  Add-Content -Path $PROFILE -Value '$env:GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"'
  . $PROFILE
```

### Persist variables in a user-wide `.gemini/.env` file

```bash
  mkdir -p ~/.gemini
  cat >> ~/.gemini/.env <<'EOF'
  GOOGLE_CLOUD_PROJECT="your-project-id"
  # Add other variables like GEMINI_API_KEY as needed
  EOF
```

```powershell
  New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini"
  @"
  GOOGLE_CLOUD_PROJECT="your-project-id"
  # Add other variables like GEMINI_API_KEY as needed
  "@ | Out-File -FilePath "$env:USERPROFILE\.gemini\.env" -Encoding utf8 -Append
```

## Notes

- Treat API keys and service account key files as sensitive credentials; do not commit them.
- If `GOOGLE_API_KEY` or `GEMINI_API_KEY` was set previously, unset it before using Vertex AI ADC or a service account key.
- Gemini CLI checks `GOOGLE_CLOUD_PROJECT` first, then falls back to `GOOGLE_CLOUD_PROJECT_ID`. `.env` variables are loaded from the first file found, not merged.
- Headless mode uses cached credentials if present; otherwise configure a Gemini API key or Vertex AI through environment variables.
- Several fences keep the leading indentation of the official source, which is indented inside tab blocks.
- Authentication here applies to Google's Gemini CLI only, not to Claude Code, OpenAI Codex, or OpenCode.
- Account status: the repository README at v0.72.1 states that free individual access and Google AI Pro / Ultra (Google One) moved to Antigravity CLI (`agy`) on June 18, 2026, and that Gemini CLI is designed for Gemini Code Assist Standard / Enterprise licenses and Code Assist for GitHub on Google Cloud. The sign-in guidance on this page is reproduced from the v0.72.1 docs as written; for Antigravity CLI see the google-antigravity skill.
- Source: https://geminicli.com/docs/get-started/authentication/ (v0.72.1)
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/README.md (v0.72.1)

## Related

- [install.md](./install.md)
- [headless.md](./headless.md)
