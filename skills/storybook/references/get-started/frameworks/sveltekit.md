# Storybook for SvelteKit

`@storybook/sveltekit` is the Storybook framework for SvelteKit applications. It provides mocks for SvelteKit-specific modules.

## Signature / Usage

```bash
npm install --save-dev @storybook/sveltekit
```

```ts
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/sveltekit';

const config: StorybookConfig = {
  // ...
  framework: '@storybook/sveltekit', // 👈 Add this
  // svelteOptions: { ... }, 👈 Remove this
};

export default config;
```

Mocking SvelteKit state per story (Storybook 11: set the mocks in `beforeEach`; `parameters.sveltekit_experimental` is removed and a story that still sets it fails):

```svelte
<script module lang="ts">
  // 👇 $app/state is a native SvelteKit module. Storybook mocks it, so stories can set it.
  import { page } from '$app/state';
  import { expect } from 'storybook/test';

  import preview from '../.storybook/preview';

  import Header from './Header.svelte';

  const { Story } = preview.meta({
    component: Header,
    // 👇 Runs before every story in this file
    beforeEach() {
      page.url = new URL('http://localhost/dashboard');
      page.data = { user: null };
    },
  });
</script>

<Story name="Logged out" />

<Story
  name="Logged in"
  beforeEach={() => {
    // 👇 Runs after the meta's beforeEach, so it overrides page.data
    page.data = { user: { name: 'Ada' } };
  }}
/>
```

Spying on and implementing `$app/navigation` functions:

```svelte
<script module lang="ts">
  // 👇 $app/navigation is a native SvelteKit module. Storybook mocks it, so stories can spy on it.
  import { goto } from '$app/navigation';
  import { page } from '$app/state';
  import { expect, mocked } from 'storybook/test';

  import preview from '../.storybook/preview';

  import LogoutButton from './LogoutButton.svelte';

  const { Story } = preview.meta({
    component: LogoutButton,
  });
</script>

<Story
  name="Logs out"
  play={async ({ canvas, userEvent }) => {
    await userEvent.click(canvas.getByRole('button', { name: 'Log out' }));
    // 👇 Assert that the component called goto()
    await expect(goto).toHaveBeenCalledWith('/login');
  }}
/>

<Story
  name="Updates the URL"
  beforeEach={() => {
    // 👇 Give goto() an implementation for this story only
    mocked(goto).mockImplementation(async (url) => {
      page.url = new URL(url, page.url.href);
    });
  }}
/>
```

Importing Svelte CSF (migrating from the community addon):

```svelte
<script module>
  // import { defineMeta } from '@storybook/addon-svelte-csf'; 👈 Remove this
  import { defineMeta } from '@storybook/sveltekit'; // 👈 Add this
</script>
```

## Options / Props

Framework options:

| Name | Type | Description |
|------|------|-------------|
| `builder` | `Record<string, any>` | Options for the framework's builder (Vite builder docs). |
| `docgen` | `boolean` (default `true`) | Turns builder docgen on or off. Builder docgen is used only when `features.docgenServer` is off (server-side docgen is on by default); it is deprecated and will be removed in Storybook 12. Turning docgen off completely needs both `docgenServer: false` and `docgen: false`; argTypes are then not inferred. |

Modules (replace the removed `sveltekit_experimental` parameters):

| Name | Type | Description |
|------|------|-------------|
| `@storybook/sveltekit/forms.mock` | `typeof import('$app/forms') & { formAction }` | Mocked `$app/forms` exports plus `formAction`. |
| `formAction` | `Mock<(submission: { action: URL; formData: FormData; formElement: HTMLFormElement; submitter: HTMLElement \| null }) => Promise<ActionResult>>` | Called instead of the server when a form with `use:enhance` is submitted. Default resolves `{ type: 'success', status: 200 }`. |
| `@storybook/sveltekit/navigation.mock` | `typeof import('$app/navigation') & { link, setAfterNavigate }` | Mocked `$app/navigation` exports plus `link` and `setAfterNavigate`. |
| `link` | `Mock<(href: string, event: MouseEvent) => void>` | Called instead of navigating when a link in a story is clicked (logged in the Actions panel as `$app/navigation::link`). |
| `setAfterNavigate` | `(navigation: Partial<AfterNavigate>) => void` | Sets the navigation that `afterNavigate()` callbacks receive on mount (merged into the default `{ type: 'enter', from: null, to: null, shallow: false, willUnload: false, complete: Promise.resolve() }`). Call in `beforeEach`; reset before each story. |

