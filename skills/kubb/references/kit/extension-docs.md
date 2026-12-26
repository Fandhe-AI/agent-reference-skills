# Kit: Extension docs

## Signature / Usage

An extension's `docs/` folder, next to the [extension manifest](./manifest.md), becomes its pages on kubb.dev. The registry reads it from the pinned version's npm tarball or GitHub release, so list `docs` in `package.json` `files`.

Snippet taken from https://kubb.dev/docs/5.x/how-to/publish-a-plugin#write-the-docs:

```tree
docs/
├── overview.md      required
├── options.md       optional, option reference
└── guides/<id>.md   optional, one per task
```

### Files

| File                  | Page under `/extensions/<owner>/<slug>` | Required |
| --------------------- | --------------------------------------- | -------- |
| `docs/overview.md`    | `/`                                     | Yes      |
| `docs/options.md`     | `/options`                              | No       |
| `docs/guides/<id>.md` | `/guides/<id>`                          | No       |

Other files are ignored, and a file over 256 KiB is skipped and reported.

### Title and description

Start each file with a `#` title line, no frontmatter, then the description paragraph. Guides show it on their card, in the filter, and as meta description, while the overview uses the manifest's `description`. Any other block first (heading, list, table, quote, fence, component, rule, or `<` line) leaves none.

### Guides

| Rule      | Detail                                                 |
| --------- | ------------------------------------------------------ |
| File name | Kebab case, such as `base-url.md`. The id drops `.md`. |
| Order     | By file name.                                          |
| Limit     | 50 per version. Validation reports the rest.           |
| Listing   | Needs a title, description, and kebab-case id.         |

### Markdown

Use absolute `https://` link and image URLs. A fence can carry a title, such as ` ```ts [kubb.config.ts] `. A ` ```tree ` fence renders a file structure as a file tree. Validation reports what does not render.

| Renders                                                                                                     | Does not render                                                        |
| ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| The callouts `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, and `> [!CAUTION]`                  | Raw HTML outside code, except an autolink such as `<https://kubb.dev>` |
| `::code-group`, `::field-group` with `:::field`, `::steps`, `::code-collapse`, `::tabs` with `:::tabs-item` | `<!--@include-->` lines, twoslash code fences, and any other component |

### What the overview covers

Cover, in sentence case and plain language ([example](../guides/publish-a-plugin.md#write-the-docs)):

1. What the extension does, in one or two paragraphs.
2. How it works, if not obvious.
3. The setup it needs, such as other plugins.
4. Options worth explaining, and known limits.

Skip em dashes, badges, changelogs, license text, and marketing.

> [!IMPORTANT]
> Say so when the package runs an install script, uses the network, or touches files outside its output path.

> [!WARNING]
> Validation fails for an overview containing `kubb add`, `npm install`, `npm i`, `pnpm add`, or `yarn add` anywhere, code blocks included. The page already shows how to install.

## Notes

- Migration (5.20 → 5.40): the 5.40 page states that the first paragraph is the description only when nothing else precedes it: a heading, list, table, quote, code fence, component, horizontal rule, or a line that starts with `<` before that paragraph leaves the file without a description. The overview page uses the `description` from `kubb-extension.json` instead of its first paragraph; kubb.dev uses a guide's description as its meta description. The 5.40 callout list also includes `> [!CAUTION]`, and "not rendered" now reads raw HTML outside code, except an autolink such as `<https://kubb.dev>`. Validation fails for an overview that contains an install command anywhere, code blocks included. A version that ships more than 50 guides lists the first 50 by file name, and validation reports it.
- Source: https://kubb.dev/docs/5.x/reference/kit/extension-docs (`docs/5.x/reference/kit/extension-docs.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Manifest](./manifest.md)
- [Extensions](./extensions.md)
