# app-hosting

| Name | Description | Path |
|---|---|---|
| Firebase App Hosting | Capabilities, deploy flow from GitHub commit to rollout, implementation path | [overview.md](./overview.md) |
| About App Hosting | Key terms, architecture, framework and repository integration, regions, service account | [about-app-hosting.md](./about-app-hosting.md) |
| Get started with App Hosting | Create a backend, root directory, live branch, hosted.app URL, first rollout | [get-started.md](./get-started.md) |
| App Hosting and other serverless products | Choosing among Cloud Run, functions, App Hosting, and Firebase Hosting | [product-comparison.md](./product-comparison.md) |
| Frameworks and tooling | Framework adapters, support schedules, runtimes, ABIU, npm, yarn, pnpm, Nx | [frameworks-tooling.md](./frameworks-tooling.md) |
| Configure a backend | env and secrets, apphosting.yaml, runConfig, scripts, outputFiles, VPC, backend CLI | [configure.md](./configure.md) |
| Deploy multiple environments | Environment name, apphosting.ENVIRONMENT_NAME.yaml, merge rules | [multiple-environments.md](./multiple-environments.md) |
| Integrate Firebase SDKs | No-argument initializeApp, FIREBASE_CONFIG, FIREBASE_WEBAPP_CONFIG, FirebaseServerApp, App Check | [firebase-sdks.md](./firebase-sdks.md) |
| Connect to a VPC network | Direct VPC egress, Serverless connectors, Memorystore for Redis, local override | [vpc-network.md](./vpc-network.md) |
| The build process | Cloud Build steps, buildpacks, publisher, retention and cleanup | [build.md](./build.md) |
| Manage rollouts and releases | rollouts:create, git branch or commit, instant rollback, rebuild, rollout triggers | [rollouts.md](./rollouts.md) |
| Alternative ways to deploy | Deploy from source (CLI or zip upload), permissions, firebase.json, Terraform | [alt-deploy.md](./alt-deploy.md) |
| Use monorepos | Turborepo and Nx root directory, Angular builder | [monorepos.md](./monorepos.md) |
| Test locally with the App Hosting emulator | firebase init emulators, apphosting.emulator.yaml, secrets access, startCommand | [emulate.md](./emulate.md) |
| Connect a custom domain | DNS records A, CNAME, TXT, CAA, migrate without downtime, SSL status | [custom-domain.md](./custom-domain.md) |
| Cache app content | Cloud CDN cacheability, Cache-Control directives, Next.js and Angular headers | [optimize-cache.md](./optimize-cache.md) |
| Configure server caching on Next.js | isrFlushToDisk, memory limit exceeded, cacheMaxMemorySize | [configure-server-caching.md](./configure-server-caching.md) |
| Optimize image loading on Next.js | Built-in image optimization, `remotePatterns` allowlist, why the Image Processing Extension setup is omitted | [optimize-image-loading.md](./optimize-image-loading.md) |
| View logs and metrics | Overview, Logs, Usage tabs, console.log levels, Error Reporting | [logging.md](./logging.md) |
| Route-based monitoring | Register routes, URL patterns, p95 latency, errors, CDN hit rate | [monitor-routes.md](./monitor-routes.md) |
| Cloud Audit Logs for App Hosting | firebaseapphosting.googleapis.com, audited methods, roles, gcloud logging read | [cloud-audit-logs.md](./cloud-audit-logs.md) |
| App Hosting costs | Blaze no-cost limits, bandwidth, Cloud Run, budget alerts, spend cap, formulas | [costs.md](./costs.md) |
| FAQ and troubleshooting | Regions, providers, WebView, GitHub connection, Angular 400 errors, Next.js limits | [troubleshooting.md](./troubleshooting.md) |
