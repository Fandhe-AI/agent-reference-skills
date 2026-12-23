# Retries

Playwright Test can automatically retry failed tests. When retries are enabled, tests are categorized as passed, flaky, or failed based on their retry outcomes.

## Enabling Retries

### CLI

```bash
npx playwright test --retries=3
```

### Configuration

```typescript
// playwright.config.ts
import { defineConfig } from '@playwright/test';

export default defineConfig({
  retries: 3,
});
```

### Per-Group Retries

```typescript
import { test } from '@playwright/test';

test.describe(() => {
  test.describe.configure({ retries: 2 });

  test('flaky test 1', async ({ page }) => {
    // Will be retried up to 2 times
  });

  test('flaky test 2', async ({ page }) => {
    // Will be retried up to 2 times
  });
});
```

### Conditional retries (v1.66)

The number of retries can depend on the error. Give a list of entries, each with a `count` and an optional `condition` regular expression. After each failed attempt, the largest `count` among the entries whose condition matches an error message of that attempt applies. An entry without a condition always applies.

```js title="playwright.config.ts"
import { defineConfig } from '@playwright/test';

export default defineConfig({
  retries: [
    // Retry any failure once.
    { count: 1 },
    // Retry up to three times when the browser or the worker crashed.
    { count: 3, condition: /Target crashed|worker process exited unexpectedly/ },
  ],
});
```

Worker crashes and timeouts are matched by their error message like any other failure. The latest failed attempt decides: a test that first crashes and then fails on an assertion only gets the retries of the assertion failure.

## Test Categories

| Category | Description |
|----------|-------------|
| **passed** | Test succeeded on the first attempt |
| **flaky** | Test failed on first attempt but passed on a retry |
| **failed** | Test failed on first attempt and all retries |

Example output:

```
Running 3 tests using 1 worker

  1 flaky
    1) example.spec.ts:5:2 > second flaky ─────────────────────────────
  2 passed (4s)
```

## Detecting Retries with testInfo.retry

Access the current retry attempt number (0-based) in tests, hooks, and fixtures.

```typescript
import { test, expect } from '@playwright/test';

test('my test', async ({ page }, testInfo) => {
  if (testInfo.retry) {
    // This is a retry - clean up before re-running
    await cleanSomeCachesOnTheServer();
  }

  // testInfo.retry is 0 on first run, 1 on first retry, etc.
  console.log(`Attempt ${testInfo.retry + 1}`);
});
```

### In beforeEach / afterEach

```typescript
test.beforeEach(async ({ page }, testInfo) => {
  if (testInfo.retry > 0) {
    console.log(`Retrying: ${testInfo.title}, attempt ${testInfo.retry}`);
    await resetTestState();
  }
});
```

## Worker Behavior on Retry

When a test fails, Playwright:

1. Discards the worker process along with its browser instance.
2. Starts a new worker process with a fresh browser.
3. Re-runs `beforeAll` / `beforeEach` hooks.
4. Retries the failed test. With the default `'immediate'` strategy the new worker then runs the remaining tests from the same file.

This ensures a completely clean environment for each retry attempt.

### Retry Strategy

`retryStrategy` (config, v1.62) controls when failed tests are retried. Defaults to `'immediate'`.

- `'immediate'`: The retry runs before the tests that did not run yet. This is the default. You get the result of a flaky test early, but a test that fails on every attempt delays the first run of the other tests.
- `'deferred'` (v1.66): The retry goes to the end of the queue, after the tests that did not run yet. Retries use any free worker, so they run in parallel with each other and with the tests that are still running. Use this strategy when every test must get its first attempt early, for example when the CI job has a time limit.
- `'isolated'`: Retries wait until all other tests have finished, and then run one at a time. No other test runs in parallel with a retry. Use this strategy when tests fail because other tests run at the same time, for example under high load on the machine. The total run time is longer, because retries do not run in parallel.

```js title="playwright.config.ts"
import { defineConfig } from '@playwright/test';

export default defineConfig({
  retries: 2,
  // Run retries after the tests that did not run yet.
  retryStrategy: 'deferred',
});
```

With `'deferred'` and `'isolated'`, the remaining tests from the same file keep their place in the queue, and only the retry moves to the end. A test that fails again goes to the end of the queue again, so each test gets its first retry before any test gets its second retry. Tests in serial mode are retried together as a group with any strategy.

## Serial Mode Retries

In `test.describe.configure({ mode: 'serial' })` groups:

### Without Retries

If a test fails, all subsequent tests in the group are skipped.

```
  x step 1  (failed)
  - step 2  (skipped)
  - step 3  (skipped)
```

### With Retries

The entire group retries from the first test, not just the failed one.

```
  x step 1  (failed)
  - step 2  (skipped)
  - step 3  (skipped)

  Retry #1:
  ✓ step 1  (passed)
  ✓ step 2  (passed)
  ✓ step 3  (passed)
```

```typescript
import { test, type Page } from '@playwright/test';

test.describe.configure({ mode: 'serial' });

let page: Page;

test.beforeAll(async ({ browser }) => {
  page = await browser.newPage();
});

test.afterAll(async () => {
  await page.close();
});

test('step 1', async () => {
  await page.goto('https://playwright.dev/');
});

test('step 2', async () => {
  await page.getByText('Get Started').click();
});

test('step 3', async () => {
  await page.waitForURL('**/docs/intro');
});
```

## Combining Retries with Other Features

### Retries + Screenshots on Failure

```typescript
export default defineConfig({
  retries: 2,
  use: {
    screenshot: 'only-on-failure',
    trace: 'on-first-retry',
  },
});
```

This captures a screenshot on every failure and a full trace on the first retry, providing diagnostics for flaky test investigation.

### Retries + Video

```typescript
export default defineConfig({
  retries: 2,
  use: {
    video: 'retain-on-failure',
  },
});
```

Videos are recorded for all tests but only retained for tests that fail (including retries).

## Best Practices

- Prefer isolated tests that can retry independently over serial groups.
- Use `trace: 'on-first-retry'` to capture diagnostics for flaky tests.
- Use `testInfo.retry` to perform cleanup or reset state before retrying.
- Set higher retries in CI where flakiness from infrastructure is more common.

## Notes

- `retries` of `TestConfig`, `TestProject` and `test.describe.configure` accepts either a number or a list of `{ count, condition? }` rules (v1.66). The v1.66.1 type declaration of `test.describe.configure` (`types/test.d.ts`) still declares `retries?: number`, while the API docs describe the list form.
- Source: https://playwright.dev/docs/test-retries (microsoft/playwright v1.66.1 `docs/src/test-retries-js.md`)
- Source: https://playwright.dev/docs/api/class-testconfig (microsoft/playwright v1.66.1 `docs/src/test-api/class-testconfig.md`)
- Source: https://playwright.dev/docs/api/class-test (microsoft/playwright v1.66.1 `docs/src/test-api/class-test.md`)
