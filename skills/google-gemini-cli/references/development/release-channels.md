---
source: https://geminicli.com/docs/releases
---

# Release channels and cadence

Gemini CLI publishes `nightly`, `preview` and `stable` (`latest`) npm channels, promoted weekly, in `dev` and `prod` environments.

## Signature / Usage

```bash
npm install -g @google/gemini-cli@preview
```

```bash
npm install -g @google/gemini-cli@latest
```

```bash
npm install -g @google/gemini-cli@nightly
```

## Options / Props

Package scopes:

| Package | `prod` (Wombat Dressing Room) | `dev` (GitHub Private NPM Repo) |
| --- | --- | --- |
| CLI | @google/gemini-cli | @google-gemini/gemini-cli |
| Core | @google/gemini-cli-core | @google-gemini/gemini-cli-core |
| A2A Server | @google/gemini-cli-a2a-server | @google-gemini/gemini-cli-a2a-server |

## Notes

- Corrected from the official docs: the source table reads `@google-gemini/gemini-cli-core A2A Server` in the `dev` column of the Core row, where `A2A Server` is the label of the next row.
- Coordinate with the Release Manager, who is responsible for coordinating patches and releases, before performing any release actions.
- `dev` pushes to a private GitHub-hosted NPM repository with names beginning `@google-gemini/**`; `prod` pushes to the public global NPM registry via Wombat Dressing Room (Google's system for managing NPM packages in the `@google/**` namespace).
- Versioning follows semver as closely as possible. Weekly releases are minor increments; bug or hotfixes go out as patch versions on the most recent release.
- Each Tuesday ~20:00 UTC new Stable and Preview releases are cut. Flow: code is committed to main and pushed each night to nightly; after no more than 1 week on main it is promoted to `preview`; after 1 week the most recent `preview` is promoted to `stable`; patch fixes are produced against both `preview` and `stable` as needed.
- Preview releases are not fully vetted and may contain regressions. Nightly releases are published each day at UTC 00:00 from the main branch and should be assumed to have pending validations and issues.
- Weekly promotion: each Tuesday the on-call engineer triggers the "Promote Release" workflow, which (1) promotes preview to stable (the new `latest` on npm), (2) promotes nightly to preview, (3) automatically creates and merges a PR bumping the version in `main` for the next nightly.
- Source of truth for versioning is the NPM registry: the workflow reads `dist-tags` (`latest`, `preview`, `nightly`), verifies that a git tag and a GitHub release exist for each version, fails immediately on a discrepancy, and only then calculates the next semantic version.
- Source: https://geminicli.com/docs/releases (v0.72.1, retrieved 2026-12-07)

## Related

- [Release patching and manual releases](./release-patching.md)
- [Release process internals](./release-process-internals.md)
- [Release confidence](./release-confidence.md)
- [Package overview](./npm-packages.md)
