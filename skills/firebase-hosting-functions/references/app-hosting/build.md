---
source: https://firebase.google.com/docs/app-hosting/build
---

# The build process

App Hosting uses Cloud Build to turn source into a container for Cloud Run.

## Signature / Usage

A build is started by a push to the live branch or manually:

Snippet taken from https://firebase.google.com/docs/app-hosting/rollouts
```bash
firebase apphosting:rollouts:create BACKEND_ID
```

Build steps, as shown in Cloud Build:

1. `ubuntu`: initializes the workspace and file permissions.
2. `preparer`: reads, sanitizes, and writes environment variables, and dereferences and pins the secrets in `apphosting.yaml`.
3. `pre-buildpack`: translates the configuration into the format of the Cloud Native Buildpacks.
4. `build`: produces the container image and a `bundle.yaml` with the build configuration.
5. `publisher`: sends the image and metadata to the backend, which configures Cloud Run.

Buildpacks used: Runtime, Monorepo, Framework (installs the Angular or Next.js adapter), Package Manager (npm, yarn, or pnpm), and Output Bundle (defines the run command).

## Notes

- Successful builds and their Cloud Run revisions are kept for 14 days, and the 5 most recent successful builds and rollouts are kept regardless of age. A build in the active traffic split or in an in-progress rollout is not removed.
- Older builds become `EXPIRED`: they cannot be rolled back instantly. [Rebuild and roll back](./rollouts.md) instead.
- Source: the [buildpacks](https://github.com/GoogleCloudPlatform/buildpacks) and [framework adapters](https://github.com/firebase/apphosting-adapters) are open source.
- Source: https://firebase.google.com/docs/app-hosting/build (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage rollouts and releases](./rollouts.md)
- [Frameworks and tooling](./frameworks-tooling.md)
