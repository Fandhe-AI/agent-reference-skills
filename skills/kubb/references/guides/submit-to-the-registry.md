# Submit to the registry

## Signature / Usage

Open a [submission issue](https://github.com/kubb-labs/registry/issues/new?template=submit-extension.yml) and enter one of these in **Source**:

| You have                                      | Enter                                                              |
| --------------------------------------------- | ------------------------------------------------------------------ |
| An npm package, pinning `latest` or a version | `kubb-plugin-example`, `kubb-plugin-example@1.0.0`, or its npm URL |
| An npm package's folder in a GitHub monorepo  | `https://github.com/acme/kubb-plugins/tree/main/packages/example`  |
| A GitHub release                              | `https://github.com/acme/kubb-plugin-example/tree/v1.0.0`          |

In **Categories**, tick each that fits. The first is the main one.

Within minutes, a workflow opens a review pull request and links it on your issue. If it reports a problem, fix it and edit the issue. Your id is `<owner>/<slug>`.

Checks [validate the record and the docs](../kit/manifest.md#manifest-validation) and load your extension with install scripts off, then a maintainer reviews it against [`REVIEW.md`](https://github.com/kubb-labs/registry/blob/main/REVIEW.md). For changes, publish a fixed version and reply in the pull request, since editing the issue no longer resubmits. Within minutes of the merge, users run `kubb add acme/kubb-plugin-example`.

Snippet taken from https://kubb.dev/docs/5.x/how-to/publish-a-plugin#add-the-manifest:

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

## Notes

- The 5.x docs have no standalone page. This page is the "Submit to the registry" section of [publish-a-plugin.md](./publish-a-plugin.md).
- Migration (5.20 → 5.40): in 5.40 a `preinstall` / `install` / `postinstall` script is allowed when the overview explains it; for a GitHub release the forbidden scripts are `preinstall`, `install`, `postinstall`, `prepare`, `prepack`, `prepublish`, `publish`, `build`, plus `workspaces`; the tag may be written with or without a leading `v`. The 5.40 `package.json` example also has `exports` entries for `kubb-extension.json` and `package.json`.
- Source: https://kubb.dev/docs/5.x/how-to/publish-a-plugin#submit-to-the-registry (`docs/5.x/how-to/publish-a-plugin.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [publish-a-plugin.md](./publish-a-plugin.md)
