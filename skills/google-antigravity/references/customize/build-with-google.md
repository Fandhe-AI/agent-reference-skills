---
source: https://antigravity.google/docs/build-with-google
---

# Build with Google

Curated official Google plugins that bundle skills, MCP servers, rules, and custom agents for specific Google ecosystems, published in the `antigravity-plugins-official` Marketplace.

## Signature / Usage

```text
agy plugin install gdocs
```

```text
/plugin
```

## Options / Props

| Bundle | Plugin ID | Group | What's included | Key capabilities |
| --- | --- | --- | --- | --- |
| Firebase Bundle | `firebase` | Cloud & Data | Agent skills, custom security rules agent, and MCP integration for Firestore, Authentication, App Hosting, and Firebase AI Logic. | Initialize services, manage Authentication users, deploy and audit Firebase Security Rules, and work directly with Cloud Firestore data; official, version-aware guidance for Firebase setup, AI Logic integration, and App Hosting deployment; grounded configurations and rules from your project's environment and schemas. |
| Gemini API | `gemini-api` | AI & Science | Official Gemini API agent skills covering current model IDs, Interactions API, Live API multimodal streaming, and structured tool calling. | Idiomatic Google GenAI SDK code with structured outputs, function calling, and stateful multi-turn interactions; low-latency voice and video agents using the Gemini Live API and non-blocking tool execution. |
| Chrome DevTools | `chrome-devtools-plugin` | Web & Chrome | Chrome DevTools MCP server and agent skills for live browser inspection, network tracing, and Puppeteer automation. | Debug accessibility issues, audit Core Web Vitals (LCP, CLS, and INP), run visual checks, and diagnose runtime errors or memory leaks. |
| Modern Web Guidance | `modern-web-guidance-plugin` | Web & Chrome | Evergreen, expert-vetted skills for modern HTML, CSS, JavaScript, Baseline APIs, and Manifest V3 Chrome Extensions. | Build accessible, performant, and secure web experiences using native dialogs, popovers, View Transitions, and modern layout primitives. |
| Android CLI | `android-cli-plugin` | Mobile & Maps | Android CLI integration and curated Android skills for edge-to-edge adaptive UI, testing frameworks, Play compliance checks, and R8 optimization. | Scaffold new Android projects and build adaptive Compose layouts; deploy and test apps on connected devices or Android virtual devices using natural language; analyze R8 rules and migrate to current AndroidX libraries and Gradle plugins. |
| Dart and Flutter | `flutter` | Mobile & Maps | Flutter and Dart skills, rules, custom accessibility agent, and the Dart MCP server to inspect and drive running Dart or Flutter applications. | Run static analysis, manage packages with pub, format code, fix layout overflows, and execute widget tests; adaptive layouts across mobile, web, and desktop and automated Flutter accessibility audits. |
| Google Cloud Developer | `google-cloud-developer` | Cloud & Data | Google Cloud onboarding, IAM/ADC authentication, and gcloud CLI safety skills bundled with the Google Developer Knowledge MCP server. | Author service architectures, container definitions, Terraform configs, and client integrations across Cloud Run, GKE, Cloud SQL, Firestore, Spanner, AlloyDB, and BigQuery; project provisioning, Application Default Credentials, IAM roles, and safety-checked gcloud CLI commands. |
| Data Agent Kit Starter Pack | `data-agent-kit-plugin` | Cloud & Data | Domain skills for BigQuery SQL & ML, dbt transformations, Apache Spark, Dataflow, Spanner, AlloyDB, Cloud SQL, Bigtable, and workflow orchestration; notebook, Streamlit dashboard, and semantic modeling guidance. | Architect ingestion and transformation pipelines across Cloud Storage, dbt, Spark, Dataflow, and BigQuery in natural language; write optimized BigQuery SQL, build PySpark ML notebooks, explore dataset lineage, and diagnose failed pipeline jobs. |
| Looker | `looker` | Cloud & Data | Managed Looker MCP server configuration and Looker analytics and LookML authoring skills. | Inspect Looker models and explores, query governed metrics, build dashboards, and audit instance health without leaving your workspace. |
| Google Developer Knowledge | `google-developer-knowledge` | Cloud & Data | Google Developer Knowledge MCP server and retrieval skill grounded in official Google developer documentation. | Check current SDK signatures, IAM roles, gcloud flags, and architecture guides before generating code. |
| Google Antigravity SDK | `google-antigravity-sdk` | AI & Science | Agent skill with architecture references, quickstart examples, and configuration guides for the Antigravity Python SDK (google-antigravity). | Scaffold Python agents, configure models, register custom tools and MCP servers, and author declarative safety policies; lifecycle hooks, multi-agent delegation, structured outputs, multimodal input, and token usage observability. |
| Google Maps Platform | `google_maps_platform` | Mobile & Maps | Agent skills covering Maps (2D/3D, Street View, Styling, Clustering), Places, Address Validation, Geocoding, Routes & ETA, Geofencing, and Environmental APIs. | Production-ready code for interactive maps, place search, route optimization, heatmaps, and air quality, solar, or weather insights; guided best practices to restrict API keys before shipping to production. |
| Google Home Developer | `google-home-developer` | Mobile & Maps | Google Home Developer MCP server covering Google Home APIs, Matter commissioning, Thread networking, and smart home traits. | Implement Matter device commissioning, Cloud-to-cloud SYNC/EXECUTE intents, and OpenThread Border Router configurations with grounded references. |
| Science | `science-overview` | AI & Science | Science Overview plugin plus dedicated domain plugins for Genomics, Structural Biology, Scientific Literature, and Chemistry. | Analyze DNA variants with AlphaGenome, inspect 3D protein structures with AlphaFold, run RDKit cheminformatics, and search PubMed, clinical trials, and preprints. |
| Robotics | `robotics-overview` | AI & Science | Curated robotics and MuJoCo simulation skills, SimReady 3D asset auditing workflows, and an interactive MuJoCo Studio 3D web sidecar. | Plan collision-free joint trajectories, train reinforcement learning locomotion policies in MuJoCo Playground, audit physics models, and run visual servoing loops. |
| Google Health Developer | `google-health-developer` | AI & Science | Google Health Developer MCP server for grounded lookup of endpoints, OAuth scopes, data types, and webhook subscriptions. | Implement health and wellness integrations (sleep stages, heart rate metrics, OAuth authorization, and webhook updates) against current API specs. |

