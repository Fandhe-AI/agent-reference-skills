# CSF API

The CSF 4 API: functions to write stories plus the annotations that configure them. Three functions are factories, each producing the next in the chain (`definePreview` → `preview.meta` → `meta.story`), giving full type safety at each step.

## Signature / Usage

### `defineMain`

Type: `(config: StorybookConfig) => StorybookConfig`

The main Storybook config is specified with `defineMain`. It is type-safe and infers types for the project.

```ts filename=".storybook/main.js|mjs|ts" renderer="common" language="ts"
// Replace your-framework with the framework you are using (e.g., nextjs-vite, sveltekit, etc.)
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  addons: ['@storybook/addon-a11y'],
});
```
For Svelte, to index Svelte CSF files add `svelte` to the file extensions in `stories`, such as `'../src/**/*.stories.@(js|ts|svelte)'`.

### `definePreview`

Type: `(annotations: Annotations) => Preview`

Specifies the story configuration of the project and infers types throughout it. It accepts the annotations to apply to all stories. `addons` is particularly important: any addon listed there has its types available across the project. It returns a preview object containing the `meta` function.

```ts filename=".storybook/preview.ts|tsx" renderer="common" language="ts"
// Replace your-framework with the framework you are using (e.g., nextjs-vite, sveltekit, etc.)
import { definePreview } from '@storybook/your-framework';
import addonA11y from '@storybook/addon-a11y';

export default definePreview({
  // 👇 Add your addons here
  addons: [addonA11y()],
  parameters: {
    // type-safe!
    a11y: {
      options: { xpath: true },
    },
  },
});
```
The preview configuration is updated automatically to reference the necessary addons when you install an addon via `npx storybook add <addon-name>` or run `storybook dev`.

Which addons belong in `preview`: addon-provided annotation types (`parameters`, `globals`, ...) are new and not all addons support them. If an addon provides annotations (it distributes a `./preview` export), import it in one of two ways:

1. Official Storybook addons: import the default export, `import addonName from '@storybook/addon-name'`.
2. Community addons: import the entire module and access the addon from there, `import * as addonName from 'community-addon-name'`.

### `preview.meta`

Type: `(annotations: Annotations) => Meta`

Defines the metadata for your stories. Accepts `component`, `title`, and other annotations. `component` is used to render the component (unless a custom render function is provided) and for automatic prop table generation. `title` is optional and should be unique; if omitted it is inferred from the story's path on disk. Returns a meta object containing the `story` function. In a Svelte CSF file, `preview.meta` returns the meta that has the `Story` component, and a Svelte CSF file compiles to CSF 4 stories, so `.stories.svelte` and `.stories.ts` files can be used together.

```ts filename="Button.stories.js|ts" renderer="common" language="ts"
import preview from '../.storybook/preview';

import { Button } from './Button';

const meta = preview.meta({
  component: Button,
  parameters: {
    // type-safe!
    layout: 'centered',
  },
});
```
### `preview.type.meta`

By default `preview.meta` infers the component's props. Use `preview.type` to extend or modify the inferred types; the props are still inferred, so the type only has to hold the args you add.

```tsx filename="Button.stories.ts|tsx" renderer="react" language="ts"
import preview from '../.storybook/preview';

import { Button } from './Button';
import { Icon } from './Icon';

type CustomArgs = { icon: 'check' | 'heart' | 'star' };

const meta = preview.type<{ args: CustomArgs }>().meta({
  component: Button,
  // 👇 Correct types
  render: ({ children, icon, ...args }) => (
    <Button {...args}>
      <Icon name={icon} /> {children}
    </Button>
  ),
});

export const Primary = meta.story({
  // 👇 Correct types
  args: {
    children: 'Button',
    icon: 'star',
  },
});
```
Every key in the `args` of `preview.meta` must be an arg of your stories: a prop of the component, an arg of its typed `render` function, an arg used by one of its decorators, or an arg declared with `preview.type`. The values are checked against those types, so literal values like `variant: 'primary'` need no `as const`.

### `meta.story`

Type: `(annotations: Annotations) => Story`

Defines a story. Accepts `args`, `parameters`, and other story annotations. In Svelte CSF, define a story with the `Story` component returned by `preview.meta`; the sidebar name is the `name` attribute and annotations are attributes of the component.

