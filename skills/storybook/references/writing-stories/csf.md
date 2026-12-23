# Component Story Format (CSF)

The way to write stories in Storybook: a standardized, type-safe approach to defining component metadata and story behavior. This page covers CSF 4; the factory-function API is in [CSF API](./csf-api.md) and the migration steps in [Upgrade to CSF 4](./csf-upgrade.md).

## Signature / Usage

CSF 4 is supported in React, Vue, Angular, Web Components, Svelte, and SolidJS projects. There are two types of files:

- **Preview file**: global configuration for stories (decorators, parameters, addons). Typically `.storybook/preview.js|jsx|ts|tsx`.
- **Story files**: component metadata and story definitions (`.stories.js|jsx`, `.stories.ts|tsx`, or `.stories.svelte`; Svelte projects use `.stories.svelte`).

### Preview file

The preview file contains the configuration for every story in the project (addons, decorators, parameters, and other annotations). It is created with `definePreview` and must default export the `preview` object. Most annotations defined here can be overridden in story files.

```ts filename=".storybook/preview.ts|tsx" renderer="common" language="ts" tabTitle="CSF 4"
// Replace your-framework with the framework you are using (e.g., react-vite, vue3-vite, angular, sveltekit, etc.)
import { definePreview } from '@storybook/your-framework';

export default definePreview({
  addons: [/* ... */],
  parameters: {
    backgrounds: {
      options: {
        light: { name: 'Light', value: '#fff' },
        dark: { name: 'Dark', value: '#333' },
      },
    },
  },
});
```
### Meta

The `meta` object specifies the component that the stories are for, plus annotations that apply to all stories in the file and override those from the preview file. With CSF 4 it is created with `preview.meta` and does not need to be exported (CSF 3 and earlier require the default export of `meta`).

### Stories

Each story is a named export, created with `meta.story`. Story-level annotations (`args`, `decorators`, `parameters`, ...) override those of the meta and the preview file. Type safety is inherited from the meta.

```ts filename="Button.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Button } from './Button';

const meta = preview.meta({
  component: Button,
});

export const Primary = meta.story({
  args: {
    primary: true,
    label: 'Button',
  },
});
```
By default Storybook renders the `component` of the meta and passes the story's `args` as props or attributes. Use a [custom `render` function](#custom-render-functions) to change this.

### Story configuration