Google Workspace plugins: `gdocs` (Google Docs), `gsheets` (Google Sheets), `gslides` (Google Slides), `gdrive` (Google Drive), `gcalendar` (Google Calendar), `gmail` (Gmail).

## Notes

- In the Marketplace the former single Robotics plugin is split into five plugins (App v2.43.0); see the catalog page. The bundle link on this page points to `robotics-overview`.
- Source text: "The Antigravity App and Antigravity CLI make it straightforward to build with popular Google technology stacks." Each bundle can be opened from its card (**Open in Antigravity**) or installed with `agy plugin install <id>` (for example, `agy plugin install gdocs`).
- How to enable: click **Customizations** in the left sidebar, open the **Marketplace** tab, and browse the **Build with Google** shelf (or run `/plugin` in the CLI); manage installed plugins from **Customizations** > **Installed**.
- The Science bundle's domain plugins are `genomics`, `structural-biology`, `scientific-literature`, and `chemistry`.
- To ground answers about any Google developer product in current documentation, pair bundles with the Google Developer Knowledge plugin, which connects with your Google credentials (see mcp.md).
- Several cards link to external docs (for example, the Firebase Agent Skills Guide, Gemini API documentation at https://aistudio.google.com/docs, the Chrome DevTools MCP repository, and the Antigravity SDK docs); only the bundles themselves are tabulated here.
- The Gemini API bundle is an Antigravity plugin; for the Gemini Developer API itself use the google-gemini-api skill, and for the Gemini CLI use google-gemini-cli.
- Source: https://antigravity.google/docs/build-with-google (retrieved 2026-12-07; only the statements changed by later releases were re-checked on 2026-12-23)

## Related

- [marketplace.md](./marketplace.md)
- [marketplace-catalog.md](./marketplace-catalog.md)
- [plugins.md](./plugins.md)
