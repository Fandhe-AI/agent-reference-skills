---
source: https://docs.cloud.google.com/gemini/docs/codeassist/overview
---

# Gemini Code Assist Standard and Enterprise Overview and Sunset

Gemini Code Assist Standard and Enterprise offer AI-powered assistance in supported IDEs (VS Code, JetBrains IDEs, Android Studio, Cloud Shell Editor, Cloud Workstations) and across some Google Cloud services. New subscriptions can no longer be purchased starting October 9, 2026; agentic coding assistance moves to Antigravity, included in Gemini Enterprise editions. Pricing: https://cloud.google.com/products/gemini/pricing; quotas: https://docs.cloud.google.com/gemini/docs/quotas.

## Signature / Usage

Caution (from https://docs.cloud.google.com/cloud-assist/set-up-gemini): Gemini Cloud Assist can store data in any Google Cloud data center globally. You shouldn't enable the Gemini Cloud Assist API for projects that have data residency or [customer-managed encryption key](https://docs.cloud.google.com/kms/docs/cmek) requirements.

Gemini Code Assist Enterprise includes the Gemini Cloud Assist features; enabling Gemini Cloud Assist on a project uses:

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the API is enabled in the intended project, not the one of the current gcloud configuration.

```bash
gcloud services enable geminicloudassist.googleapis.com --project=PROJECT_ID
```

## Options / Props

### Edition comparison

|   | Standard | Enterprise |
|---|---|---|
| Intended audience | Customers with basic coding needs; Organizations with strict data security and compliance requirements. | Large enterprises with complex software development processes; Customers wanting to have AI response customized based on private source code repositories to accelerate development based on organizational best practices; Customers needing AI-powered application development assistant across an expanding list of Google Cloud services. |
| Benefits | Code completion and generation for popular programming languages, and available across some Google Cloud services; AI-powered chat support; Simplified user interface and integration with IDEs; Local codebase awareness in your IDE: Use the power of Gemini's large context window for in-depth local codebase understanding; Enterprise-grade security: Robust data governance, secure infrastructure, and indemnification for code suggestions; Extended integrations: Gemini Code Assist Standard provides AI assistance in Firebase, Colab Enterprise, BigQuery data insights, Cloud Run, and Database Studio. | All of the benefits mentioned for Gemini Code Assist Standard, with the addition of the following: Code customization: Your organization can augment the model with your private codebases for tailored suggestions; Extended integrations: Gemini Code Assist Enterprise provides AI assistance across Google Cloud like Apigee, Application Integration, and Gemini Cloud Assist, empowering cloud teams to build, design and operate, and optimize their applications and infrastructure more effectively on Google Cloud. |

### Code assistance and chat (supported IDEs)

| AI coding assistance | Standard | Enterprise |
|---|---|---|
| Code completion and generation in your IDE project in the following IDEs: Cloud Shell Editor, Cloud Workstations, JetBrains IDEs (such as IntelliJ and PyCharm), VS Code, Android Studio | Yes | Yes |
| Conversational assistant in your IDE using your opened files' context | Yes | Yes |
| Multi-IDE support (VS Code, JetBrains IDEs such as IntelliJ and PyCharm, Cloud Workstations) | Yes | Yes |
| Prompt Gemini to complete complex, multi-step tasks that use system tools and Model Context Protocol (MCP) servers. For more information, see Use the Gemini Code Assist agent mode. | Yes | Yes |
| Quota for using Gemini CLI. (Important: Gemini CLI is not optimized for the latest Gemini models. For the best coding experience with Gemini models, use Antigravity CLI.) | Yes | Yes |
| Initiate smart actions by right-clicking selected code (VS Code, JetBrains IDEs such as IntelliJ and PyCharm, Cloud Shell Editor, Cloud Workstations, and Android Studio). Initiate smart commands with the slash `/` on the quick pick bar either with or without selected code (VS Code, Cloud Shell Editor, and Cloud Workstations). | Yes | Yes |
| Source citations in your IDE and the Google Cloud console | Yes | Yes |
| IP indemnification | Yes | Yes |
| VPC-SC and Private Google Access | Yes | Yes |
| Customized code suggestions from your code bases in GitHub, GitLab, and Bitbucket in your IDE |   | Yes |

### Gemini Cloud Assist (Google Cloud console)

| Gemini Cloud Assist assistance | Standard | Enterprise |
|---|---|---|
| Gemini Cloud Assist features (including features available to all Google users and available to Gemini Code Assist Enterprise users) |   | Yes |

### Gemini in Apigee (IDE and Google Cloud console)

| Gemini Code Assist for API management | Standard | Enterprise |
|---|---|---|
| Create or edit OpenAPI specification using natural language prompts. |   | Yes |
| Enterprise context used when creating or updating API specifications. |   | Yes |
| Gemini Code Assist code explained for Apigee policies. (Preview) |   | Yes |

### Gemini in Application Integration (Google Cloud console)

| Integration creation assist | Standard | Enterprise |
|---|---|---|
| AI-assisted visual editor for automation flow generation |   | Yes |
| Enterprise context embedded AI-assisted automation authoring |   | Yes |
| Generative AI Automation flow documentation generation and refinement |   | Yes |

### Gemini in BigQuery (BigQuery Studio)

| Data insights | Standard | Enterprise |
|---|---|---|
| Data insights provides an insightful library of queries generated from the metadata of your tables. | Yes | Yes |

### Gemini in Colab Enterprise

| Notebook code assist | Standard | Enterprise |
|---|---|---|
| Python code generation and completion in notebook | Yes | Yes |

### Gemini in databases

| Generate SQL queries | Standard | Enterprise |
|---|---|---|
| Write in natural language to generate SQL statements. | Yes | Yes |
| Get contextual code that works with your schema. | Yes | Yes |
| Optimize and explain existing queries. | Yes | Yes |

### Gemini in Firebase

| Chat AI assistance in the Firebase console | Standard | Enterprise |
|---|---|---|
| Use deep knowledge, best practices, and troubleshooting expertise for Firebase products and services. | Yes | Yes |
| Generate, refactor, and debug sample code for Firebase with natural language in chat. | Yes | Yes |
| Use natural language prompts to explain, generate, and transform code. | Yes | Yes |
| Summarize app crashes and provide insights and troubleshooting steps to help developers investigate and resolve app quality issues. | Yes | Yes |
| Analyze existing code, identify potential issues, and suggest improvements. | Yes | Yes |
| Summarize and analyze your messaging campaigns, providing actionable recommendations to improve performance. | Yes | Yes |
| Generate database schemas with natural language. | Yes | Yes |
| Generate GraphQL queries and mutations with natural language. | Yes | Yes |
| Use project and application context to guide conversational assistance, troubleshooting, and app quality analysis. | Yes | Yes |

## Notes

- Deprecated: "Starting October 9, 2026, you can no longer purchase new Gemini Code Assist Standard or Enterprise subscriptions." (https://docs.cloud.google.com/gemini/docs/codeassist/sunset, retrieved 2026-11-21). Plan the transition to Gemini Enterprise before the plan reaches its final renewal or contract end date.
- Sunset (from the sunset page): starting October 9, 2026, new Gemini Enterprise Standard and Plus subscriptions no longer include an entitlement to Gemini Code Assist. Existing Gemini Code Assist subscriptions remain supported until the end of the contractual agreement. Annual subscriptions can auto-renew until January 31, 2027 and monthly subscriptions until December 31, 2027; after those dates they can't be renewed. Existing Gemini Enterprise subscriptions retain their Gemini Code Assist entitlement until March 31, 2027. Licenses can be added to an existing subscription until January 31, 2027. Support is limited to the Gemini 3.x model family only. Agentic coding assistance moves to Antigravity, included in Gemini Enterprise editions.
- The sunset FAQ points to a Gemini CLI to Antigravity CLI migration guide and to Antigravity IDE extensions for VS Code and JetBrains.
- Gemini Code Assist responses include source citations when quoting at length from another source; as early-stage technology it can generate plausible but incorrect output, so validate all output.
- The source also lists the IDE interaction (code completions in the editor, the Gemini conversational assistant with prompts such as "Write unit tests for my code.") and Console-only setup links.
- This page merges the overview and sunset pages. Neither has a code block; the enable command is borrowed because Gemini Code Assist Enterprise includes the Gemini Cloud Assist features.
- Snippet taken from https://docs.cloud.google.com/cloud-assist/set-up-gemini
- Corrected from the official docs: `set-up-gemini` first shows `gcloud services enable` with no `--project`, using the project of the current gcloud configuration; `--project` is a gcloud-wide flag of the command (gcloud 593.0.0 help).
- Source: https://docs.cloud.google.com/gemini/docs/codeassist/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/docs/codeassist/sunset (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [set-up-gemini.md](./set-up-gemini.md)
