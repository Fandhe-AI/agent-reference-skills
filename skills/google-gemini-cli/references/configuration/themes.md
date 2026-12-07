---
source: https://geminicli.com/docs/cli/themes
---

# Themes

Gemini CLI supports pre-defined themes to customize its color scheme and appearance. Change the theme with the `/theme` command or the `"theme":` configuration setting.

## Signature / Usage

```text
/theme
```

1. Enter `/theme` into Gemini CLI.
2. A dialog or selection prompt appears, listing the available themes.
3. Using the arrow keys, select a theme. Some interfaces might offer a live preview or highlight as you select.
4. Confirm your selection to apply the theme.

## Options / Props

| Type | Themes |
| --- | --- |
| Dark themes | `ANSI`, `Atom One`, `Ayu`, `Default`, `Dracula`, `GitHub`, `Holiday`, `Shades Of Purple`, `Solarized Dark`, `Tokyo Night` |
| Light themes | `ANSI Light`, `Ayu Light`, `Default Light`, `GitHub Light`, `Google Code`, `Solarized Light`, `Xcode` |

## Notes

- If a theme is defined in your `settings.json` file (either by name or by a file path), you must remove the `"theme"` setting from the file before you can change the theme using the `/theme` command.
- Selected themes are saved in Gemini CLI's configuration so your preference is remembered across sessions.
- Extensions can also provide custom themes. Once an extension is installed and enabled, its themes are added to the `/theme` selection list, shown with the extension name in parentheses, for example: `shades-of-green (green-extension)`.
- The official page also shows a screenshot of each theme; images are not reproduced here.
- Custom themes are described in [Custom color themes](./custom-themes.md).
- Source: https://geminicli.com/docs/cli/themes (v0.72.1)

## Related

- [Custom color themes](./custom-themes.md)
- [Settings reference tables](./settings-reference.md)
