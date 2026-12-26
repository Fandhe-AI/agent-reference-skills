# Publish a plugin

## Signature / Usage

A registry plugin installs with `kubb add` and shows on [kubb.dev/extensions](https://kubb.dev/extensions) and in Studio. Adapters and parsers follow the same steps. Start from a tested plugin, such as the one from [Create a plugin](./creating-plugins.md).

> [!TIP]
> A package already on npm needs the manifest and `docs/` in a new published version before you [submit it](#submit-to-the-registry).

### Build the package

Export the factory. A `.js` extension on relative imports lets the compiled ESM run in Node:

```typescript [src/index.ts]
export { pluginExample } from './plugin.js'
```

Add these `package.json` fields, with a package name you own, and a TypeScript build config:

```json [package.json]
{
  "name": "kubb-plugin-example",
  "version": "1.0.0",
  "type": "module",
  "files": ["dist", "kubb-extension.json", "docs"],
  "repository": { "type": "git", "url": "https://github.com/acme/kubb-plugin-example" },
  "scripts": {
    "build": "tsc -p tsconfig.json",
    "test": "vitest run src/plugin.test.ts",
    "prepack": "npm run build && npm test"
  },
  "exports": {
    ".": { "types": "./dist/index.d.ts", "import": "./dist/index.js" },
    "./kubb-extension.json": "./kubb-extension.json",
    "./package.json": "./package.json"
  },
  "peerDependencies": { "kubb": "^5.0.0" }
}
```

```json [tsconfig.json]
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "declaration": true,
    "skipLibCheck": true,
    "rootDir": "src",
    "outDir": "dist"
  },
  "include": ["src/index.ts", "src/plugin.ts"]
}
```

- `exports` lists `kubb-extension.json` and `package.json`, since an `exports` map hides every other path.
- `repository` points to a GitHub repository you own or one in your organization.
- `kubb` or `@kubb/core` is a peer dependency, not bundled.
- A `preinstall`, `install`, or `postinstall` script needs an explanation in the overview.

### Add the manifest

Create `kubb-extension.json` at the package root. It tells the registry, `kubb add`, and Studio which factory to call:

```json [kubb-extension.json]
{
  "$schema": "https://kubb.dev/schemas/kubb-extension.json",
  "kind": "plugin",
  "name": "plugin-example",
  "export": "pluginExample",
  "displayName": "Example",
  "description": "Writes a comment per operation.",
  "maintainers": [{ "name": "Acme", "github": "acme" }],
  "compatibility": { "kubb": ">=5.8.3", "node": ">=22" }
}
```

Set `name` to the plugin's `meta.name` and `export` to the exported factory. Give `meta.compatibility` the same ranges so Kubb checks them at runtime too, or [import them from the manifest](../kit/manifest.md#import-compatibility-into-meta) with a bundler. [Extension manifest](../kit/manifest.md) lists every field.

### Write the docs

Create `docs/` next to the manifest. kubb.dev renders it as the extension's page:

```tree
docs/
├── overview.md      required
├── options.md       optional, option reference
└── guides/<id>.md   optional, one per task
```

Start each file with a `#` title and a one-paragraph description:

```md [docs/overview.md]
# Example

Writes a comment per operation.

## Setup

Runs on its own and needs no other plugin.
```

Leave install commands out of the overview, since the page shows them and validation fails on them. [Extension docs](../kit/extension-docs.md) has the rules. Ship a license and a README with installation and a config example.

### Check the tarball

```shell [Terminal]
npm pack --dry-run
npm pack
```

`prepack` builds and tests first. The list should hold `dist/`, `kubb-extension.json`, `docs/`, and `package.json`, without fixtures, tests, or generated clients.

### Publish a version

Tab `npm`:

Bump the version, then publish:

```shell [Terminal]
npm login
npm publish --access public
```

Tab `GitHub release`:

`kubb add` installs `github:<owner>/<repo>#<commit>`, so nothing builds on the user's machine. Commit the manifest, docs, and `dist/`, then create a release from that commit, where:

- The package sits at the repository root, and a scoped name uses your GitHub owner, such as `@acme/`.
- `main`, `module`, and `exports` point to committed files, and `files` lists them and `kubb-extension.json`.
- `package.json` has no `workspaces` and no `preinstall`, `install`, `postinstall`, `prepare`, `prepack`, `prepublish`, `publish`, or `build` script. Rename `build` to, say, `compile`, and drop `prepack`.
- The tag equals the version, with or without a leading `v`.

### Submit to the registry

Open a [submission issue](https://github.com/kubb-labs/registry/issues/new?template=submit-extension.yml) and enter one of these in **Source**:

| You have                                      | Enter                                                              |
| --------------------------------------------- | ------------------------------------------------------------------ |
| An npm package, pinning `latest` or a version | `kubb-plugin-example`, `kubb-plugin-example@1.0.0`, or its npm URL |
| An npm package's folder in a GitHub monorepo  | `https://github.com/acme/kubb-plugins/tree/main/packages/example`  |
| A GitHub release                              | `https://github.com/acme/kubb-plugin-example/tree/v1.0.0`          |

In **Categories**, tick each that fits. The first is the main one.

Within minutes, a workflow opens a review pull request and links it on your issue. If it reports a problem, fix it and edit the issue. Your id is `<owner>/<slug>`.

Checks [validate the record and the docs](../kit/manifest.md#manifest-validation) and load your extension with install scripts off, then a maintainer reviews it against [`REVIEW.md`](https://github.com/kubb-labs/registry/blob/main/REVIEW.md). For changes, publish a fixed version and reply in the pull request, since editing the issue no longer resubmits. Within minutes of the merge, users run `kubb add acme/kubb-plugin-example`.

### Release a new version

`kubb add` keeps the pinned version until a Monday workflow moves the pin to the latest npm version or GitHub release, with the same review. After the merge, users get it with [`kubb update`](../commands/update.md).

## Notes

- Migration (5.20 → 5.40): the page now also covers submitting to the registry, the review, and weekly version bumps; the standalone `how-to/submit-to-the-registry` page no longer exists upstream (see [submit-to-the-registry.md](./submit-to-the-registry.md)). The official `package.json` example adds `repository`; the 5.40 page adds that `exports` should list `kubb-extension.json` and `package.json`, and a "Less common cases" section "Registry checks" (the registry reads `kubb-extension.json` and `docs/` from the npm tarball or GitHub release, plus `package.json` for a GitHub release).
- The former `reference/registry` page (record format and self-hosting a registry) was removed upstream (#4640); its URL redirects to the [extension list](https://kubb.dev/extensions), which does not carry that content. `KUBB_REGISTRY` is described in the [commands reference](https://kubb.dev/docs/5.x/reference/commands).
- Source: https://kubb.dev/docs/5.x/how-to/publish-a-plugin (`docs/5.x/how-to/publish-a-plugin.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [creating-plugins.md](./creating-plugins.md)
- [submit-to-the-registry.md](./submit-to-the-registry.md)