Built-in mocked modules: `$app/forms`, `$app/navigation`, `$app/state`. Every function is a mock function (calls such as `goto()` appear in the Actions panel); use `mocked()` from `storybook/test` to give one an implementation. `$app/state` `page`, `navigating` and `updated` are reactive and writable (set them in `beforeEach`, or in a play function to re-render). Defaults: `page` = `{ url: new URL(window.location.origin), params: {}, route: { id: null }, status: -1, error: null, data: {}, form: null, state: {} }`; `navigating` = all-null fields; `updated` = `{ current: false, check: fn(() => Promise.resolve(updated.current)) }`. `updated.current = true` does not type-check (read-only); use `Object.assign(updated, { current: true })`.

## Notes

- Requirements: SvelteKit ≥ 3, Vite ≥ 8 (SvelteKit 3: replace `$app/stores` with `$app/state`).
- Module support: `$app/env` (supported; `version` is always empty; the deprecated `$app/environment` works the same), `$app/paths`, `#lib`, `@sveltejs/kit/*` (supported); `$app/forms`, `$app/navigation`, `$app/state` (supported, mocked by Storybook); `$app/env/public` and the deprecated `$env/*/public` (partially supported: static variables work, dynamic ones are `undefined`); `$app/manifest` (partially supported: values only in development mode); `$app/env/private`, `$app/server`, deprecated `$env/*/private`, remote functions, `$app/service-worker` (not supported; stories importing them fail to load, mock the importing module with a mock file).
- Static assets: Storybook serves the SvelteKit `static` directory at the root; if `files.assets` points elsewhere, add that directory to `staticDirs`.
- Links: a click on a link in a story calls the `link` mock instead of navigating. Left to the browser: links opening another window (`target="_blank"` or a window name), `download` links, clicks with a modifier key or non-main button, and clicks already handled with `event.preventDefault()`. All other links (including external links and `data-sveltekit-reload`, `target="_top"` / `"_parent"`) are intercepted. On a docs page only the links inside each story are intercepted.
- Forms: a form with `use:enhance` calls `formAction` instead of the server; results: `success` (form resets, `refreshAll()` is called, `page.form` / `page.status` set), `failure` (`page.form` / `page.status` set), `redirect` (`goto(location)`), `error` (`page.error` / `page.status` set; a throwing `formAction` gives status 500). Only `method="post"` forms are handled. For a route component that reads the `form` prop, set `form` in args.
- Docs pages: inline stories on a docs page share one set of mocks, so Storybook shows a message instead of the wrong state; render the stories of that file in iframes with `parameters.docs.story.inline: false`. This matters only for stories that set `page` / `navigating` / `updated`, call `setAfterNavigate()`, or configure `goto` / `formAction` in `beforeEach`.
- Other modules: use automocking or the alternative mocking methods (see `writing-stories/mocking-modules`).
- Migration (Storybook 10 to 11): `parameters.sveltekit_experimental` (`forms`, `hrefs`, `navigation`, `stores`, `state`) is removed; run `npx storybook automigrate sveltekit-mocking-before-each` to rewrite it into `beforeEach`. `$app/stores` mocks are gone (use `$app/state`). `@storybook/addon-svelte-csf` is removed in favor of built-in Svelte CSF (`defineMeta` from `@storybook/sveltekit`); remove it from `addons`.
- Svelte CSF is built in (see `svelte-vite`); the former `legacyTemplate` addon option is no longer documented.
- Manual install: install `@storybook/sveltekit`, update `framework`, and remove now-obsolete `@storybook/svelte-vite`, `storybook-builder-vite`, `@storybook/builder-vite`, and `@storybook/addon-svelte-csf`.
- Source inconsistency: the official SvelteKit page says projects on TypeScript 7 get no docgen, while the TypeScript configuration page and `MIGRATION.md` (Storybook 11.1.0, https://github.com/storybookjs/storybook/blob/v11.1.0/MIGRATION.md) say Svelte projects can use TypeScript 7.1 with `@sveltejs/ts-content-mapper` (see [TypeScript](../../configure/typescript.md)).
- Source: https://storybook.js.org/docs/get-started/frameworks/sveltekit (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [svelte-vite](./svelte-vite.md)