Common annotations: `args`, `parameters`, `decorators`, `play`, `tags` (see [CSF API](./csf-api.md#annotations)). Nearly all annotations can be defined at the preview level (all stories), the meta level (all stories of the component), or the story level; story overrides or merges with meta, which overrides or merges with preview.

### Story names

Exported identifiers are converted to "start case" (similar to Lodash `startCase`):

| Identifier | Transformation |
| --- | --- |
| name | Name |
| someName | Some Name |
| someNAME | Some NAME |
| some_custom_NAME | Some Custom NAME |
| someName1234 | Some Name 1 2 3 4 |

Start export names with a capital letter. Use the `name` property to customize the display name, for example for reserved keywords like "default", special characters like emoji, or different spacing/capitalization. It also lets you keep the story ID stable while changing how it is displayed. Not applicable to Svelte CSF (use the `name` attribute of `Story`).

```tsx filename="MyComponent.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { MyComponent } from './MyComponent';

const meta = preview.meta({
  component: MyComponent,
});

export const Simple = meta.story({
  name: 'So simple!',
  // ...
});
```
### Custom render functions

`render` gives additional control over how a story renders. `args` are the first argument. A `render` function can be set at the meta level (all stories) or per story.

```tsx filename="Button.stories.tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Alert } from './Alert';
import { Button } from './Button';

const meta = preview.meta({
  component: Button,
  render: (args) => (
    <Alert>
      Alert text
      <Button {...args} />
    </Alert>
  ),
});

export const DefaultInAlert = meta.story({
  args: {
    label: 'Button',
  },
});

export const PrimaryInAlert = meta.story({
  args: {
    primary: true,
    label: 'Button',
  },
});
```
```tsx filename="Button.stories.tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { Alert } from './Alert';
import { Button } from './Button';

const meta = preview.meta({
  component: Button,
});

export const PrimaryInAlert = meta.story({
  args: {
    primary: true,
    label: 'Button',
  },
  render: (args) => (
    <Alert>
      Alert text
      <Button {...args} />
    </Alert>
  ),
});
```
In Svelte CSF, use a custom `template` snippet instead of `render`.

### Non-story exports

To export a mixture of stories and non-stories (for example mocked data), use `includeStories` and `excludeStories` in the meta (an array of strings or a regular expression). Not applicable to Svelte CSF.

```tsx filename="MyComponent.stories.ts|tsx" renderer="react" language="ts" tabTitle="CSF 4"
import preview from '../.storybook/preview';

import { MyComponent } from './MyComponent';

import someData from './data.json';

const meta = preview.meta({
  component: MyComponent,
  includeStories: ['SimpleStory', 'ComplexStory'], // 👈 Storybook loads these stories
  excludeStories: /.*Data$/, // 👈 Storybook ignores anything that contains Data
});

export const simpleData = { foo: 1, bar: 'baz' };
export const complexData = { foo: 1, foobar: { bar: 'baz', baz: someData } };

export const SimpleStory = meta.story({
  args: {
    data: simpleData,
  },
});

export const ComplexStory = meta.story({
  args: {
    data: complexData,
  },
});
```
Equivalent options: `includeStories: /^[A-Z]/` (recommended with UpperCamelCase story exports), `includeStories: /.*Story$/`, `includeStories: ['SimpleStory', 'ComplexStory']`, `excludeStories: /^[a-z]/`, `excludeStories: /.*Data$/`, `excludeStories: ['simpleData', 'complexData']`.

### Absolute preview imports (subpath imports)

Absolute imports of the preview file do not break when story files move. Configure Node.js subpath imports in `package.json` (or [configure an alias in your builder](./mocking-modules.md)):

```json title="package.json"
{
  "imports": {
    "#*": ["./*", "./*.ts", "./*.tsx"]
  }
}
```

```ts
// ✅ Absolute imports won't break if you move story files around
import preview from '#.storybook/preview';

// ❌ Relative imports can break if you move story files around
import preview from '../../../.storybook/preview';
```

## Notes

- Source: https://storybook.js.org/docs/writing-stories/csf (storybookjs/storybook tag v11.1.0, `docs/writing-stories/csf/index.mdx`, retrieved 2026-12-23). In v10.6 this page lived at `docs/api/csf/index.mdx` (`/docs/api/csf`); in v11 it moved to `writing-stories/csf` and documents CSF 4 only.
- Earlier formats (CSF 1, 2, 3) are documented in the Storybook 10 docs (tag v10.6.7, `docs/api/csf/index.mdx`; CSF 2: Storybook 6.5 docs). Storybook continues to support CSF 1, 2, and 3 and none of them is deprecated, but the v11 code samples carry the warning "CSF versions 1, 2, and 3 will be removed in a future version of Storybook". Older formats can be used while CSF 4 is in use, as long as they are not mixed in the same file.
- Custom arg types: use `preview.type` (all stories of a file) or `meta.type` (a single story); see [CSF API](./csf-api.md#previewtypemeta).
- Doc blocks used to reference stories in MDX support CSF 4 with no changes.
- This page is the CSF 4 reference only; v10 pages `api/csf.md` (CSF 3 reference) and `api/csf-next.md` (CSF Next preview) were removed from this skill because the v11 docs no longer have them. CSF 4 here is the former "CSF Next" (CSF Factories), now stable.
- For CSF with Svelte (`defineMeta` from the Svelte CSF addon), v11 ships Svelte CSF with the Svelte frameworks: `import { defineMeta } from '@storybook/your-framework'` (replace `your-framework`, e.g. `sveltekit`, `svelte-vite`) replaces `@storybook/addon-svelte-csf`.

## Related

- [CSF API](./csf-api.md)
- [Upgrade to CSF 4](./csf-upgrade.md)
- [Args](./args.md)
- [Decorators](./decorators.md)
- [TypeScript](./typescript.md)
- [README](./README.md)
