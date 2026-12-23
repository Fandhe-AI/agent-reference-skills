# Locators

Locators are the central mechanism for finding elements on a page in Playwright. They are strict by default (throw if multiple elements match), auto-wait for elements, and auto-retry on flaky conditions. Locators pierce Shadow DOM by default (except XPath).

## Recommended Built-in Locators

Prefer these user-facing locators. They are resilient to DOM changes and read like a user would describe the page.

### getByRole

Locates by ARIA role. The primary and most recommended locator.

```typescript
import { test, expect } from "@playwright/test";

test("role locators", async ({ page }) => {
  await page.getByRole("button", { name: "Sign in" }).click();
  await page.getByRole("heading", { name: "Sign up" }).isVisible();
  await page.getByRole("checkbox", { name: "Subscribe" }).check();
  await page.getByRole("link", { name: "Get started" }).click();

  // Options: name (string | RegExp), exact, checked, disabled, expanded, includeHidden, level, pressed, selected
  await page.getByRole("button", { name: /submit/i }).click();
  await page.getByRole("heading", { name: "Welcome", level: 2 }).isVisible();
  await page.getByRole("checkbox", { checked: true }).first().click();
});
```

### getByText

Finds elements containing the given text.

```typescript
test("text locators", async ({ page }) => {
  // Substring match (default)
  await expect(page.getByText("Welcome, John")).toBeVisible();

  // Exact match
  await expect(
    page.getByText("Welcome, John", { exact: true }),
  ).toBeVisible();

  // Regex match
  await expect(page.getByText(/welcome, [A-Za-z]+$/i)).toBeVisible();
});
```

### getByLabel

Locates form controls by their associated `<label>` text.

Since v1.66 associated `<label>` elements are also supported for form-associated custom elements.

```typescript
test("label locators", async ({ page }) => {
  await page.getByLabel("User Name").fill("John");
  await page.getByLabel("Password").fill("secret-password");
  await page.getByLabel("I agree to the terms").check();
});
```

### getByPlaceholder

Locates inputs by placeholder text.

```typescript
test("placeholder locators", async ({ page }) => {
  await page
    .getByPlaceholder("name@example.com")
    .fill("playwright@microsoft.com");
  await page.getByPlaceholder("Search...", { exact: true }).fill("query");
});
```

### getByAltText

Locates elements (typically images) by their `alt` attribute.

```typescript
test("alt text locators", async ({ page }) => {
  await page.getByAltText("playwright logo").click();
  await expect(page.getByAltText(/company logo/i)).toBeVisible();
});
```

### getByTitle

Locates elements by the `title` attribute.

```typescript
test("title locators", async ({ page }) => {
  await expect(page.getByTitle("Issues count")).toHaveText("25 issues");
});
```

### getByTestId

Locates by `data-testid` attribute (customizable).

```typescript
test("test id locators", async ({ page }) => {
  await page.getByTestId("directions").click();
  await page.getByTestId("submit-button").isEnabled();
});
```

Custom test ID attribute via config:

```typescript
// playwright.config.ts
import { defineConfig } from "@playwright/test";

export default defineConfig({
  use: {
    testIdAttribute: "data-pw",
  },
});
```

## Shadow DOM

All built-in locators pierce open Shadow DOM by default. No special syntax is needed.

```typescript
test("shadow DOM", async ({ page }) => {
  // Finds text inside shadow roots automatically
  await page.getByText("Details").click();

  // CSS locators also pierce shadow DOM
  await page.locator("x-details", { hasText: "Details" }).click();
  await expect(page.locator("x-details")).toContainText("Details");
});
```

XPath locators do **not** pierce Shadow DOM. Closed-mode shadow roots are not accessible.

## Filtering Locators

### Filter by text

```typescript
test("filter by text", async ({ page }) => {
  // hasText accepts string or RegExp
  await page
    .getByRole("listitem")
    .filter({ hasText: "Product 2" })
    .getByRole("button", { name: "Add to cart" })
    .click();
});
```

### Filter by NOT having text

```typescript
test("filter by not having text", async ({ page }) => {
  await expect(
    page.getByRole("listitem").filter({ hasNotText: "Out of stock" }),
  ).toHaveCount(5);
});
```

### Filter by child/descendant

```typescript
test("filter by child locator", async ({ page }) => {
  // has: match items containing a child that matches the inner locator
  await page
    .getByRole("listitem")
    .filter({ has: page.getByRole("heading", { name: "Product 2" }) })
    .getByRole("button", { name: "Add to cart" })
    .click();
});
```

