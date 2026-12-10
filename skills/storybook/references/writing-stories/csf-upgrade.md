# Upgrade to CSF 4

Upgrade stories from CSF 1, 2, or 3 to CSF 4, the factory-function format (`defineMain` → `definePreview` → `preview.meta` → `meta.story`) that gives full type safety to stories. The upgrade is incremental: you do not have to upgrade all story files at once, but you cannot mix story formats within the same file.

## Signature / Usage

First use the latest version of Storybook:

```shell
npx storybook@latest upgrade
```

### Automatically (CSF 3 to CSF 4)

```shell
npx storybook automigrate csf-factories
```

pnpm: `pnpm dlx storybook automigrate csf-factories`; yarn: `yarn dlx storybook automigrate csf-factories`.

Monorepos with multiple Storybook configurations: run the command with `--config-dir` pointing to each config directory:

```shell
npx storybook automigrate csf-factories --config-dir apps/admin/.storybook
npx storybook automigrate csf-factories --config-dir apps/website/.storybook
```

The command runs through each of the manual steps below on all story files. In Svelte CSF files (`.stories.svelte`) it changes `defineMeta` to `preview.meta` and imports the preview; the `Story` components stay the same. When a file reuses a story of another stories file, such as `HeaderStories.LoggedIn.args`, it changes it to `HeaderStories.LoggedIn.input.args`.

CSF 2 must be upgraded to CSF 3 first:

```shell
npx storybook migrate csf-2-to-3 --glob="**/*.stories.tsx"
```

### Manually

Before using CSF 4 in a story file, upgrade `.storybook/main.*` and `.storybook/preview.*`.

**1. Update the main config**

```diff title=".storybook/main.ts"
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
+ import { defineMain } from '@storybook/your-framework/node';
- import { StorybookConfig } from '@storybook/your-framework';

+ export default defineMain({
- export const config: StorybookConfig = {
    // ...config itself is unchanged
+ });
- };
- export default config;
```

**2. Update the preview config**

```diff title=".storybook/preview.jsx|tsx"
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
+ import { definePreview } from '@storybook/your-framework';
- import type { Preview } from '@storybook/your-framework';
// 👇 Import the addons you are using
+ import addonA11y from '@storybook/addon-a11y';

+ export default definePreview({
- export const preview: Preview = {
    // ...current config
    // 👇 Add your addons here
+   addons: [addonA11y()],
+ });
- };
- export default preview;
```

Official addons are imported as default exports; community addons that distribute a `./preview` export are imported as a whole module (`import * as addonName from 'community-addon-name'`). Not all addons provide annotation types yet.

**3. Update story files**

- Import the preview construct from the Storybook preview file
- The meta is created via `preview.meta` and does not have to be exported as default
- Stories are created from the meta via `meta.story`

```diff title="Button.stories.js|ts"
+ import preview from '../.storybook/preview';
- import type { Meta, StoryObj } from '@storybook/your-framework';

import { Button } from './Button';

+ const meta = preview.meta({
- const meta = {
    // ...meta object is unchanged
+ });
- } satisfies Meta<typeof Button>;
- export default meta;

- type Story = StoryObj<typeof meta>;

+ export const Primary = meta.story({
- export const Primary: Story = {
    // ...story object is unchanged
+ });
- };
```

Importing or manually applying the component props type to the meta or stories is no longer necessary: types are inferred. In a Svelte CSF file, import the preview and call `preview.meta` instead of `defineMeta`:

```diff title="Button.stories.svelte"
<script module lang="ts">
+ import preview from '../.storybook/preview';
- import { defineMeta } from '@storybook/your-framework';

  import Button from './Button.svelte';

+ const { Story } = preview.meta({
- const { Story } = defineMeta({
    // ...meta object is unchanged
  });
</script>

<!-- ...stories are unchanged -->
```

With `preview.meta`, a Svelte story must set every required arg that the meta doesn't set, including the arg a story template uses, such as `children`.

#### Handling complex types

Previously complex meta or story types (for example intersection types to add custom args) become `preview.type`:

```diff title="Button.stories.js|ts"
+ import preview from '../.storybook/preview';
- import type { Meta, StoryObj } from '@storybook/your-framework';

import { Button } from './Button';

type CustomProps = React.ComponentProps<typeof Button> & { customProp: string };

+ const meta = preview.type<{ args: CustomProps }>().meta({
- const meta = {
    // ...meta object is unchanged
+ });
- } satisfies Meta<CustomProps>;
- export default meta;

- type Story = StoryObj<typeof meta>;

+ export const Primary = meta.story({
- export const Primary: Story = {
    // ...story object is unchanged
+ });
- };
```

A type that also holds the component props, like the one above, keeps working in React, Vue, and Svelte. In Angular and Web Components, leave the component class out of the type and only pass your custom args, such as `preview.type<{ args: { customProp: string } }>()`; the component's args are already inferred, all of them optional, and a component class passed to `preview.type` would make every member a required arg. Types passed to `preview.type` apply to every story of the file; if only one story needs custom args, type that story with `meta.type`. Unlike `StoryObj`, a required arg of that type must then be set in the story:

