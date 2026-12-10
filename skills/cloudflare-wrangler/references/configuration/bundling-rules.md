---
source: https://developers.cloudflare.com/workers/wrangler/configuration/#bundling
---

# Bundling Configuration (rules, find_additional_modules, python_modules)

Wrangler can bundle (default) or run with `--no-bundle`. In bundling mode it traverses all imports and generates a single JavaScript entry-point file. Additional modules uploaded alongside the entry-point are specified with the `rules` key.

## Signature / Usage

```jsonc
{
	"rules": [
		{
			"type": "Text",
			"globs": ["**/*.md"],
			"fallthrough": true,
		},
	],
}
```

```toml
[[rules]]
type = "Text"
globs = [ "**/*.md" ]
fallthrough = true
```

```js
import markdown from "./example.md";

export default {
	async fetch() {
		return new Response(markdown);
	},
};
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `type` | `string` required | One of `ESModule`, `CommonJS`, `CompiledWasm`, `Text` or `Data`. |
| `globs` | `string[]` required | Glob rules, e.g. `["**/*.md"]`. |
| `fallthrough` | `boolean` optional | When `true`, allows multiple rules for the same `type`. |

### Python Workers: `python_modules.exclude`

By default Python Workers bundle files in `python_modules` at the root of the Worker (where pywrangler copies packages). Exclude files to reduce bundle size:

```jsonc
{
	"python_modules": {
		"exclude": ["**/*.pyc", "**/__pycache__"],
	},
}
```

```toml
[python_modules]
exclude = [ "**/*.pyc", "**/__pycache__" ]
```

## Notes

- Normally Wrangler only includes additional modules that are statically imported. Setting `find_additional_modules` to `true` traverses the file tree below `base_dir` (defaults to the directory containing `main`); files matching `rules` are included as unbundled, external modules.
- By default `python_modules.exclude` is `["**/*.pyc"]`; include this when setting a different value.
- Wrangler bundling is not applicable with the Cloudflare Vite plugin.
- Docs inconsistency: this page and the type list use `ESModule`, while the official Bundling page example writes `"type": "EsModule"`; [bundling.md](./bundling.md) corrects that example to `ESModule`.
- Built-in default rules: Wrangler automatically appends default rules for standard text, binary, and Wasm modules (`Text`: `**/*.txt`, `**/*.html`, `**/*.sql`; `Data`: `**/*.bin`; `CompiledWasm`: `**/*.wasm`, `**/*.wasm?module`). Configure `rules` only for non-default extensions (such as `**/*.md`) or to override how Wrangler treats a matching module (for example, loading `.js` files as `ESModule` instead of `CommonJS`). Wrangler evaluates custom rules before built-in defaults. To keep the default rules for the same module type, set `fallthrough: true` on the custom rule (a `Text` rule for `**/*.md` needs `fallthrough: true` to keep the default `.txt`, `.html`, and `.sql` rules); omit `fallthrough` to replace later rules for that type.

### Unbundled Workers

When `no_bundle` is `true`, Wrangler skips esbuild bundling and transpilation, so your entry point must already be runnable JavaScript without unbundled npm dependencies. Because `find_additional_modules` defaults to `true` in this mode, Wrangler searches recursively under `base_dir` and uploads modules that match your configured `rules` or its built-in defaults alongside the entry point. Wrangler uploads the JavaScript entry point without a module rule; to include additional JavaScript modules, add an `ESModule` rule that matches the files you import, or a `CommonJS` rule for modules written in CommonJS.

```jsonc
{
	"main": "src/index.js",
	"no_bundle": true,
	"rules": [
		{
			"type": "ESModule",
			"globs": ["**/*.js"],
			"fallthrough": true,
		},
	],
}
```

```js
// src/dependency.js
export function greet(name) {
	return `Hello, ${name}!`;
}
```

```js
// src/index.js
import { greet } from "./dependency.js";

export default {
	fetch() {
		return new Response(greet("world"));
	},
};
```

Wrangler keeps the `./dependency.js` import in `src/index.js` and uploads `src/dependency.js` as a separate ES module.
- Source: https://developers.cloudflare.com/workers/wrangler/configuration/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [bundling.md](./bundling.md)
- [top-level-keys.md](./top-level-keys.md)
- [custom-builds.md](./custom-builds.md)
