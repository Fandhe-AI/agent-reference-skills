# Fonts

Dynamic font loading and fallback font configuration for the Rive web runtime.

## Signature / Usage

Register the fallback callback before Rive begins rendering.

```ts
import { RiveFont, decodeFont, Rive } from "@rive-app/webgl2";

const THAI_FALLBACK_FONT_URL =
  "https://raw.githubusercontent.com/google/fonts/main/ofl/notoserifthai/NotoSerifThai%5Bwdth%2Cwght%5D.ttf";

const setFallbackFonts = async () => {
  const notoSerifThai = await fetch(THAI_FALLBACK_FONT_URL).then((res) => res.arrayBuffer());
  const riveThaiDecodedFont = await decodeFont(new Uint8Array(notoSerifThai));

  RiveFont.setFallbackFontCallback((codePoint: number, weight: number, languages: string[]) => {
    console.log("fallback font missing glyph: ", codePoint, " + weight: ", weight);
    // For Thai, use Noto Serif Thai font
    if (codePoint >= 0x0E00 && codePoint <= 0x0E7F) {
      return [riveThaiDecodedFont];
    }
    return null;
  });
};

const main = async () => {
  await setFallbackFonts();
  const r = new Rive({
    src: "my.riv",
    autoplay: true,
    stateMachine: "State Machine 1",
    // ...
  });
};
main();
```

## Options / Props

### Dynamic font loading via `assetLoader`

See [loading-assets.md](./loading-assets.md) for the full `assetLoader` API. For fonts, the key steps are:

1. Fetch the font file as an `ArrayBuffer`
2. Decode with `decodeFont(bytes: Uint8Array): Promise<Font>`
3. Call `asset.setFont(font)`
4. Call `font.unref()` to release the reference

### Fallback font callback (`v2.37.1+`)

The callback receives three arguments and should return a list of fallback fonts, or `null` if you have none for that glyph. It may be called multiple times if successive fallback fonts also lack support for the glyph.

| Parameter | Type | Description |
| --- | --- | --- |
| `codePoint` | `number` | The glyph that failed to render, as a Unicode code point |
| `weight` | `number` | The weight of the text run's font |
| `languages` | `string[]` | Ordered language preferences: the text's language, when set on the text run or its text, followed by the browser's preferred languages (`navigator.languages`, or the list you pass to `RiveFont.setSystemLanguages()`). Rive doesn't infer the text's language from its characters, and each entry is a language tag as supplied |

Use `languages` when characters are shared between languages. For example, Japanese and Chinese both use Han characters, and the language decides which regional glyph shapes you may want to use.

### Fetching Noto fallback fonts (`v2.59.0+`)

The JS runtime can download a fallback font for you when no other font can draw a glyph. When it's on, Rive picks a [Noto](https://fonts.google.com/noto) font that covers the missing character and fetches it from [jsDelivr](https://www.jsdelivr.com/), where Rive publishes the Noto fonts as `@rive-app/noto-*` npm packages. Use it on its own if you don't want to ship fallback fonts with your app, or alongside `setFallbackFontCallback()` as a final catch-all. To enable it, call `RiveFont.setFallbackFontFetch(true)`.

```javascript
import { RiveFont, Rive } from "@rive-app/webgl2";

// Fetch Noto fonts from jsDelivr for glyphs no other font can draw
RiveFont.setFallbackFontFetch(true);

const r = new Rive({
  src: "my.riv",
  autoplay: true,
  stateMachine: "State Machine 1",
  // ...
});
```

Calling `setFallbackFontFetch()` starts loading the Rive WASM. If you set a custom WASM location with `RuntimeLoader.setWasmUrl()`, call it first. See [Preloading WASM](./preloading-wasm.md).

How fonts are chosen and loaded:

- If you've set a callback with `setFallbackFontCallback()`, Rive asks it first. A Noto font is fetched only when your callback has no font to give for the missing glyph.
- The font is chosen by the missing character. For Han characters, which Chinese, Japanese, and Korean (CJK) share, the language also decides which font is used: the text's own language first, then the browser's languages (`navigator.languages`). To set the languages yourself, call `RiveFont.setSystemLanguages()`.
- Only the part of the font that holds the missing character is downloaded, at the weight closest to the text's weight.
- The missing characters don't draw until the font arrives. Once it loads, the text redraws with them. A downloaded font stays loaded for the life of the page.
- If a font request fails, the characters stay missing, and Rive logs a warning to the console once per page.

## Notes

- For security reasons, browsers do not allow direct access to a user's system fonts, so this runtime can't fall back to them. Supply your own fallback fonts, or have Rive fetch Noto fonts.
- `RiveFont.setFallbackFontCallback` must be registered before Rive begins rendering.
- Fonts embedded in the `.riv` file are loaded automatically with no extra code.
- Fetched Noto fonts are requested from `cdn.jsdelivr.net` by default, so the page needs network access to that host. If your page uses a [Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), allow the host in `connect-src`.
- In the `@rive-app/webgl2` 2.61.0 type definitions, `setFallbackFontFetch()` is marked experimental and also accepts `false` / `null` to stop, or `{ url }` to fetch the font packages from another host; `setSystemLanguages()` takes BCP 47 tags, and passing nothing follows `navigator.languages`.
- Since 2.60.0, fallback glyphs from a variable fallback font draw at the text's weight (https://github.com/rive-app/rive-wasm/releases/tag/2.60.0).
- The official page labels the fallback callback example `javascript`, but the callback parameters carry TypeScript type annotations, which are a syntax error in plain JavaScript. It is labeled `ts` here with the code unchanged.
- Source: https://rive.app/docs/runtimes/web/fonts.md (fetched 2026-12-23)

## Related

- [loading-assets.md](./loading-assets.md)
- [rive-constructor.md](./rive-constructor.md)
