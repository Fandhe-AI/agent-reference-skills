# functions

| Name | Description | Path |
|---|---|---|
| Cloud Functions for Firebase | Capabilities, lifecycle of a background function | [overview.md](./overview.md) |
| What can I do with Cloud Functions? | Notifications, database sanitization, intensive tasks, third-party integrations | [use-cases.md](./use-cases.md) |
| Call functions through HTTP requests | onRequest, CORS, request and response objects, Express apps | [http-events.md](./http-events.md) |
| Get started: write, test, and deploy your first functions | init, HTTP and Firestore functions, emulate, deploy | [get-started.md](./get-started.md) |
| Write Functions with TypeScript | TypeScript project setup, predeploy hook, migrating from JavaScript, source maps | [typescript.md](./typescript.md) |
| Cloud Functions version comparison | 1st gen vs 2nd gen differences and limits | [version-comparison.md](./version-comparison.md) |
| Upgrade 1st gen Node.js functions to 2nd gen | Imports, triggers, config, runtime options, traffic migration | [2nd-gen-upgrade.md](./2nd-gen-upgrade.md) |
| Cloud Run functions and Firebase | Relation to Cloud Run functions | [functions-and-firebase.md](./functions-and-firebase.md) |
| Call functions from your app | onCall, httpsCallable, errors, streaming, App Check | [callable.md](./callable.md) |
| Invoke Genkit flows | onCallGenkit, streaming flows as callable functions, API key secrets, App Check | [oncallgenkit.md](./oncallgenkit.md) |
| Protocol specification for https.onCall | HTTP protocol of callable functions | [callable-reference.md](./callable-reference.md) |
| Enqueue functions with Cloud Tasks | onTaskDispatched, Cloud Tasks queues, IAM | [task-functions.md](./task-functions.md) |
| Schedule functions | onSchedule, cron and App Engine syntax, Cloud Scheduler jobs, retry options | [schedule-functions.md](./schedule-functions.md) |
| Sync, async, and promises | Promises and function termination | [terminate-functions.md](./terminate-functions.md) |
| Tips and tricks | Idempotency, cold starts, onInit, global scope, lazy loading, deployment timeouts | [tips.md](./tips.md) |
| Retry asynchronous functions | retry option, idempotency, end conditions | [retries.md](./retries.md) |
| Auth blocking triggers | beforeUserCreated, beforeUserSignedIn | [auth-blocking-events.md](./auth-blocking-events.md) |
| Firebase Authentication triggers | onUserCreated, onUserDeleted, tenant filtering, AuthEvent (Preview) | [auth-events.md](./auth-events.md) |
| Cloud Firestore triggers | onDocumentCreated / Updated / Deleted / Written | [firestore-events.md](./firestore-events.md) |
| Realtime Database triggers | onValueWritten / Created / Updated / Deleted | [database-events.md](./database-events.md) |
| Cloud Storage triggers | onObjectFinalized, thumbnails | [gcp-storage-events.md](./gcp-storage-events.md) |
| Pub/Sub triggers | onMessagePublished, payloads and attributes | [pubsub-events.md](./pubsub-events.md) |
| SQL Connect triggers | SQL Connect onMutationExecuted | [data-connect-events.md](./data-connect-events.md) |
| Firebase Alerts triggers | Crashlytics, Performance Monitoring, App Distribution alerts | [alert-events.md](./alert-events.md) |
| Create and handle custom event triggers | Eventarc channels, onCustomEventPublished | [custom-events.md](./custom-events.md) |
| Firebase Test Lab triggers | onTestMatrixCompleted | [test-lab-events.md](./test-lab-events.md) |
| Remote Config triggers | onConfigUpdated, comparing Remote Config template versions | [rc-events.md](./rc-events.md) |
| Manage functions | Deploy, delete, Node.js version, instances, memory, concurrency | [manage-functions.md](./manage-functions.md) |
| Cloud Functions locations | Supported regions, pricing tiers, region option, client region, Firestore and Storage mapping | [locations.md](./locations.md) |
| Organize multiple functions | Codebases, multiple files, function groups | [organize-functions.md](./organize-functions.md) |
| Handling dependencies | npm dependencies, local modules, private registries | [handle-dependencies.md](./handle-dependencies.md) |
| Configure your environment | params, .env, secrets, functions.config migration | [config-env.md](./config-env.md) |
| Run functions locally | Emulator Suite for functions | [local-emulator.md](./local-emulator.md) |
| Test functions interactively | firebase functions:shell, test data per trigger type, admin credentials | [local-shell.md](./local-shell.md) |
| Unit testing of Cloud Functions | firebase-functions-test with Jest | [unit-testing.md](./unit-testing.md) |
| Write and view logs | logger SDK, severity, firebase functions:log | [writing-and-viewing-logs.md](./writing-and-viewing-logs.md) |
| Cloud Functions audit logs | cloudfunctions.googleapis.com methods, permissions, log types, Logs Explorer filters | [cloud-audit-logs.md](./cloud-audit-logs.md) |
| Report errors | Error Reporting | [reporting-errors.md](./reporting-errors.md) |
| Quotas and limits | Resource, time, rate, and networking limits | [quotas.md](./quotas.md) |
| Optimize networking | Persistent HTTP connections, reusing Google API clients, outbound limits, load testing | [networking.md](./networking.md) |
| FAQ and troubleshooting | Node.js runtime upgrade, pricing questions | [faq-and-troubleshooting.md](./faq-and-troubleshooting.md) |
