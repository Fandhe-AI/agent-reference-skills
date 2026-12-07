---
source: https://geminicli.com/docs/releases
---

# Release validation, dry runs and release internals

Smoke-testing a published release, dry-running the publish pipeline, how npm and GitHub release artifacts are built, and failure notifications.

## Signature / Usage

Release validation:

```text
npx -y @google/gemini-cli@latest --version
```

```text
npx -y @google/gemini-cli@<release tag> --version
```

Destructive local reinstall:

```text
npm uninstall @google/gemini-cli && npm uninstall -g @google/gemini-cli && npm cache clean --force &&  npm install @google/gemini-cli@<version>
```

Dry run of the publishing process:

```bash
npm_package_version=9.9.9 SANDBOX_IMAGE_REGISTRY="registry" SANDBOX_IMAGE_NAME="thename" npm run publish:npm --dry-run
```

## Notes

- Validation: `npx -y @google/gemini-cli@latest --version` validates the push worked if you were not doing an rc or dev tag; the `<release tag>` form validates the tag. The uninstall/reinstall command is destructive locally. Smoke testing a few llm commands and tools is recommended.
- Dry run via UI: Actions tab, `release-manual.yml`, **Run workflow**, leave `dry_run` checked (`true`). The `npm publish` and `gh release create` steps are skipped.
- The `npm run publish:npm --dry-run` command builds all packages, runs prepublish scripts, creates the tarballs that would be published, and prints a summary. Tarballs are created in the root of each package directory (for example `packages/cli/google-gemini-cli-0.1.6.tgz`).
- Release deep dive, two artifact types. Stage 1: sanity checks and versioning (`npm run preflight`; version updated in the root `package.json` and `packages/cli/package.json`). Stage 2: TypeScript in `packages/core/src` and `packages/cli/src` compiled to `dist/` (core first). Stage 3: `npm publish` of `@google/gemini-cli-core` and `@google/gemini-cli` as standard, un-bundled Node.js packages. Stage 4 (after publish): `esbuild` bundles core, cli and third-party dependencies into a single `gemini.js` (the `node-pty` library is excluded because it contains native binaries); the `bundle` directory holds `gemini.js`, `README.md`, `LICENSE` and the sandbox profiles `packages/cli/src/utils/*.sb`; these are attached to a GitHub Release, which enables `npx https://github.com/google-gemini/gemini-cli`.
- Summary of artifacts: NPM publishes standard un-bundled packages (primary artifact is `packages/cli/dist`, depending on `@google/gemini-cli-core`); the GitHub release publishes one bundled `gemini.js`.
- Source inconsistency: this page (https://geminicli.com/docs/releases) says npm publishes "standard, un-bundled Node.js packages" and that "The code in these packages is not bundled into a single file", while the package overview (https://geminicli.com/docs/npm) says `@google/gemini-cli` "is bundled into a single executable file" that includes `@google/gemini-cli-core`. Both statements are kept as written.
- Failing release workflows create an issue labeled `release-failure`; a notification is posted to the maintainer chat channel. Notifications use GitHub for Google Chat and are modified with `/github-settings`. The source warns that its workaround for labels missing from the first 30 (editing the `data-option-value` attribute of a label `<li>` in browser developer tools) is fragile and likely to break with UI updates.
- Source: https://geminicli.com/docs/releases (v0.72.1, retrieved 2026-12-07)

## Related

- [Release channels and cadence](./release-channels.md)
- [Release patching and manual releases](./release-patching.md)
- [Package overview](./npm-packages.md)
