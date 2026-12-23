---
source: https://firebase.google.com/docs/app-hosting/monorepos
---

# Use monorepos

App Hosting deploys Turborepo and Nx apps.

## Signature / Usage

In the console or CLI flow, set the **Root directory** to the app inside the monorepo, for example `apps/target-app` (which holds `package.json` for Turborepo or `project.json` for Nx, next to `nx.json` or `turbo.json` at the repository root).

Adapted (not in the official docs): the placeholder is quoted so that the shell does not treat `[...]` as a glob, and the prompt output is removed.
```bash
firebase apphosting:backends:create --project "[project-name]"
```

At the prompt "Specify your app's root directory relative to your repository", enter the path, such as `apps/target-app`.

## Notes

- Nx without a root directory fails with a message that no project to target was found. Turborepo also needs a target app directory, because it has no default project.
- Nx with Angular must use the [Angular application builder](https://angular.dev/tools/cli/build-system-migration), specified in `project.json`.
- Adapted: the `[project-name]` placeholder is quoted, because zsh and bash treat unquoted `[...]` as a glob pattern; the prompt output of the official sample is described in the text instead.
- Source: https://firebase.google.com/docs/app-hosting/monorepos (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Frameworks and tooling](./frameworks-tooling.md)
- [Get started with App Hosting](./get-started.md)
