# Suppressions

Disable Biome diagnostics for a single line, a range, or an entire file.

```javascript
// Inline: suppress next line only
// biome-ignore lint/suspicious/noDebugger: temporary debugging
debugger;

// File-level: suppress throughout the file (must be at top of file)
// biome-ignore-all lint/suspicious/noDebugger: test file

// Range: suppress a block of lines
// biome-ignore-start lint/suspicious/noDoubleEquals: legacy code
a == b;
c == d;
// biome-ignore-end lint/suspicious/noDoubleEquals: legacy code

// Suppress formatter for a single statement
// biome-ignore format: hand-formatted table
const matrix = [[1,0,0],[0,1,0],[0,0,1]];

// Suppress an entire category
// biome-ignore lint: third-party code
eval(code);

// Suppress an assist action
// biome-ignore assist/source/useSortedKeys: keys follow the visual order
const layout = { top: 0, right: 0, bottom: 0, left: 0 };

// Suppress a linter plugin diagnostic (preferObjectSpread.grit)
// biome-ignore lint/plugin/preferObjectSpread: reason
Object.assign({}, foo);
```

Suppress every current lint violation at once (adds a `biome-ignore` comment with the reason above each one):

```bash
biome lint --suppress --reason="TODO: fix after adopting Biome"
```

## Notes

- Syntax: `// biome-ignore <category>[/<group>[/<rule>]]: <reason>` — reason is required
- `biome-ignore-all` placed outside the file top triggers a `suppression/unused` diagnostic
- Range suppressions can be nested; each `biome-ignore-start` must have a matching `biome-ignore-end`
- Plugin diagnostics use `lint/plugin` (all plugins) or `lint/plugin/<plugin-name>`; `<plugin-name>` is the `.grit` file name without the extension
- Categories: `lint`, `assist`, `format`, `syntax`
- A suppression comment that no longer hides anything is reported as unused; remove it
- Disable the editor's suppression quick fixes with `source.suppressRule.inline.biome` / `source.suppressRule.topLevel.biome` set to off