```diff title="Button.stories.js|ts"
+ const meta = preview.meta({
- const meta = {
    component: Button,
+ });
- } satisfies Meta<typeof Button>;
- export default meta;

+ export const WithCustomProp = meta.type<{ args: { customProp: string } }>().story({
- export const WithCustomProp: StoryObj<CustomProps> = {
    args: { customProp: 'Hello, world!' },
+ });
- };
```

#### Mock functions in args

Args in `play`, `beforeEach`, and other functions are typed as your component declares them, so an arg set to `fn()` is not typed as a mock. Wrap it in `mocked()` from `storybook/test`. The automigrations do this: `csf-factories` when converting CSF 3 stories, and `csf-next-mocked-args` for stories already written in CSF 4.

```diff title="EventForm.stories.js|ts"
- import { fn } from 'storybook/test';
+ import { fn, mocked } from 'storybook/test';

  beforeEach: async ({ args }) => {
-   args.getUsers.mockResolvedValue(users);
+   mocked(args.getUsers).mockResolvedValue(users);
  },
```

**3.1 Reusing story properties**

To create a new story based on another for the same component, `<Story>.extend` is the recommended way. Direct access to story properties such as `Story.args` or `Story.parameters` is still supported but deprecated in CSF 4; read them from `composed` (`Story.composed.args`, `Story.composed.parameters`), whose values are composed from the story, its meta, and the preview configuration. `Story.input` gives the direct input to the story.

```diff title="Button.stories.js|ts"
// ...rest of file

+ export const Primary = meta.story({
- export const Primary: Story = {
    args: { primary: true },
+ });
- };

+ export const PrimaryDisabled = meta.story({
- export const PrimaryDisabled: Story = {
    args: {
+     ...Primary.composed.args,
-     ...Primary.args,
      disabled: true,
    }
+ });
- };
```

**4. Update the Vitest setup file**

With the Storybook Vitest addon, the Vitest setup file (`.storybook/vitest.setup.ts`) is no longer needed and must be removed. If you use portable stories in Vitest, the setup file must be updated to the CSF 4 format (see the Portable Stories page).

**5. Reusing stories in test files (not Svelte)**

If you cannot use the Vitest addon, you can reuse stories in test files via portable stories. With CSF 4 the stories are used directly, without `composeStories`:

```diff title="Button.test.js|ts"
import { test, expect } from 'vitest';
import { screen } from '@testing-library/react';
- import { composeStories } from '@storybook/your-framework';

// Import all stories from the stories file
import * as stories from './Button.stories';

+ const { Primary } = stories;
- const { Primary } = composeStories(stories);

test('renders primary button with default args', async () => {
  // The run function will mount the component and run all of Storybook's lifecycle hooks
  await Primary.run();
  const buttonElement = screen.getByText('Text coming from args in stories file!');
  expect(buttonElement).not.toBeNull();
});
```

The `Story` object also provides a `Component` property, so you can render the component with any method, such as Testing Library, and access composed properties (`args`, `parameters`, ...) via `composed`:

```tsx filename="Button.test.tsx" renderer="react" language="ts"
import { test, expect } from 'vitest';
import { render, screen } from '@testing-library/react';

// Import all stories from the stories file
import * as stories from './Button.stories';

const { Primary, Secondary } = stories;

test('renders primary button with default args', async () => {
  // Access the story's component via the .Component property
  render(<Primary.Component />);
  const buttonElement = screen.getByText('Text coming from args in stories file!');
  expect(buttonElement).not.toBeNull();
});

test('renders primary button with overridden props', async () => {
  // You can override props by passing them directly to the story's component
  render(<Primary.Component>Hello world</Primary.Component>);
  const buttonElement = screen.getByText(/Hello world/i);
  expect(buttonElement).not.toBeNull();
});
```
## Notes

- Source: https://storybook.js.org/docs/writing-stories/csf/upgrade (storybookjs/storybook tag v11.0.3, `docs/writing-stories/csf/upgrade.mdx`, retrieved 2026-12-10). Replaces the "Upgrade to CSF Next" section of the v10 `api/csf-next` page.
- Changes from v10.6: the monorepo flag is `--config-dir` (v10 docs used `-c`); `migrate csf-2-to-3` no longer passes `--parser=tsx`; mock arg typing via `mocked()` and the `csf-next-mocked-args` automigration are documented; Svelte CSF (`defineMeta` to `preview.meta`) and `preview.type` / `meta.type` guidance for Angular and Web Components are new.
- CSF 4 can be adopted file by file; CSF 1, 2, and 3 are not deprecated, but cannot be mixed with CSF 4 in the same file. Automatic upgrade requires CSF 3.

## Related

- [CSF](./csf.md)
- [CSF API](./csf-api.md)
- [Portable Stories — Vitest](../api/portable-stories/vitest.md)
- [README](./README.md)
