# Migrating from test-runner to the Vitest addon

Steps to move a project from `@storybook/test-runner` (Jest + Playwright) to `@storybook/addon-vitest`. Story-writing does not change. The test-runner is incompatible with Storybook 11, so this migration is required before upgrading.

## Signature / Usage

Replace the `package.json` script:

```diff
{
  "scripts": {
-    "test-storybook": "test-storybook"
+    "test-storybook": "vitest --project=storybook"
  }
}
```

Steps:

1. Remove `@storybook/test-runner` and `@storybook/addon-coverage` (if present).
2. Remove `test-runner-jest.config.js` and `.storybook/test-runner.ts` (if present). Accessibility testing is built in; for image snapshots see the FAQ; for advanced hooks such as `prepare`, ask on Discord or GitHub Discussions.
3. Run the addon setup command (`addon-test` install snippet; see the Vitest addon page), then update the script above.
4. Update CI: drop build / serve / wait-on steps and run the single Vitest script (`npm run test-storybook`); add `-- --coverage` for coverage reports.

CI diff (GitHub Actions), replacing the build-and-serve flow:

```diff
-      - name: Build Storybook
-        run: npm run build-storybook --quiet
-      - name: Serve Storybook and run tests
-        run: |
-          npx concurrently -k -s first -n "SB,TEST" -c "magenta,blue" \
-            "npx http-server storybook-static --port 6006 --silent" \
-            "npx wait-on tcp:127.0.0.1:6006 && npm run test-storybook --coverage"
+      - name: Run storybook tests
+        run: |
+          npm run test-storybook
```

## Notes

- Eligibility (11.0.3): supported for React, Preact, Vue, Svelte, Web Components, and Angular projects that use the Vite builder, including `@storybook/nextjs-vite` and `@storybook/angular-vite`. If you use the Webpack builder, migrate to Vite first.
- Benefits: Vitest instead of Jest, no need to build and run Storybook to test, Vitest browser mode (Playwright), built-in accessibility and coverage (no `@storybook/addon-coverage` instrumentation).
- Image snapshot testing options that integrate with the testing widget: the Visual tests addon (cloud) or `storybook-addon-vis` (local).
- Jest for unit tests does not block migration: the Vitest addon only runs your stories as tests, so it works alongside an existing Jest setup.
- Source: https://storybook.js.org/docs/writing-tests/integrations/vitest-addon/migration-guide (Storybook v11.0.3, fetched 2026-12-10).

### What if I am using Storybook with Webpack or Rspack?

- The test-runner is incompatible with Storybook 11, so switch to a Vite-based framework before migrating:
  - Next.js: migrate to `@storybook/nextjs-vite`.
  - Angular: migrate to `@storybook/angular-vite`.
  - React with Webpack: migrate to `@storybook/react-vite`.
  - Other frameworks: follow the steps to migrate from Webpack to Vite (builders/vite#migrating-from-webpack).
- If you cannot switch to Vite, keep using Storybook 10.x, or follow the MIGRATION.md notes "test-runner support removed" (https://github.com/storybookjs/storybook/blob/next/MIGRATION.md#test-runner-support-removed) to set up Playwright to run your stories as tests.

### Comparison to the Vitest addon

The test-runner required a running Storybook instance (it visited each story, executed the play function, and listened for results). The Vitest addon transforms stories into tests with Vite and portable stories, so it needs no running Storybook, but it only works with Vite-based frameworks.

| Feature | test-runner | Vitest addon |
|---------|-------------|--------------|
| Interaction tests | Yes | Yes |
| Accessibility tests | Yes | Yes |
| Visual tests | No | Yes |
| Snapshot tests | Yes | No |
| Storybook UI | No | Yes |
| Editor extensions | No | Yes |
| CLI / In CI | Yes | Yes |
| Tests run via | Jest | Vitest |
| Works with all Storybook frameworks | Yes | No (requires Vite) |
| Runs tests in a real browser environment | Yes | Yes |
| Calculates code coverage | Yes (with addon-coverage) | Yes |
| Requires a running or published Storybook | Yes | No |
| Extensible to other addons | No | Yes |

## Related

- [Vitest addon](./vitest-addon.md)
- [Test runner (removed in Storybook 11)](./test-runner.md)
- [Testing in CI](./in-ci.md)
- [Visual testing](./visual-testing.md)
