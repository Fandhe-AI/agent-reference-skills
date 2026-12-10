# オプション哲学

Source: https://biomejs.dev/guides/formatter/#why-biome-has-few-options

## 原則

Biome はオピニオン型フォーマッター。コードのフォーマット方法は1つだけが正しいと考える。スタイル論争を消滅させ、コードレビューを簡潔にする。

## オプションが少ない理由

Biome はオピニオン型フォーマッター。多数のスタイル設定をチームに合意させる代わりに判断を代行し、コードレビューを「見た目」でなく「コードの動作」に集中させる。Prettier の option philosophy と同じ方針。

- オプションセットは安定とみなし、新しいオプションの要望は受け付けない見込み
- `bracketSameLine` や `arrowParentheses` などは Prettier に合わせて移行しやすくするためだけに存在し、legacy 機能として扱う。追加オプションの正当化には使わない
- スタイル自体は時間とともに改善され得るが、変更は全員に適用され、新しいオプションにはならない

## Notes

- 2.6 で公式ページ `/formatter/option-philosophy` は `/guides/formatter#why-biome-has-few-options` に統合された。旧ページにあった「当初は最も議論の余地がある 3 つ（インデントスタイル・インデント幅・セミコロン）に限定し、Prettier チャレンジ対応で全オプションを実装した」という経緯は 2.6 の公式ページには無い
- Source: https://biomejs.dev/guides/formatter/#why-biome-has-few-options (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