```ts filename="Button.stories.js|ts" renderer="common" language="ts"
// ...from above
const meta = preview.meta({
  //...
});

export const Primary = meta.story({
  args: {
    primary: true,
  },
});
```
### `meta.type.story`

Stories take their types from the meta. When a single story needs something the other stories of the file don't have (for example an extra arg read by its `render` function), use `meta.type` to add it for that story only. (In a Svelte CSF file, call `preview.meta` for the standard case and `preview.type.meta` for the story that needs the extra args; each returns a meta object with its own `Story` component, so rename the destructured `Story` of the typed meta.)

```tsx filename="Button.stories.ts|tsx" renderer="react" language="ts"
import preview from '../.storybook/preview';

import { Button } from './Button';
import { Icon } from './Icon';

type CustomArgs = { icon: 'check' | 'heart' | 'star' };

const meta = preview.meta({
  component: Button,
});

export const Primary = meta.story({
  args: { children: 'Button' },
});

export const WithIcon = meta.type<{ args: CustomArgs }>().story({
  // 👇 `icon` is typed, and required, in this story only
  args: { children: 'Button', icon: 'star' },
  render: ({ children, icon, ...args }) => (
    <Button {...args}>
      <Icon name={icon} /> {children}
    </Button>
  ),
});
```
`meta.type` accepts the same type argument as `preview.type`, and the two can be combined.

An arg you add must be set in that story unless declared optional (`meta.type<{ args: { icon?: string } }>()`). Args that the meta already sets stay optional, except the ones you redeclare in `meta.type`: the story must set those again, because the meta's value was not checked against the new type.

### `<Story>.extend`

Creates a new story based on an existing one, with the option to override or add properties. In Svelte CSF use the `extend` attribute; its value is the name of a story in the same file, so the story to extend must have a `name` attribute.

```ts filename="Button.stories.js|ts" renderer="common" language="ts"
// ...from above
const meta = preview.meta({
  //...
});

export const Primary = meta.story({
  args: {
    primary: true,
  },
});

export const PrimaryDisabled = Primary.extend({
  args: {
    disabled: true,
  },
});
```
Property merging:

- `args` are shallow merged
- `parameters` are deep merged, except for arrays, which are replaced
- `decorators` and `tags` are concatenated

```ts title="Button.stories.js|ts"
// ...from above
const meta = preview.meta({
  //...
});

export const Example = meta.story({
  args: {
    primary: true,
    exampleArray: ['a', 'b'],
    exampleObject: { a: 'a', b: 'b' },
  },
  parameters: {
    exampleArray: ['a', 'b'],
    exampleObject: { a: 'a', b: 'b' },
  },
  tags: ['a'],
});

/*
 * 👇 Final values applied:
 *    {
 *      args: {
 *        primary: true,
 *        disabled: true,
 *        exampleArray: ['c'],
 *        exampleObject: { a: 'c' }
 *      },
 *      parameters: {
 *        exampleArray: ['c'],
 *        exampleObject: { a: 'c', b: 'b' }
 *      },
 *      tags: ['a', 'b']
 *    }
 */
export const ExtendedExample = Example.extend({
  args: {
    disabled: true,
    exampleArray: ['c'],
    exampleObject: { a: 'c' },
  },
  parameters: {
    disabled: true,
    exampleArray: ['c'],
    exampleObject: { a: 'c' },
  },
  tags: ['b'],
});
```

### `<Story>.test` (experimental)

