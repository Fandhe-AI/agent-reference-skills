# Changelog

Biome's Version History. Maintained in the `biomejs/biome` repository, with a dedicated page published for each version (e.g. `/internals/changelog/version/2-6-10/`).

## Format

Each version entry has the following structure.

- **Version heading** (e.g. `2.6.10 Latest`) — links to the detail page
- **Change category**: Patch Changes / Minor Changes
- Each item lists the PR number, commit hash, contributor GitHub handle, and a description of the change
- May include before/after code examples showing behavior changes, links to related issues/PRs, and cross-references to rule documentation

Entries can be searched and filtered by version range (v1.x / v2.x / next).

## Notes

- Latest patch release: `@biomejs/biome` 2.6.10 (npm publish date 2026-12-03). npm publish dates: 2.6.0 and 2.6.1 on 2026-10-21 (09:51 and 10:28 UTC), 2.6.2 on 2026-10-21 (11:08 UTC), 2.6.3 on 2026-10-24, 2.6.4 on 2026-10-28, 2.6.5 on 2026-11-04, 2.6.6 on 2026-11-06, 2.6.7 on 2026-11-11, 2.6.8 on 2026-11-15, 2.6.9 on 2026-11-24
- The tag-pinned CHANGELOG (`@biomejs/biome@2.6.10`) has no 2.6.0 / 2.6.1 sections and no dated entries. Its first 2.6 section is `## 2.6.2`, whose Minor Changes list holds the 2.6 feature set below (so the 2.6.0 minor highlights are not separately recorded; the main points are not attributed to 2.6.0 versus 2.6.1 here). Sections 2.6.3 to 2.6.10 list Patch Changes only
- 2.6 minor highlights from the `## 2.6.2` section (PR numbers are from the CHANGELOG): YAML formatting for `.yaml` / `.yml` ([#11451](https://github.com/biomejs/biome/pull/11451)); Markdown linting and formatting, CommonMark-compatible parser ([#11394](https://github.com/biomejs/biome/pull/11394)); SCSS format / lint support and `.module.scss` as CSS Modules ([#12132](https://github.com/biomejs/biome/pull/12132)); `.htm` recognized as HTML ([#11126](https://github.com/biomejs/biome/pull/11126)); packages can distribute named Grit rules, presets, and configurations through a manifest file with `plugins` and `configs` ([#11408](https://github.com/biomejs/biome/pull/11408), see `guides/publish-packages.md`); the `resolutionKind` option for object-syntax plugin entries ([#10711](https://github.com/biomejs/biome/pull/10711)); configurations can recursively extend up to ten levels ([#11432](https://github.com/biomejs/biome/pull/11432)); `biome init --git` and automatic Git VCS integration of `biome init` inside a Git repository ([#11479](https://github.com/biomejs/biome/pull/11479), [#11477](https://github.com/biomejs/biome/pull/11477)); `biome migrate stylelint` ([#11742](https://github.com/biomejs/biome/pull/11742)); `biome inspect config` / `inspect plugins` / `inspect file` ([#11432](https://github.com/biomejs/biome/pull/11432), [#11634](https://github.com/biomejs/biome/pull/11634), [#11709](https://github.com/biomejs/biome/pull/11709)); `--profile-type-inference` for `lint` / `check` ([#11244](https://github.com/biomejs/biome/pull/11244)); promotion of 59 nursery rules to stable groups ([#12108](https://github.com/biomejs/biome/pull/12108)); Android (Termux) support in the npm distribution ([#11133](https://github.com/biomejs/biome/pull/11133)); the `tailwind` domain now auto-enables for `tailwindcss` v4 or later ([#12291](https://github.com/biomejs/biome/pull/12291)); removal of the internal `javascript.parser.gritMetavariables` option, now an unknown-key configuration error ([#12424](https://github.com/biomejs/biome/pull/12424)). The `## 2.6.7` section removes the JS plugin `semantic()` query (use `ast()` with `{ semantic: true }`, [#13066](https://github.com/biomejs/biome/pull/13066)) and adds `grit()` queries to JS plugins ([#12952](https://github.com/biomejs/biome/pull/12952))
- 2.5-era snapshot (previous latest minor, 2.5.0): the `concise` reporter, `--watch` for `check` / `lint` / `format`, `biome upgrade`, linter / assist `preset`, promotion of 73 nursery rules to stable groups, SVG support, and the `delimiterSpacing` formatter option. The latest 2.5 patch was 2.5.15 (GitHub release dated 30 Sep 2026)
- Source (tag-pinned; claims checked against the CHANGELOG body, fetched 2026-12-10): https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.10/packages/%40biomejs/biome/CHANGELOG.md
- The separate Changelog v1 page (`/internals/changelog_v1`) covers v1.x and is not transcribed here
- Since the latest changes are updated continuously, this page does not transcribe individual version contents. Refer directly to the official Version History page or GitHub releases for current information
- Source: https://biomejs.dev/internals/changelog/ (website commit 7e55b3de, 2.6.10, fetched 2026-12-10)

## Related

- [Philosophy](./philosophy.md)
- [Architecture](./architecture.md)
