# Prettier との違い

Source: https://biomejs.dev/introduction/comparison-with-other-tools/#formatting-differences

Intentional differences between Biome and Prettier (merged into `/introduction/comparison-with-other-tools#formatting-differences` on the 2.6 official site).

## 1. オブジェクトプロパティのクォート削除

Biome は ES2015 以降の全有効識別子のクォートを削除。Prettier は ES5 識別子のみ。
例: Unicode 識別子 `"𐊧"` — Biome は削除、Prettier は保持。

## 2. 計算キーの代入における括弧

Prettier はオブジェクトプロパティの計算キーで `[(x = 0)]` と括弧追加するが、クラスプロパティでは追加しない矛盾がある。Biome は両方で括弧を省略し一貫性を保つ。

## 3. アロー関数の型パラメータの末尾カンマ

`<T = unknown>() => {}` — Prettier は `<T = unknown,>` と末尾カンマ追加。Biome は追加しない。JSX 区別が不要な場合は不要という元の意図を尊重。

## 4. Non-null アサーション付きオプショナルチェーン

In TypeScript, `(a?.b)!` / `(a?.b!)` / `a?.b!` all mean the same thing. Prettier keeps the parentheses and moves the `!` outside them. Biome removes the parentheses and writes all three the same way.

```ts
(a?.b)! // Prettier
a?.b! // Biome
```

## 5. 無効な構文の扱い

Prettier は Babel ベースのパースが緩く、複数の構文エラーを見過ごして整形する。Biome のパーサーは意図的に厳格で、次を構文エラーとして検出する:
- 関数の重複修飾子 / プロパティ修飾子の不正な順序
- 本体を持つ関数宣言（`declare function foo() {}`）
- 非 abstract クラスの abstract プロパティ
- オプショナルチェーンへの代入
- interface の型パラメータへの `const` 修飾子
- トップレベル return

Biome ではパースエラーが「Bogus」ノードになり、フォーマットせず逐語的に出力する（整形で意味が変わるのを避けるため）。クラスプロパティでは、Prettier は修飾子を boolean で保持するため各種 1 つしか残らないが、Biome は修飾子のリストを保持するため重複が残る。

### クラスプロパティの重複修飾子

```ts
class Foo {
  private public a  = 1;   // Prettier: private a = 1;  Biome: そのまま出力
}
declare function foo ( ) {  }   // Prettier: declare function foo() {};
class Read {
  readonly readonly   x: number;   // Prettier は 1 つに整形
}
```

### オプショナルチェーンへの代入
`(a?.b) = c` のような代入を Prettier は整形し、Biome は Bogus として逐語出力。

### interface の型パラメータへの不正な修飾子
interface の型パラメータへの不正な `const` 修飾子を Prettier は整形し、Biome は構文エラー。

### トップレベル return
トップレベルの `return` を Prettier は整形し、Biome は構文エラー。

## Notes

- The old page's "6. Inconsistencies between TypeScript/Babel parsers" (Prettier's output differs depending on the parser chosen) is absent from the 2.6 official page. The official syntax-error examples are the duplicate modifier `private public a = 1` (Prettier formats it to `private a = 1`) and assignment to an optional chain `(a?.b) = c` (Biome outputs it verbatim)
- For code containing syntax errors, the official page explains that Biome leaves it as is, while Prettier formats it as valid code and may silently drop parts. Once the errors are fixed, it is formatted as usual
- Source: https://biomejs.dev/introduction/comparison-with-other-tools/#formatting-differences (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
