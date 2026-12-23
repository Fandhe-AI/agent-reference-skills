---
source: https://firebase.google.com/docs/app-hosting/frameworks-tooling
---

# Frameworks and tooling

Framework adapters read your source and framework config, run the build (`npm run build`: `next build` or `ng build`), and produce an output bundle for App Hosting.

## Signature / Usage

To replace the inferred build and run commands, set `scripts` in `apphosting.yaml` ([details](./configure.md)):

Snippet taken from https://firebase.google.com/docs/app-hosting/configure
Adapted (not in the official docs): `--no-lint` is removed from `buildCommand`, because Next.js 16 exits with an error on it.
```yaml
scripts:
  buildCommand: next build
  runCommand: node dist/index.js
```

Preconfigured build and deploy support (framework detected from `package-lock.json` or another lock file) exists for Next.js and Angular. Other frameworks are community-supported if they match the [output bundle specification](https://github.com/firebase/apphosting-adapters#app-hosting-output-bundle) (for example, Nuxt through the [Nitro adapter](https://nitro.build/deploy/providers/firebase)). Express apps with `start` and `build` scripts generally work, without a guarantee.

Runtime requirements: Next.js 13.5.x and higher, Angular 18.2.x and higher, Node.js 22 and higher.

## Options / Props

| Framework | Version | Status | Deprecation |
| --- | --- | --- | --- |
| Next.js | 13.5.x | lts | 2026-10-9 |
| Next.js | 14.2.x | lts | 2026-10-9 |
| Next.js | 15.0.x | lts | 2027-10-9 |
| Next.js | 15.1.x | lts | 2027-10-9 |
| Next.js | 15.2.x | active | not before 2026-10-9 |
| Angular | 18.2.x | lts | 2026-10-9 |
| Angular | 19.0.x | lts | 2027-10-9 |
| Angular | 19.1.x | lts | 2027-10-9 |
| Angular | 19.2.x | active | - |
| Nx | 20.8.x | lts | not before 2027-10-9 |

## Notes

- The tables are as published. At retrieval (2026-12-23) the 2026-10-9 dates for Next.js 13.5.x, 14.2.x, and Angular 18.2.x have passed although they are still listed as `lts`, and the Angular table ends at 19.2 while the [troubleshooting page](./troubleshooting.md) mentions v22.
- Versions newer than the current `active` one are treated as preview. LTS covers the latest minor of a major release for one year, if you keep patch releases current.
- A Node.js app without a lock file fails to build; create one with `npm install`.
- **ABIU** (Automatic Base Image Updates) applies security patches to the runtime without a new rollout. It is on by default for new backends and needs a versioned runtime (`nodejs22`, `nodejs24`; even versions only) that is compatible with `engines` in `package.json`, otherwise the build fails. Choosing "Not Specified" disables it. Change it in the backend's **Settings** tab.
- Deprecated runtimes keep working with a warning. Decommissioned runtimes cannot be used for new builds, and existing deployments may stop working ([Cloud Run runtime support](https://cloud.google.com/run/docs/runtime-support)).
- **npm** is the default and prunes non-production dependencies after the build (`engines.npm`). **Yarn** is used when `yarn.lock` exists (`engines.yarn` or `packageManager`; PnP supported). **pnpm** is used when `pnpm-lock.yaml` exists (`engines.pnpm` or `packageManager`). Other package managers are not supported.
- Adapted: the official `scripts` example runs `next build --no-lint`. Next.js 16 removed the option and `next build` exits with an error when it is passed ([upgrade guide](https://nextjs.org/docs/app/guides/upgrading/version-16), checked against the `next` 16.5.3 CLI), so the example omits it. On Next.js 15 and earlier, add `--no-lint` to skip linting during the build.
- Source: https://firebase.google.com/docs/app-hosting/frameworks-tooling (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure a backend](./configure.md)
- [Use monorepos](./monorepos.md)
- [Integrate Firebase SDKs](./firebase-sdks.md)
