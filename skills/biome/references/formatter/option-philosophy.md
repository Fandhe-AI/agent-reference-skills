# オプション哲学

Source: https://biomejs.dev/guides/formatter/#why-biome-has-few-options

## 原則

Biome はオピニオン型フォーマッター。コードのフォーマット方法は1つだけが正しいと考える。スタイル論争を消滅させ、コードレビューを簡潔にする。

## Why there are few options

Biome is an opinionated formatter. Instead of making the team agree on many style settings, it makes the decisions for you, so code review can focus on how the code behaves rather than how it looks. This follows the same policy as Prettier's option philosophy.

- The option set is considered stable, and requests for new options are not expected to be accepted
- `bracketSameLine`, `arrowParentheses` and similar exist only to ease migration by matching Prettier, and are treated as legacy features. They are not used to justify additional options
- The style itself may improve over time, but changes apply to everyone and do not become new options

## Notes

- In 2.6 the official page `/formatter/option-philosophy` was merged into `/guides/formatter#why-biome-has-few-options`. The history on the old page ("initially limited to the three most contentious options (indent style, indent width, semicolons), then all options were implemented to support the Prettier challenge") is not on the 2.6 official page
- Source: https://biomejs.dev/guides/formatter/#why-biome-has-few-options (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
