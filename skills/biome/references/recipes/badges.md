# バッジ

Biome badges to add to README.md (the official page is named Social badges). Each badge links to the Biome site. The official page also lists image URL and HTML formats besides Markdown.

## フォーマッタバッジ

```text
https://img.shields.io/badge/Formatted_with-Biome-60a5fa?style=flat&logo=biome
```

```html
<a href="https://biomejs.dev"><img alt="Formatted with Biome" src="https://img.shields.io/badge/Formatted_with-Biome-60a5fa?style=flat&logo=biome"></a>
```

```markdown
[![Formatted with Biome](https://img.shields.io/badge/Formatted_with-Biome-60a5fa?style=flat&logo=biome)](https://biomejs.dev)
```

## リンターバッジ

```markdown
[![Linted with Biome](https://img.shields.io/badge/Linted_with-Biome-60a5fa?style=flat&logo=biome)](https://biomejs.dev)
```

## チェックバッジ

```markdown
[![Checked with Biome](https://img.shields.io/badge/Checked_with-Biome-60a5fa?style=flat&logo=biome)](https://biomejs.dev)
```

## Notes

- The Linter / Check badges use the same format; the URLs are `Linted_with-Biome` / `Checked_with-Biome`, and the HTML is `<a href="https://biomejs.dev"><img alt="Linted with Biome" src="..."></a>`
- Source: https://biomejs.dev/recipes/badges/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
