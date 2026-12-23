# ARIA Snapshots

ARIA snapshots provide a YAML-based representation of a page's accessibility tree for structural validation through snapshot testing. The core assertion is `toMatchAriaSnapshot()`.

## Basic Usage

```typescript
import { test, expect } from "@playwright/test";

test("navigation structure", async ({ page }) => {
  await page.goto("https://example.com");
  await expect(page.locator("body")).toMatchAriaSnapshot(`
    - navigation:
      - link "Home"
      - link "About"
      - link "Contact"
  `);
});
```

## YAML Syntax

Each accessible element uses the format: `- role "name" [attribute=value]`

### Roles

Standard ARIA and HTML roles:

```yaml
- heading "Page Title" [level=1]
- button "Submit"
- link "Read more"
- textbox "Email"
- list:
  - listitem: "Item 1"
  - listitem: "Item 2"
- navigation
- checkbox "Remember me" [checked]
```

### Accessible Name

Use quoted strings for exact names:

```yaml
- heading "Welcome to Our Site"
- button "Sign In"
```

Since v1.65, text that the browser does not render, such as text that is not assigned to a slot or text directly inside a closed `<details>`, is no longer part of accessible names and aria snapshots. This can change the results of `page.getByRole()` with a name, `locator.ariaSnapshot()` and `expect(locator).toMatchAriaSnapshot()`. An AI-optimized snapshot (`locator.ariaSnapshot({ mode: 'ai' })`) can also omit names that repeat printed descendants, such as a heading containing a link; names that identify dialogs, landmarks, groups, tables and table headers are retained. Source: https://playwright.dev/docs/release-notes (microsoft/playwright v1.65.1 `docs/src/release-notes-js.md`) and https://playwright.dev/docs/api/class-locator (microsoft/playwright v1.65.1 `docs/src/api/class-locator.md`)

Since v1.66 the accessible names of `<option>` and `<optgroup>` elements use their `label` attribute when present, and snapshots include `[required]` for required controls (breaking: snapshot expectations may need updates).

### Text Content

Use colon syntax for text content:

```yaml
- paragraph: This is the paragraph text
- listitem: Feature A
- text: Sample accessible name
```

Multiline text is normalized to a single line:

```yaml
- paragraph: Line 1 Line 2
```

### Attributes

Supported ARIA attributes in brackets:

```yaml
- heading "Title" [level=1]
- heading "Subtitle" [level=2]
- checkbox [checked]
- checkbox [checked=false]
- button "Toggle" [pressed=true]
- button "Menu" [expanded]
- option "Choice" [selected]
- textbox [disabled]
```

On roles that support `aria-required`, native `required` attributes on inputs, textareas and selects, or `aria-required="true"`, render as `[required]` (v1.66). A native `required` attribute takes precedence over `aria-required="false"`. A false value is omitted from snapshots, but can be asserted with `[required=false]`.

```html
<input type="email" aria-label="Email" required>
```

```yaml title="aria snapshot"
- textbox "Email" [required]
```

## Partial Matching (Default)

By default, matching is partial. Omit attributes or names to match flexibly:

```yaml
# Matches any button regardless of label
- button

# Matches any checkbox regardless of state
- checkbox

# Matches list containing "Feature B" among other items
- list:
  - listitem: Feature B
```

Specified children must appear in order, but additional children are allowed.

## Strict Matching with /children

Control child element matching with the `/children` directive:

```yaml
# Children must exactly match (no extras, same order)
- list:
  - /children: equal
  - listitem: Feature A
  - listitem: Feature B

# Default behavior (specified subset in order)
- list:
  - /children: contain
  - listitem: Feature A

# Exact match including all nested descendants
- list:
  - /children: deep-equal
  - listitem: Feature A
  - listitem: Feature B
```

| Mode | Behavior |
|------|----------|
| `contain` (default) | All specified children present in order; extras allowed |
| `equal` | Children exactly match the specified list in order |
| `deep-equal` | Exact match including nested children at all levels |

## Regular Expressions

Use regex for dynamic text:

```yaml
- heading /Issues \d+/
- link /View \w+ profile/
- text /Updated: \d{4}-\d{2}-\d{2}/
```

```typescript
await expect(page.locator("main")).toMatchAriaSnapshot(`
  - heading /Issues \\d+/
  - list:
    - listitem /Bug #\\d+: .*/
`);
```

## Generating Snapshots

### Programmatically

```typescript
const snapshot = await page.locator("body").ariaSnapshot();
console.log(snapshot);

// Page-level (v1.59) and options
const pageSnapshot = await page.ariaSnapshot();
const detailed = await page.locator("main").ariaSnapshot({ mode: "ai", depth: 3, boxes: true });

// JSON form (v1.63)
const tree = await page.locator("main").ariaSnapshotJSON();
```

