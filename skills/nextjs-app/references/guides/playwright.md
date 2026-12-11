# Testing: Playwright

Set up Playwright with Next.js for End-to-End (E2E) Testing across Chromium, Firefox, and WebKit.

## Signature / Usage

```ts filename="tests/example.spec.ts"
import { test, expect } from '@playwright/test'

test('should navigate to the about page', async ({ page }) => {
  await page.goto('http://localhost:3000/')
  await page.getByRole('link', { name: 'About' }).click()
  await expect(page).toHaveURL('http://localhost:3000/about')
  await expect(page.getByRole('heading', { level: 1 })).toContainText('About')
})
```

## Setup

1. Quickstart: `create-next-app --example with-playwright with-playwright-app`.
2. Manual: run `npm init playwright` (or `pnpm create playwright` / `yarn create playwright`), which generates `playwright.config.ts` and prompts through setup.
3. Set `baseURL` in `playwright.config.ts` to use relative `page.goto("/")` calls.

## Running tests

Run `npm run build && npm run start` (test against a production-like build), then `npx playwright test` in another terminal. Alternatively use Playwright's `webServer` option to have it start the dev server automatically.

## Notes

- Source: https://nextjs.org/docs/app/guides/testing/playwright (v16.5.1)
- Playwright runs headless by default in CI; run `npx playwright install-deps` to install required system dependencies.
- v16.5 example changes: the first-test example uses `page.getByRole('link', { name: 'About' }).click()` and `page.getByRole('heading', { level: 1 })` instead of `page.click('text=About')` / `page.locator('h1')`; Pages Router example files are `pages/index.tsx` / `pages/about.tsx`.
- With Cache Components, previous pages remain hidden in the DOM after client-side navigation, so locators can match elements in both visible and hidden routes; use visibility-aware locators (`getByRole` excludes hidden elements by default; filter others with `.filter({ visible: true })`). See `preserving-ui-state.md`.

### Testing standalone output

With `output: 'standalone'`, run `npm run build` and copy the static assets into the standalone folder (see the `output` config reference), then run `npx playwright test` with this configuration to test the generated server:

```ts filename="playwright.config.ts"
import { defineConfig } from '@playwright/test'

const baseURL = 'http://localhost:3000'

export default defineConfig({
  webServer: {
    command: 'node .next/standalone/server.js',
    env: { HOSTNAME: 'localhost', PORT: '3000' },
    url: baseURL,
  },
  use: { baseURL },
})
```

### Testing instant navigations

With [Cache Components](https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents), the `instant()` helper from `@next/playwright` (experimental) asserts what is visible immediately after a navigation, before dynamic content streams in. It tests the same UI as **Pause on navigations** in the Navigation Inspector; when the callback finishes, `instant()` releases the pause (like **Resume**), including when an assertion fails. Install with `npm install -D @next/playwright` (or pnpm / yarn / bun `add -D`). In `next dev` with Cache Components no extra configuration is needed. A `Page` from `playwright` / `playwright-core` can also be passed in a standalone script; `@playwright/test` is optional.

```ts filename="e2e/initial-load.test.ts"
import { expect, test } from '@playwright/test'
import { instant } from '@next/playwright'

test('shows the initial shell', async ({ page, baseURL }) => {
  await instant(
    page,
    async () => {
      await page.goto('/dashboard')
      await expect(
        page.getByRole('heading', { name: 'Dashboard' })
      ).toBeVisible()
    },
    { baseURL }
  )
})
```

- Initial page load or reload: `instant()` tests the route's static shell while dynamic server content stays paused. Pass Playwright's configured `baseURL` so the helper can set up the pause before `page.goto()`; after `instant()` returns, dynamic content can stream in and you can assert on the completed page.
- Client navigation: click a link inside the callback and test the destination's prefetched UI (which can contain more than the initial static shell, depending on the link's prefetch configuration). Wait for the destination URL (`page.waitForURL(...)`) before asserting, otherwise a shared selector could match the source page; if the destination cannot appear while dynamic content is paused, the wait times out and the test fails. Check remaining dynamic content after `instant()` returns.
- Production builds: the testing API is automatic in `next dev` with Cache Components. For `next build` / `next start`, enable `experimental.exposeTestingApiInProductionBuild` only for the test server (e.g. `exposeTestingApiInProductionBuild: process.env.EXPOSE_TESTING_API === '1'`, then `EXPOSE_TESTING_API=1 pnpm build` and `EXPOSE_TESTING_API=1 pnpm start`). Keep it disabled on user-facing production deployments.
- Signature (checked against `@next/playwright@16.5.1`): `instant<T>(page, callback: () => Promise<T>, options?: { baseURL?: string }): Promise<T>`. `options.baseURL` is required before the first page load and defaults to `page.url()` once a page has loaded. The returned promise resolves with the callback's result or rejects with its error.
- Request interception in development: registering `page.route()` or `browserContext.route()` disables the browser HTTP cache even if no request matches; Chromium then sends `Cache-Control: no-cache`, so `next dev` bypasses server caches and skips Instant Navigation validation for that request, and a test can pass without reporting that the navigation blocks. To check a loading state, wrap the page load or link click in `instant()` instead of delaying a request; to simulate a failed request keep the route handler, and validate navigation to the same page in a fresh browser context without interception.
- Limitations: a route with no static shell cannot be displayed by `instant()` (Next.js releases the pause; open the route outside `instant()` in `next dev` to see what blocked it). Tests assume a warm cache and do not measure cold-cache loading or prefetch latency. The pause applies to the browser context, so nested or concurrent `instant()` calls in the same context throw (use separate contexts). The pause holds back dynamic server content but lets hydration continue. The pause uses a cookie scoped to the hostname, not the port; avoid using it across different applications on the same hostname in one browser context.
- Search-parameter updates: changing only search parameters updates the existing page and React can keep the previous content visible instead of a fallback; `instant()` holds that data until the callback finishes, so waiting for the updated URL/content inside the callback can time out even when ordinary navigation works. Test pending feedback and the completed update without the pause.

## Related

- [Testing](./testing.md)
- [Cypress](./cypress.md)
