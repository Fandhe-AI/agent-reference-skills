# Upgrade Biome

Source: https://biomejs.dev/installation/upgrade-biome

This page explains how to upgrade Biome in your project, lists the upgrade guides for each major version, and describes what each kind of release can change. For every change in each release, see `internals/changelog.md`; for the release types and why to pin the version, see `internals/versioning.md`.

## Signature / Usage

### Upgrade via CLI

1. Install the latest version of Biome with the same method you used to install it (`biome upgrade` for the standalone binary):

```bash
npm i -D -E @biomejs/biome@latest
pnpm add -D -E @biomejs/biome@latest
yarn add -D -E @biomejs/biome@latest
bun add -D -E @biomejs/biome@latest
deno add -D npm:@biomejs/biome@latest
biome upgrade
```

2. Run the `migrate` command to update the configuration:

```bash
npx @biomejs/biome migrate --write
```

3. Check the output of the command. The `migrate` command updates your configuration to *mitigate* possible breaking changes, but in some cases you need to perform some manual steps. If so, the command points them out to you.

### Automate upgrades

If you use Renovate to update your dependencies, it can also keep the `$schema` version in your Biome configuration files up to date. Add the `customManagers:biomeVersions` preset to the `extends` list of your Renovate configuration:

```json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "extends": ["customManagers:biomeVersions"]
}
```

### Upgrade guides

Each major version comes with an upgrade guide that explains its breaking changes and how to update your project: `upgrade-to-biome-v2.md` (currently v2 only).

## Notes

- When you run `biome upgrade`, Biome detects whether it was installed through Homebrew or as a plain binary and upgrades accordingly. If the detection is wrong, set the `BIOME_DISTRIBUTION` environment variable (`npm` / `homebrew` / `standalone`; see `reference/environment-variables.md`). If you installed Biome through Winget or pacman, update it with that tool instead.
- Biome follows semantic versioning. Even patch releases can change formatting or linting results, so save the exact version in `package.json` (no range operator). The patch / minor / major classification is in `internals/versioning.md`.
- The former official page `/internals/versioning` was merged into `/installation/upgrade-biome#versioning`, and `/recipes/renovate` into "Automate upgrades" on the same page (`recipes/renovate.md` keeps its old name). The "Upgrade Biome" section of `/guides/manual-installation` also moved to this page.
- Source: https://biomejs.dev/installation/upgrade-biome/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)

## Related

- [Manual Installation](./manual-installation.md)
- [Upgrade to Biome v2](./upgrade-to-biome-v2.md)
- [Versioning](../internals/versioning.md)
- [Renovate](../recipes/renovate.md)
