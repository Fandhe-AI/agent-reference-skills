# Storybook for Svelte with Vite

`@storybook/svelte-vite` is the Storybook framework for Svelte applications built with Vite.

## Signature / Usage

```bash
npm install --save-dev @storybook/svelte-vite
```

```ts
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/svelte-vite';

const config: StorybookConfig = {
  // ...
  framework: '@storybook/svelte-vite', // 👈 Add this
};

export default config;
```

Native Svelte stories via the built-in Svelte CSF (Storybook 11 ships it with the Svelte frameworks; `defineMeta` is imported from the framework package, not `@storybook/addon-svelte-csf`):

```svelte
<script module>
  // Replace your-framework with svelte-vite or sveltekit
  import { defineMeta } from '@storybook/your-framework';

  import MyComponent from './MyComponent.svelte';

  const { Story } = defineMeta({
    component: MyComponent,
  });
</script>

<Story name="Default" args={{ exampleProperty: true }}>
  {#snippet template(args)}
    <MyComponent {...args}>Reactive component</MyComponent>
  {/snippet}
</Story>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `builder` | `Record<string, any>` | Options for the framework's builder (Vite builder docs). |
| `docgen` | `boolean` (default `true`) | Turns builder docgen on or off. Builder docgen is used only when `features.docgenServer` is off (server-side docgen is on by default); it is deprecated and will be removed in Storybook 12. Turning docgen off completely needs both `docgenServer: false` and `docgen: false`. |

## Notes

- Requirements: Svelte ≥ 5, Vite ≥ 6.3.
- Svelte CSF is built in to the Svelte frameworks in Storybook 11; the community `@storybook/addon-svelte-csf` addon (and its `legacyTemplate` option and the "Upgrade to Svelte CSF addon v5" guide) is no longer documented. Migrate with the `addon-svelte-csf-to-core` automigration. Svelte CSF supports only stories defined with `defineMeta` (Svelte CSF 3) or `preview.meta` (Svelte CSF 4); `<Meta>`, `<Template>`, `let:args`, and the `id` / `autodocs` / `source` props on `<Story>` must be migrated by hand (use `tags` instead of `autodocs`). A stories file needing a preprocessor outside `<style>` (e.g. TypeScript enums) must move that code to a separate module.
- Component documentation (Storybook 11): server-side docgen reads Svelte props with `svelte2tsx` and `typescript` 5.9 or 6 (JSDoc in JavaScript projects); it also improves skill output. Projects on TypeScript 7 get no docgen (both docgen paths need TypeScript 5.9 or 6). Builder docgen needs `features.docgenServer: false` and is deprecated.
- Disabling docgen completely (both `docgenServer` and `docgen`) improves build performance but argTypes are no longer inferred, so Controls and docs need manually defined `argTypes`.
- Source inconsistency: this page says projects on TypeScript 7 get no docgen, while the TypeScript configuration page and `MIGRATION.md` (Storybook 11.1.0, https://github.com/storybookjs/storybook/blob/v11.1.0/MIGRATION.md) say Svelte projects can use TypeScript 7.1 with `@sveltejs/ts-content-mapper` (see [TypeScript](../../configure/typescript.md)).
- Source: https://storybook.js.org/docs/get-started/frameworks/svelte-vite (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [sveltekit](./sveltekit.md)
