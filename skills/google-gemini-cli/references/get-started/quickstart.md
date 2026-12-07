---
source: https://geminicli.com/docs/get-started
---

# Quickstart

Install, authenticate, configure, and use Gemini CLI. Gemini CLI brings the power of advanced language models directly to your command line interface.

## Signature / Usage

```bash
npm install -g @google/gemini-cli
```

Once Gemini CLI is installed, run Gemini CLI from your command line:

```bash
gemini
```

### Authenticate

1. Run Gemini CLI after installation.
2. When asked "How would you like to authenticate for this project?" select **1. Sign in with Google**.
3. Select your Google account.
4. Click on **Sign in**.

Certain account types may require you to configure a Google Cloud project. See [Authentication](./authentication.md).

### Configure

Gemini CLI offers several ways to configure its behavior, including environment variables, command-line arguments, and settings files. See Gemini CLI Configuration (Configuration reference) in the official docs.

### Use examples

These examples demonstrate potential capabilities. Actual results can vary based on the model used and your project environment.

Rename your photographs based on content. Scenario: a folder containing the following files:

```bash
photos/photo1.png
photos/photo2.png
photos/photo3.png
```

Prompt:

```text
Rename the photos in my "photos" directory based on their contents.
```

Gemini asks for permission to rename your files. Select **Allow once** and your files are renamed:

```bash
photos/yellow_flowers.png
photos/antique_dresser.png
photos/green_android_robot.png
```

Explain a repository by reading its code:

```text
Clone the 'chalk' repository from https://github.com/chalk/chalk, read its key source files, and explain how it works.
```

Gemini CLI asks for permission to run `git clone`, finds and reads the important source files (with permission), then provides a summary.

Combine two spreadsheets (`Revenue - 2023.csv` and `Revenue - 2024.csv`) into one:

```text
Combine the two .csv files into a single .csv file, with each year a different column.
```

Result: Gemini CLI reads each file, asks for permission to write a new file, then provides the combined data:

```csv
Month,2023,2024
January,0,1000
February,0,1200
March,0,2400
April,900,500
May,1000,800
June,1000,900
July,1200,1000
August,1800,400
September,2000,2000
October,2400,3400
November,3400,1800
December,2100,9000
```

Run unit tests:

```text
Write unit tests for Login.js.
```

Gemini CLI asks for permission to write a new file and creates a test for your login page.

### Check usage and quota

You can check your current token usage and quota information using the `/stats model` command. It provides a snapshot of your current session's token usage, as well as your overall quota and usage for the supported models.

## Notes

- Gemini CLI is a separate product from Claude Code, OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill).
- Next steps listed by the source: the File management guide and the Shell commands guide.
- Account status: the repository README at v0.72.1 states that free individual access and Google AI Pro / Ultra (Google One) moved to Antigravity CLI (`agy`) on June 18, 2026, and that Gemini CLI is designed for Gemini Code Assist Standard / Enterprise licenses and Code Assist for GitHub on Google Cloud. The sign-in guidance on this page is reproduced from the v0.72.1 docs as written; for Antigravity CLI see the google-antigravity skill.
- Source: https://geminicli.com/docs/get-started (v0.72.1)
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/README.md (v0.72.1)

## Related

- [Installation](./installation.md)
- [Authentication](./authentication.md)
- [CLI cheatsheet](./cli-cheatsheet.md)
