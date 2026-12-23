# Fonts (React)

Loading and replacing fonts at runtime, and supplying fallback fonts for glyphs the active font cannot render.

## Signature / Usage

```tsx
import { useEffect } from "react";
import { useRive, RiveFont, decodeFont } from "@rive-app/react-webgl2";

const THAI_FONT_URL =
  "https://raw.githubusercontent.com/google/fonts/main/ofl/notoserifthai/NotoSerifThai%5Bwdth%2Cwght%5D.ttf";

export default function MyRiveComponent() {
  useEffect(() => {
    const loadFonts = async () => {
      const notoSerifThai = await fetch(THAI_FONT_URL).then((res) => res.arrayBuffer());
      const riveThaiDecodedFont = await decodeFont(new Uint8Array(notoSerifThai));

      RiveFont.setFallbackFontCallback((codePoint: number, weight: number, languages: string[]) => {
        // For Thai, use Noto Serif Thai font
        if (codePoint >= 0x0E00 && codePoint <= 0x0E7F) {
          return [riveThaiDecodedFont];
        }
        return null;
      });
    };
    loadFonts();
  }, []);

  const { RiveComponent } = useRive({
    src: "my.riv",
    autoplay: true,
    stateMachine: "State Machine 1",
  });

  return <RiveComponent />;
}
```

## Options / Props

### Fallback font callback (`v4.28.0+`)

The callback receives three arguments and should return a list of fallback fonts, or `null` if you have none for that glyph. It may be called multiple times if successive fallback fonts also lack support for the glyph.

| Parameter | Type | Description |
| --- | --- | --- |
| `codePoint` | `number` | The glyph that failed to render, as a Unicode code point |
| `weight` | `number` | The weight of the text run's font |
| `languages` | `string[]` | Ordered language preferences: the text's language, when set on the text run or its text, followed by the browser's preferred languages (`navigator.languages`, or the list you pass to `RiveFont.setSystemLanguages()`). Rive doesn't infer the text's language from its characters, and each entry is a language tag as supplied |

Use `languages` when characters are shared between languages. For example, Japanese and Chinese both use Han characters, and the language decides which regional glyph shapes you may want to use.

### Fetching Noto fallback fonts (`v4.43.0+`)

The React runtime can download a fallback font for you when no other font can draw a glyph. When it's on, Rive picks a [Noto](https://fonts.google.com/noto) font that covers the missing character and fetches it from [jsDelivr](https://www.jsdelivr.com/), where Rive publishes the Noto fonts as `@rive-app/noto-*` npm packages. Use it on its own if you don't want to ship fallback fonts with your app, or alongside `setFallbackFontCallback()` as a final catch-all. To enable it, call `RiveFont.setFallbackFontFetch(true)`.

```tsx
import { useRive, RiveFont } from "@rive-app/react-webgl2";

// Fetch Noto fonts from jsDelivr for glyphs no other font can draw
RiveFont.setFallbackFontFetch(true);

export default function MyRiveComponent() {
  const { RiveComponent } = useRive({
    src: "my.riv",
    autoplay: true,
    stateMachine: "State Machine 1",
  });

  return <RiveComponent />;
}
```

Calling `setFallbackFontFetch()` starts loading the Rive WASM. If you set a custom WASM location with `RuntimeLoader.setWasmUrl()`, call it first. See [Preloading WASM](./preloading-wasm.md).

How fonts are chosen and loaded:

- If you've set a callback with `setFallbackFontCallback()`, Rive asks it first. A Noto font is fetched only when your callback has no font to give for the missing glyph.
- The font is chosen by the missing character. For Han characters, which Chinese, Japanese, and Korean (CJK) share, the language also decides which font is used: the text's own language first, then the browser's languages (`navigator.languages`). To set the languages yourself, call `RiveFont.setSystemLanguages()`.
- Only the part of the font that holds the missing character is downloaded, at the weight closest to the text's weight.
- The missing characters don't draw until the font arrives. Once it loads, the text redraws with them. A downloaded font stays loaded for the life of the page.
- If a font request fails, the characters stay missing, and Rive logs a warning to the console once per page.

## Notes

- Data-bound fonts: swapped at runtime, only changes text bound to that font property (different parts of a file can use different fonts); they need not be embedded in the `.riv`. See the data-binding page (`#fonts`).
- Font assets: swapping a font asset replaces all instances of that font; useful for localization without growing the `.riv`. See the loading-assets page.
- Fallback fonts are used when the primary font cannot render a glyph (limited language/Unicode coverage, subsetted embedded font, unexpected dynamic text).
- For security reasons, browsers do not allow direct access to a user's system fonts, so this runtime can't fall back to them. Supply your own fallback fonts, or have Rive fetch Noto fonts.
- Fallback font API available as of `v4.28.0`. `RiveFont.setFallbackFontCallback()` must be registered before Rive begins rendering.
- The official snippet registers the fallback callback inside an async `useEffect` without delaying `useRive`, so a cached `.riv` can start rendering before the callback is set. To strictly guarantee registration before rendering, track readiness in state (e.g. `const [fontsReady, setFontsReady] = useState(false);` and call `setFontsReady(true)` after `setFallbackFontCallback`) and render the component that calls `useRive` only when `fontsReady` is true.
- Fetched Noto fonts are requested from `cdn.jsdelivr.net` by default, so the page needs network access to that host. If your page uses a [Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), allow the host in `connect-src`.
- In the `@rive-app/webgl2` 2.61.0 type definitions, `setFallbackFontFetch()` is marked experimental and also accepts `false` / `null` to stop, or `{ url }` to fetch the font packages from another host; `setSystemLanguages()` takes BCP 47 tags, and passing nothing follows `navigator.languages`.
- Since 2.60.0 of the underlying web runtime, fallback glyphs from a variable fallback font draw at the text's weight (https://github.com/rive-app/rive-wasm/releases/tag/2.60.0).
- Source: https://rive.app/docs/runtimes/react/fonts.md (fetched 2026-12-23)

## Related

- [Loading Assets](./loading-assets.md)
- [Data Binding](./data-binding.md)
- [useRive](./use-rive.md)
