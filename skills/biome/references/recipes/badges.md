# バッジ

README.md に追加する Biome バッジ（公式ページ名は Social badges）。各バッジは Biome のサイトにリンクする。Markdown のほかに画像 URL と HTML の書式も公式に載る。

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

- Linter / Check バッジも同じ形式で、URL は `Linted_with-Biome` / `Checked_with-Biome`、HTML は `<a href="https://biomejs.dev"><img alt="Linted with Biome" src="..."></a>`
- Source: https://biomejs.dev/recipes/badges/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
