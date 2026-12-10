# Versioning

Source: https://biomejs.dev/internals/versioning/

How Biome is versioned. Biome follows semantic versioning, with its own guide for what counts as a patch, minor, or major change in a toolchain.

## Signature / Usage

Pin the exact version in `package.json` instead of using range operators:

```json
{
  "devDependencies": {
    "@biomejs/biome": "2.6.10"
  }
}
```

## Semantic Versioning

Because Biome is a toolchain, it is not always clear whether a change is major, minor, or patch. The Biome team classifies changes as follows. Even patch releases can change your formatting or linting results.

### Patch Release

Patch releases fix bugs and make internal improvements. They increase the last number of the version, for example from `2.6.7` to `2.6.8`. You do not need to change your configuration, but your formatting or linting results can still change slightly.

- Fixing false positives in lint rules, and incorrect code suggestions.
- Fixing formatting that produces invalid code or changes how the program behaves.
- Making internal changes, such as refactors and performance improvements.

### Minor Release

Minor releases add new features. They increase the middle number of the version, for example from `2.5.3` to `2.6.0`. A minor release can report new lint errors, for example when it adds a recommended rule.

- Adding new rules, or promoting rules from the *nursery* group to a stable group.
- Supporting new language features.
- Adding configuration options that do not change your results by default.

### Major Release

Major releases include breaking changes that can require updates to your configuration. They increase the first number of the version, for example from `1.9.4` to `2.0.0`. Each major release comes with an upgrade guide (`guides/upgrade-biome.md`).

- Changing configuration options or their default values in a way that changes your results.
- Changing Biome's public API.

### Why pinning the version is important

Fixes to lint rules and formatting layouts can make your scripts fail, and even patch releases can produce slightly different formatting or linting results. Save the *exact* version of Biome in your `package.json` instead of using a range operator, so that every team member and your CI environments use the same version, and your scripts do not fail unexpectedly.

## Notes

- Fixes to lint rules, formatting layouts, etc. might prevent your scripts from passing; saving the exact version is highly recommended
- Pinning ensures every team member and CI environment use the same Biome version. Even patch releases can result in slightly different formatting or linting results
- The `2.6.10` in the snippet is the version this skill targets; use the version you actually adopt
- With the 2.6 site reorganization, `/internals/versioning` was merged into `/installation/upgrade-biome#versioning` and its text was greatly simplified. Details of the old page (removing or deprecating rules is a minor change; improved documentation and diagnostic wording are patch changes) and the VS Code extension version-parity rule (even = stable, odd = preview) are not in the 2.6.10 official docs; whether the VS Code parity rule still applies is unconfirmed.
- Source: https://biomejs.dev/installation/upgrade-biome/#versioning (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)

## Related

- [Changelog](./changelog.md)
- [Philosophy](./philosophy.md)