### Filter by NOT having child/descendant

```typescript
test("filter by not having child", async ({ page }) => {
  await expect(
    page
      .getByRole("listitem")
      .filter({ hasNot: page.getByText("Product 2") }),
  ).toHaveCount(1);
});
```

### Filter by visibility

```typescript
test("filter by visibility", async ({ page }) => {
  await page.locator("button").filter({ visible: true }).click();

  // Since v1.63: Locator.visible() (recommended over the :visible CSS pseudo-class)
  await page.locator("button").visible().click();
});
```

`locator.visible()` returns a locator that matches only visible elements, ignoring the invisible ones. Visibility is checked every time the locator is used, and not at the moment of the `visible()` call. To match invisible elements instead, use `locator.filter({ visible: false })`.

Elements inside hidden iframes are considered hidden by actions, `Locator.isVisible()` and `toBeVisible()` (v1.64).

### locateOnlyVisible (v1.66)

`locateOnlyVisible` (test option `use.locateOnlyVisible`, also a `browser.newContext()` / `launchPersistentContext()` option; default `false`) makes locators find only visible elements. Two rules apply:

1. The element that a locator finds must be visible. Actions, assertions and queries behave as if `locator.visible()` was called at the end of the locator chain.
2. `first()`, `last()` and `nth()` select among visible elements. They behave as if `locator.visible()` was called immediately before them.

```js
// <div hidden>One</div> <div>Two</div> <div>Three</div>
await expect(page.locator('div')).toHaveCount(2);
await expect(page.locator('div').first()).toHaveText('Two');
await expect(page.locator('div').last()).toHaveText('Three');
```

An explicit visibility filter always has priority: `page.locator('div').filter({ visible: false }).first()` finds the first hidden element. All other parts of the locator chain are not filtered: in `page.locator('section').getByRole('button')` the button must be visible, but the section can be hidden. The same applies to the inner locators of `filter()`, `and()` and `or()`: only the second rule applies to them. This option does not change the accessibility rules of `getByRole()` or the behavior of selector-based methods such as `page.querySelector()`.

## Locator Operators

### Chaining (narrowing)

Each chained locator narrows the search within the previous result.

```typescript
test("chaining locators", async ({ page }) => {
  const product = page.getByRole("listitem").filter({ hasText: "Product 2" });
  await product.getByRole("button", { name: "Add to cart" }).click();
});
```

### and() -- match both conditions

```typescript
test("and operator", async ({ page }) => {
  const button = page.getByRole("button").and(page.getByTitle("Subscribe"));
  await button.click();
});
```

### or() -- match either condition

```typescript
test("or operator", async ({ page }) => {
  const newEmail = page.getByRole("button", { name: "New" });
  const dialog = page.getByText("Confirm security settings");
  await expect(newEmail.or(dialog).first()).toBeVisible();

  if (await dialog.isVisible()) {
    await page.getByRole("button", { name: "Dismiss" }).click();
  }
  await newEmail.click();
});
```

### within() -- scope one locator inside another (v1.64)

`locator.within(locator)` "returns a locator that matches this locator's elements inside each element matched by `locator`", for example to find a "Save" button inside a particular dialog. Relative locators, such as `nth()` or `first()`, are resolved separately inside each matched parent: `page.getByRole('cell').nth(2).within(page.getByRole('row'))` picks the third cell of every row, not the third cell in the whole table.

```typescript
test("within operator", async ({ page }) => {
  await page.getByRole("button", { name: "Save" }).within(page.getByRole("dialog")).click();
});
```

### getByRef (v1.64)

`page.getByRef(ref)` locates an element by its aria ref. Refs like `[ref=e2]` are reported by `page.ariaSnapshot()` when called with the `"ai"` mode, and resolve against the latest snapshot taken in the element's frame. For example, for the snapshot line `- button "Submit" [ref=e2]`, `await page.getByRef('e2').click()` clicks the button. It replaces `Locator.ariaRef()`, which was removed in v1.60. `locator.normalize()` (v1.59) turns a ref locator into resilient locator code, e.g. `(await page.getByRef('e2').normalize()).toString()` gives `getByRole('button', { name: 'Submit' })`.

### first(), last(), nth()

Positional selectors for disambiguation. Use sparingly -- prefer more specific locators.