A more ergonomic way to define tests for your stories. Still experimental (documented in the RFC to gather feedback, https://github.com/storybookjs/storybook/discussions/30119); must be enabled via the `experimentalTestSyntax` feature flag in main config `features`. Svelte CSF stories have no `.test` method; it can still be used in `.stories.ts` files.

Adapted (not in the official docs): the import is `storybook/test` (the `@storybook/test` package was merged into `storybook/test` in Storybook 9).

```ts filename="Button.stories.js|ts" renderer="common" language="ts"
// ...from above
import { expect } from 'storybook/test';

export const PrimaryDisabled = Primary.extend({ args: { disabled: true } });

// 👇 .test method: Attach tests to a story
//    The test function can run the same code as the play function
PrimaryDisabled.test('should be disabled', async ({ canvas, userEvent, args }) => {
  const button = await canvas.findByRole('button');
  await userEvent.click(button);

  await expect(button).toHaveAttribute('aria-disabled', 'true');
  await expect(args.onClick).not.toHaveBeenCalled();
});
```
## Options / Props

### Annotations

Annotations are metadata that configure and control stories. Unless noted, they can be defined at three levels: Preview (all stories of the project), Meta (all stories of a file), Story (a single story). Story-level annotations override meta-level, which override preview-level. Cascading exceptions: `args` are shallow merged; `parameters` are deep merged except arrays, which are replaced; `decorators` and `tags` are concatenated.

| Annotation | Type | Valid within | Description |
| --- | --- | --- | --- |
| `addons` | `Array<PreviewAddonEntry>` | Preview | Addons listed here have their types made available to the project (CSF 4 only) |
| `afterEach` | `(context: StoryContext) => void` or an array | Preview, Meta, Story | Runs after the play function, for final assertions. Can be async. Not for cleanup: return a cleanup function from `beforeAll` / `beforeEach` instead |
| `args` | `{ [argName: string]: any }` | Preview, Meta, Story | Values passed to the component as props or attributes |
| `argTypes` | `{ [argName: string]: InputType }` | Preview, Meta, Story | Metadata for each arg (control, description, options); most is inferred from the component |
| `beforeAll` | `() => (void \| (() => void))` | Preview | Runs once before any story loads. Can be async and can return a (possibly async) cleanup function. In Storybook the cleanup runs before `beforeAll` is called again (after a change to `preview.ts`); in Vitest it runs after all tests of a test file |
| `beforeEach` | `(context: StoryContext) => (void \| (() => void))` or an array | Preview, Meta, Story | Runs before the story renders. Can be async. May return a cleanup function (also async) that runs when Storybook tears down the story, just before the next story (or the same story) starts rendering |
| `component` | renderer-dependent (e.g. `React.ComponentType<any>`) | Meta | The component the stories document; used to infer `argTypes` and to render stories by default |
| `decorators` | renderer-dependent (e.g. `Array<(Story, context) => JSX.Element>`) | Preview, Meta, Story | Functions that wrap the story in extra markup or context. Story decorators wrap first, then meta, then preview |
| `excludeStories` | `string[] \| RegExp` | Meta | Matching exports are not treated as stories |
| `globals` | `{ [globalName: string]: Value }` | Meta, Story | Sets global values for these stories and locks them in the toolbar; `Value` depends on the `globalTypes` definition |
| `globalTypes` | `{ [globalName: string]: ToolbarType }` | Preview | Defines globals and their toolbar menus |
| `id` | `string` | Meta | ID used in story URLs; must be statically analyzable. Generally not used; set it to keep URLs the same after renaming a `title` |
| `includeStories` | `string[] \| RegExp` | Meta | Only matching exports are treated as stories |
| `initialGlobals` | `{ [globalName: string]: Value }` | Preview | Starting values for globals such as theme or locale |
| `loaders` | `(context: StoryContext) => { [key: string]: any } \| void` | Preview, Meta, Story | Functions that load data before the story renders. Can be async; results are merged into `context.loaded` |
| `mount` | renderer-dependent (e.g. `(context: StoryContext) => (ui?: JSX.Element) => Promise<Canvas>`) | Preview, Meta, Story | Replaces the function that the play function gets as `mount`; the `Canvas` it resolves to has Testing Library queries for the story's root element. Most projects do not need it |
| `name` | `string` | Story | The story's name in the sidebar; made from the export name if not set |
| `parameters` | `{ [name: string]: any }` | Preview, Meta, Story | Static metadata, usually for addons and features; deep-merged preview → meta → story |
| `play` | `(context: StoryContext & { canvas; userEvent; context }) => void` | Meta, Story | Runs after the story renders, to interact with it and make assertions |
| `render` | renderer-dependent (e.g. `(args, context: StoryContext) => JSX.Element`) | Preview, Meta, Story | Sets how the story renders from its args; defaults to rendering `component` with the args |
| `subcomponents` | renderer-dependent (e.g. `{ [name: string]: React.ComponentType<any> }`) | Meta | Related components to show in the Controls table, each in its own tab |
| `tags` | `string[]` | Preview, Meta, Story | Built-in and custom tags; a `!` prefix removes a tag a higher level added |
| `title` | `string` | Meta | Where the component appears in the sidebar (levels separated by `/`); must be statically analyzable. Inferred from the story file path if not set |

### Annotation examples

`afterEach` (meta):

```ts filename="Page.stories.ts" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Page } from './Page';

const meta = preview.meta({
  component: Page,
  // 👇 Runs after each story in this file
  async afterEach(context) {
    console.log(`✅ Tested ${context.name} story`);
  },
});

export const Basic = meta.story({
  async play({ canvas }) {
    // ...
  },
});
```
`argTypes` (meta):

```ts filename="Button.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Button } from './Button';

const meta = preview.meta({
  component: Button,
  argTypes: {
    // 👇 All Button stories expect a label arg
    label: {
      control: 'text',
      description: 'Overwritten description',
    },
  },
});
```
`beforeAll` (preview):

```ts filename=".storybook/preview.ts|tsx" renderer="common" language="ts" tabTitle="CSF 4"
// Replace your-framework with the framework you are using (e.g., react-vite, vue3-vite, angular, sveltekit, etc.)
import { definePreview } from '@storybook/your-framework';

import { init } from '../project-bootstrap';

export default definePreview({
  addons: [/* ... */],
  async beforeAll() {
    await init();
  },
});
```
`beforeEach` (meta, with cleanup):

```ts filename="Page.stories.ts" renderer="react" language="ts" tabTitle="CSF 4"
import MockDate from 'mockdate';

import preview from '../.storybook/preview';

import { Page } from './Page';

const meta = preview.meta({
  component: Page,
  // 👇 Set the value of Date for every story in the file
  async beforeEach() {
    MockDate.set('2024-02-14');

    // 👇 Reset the Date after each story
    return () => {
      MockDate.reset();
    };
  },
});

export const Basic = meta.story({
  async play({ canvas }) {
    // ... This will run with the mocked Date
  },
});
```
`decorators` (meta):

```tsx filename="YourComponent.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { YourComponent } from './YourComponent';

const meta = preview.meta({
  component: YourComponent,
  decorators: [
    (Story) => (
      <div style={{ margin: '3em' }}>
        {/* 👇 Decorators in Storybook also accept a function. Replace <Story/> with Story() to enable it  */}
        <Story />
      </div>
    ),
  ],
});
```
`globals` (meta and story):

```ts filename="Button.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Button } from './Button';

const meta = preview.meta({
  component: Button,
  globals: {
    // 👇 Set background value for all component stories
    backgrounds: { value: 'gray', grid: false },
  },
});

export const OnDark = meta.story({
  globals: {
    // 👇 Override background value for this story
    backgrounds: { value: 'dark' },
  },
});
```
`globalTypes` and `initialGlobals` (preview):

```ts filename=".storybook/preview.ts|tsx" renderer="common" language="ts" tabTitle="CSF 4"
// Replace your-framework with the framework you are using (e.g., react-vite, vue3-vite, angular, sveltekit, etc.)
import { definePreview } from '@storybook/your-framework';

export default definePreview({
  addons: [/* ... */],
  globalTypes: {
    theme: {
      description: 'Global theme for components',
      toolbar: {
        // The label to show for this toolbar item
        title: 'Theme',
        icon: 'circlehollow',
        // Array of plain string values or MenuItem shape (see below)
        items: ['light', 'dark'],
        // Change title based on selected value (recommended for consistency with the Storybook UI)
        dynamicTitle: true,
      },
    },
  },
  initialGlobals: {
    theme: 'light',
  },
});
```
`loaders` (story):

```tsx filename="MyComponent.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { TodoItem } from './TodoItem';

/*
 *👇 Render functions are a framework specific feature to allow you control on how the component renders.
 * See https://storybook.js.org/docs/writing-stories/csf
 * to learn how to use render functions.
 */
const meta = preview.meta({
  component: TodoItem,
  render: (args, { loaded: { todo } }) => <TodoItem {...args} {...todo} />,
});

export const Primary = meta.story({
  loaders: [
    async () => ({
      todo: await (await fetch('https://jsonplaceholder.typicode.com/todos/1')).json(),
    }),
  ],
});
```
`parameters` (meta):

```ts filename="Button.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Button } from './Button';

const meta = preview.meta({
  component: Button,
  //👇 Creates specific parameters at the component level
  parameters: {
    backgrounds: {
      options: {},
    },
  },
});
```
`play` (story):

```ts filename="MyComponent.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { MyComponent } from './MyComponent';

const meta = preview.meta({
  component: MyComponent,
});

export const ExampleStory = meta.story({
  play: async ({ canvas, userEvent }) => {
    // Starts querying from the component's root element
    await userEvent.type(canvas.getByTestId('example-element'), 'something');
    await userEvent.click(canvas.getByRole('button'));
  },
});
```
`render` (story):

```tsx filename="MyComponent.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Layout } from './Layout';
import { MyComponent } from './MyComponent';

const meta = preview.meta({
  component: MyComponent,
});

// This story uses a render function to fully control how the component renders.
export const Example = meta.story({
  render: () => (
    <Layout>
      <header>
        <h1>Example</h1>
      </header>
      <article>
        <MyComponent />
      </article>
    </Layout>
  ),
});
```
`subcomponents` (meta):

```tsx filename="List.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import * as React from 'react';

import preview from '../.storybook/preview';

import { List } from './List';
import { ListItem } from './ListItem';

const meta = preview.meta({
  component: List,
  subcomponents: { ListItem }, //👈 Adds the ListItem component as a subcomponent
});

export const Empty = meta.story();

export const OneItem = meta.story({
  render: (args) => (
    <List {...args}>
      <ListItem />
    </List>
  ),
});
```
`tags` (meta and story):

```ts filename="Button.stories.ts" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Button } from './Button';

const meta = preview.meta({
  component: Button,
  /*
   * All stories in this file will have these tags applied:
   * - autodocs
   * - dev (implicit default, inherited from preview)
   * - test (implicit default, inherited from preview)
   */
  tags: ['autodocs'],
});

export const ExperimentalFeatureStory = meta.story({
  /*
   * This particular story will have these tags applied:
   * - experimental
   * - autodocs (inherited from meta)
   * - dev (inherited from meta)
   * - test (inherited from meta)
   */
  tags: ['experimental'],
});
```
`title` (meta):

```ts filename="components/MyComponent/MyComponent.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { MyComponent } from './MyComponent';

const meta = preview.meta({
  /* 👇 The title prop is optional.
   * See https://storybook.js.org/docs/configure/#configure-story-loading
   * to learn how to generate automatic titles
   */
  component: MyComponent,
  title: 'components/MyComponent/MyComponent',
});

export const Basic = meta.story({
  args: {
    something: 'Something else',
  },
});
```
## Notes

- Source: https://storybook.js.org/docs/writing-stories/csf/api (storybookjs/storybook tag v11.1.0, `docs/writing-stories/csf/api.mdx`, retrieved 2026-12-23). Replaces the v10 `api/csf-next` page (CSF Next, preview), now stable as CSF 4. This API reference documents CSF 4 only; earlier versions are in the Storybook 10 docs (tag v10.6.7, `docs/api/csf/index.mdx`).
- Examples above are the React CSF 4 variants of the official snippets (`docs/_snippets/`); the official page shows the same code for Angular, Vue, Web Components, Svelte, and SolidJS where applicable. The `beforeAll` and `globalTypes` preview examples are the renderer-common CSF 4 variants.
- Corrected from the official docs: the official page types `initialGlobals` as `{ [globalName: string]: { [key: string]: string } }`, which does not accept the page's own `initialGlobals: { theme: 'light' }` example. The type above uses `Value` as for `globals` (depends on the `globalTypes` definition).
- Adapted from the official docs: the `<Story>.test` snippet imports `expect` from `storybook/test` instead of `@storybook/test`, which was merged into `storybook/test` in Storybook 9 (see `csf-upgrade.md`).
- `<Story>.test` is experimental and requires the `experimentalTestSyntax` feature flag (see [main config features](../api/main-config/features.md)).
- The `.storybook/main` config is covered in [main-config](../api/main-config/README.md); `ArgTypes` in [ArgTypes](../api/arg-types.md).

## Related

- [CSF](./csf.md)
- [Upgrade to CSF 4](./csf-upgrade.md)
- [Args](./args.md)
- [Decorators](./decorators.md)
- [Parameters](./parameters.md)
- [Loaders](./loaders.md)
- [Play Function](./play-function.md)
- [Tags](./tags.md)
- [Multiple Components](./multiple-components.md)
- [README](./README.md)
