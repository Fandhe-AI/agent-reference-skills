# Prettier との違い

Source: https://biomejs.dev/introduction/comparison-with-other-tools/#formatting-differences

Biome と Prettier の意図的な差異（2.6 の公式サイトでは `/introduction/comparison-with-other-tools#formatting-differences` に統合された）。

## 1. オブジェクトプロパティのクォート削除

Biome は ES2015 以降の全有効識別子のクォートを削除。Prettier は ES5 識別子のみ。
例: Unicode 識別子 `"𐊧"` — Biome は削除、Prettier は保持。

## 2. 計算キーの代入における括弧

Prettier はオブジェクトプロパティの計算キーで `[(x = 0)]` と括弧追加するが、クラスプロパティでは追加しない矛盾がある。Biome は両方で括弧を省略し一貫性を保つ。

## 3. アロー関数の型パラメータの末尾カンマ

`<T = unknown>() => {}` — Prettier は `<T = unknown,>` と末尾カンマ追加。Biome は追加しない。JSX 区別が不要な場合は不要という元の意図を尊重。

## 4. Non-null アサーション付きオプショナルチェーン

TypeScript の `(a?.b)!` / `(a?.b!)` / `a?.b!` はすべて同じ意味。Prettier は括弧を保持して `!` を括弧の外に移す。Biome は括弧を外して 3 つとも同じ書き方にする。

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

- 旧ページの「6. TypeScript/Babel パーサー間の矛盾」（Prettier はパーサー選択で出力が異なる）は 2.6 の公式ページには無い。公式の構文エラーの例は、重複修飾子の `private public a = 1`（Prettier は `private a = 1` に整形）と、optional chain への代入 `(a?.b) = c`（Biome は逐語出力）
- 公式は構文エラーを含むコードについて「Biome はそのまま残す。Prettier は有効なコードとして整形し、一部を黙って落とすことがある」と説明する。エラーを直せば通常どおり整形される
- Source: https://biomejs.dev/introduction/comparison-with-other-tools/#formatting-differences (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