```typescript
test("positional selectors", async ({ page }) => {
  await page.getByRole("button").first().click();
  await page.getByRole("button").last().click();
  await page.getByRole("button").nth(2).click(); // zero-based index
});
```

## Working with Lists

```typescript
test("list operations", async ({ page }) => {
  // Count items
  await expect(page.getByRole("listitem")).toHaveCount(3);

  // Assert all items text
  await expect(page.getByRole("listitem")).toHaveText([
    "apple",
    "banana",
    "orange",
  ]);

  // Get specific item (zero-based)
  const secondItem = page.getByRole("listitem").nth(1);
  await expect(secondItem).toHaveText("banana");

  // Iterate all items
  for (const item of await page.getByRole("listitem").all()) {
    console.log(await item.textContent());
  }
});
```

## Strictness

Locators are **strict by default**. Single-element operations throw if more than one element matches.

```typescript
test("strictness", async ({ page }) => {
  // Throws if multiple buttons exist
  // await page.getByRole('button').click();

  // Multi-element operations work fine with multiple matches
  await expect(page.getByRole("button")).toHaveCount(3);
  const texts = await page.getByRole("button").allTextContents();

  // Disambiguate when needed
  await page.getByRole("button").first().click();
  await page
    .getByRole("button")
    .filter({ hasText: "Submit" })
    .click();
});
```

## CSS Pseudo-Classes

Playwright extends CSS selectors with custom pseudo-classes.

```typescript
test("CSS pseudo-classes", async ({ page }) => {
  // :visible -- only visible elements
  // (since v1.63 prefer the Locator.visible() method: page.getByRole("button").visible())
  await page.locator("button:visible").click();

  // :has-text() -- elements containing text (anywhere inside)
  await page.locator('article:has-text("Playwright")').click();

  // :has() -- elements containing a matching child
  await page.locator("article:has(div.promo)").textContent();

  // :text() -- smallest element containing text (case-insensitive substring)
  await page.locator('#nav-bar :text("Home")').click();

  // :text-is() -- exact full text match (case-sensitive)
  await page.locator(':text-is("Log")').click();

  // :text-matches() -- regex match
  await page.locator(':text-matches("Log\\\\s*in", "i")').click();

  // :is() -- matches any of the conditions
  await page
    .locator(
      'button:has-text("Log in"), button:has-text("Sign in")',
    )
    .click();

  // :nth-match() -- nth element matching selector (1-based)
  await page.locator(':nth-match(:text("Buy"), 3)').click();
});
```

## XPath Locators

```typescript
test("XPath locators", async ({ page }) => {
  // Explicit prefix
  await page.locator("xpath=//button").click();

  // Auto-detected (starts with // or ..)
  await page.locator("//html/body//button").click();

  // Union for multiple selectors
  await page
    .locator(
      `//span[contains(@class, 'spinner__loading')]|//div[@id='confirmation']`,
    )
    .waitFor();

  // Parent element via XPath
  const parent = page.getByText("Hello").locator("xpath=..");
});
```

## React Locator (Experimental)

Requires unminified application builds. Component names use CamelCase.

```typescript
test("React locators", async ({ page }) => {
  await page.locator("_react=BookItem").click();
  await page
    .locator('_react=BookItem[author = "Steven King"]')
    .click();
  // Case-insensitive
  await page.locator('[author = "steven king" i]').click();
  // Substring match
  await page.locator('_react=BookItem[author *= "King"]').click();
});
```

## Vue Locator (Experimental)

Requires unminified application builds. Component names use kebab-case.

```typescript
test("Vue locators", async ({ page }) => {
  await page.locator("_vue=book-item").click();
  await page
    .locator('_vue=book-item[author = "Steven King"]')
    .click();
  await page.locator('_vue=[author *= "King"]').click();
});
```

## Notes

- `locateOnlyVisible` and form-associated custom element labels were added in v1.66.
- Source: https://playwright.dev/docs/locators (microsoft/playwright v1.66.1 `docs/src/locators.md`)
- Source: https://playwright.dev/docs/api/class-testoptions (microsoft/playwright v1.66.1 `docs/src/test-api/class-testoptions.md`)
- Source: https://playwright.dev/docs/api/class-locator (microsoft/playwright v1.66.1 `docs/src/api/class-locator.md`)
- Source: https://playwright.dev/docs/release-notes (microsoft/playwright v1.66.1 `docs/src/release-notes-js.md`)
