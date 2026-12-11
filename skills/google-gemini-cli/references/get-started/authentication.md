---
source: https://geminicli.com/docs/get-started/authentication
---

# Authentication setup

How to authenticate Gemini CLI with Google, based on account type and usage.

## Signature / Usage

Sign in with Google (recommended): start the CLI, then select **Sign in with Google**. Gemini CLI opens a sign in prompt using your web browser; credentials are cached locally for future sessions. This requires a web browser on a machine that can communicate with the terminal running Gemini CLI.

```bash
gemini
```

Gemini API key: obtain a key from [Google AI Studio](https://aistudio.google.com/app/apikey), set `GEMINI_API_KEY`, start the CLI and select **Use Gemini API key**.

```bash
# Replace YOUR_GEMINI_API_KEY with the key from AI Studio
export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

```powershell
# Replace YOUR_GEMINI_API_KEY with the key from AI Studio
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Vertex AI: regardless of method, set `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`.

```bash
# Replace with your project ID and desired location (for example, us-central1)
export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
export GOOGLE_CLOUD_LOCATION="YOUR_PROJECT_LOCATION"
```

```powershell
# Replace with your project ID and desired location (for example, us-central1)
$env:GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
$env:GOOGLE_CLOUD_LOCATION="YOUR_PROJECT_LOCATION"
```

A. Application Default Credentials (ADC) using `gcloud`. If you have previously set `GOOGLE_API_KEY` or `GEMINI_API_KEY`, unset them:

```bash
unset GOOGLE_API_KEY GEMINI_API_KEY
```

```powershell
Remove-Item Env:\GOOGLE_API_KEY, Env:\GEMINI_API_KEY -ErrorAction Ignore
```

Verify you have a Google Cloud project with the Vertex AI API enabled, log in, configure your project, start the CLI and select **Vertex AI**:

```bash
gcloud auth application-default login
```

B. Service account JSON key (non-interactive environments, CI/CD, or when user-based ADC or API key creation is restricted). Unset `GOOGLE_API_KEY` / `GEMINI_API_KEY` as above, create a service account and key with the "Vertex AI User" role, then set the JSON file's absolute path:

```bash
# Replace /path/to/your/keyfile.json with the actual path
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/keyfile.json"
```

```powershell
# Replace C:\path\to\your\keyfile.json with the actual path
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\your\keyfile.json"
```

C. Google Cloud API key:

```bash
# Replace YOUR_GOOGLE_API_KEY with your Vertex AI API key
export GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
```

```powershell
# Replace YOUR_GOOGLE_API_KEY with your Vertex AI API key
$env:GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
```

Set your Google Cloud project (Workspace / Code Assist license accounts): find your project ID, enable the Gemini for Cloud API, configure IAM permissions, then set the variable:

```bash
# Replace YOUR_PROJECT_ID with your actual Google Cloud project ID
export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
```

```powershell
# Replace YOUR_PROJECT_ID with your actual Google Cloud project ID
$env:GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
```

Persist environment variables in a shell startup file:

```bash
echo 'export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"' >> ~/.bashrc
source ~/.bashrc
```

```powershell
Add-Content -Path $PROFILE -Value '$env:GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"'
. $PROFILE
```

Or use a `.gemini/.env` file:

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

## Options / Props

| User Type / Scenario | Recommended Authentication Method | Google Cloud Project Required |
| --- | --- | --- |
| Individual Google accounts | Sign in with Google | No, with exceptions |
| Organization users with a company, school, or Google Workspace account | Sign in with Google | Yes |
| AI Studio user with a Gemini API key | Use Gemini API Key | No |
| Google Cloud Vertex AI user | Vertex AI | Yes |
| Headless mode | Use Gemini API Key or Vertex AI | No (for Gemini API Key); Yes (for Vertex AI) |

Environment variables named in this page:

| Name | Purpose |
| --- | --- |
| `GEMINI_API_KEY` | Gemini API key from Google AI Studio |
| `GOOGLE_API_KEY` | Google Cloud API key for Vertex AI |
| `GOOGLE_CLOUD_PROJECT` | Google Cloud project ID (checked first) |
| `GOOGLE_CLOUD_PROJECT_ID` | Fallback project ID variable |
| `GOOGLE_CLOUD_LOCATION` | Location of Vertex AI resources |
| `GOOGLE_APPLICATION_CREDENTIALS` | Absolute path of service account JSON key |

## Notes

- Individual Google accounts include all free tier accounts such as Gemini Code Assist for individuals, as well as paid Google AI Pro and Ultra subscriptions. Organization accounts use paid licenses through a company, school, or Google Workspace, including Google AI Ultra for Business.
- Most individual Google accounts (free and paid) do not require a Google Cloud project. You must set one if you use a company, school, or Google Workspace account, a Gemini Code Assist license from the Google Developer Program, or a license from a Gemini Code Assist subscription.
- Gemini CLI checks `GOOGLE_CLOUD_PROJECT` first, then falls back to `GOOGLE_CLOUD_PROJECT_ID`.
- If you previously set `GOOGLE_API_KEY` or `GEMINI_API_KEY`, you must unset them to use ADC or a service account key.
- If you see errors like "API keys are not supported by this API...", your organization might restrict API key usage for this service; try the other Vertex AI methods.
- The `.gemini/.env` file is searched up from the current directory, then `~/.gemini/.env` (or `%USERPROFILE%\.gemini\.env`). Variables are loaded from the first file found, not merged.
- Exporting API keys or service account paths in a shell configuration file lets any process launched from that shell read them. Treat API keys and service account key files as sensitive credentials.
- In Cloud Shell, Gemini CLI typically authenticates automatically with your Cloud Shell credentials; in Compute Engine it uses ADC from the metadata server. If automatic authentication fails, use an interactive method.
- Headless mode uses an existing cached credential; otherwise configure authentication with environment variables (Gemini API key or Vertex AI).
- The Gemini API key here is used by Gemini CLI; for the Gemini Developer API and SDKs themselves see the google-gemini-api skill. Authentication here is separate from Claude Code, OpenAI Codex and OpenCode login.
- Account status: the repository README at v0.72.1 states that free individual access and Google AI Pro / Ultra (Google One) moved to Antigravity CLI (`agy`) on June 18, 2026, and that Gemini CLI is designed for Gemini Code Assist Standard / Enterprise licenses and Code Assist for GitHub on Google Cloud. The guidance for individual Google accounts on this page is reproduced from the v0.73.0 docs as written; for Antigravity CLI see the google-antigravity skill.
- Source: https://geminicli.com/docs/get-started/authentication (v0.73.0, retrieved 2026-12-10)
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/README.md (v0.72.1)

## Related

- [Quickstart](./quickstart.md)
- [Installation](./installation.md)
- [CLI cheatsheet](./cli-cheatsheet.md)