Options: `mode: "ai" | "default"` (v1.59; `"ai"` adds refs such as `[ref=e2]` usable with `page.getByRef()`, does not wait, throws if nothing matches, and includes iframes), `depth` (v1.59), `boxes` (v1.60, appends `[box=x,y,width,height]` in viewport CSS pixels). `expect(page).toMatchAriaSnapshot()` works on a Page since v1.60 (asserts that the page body matches the given accessibility snapshot).

An AI-optimized snapshot (`mode: "ai"`) differs from a default snapshot: (1) it includes element references `[ref=e2]`; (2) it does not wait for an element matching the locator, and throws when no elements match; (3) it includes snapshots of `<iframe>`s inside the target; (4) it can omit names that repeat printed descendants; (5) since v1.66 it shortens link URLs relative to `document.baseURI` when possible, otherwise uses a path starting with `/` for links on the same origin, or a full URL (query strings and fragments are preserved, so resolving the printed URL against `document.baseURI` gives the original target); (6) since v1.66 it includes `/baseURI` on iframe nodes for resolving links inside each iframe.

`ariaSnapshotJSON` returns the same tree as `ariaSnapshot`, serialized as a JSON value instead of YAML markup: a list of nodes, each an object with `role` (aria role, or `"text"` for a static text fragment), `name` (accessible name, if any), `text` (text content when it is the only child, or the content of a static text fragment), `children`, boolean and value properties for state flags (`checked`, `disabled`, `expanded`, `active`, `invalid`, `level`, `pressed`, `required`, `selected`), additional element properties (for example `url` for links, `placeholder` for text boxes), `baseURI` (base URI of an iframe document in AI-optimized snapshots), `ref` (element reference for AI-optimized snapshots), `cursor` (`"pointer"` for clickable elements in AI-optimized snapshots) and `box` (bounding box when `boxes` is set).

### From Empty Template

Pass an empty string to auto-generate the snapshot on first run:

```typescript
await expect(page.locator("main")).toMatchAriaSnapshot("");
```

### Using Code Generator

The Playwright code generator provides an "Assert snapshot" action and an "Aria snapshot" tab for visual creation:

```bash
npx playwright codegen https://example.com
```

## Separate Snapshot Files

Store snapshots in dedicated `.aria.yml` files instead of inline:

```typescript
await expect(page.getByRole("main")).toMatchAriaSnapshot({
  name: "main.aria.yml",
});
```

Snapshot files are placed in `{testfile}-snapshots` directories by default.

### pathTemplate

Customize snapshot file locations in `playwright.config.ts`:

```typescript
import { defineConfig } from "@playwright/test";

export default defineConfig({
  expect: {
    toMatchAriaSnapshot: {
      pathTemplate: "__snapshots__/{testFilePath}/{arg}{ext}",
    },
  },
});
```

Available template tokens: `{testFilePath}`, `{testFileDir}`, `{testFileName}`, `{arg}`, `{ext}`, `{snapshotDir}`.

## Updating Snapshots

### CLI Flag

```bash
npx playwright test --update-snapshots
```

Playwright waits for the maximum expect timeout to ensure the page is settled before taking the snapshot.

Since v1.64, `--update-snapshots=missing` passes the run after writing missing snapshots; the mode that writes missing snapshots and then fails the test is named `default` (the behavior without the flag). The flag with no value means `changed`.

### Update Source Methods

Control how source code is modified when updating:

```bash
# Create unified diff files for git apply (default)
npx playwright test --update-snapshots --update-source-method=patch

# Generate merge conflict markers for manual resolution
npx playwright test --update-snapshots --update-source-method=3way

# Directly overwrite source code
npx playwright test --update-snapshots --update-source-method=overwrite
```

| Method | Behavior |
|--------|----------|
| `patch` (default) | Creates unified diff files for `git apply` |
| `3way` | Generates merge conflict markers |
| `overwrite` | Directly replaces inline snapshot strings |

## Comparison Behavior

- Case-sensitive matching
- Whitespace is collapsed (indentation and line breaks normalized)
- Elements are compared in order
- A single snapshot is saved across all browsers (not per-browser)

## When to Use ARIA Snapshots

Best for:

- Whole page or component structural testing
- Broad checks on complex UI components
- Regression testing for accessibility tree stability
- Verifying correct ARIA roles and attributes

Use standard assertions instead when:

- Validating computed values or core logic
- Checking precise dynamic conditions
- Testing frequently changing content

Combine both approaches for comprehensive coverage.

## Notes

- Source: https://playwright.dev/docs/aria-snapshots (microsoft/playwright v1.66.1 `docs/src/aria-snapshots.md`)
- Source: https://playwright.dev/docs/api/class-locator (microsoft/playwright v1.66.1 `docs/src/api/class-locator.md`)
- Source: https://playwright.dev/docs/release-notes (microsoft/playwright v1.66.1 `docs/src/release-notes-js.md`)
