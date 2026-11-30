---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/configure-proxy-with-yaml
---

# Configuring a Proxy with YAML (Apigee Feature Templates)

You can define an Apigee API proxy in YAML and deploy it with the Google Cloud CLI, as an alternative to authoring the traditional XML proxy bundle. Endpoints, routes, policies, and backend targets are described in YAML files called Apigee Feature Templates, which Apigee compiles into a standard API proxy bundle. The result is an ordinary bundle that runs on the same Apigee runtime, with the same policies and behavior. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Import and deploy flow

```text
YAML template + feature files
  |  gcloud apigee apis import --from-template
  v
API proxy revision   (created, not yet serving traffic)
  |  gcloud apigee apis deploy
  v
Deployed proxy       (serving traffic in an environment)
```

When you import a template, the Google Cloud CLI performs these steps locally, then uploads the result to Apigee:

1. **Compile.** Reads the template and the feature files it references, merges them, and produces a single proxy definition.
2. **Convert.** Converts the proxy definition into a standard Apigee API proxy bundle (the ZIP of XML files).
3. **Import.** Uploads the bundle, which creates a new API proxy revision. Importing does not make it live; deploy the revision to an environment as a separate step.

### A minimal template

The template defines one endpoint and one backend target, and adds a rate limit by composing one feature, `spike-arrest.yaml`. Each entry in `features` is a path to a local feature file, relative to the directory that contains the template. The source places the feature in a `features` subdirectory, while the gcloud 593.0.0 help for `gcloud apigee apis import` says to keep the template and every feature file it references in the same directory; if the import cannot resolve `./features/spike-arrest.yaml`, put `spike-arrest.yaml` next to the template and list it as `./spike-arrest.yaml`.

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: hello-proxy
type: template
description: A simple proxy to the Apigee mock target, protected by a rate limit.
features:
- ./features/spike-arrest.yaml
endpoints:
- name: default
  basePath: /hello
  routes:
  - name: default
    target: default
targets:
- name: default
  url: https://mocktarget.apigee.net
```

## Options / Props

### Document types

| Document type | `type` value | Purpose |
|---|---|---|
| Template | `template` | The entry point that you deploy. Composes one or more features and defines the proxy's endpoints and routes. |
| Feature | `feature` | A reusable unit of configuration (for example an authentication check, a rate limit, or a backend target) that you include in a template. Features hold the policies and resources. |
| Proxy | `proxy` | The fully resolved proxy that the CLI produces when it compiles a template with its features. Typically an intermediate output; you can also import a proxy file directly to be translated into an API proxy bundle. |

### Supported schema values

| Field | Supported value |
|---|---|
| `gateway` | `apigee` |
| `schemaVersion` | `1.0.0` |

## Notes

- You author templates and features; Apigee generates the proxy during compilation. A template composes features but does not contain policies or resources of its own: define policies in features and reference those features from the template.
- Intended users named by the source: API developers and architects who want a concise declarative format kept in source control, AI practitioners who want a standard way to put an Apigee gateway in front of a model backend, and platform / DevOps teams who package reusable proxy configuration.
- This page describes authoring only; it does not change how existing proxies work. When you troubleshoot in the Apigee UI you see the generated XML configuration, not the YAML source (there is no round-trip back to the YAML source).
- What you can do: define endpoints, base paths, routes, flows, and targets in YAML; package reusable policies and resources as features; add backend authentication for Google Cloud targets (for example, a Google access token for a Gemini Enterprise Agent Platform backend); import a template as a new revision, then deploy it with the standard deploy command.
- Limitations stated by the source:
  - Features are local files, referenced by a path relative to the directory that contains the template. Referencing features by URL or from a shared catalog is not supported.
  - A feature parameter takes its value from the template's `parameters` list, or from the feature's `default` if the template doesn't set one. The CLI replaces a parameter that has no value with an empty string and doesn't report an error. There is no command-line flag to set parameter values at import time; edit the template and import again.
  - JSONPath parameters are not supported: a parameter that uses a `paths` (JSONPath) expression causes compilation to fail.
  - Tests are not supported: a `tests` section is accepted by the schema but is ignored and not included in the generated bundle.
  - The schema is strict: unknown fields cause an error.
- Source inconsistency: this page and the walkthrough place feature files in a `features` subdirectory (`./features/spike-arrest.yaml`), while the gcloud 593.0.0 help for `gcloud apigee apis import` states "Any feature files referenced by the template must reside in the same directory as the template file." Both are kept as written; if import cannot read a feature file, keep the template and its feature files in one directory.
- The gcloud commands used here are `gcloud apigee apis import` (GA flag `--from-template`) and `gcloud apigee apis deploy`; the full command reference is at https://docs.cloud.google.com/sdk/gcloud/reference/apigee/apis/import.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/configure-proxy-with-yaml (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also links the API proxy YAML configuration reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-yaml-configuration-reference) and Understanding APIs and API proxies (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies).

## Related

- [configure-proxy-with-yaml-example.md](./configure-proxy-with-yaml-example.md)
- [build-ai-gateway.md](./build-ai-gateway.md)
