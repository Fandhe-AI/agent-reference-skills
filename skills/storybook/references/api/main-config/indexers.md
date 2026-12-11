# indexers

Customizes how Storybook discovers and parses story files, enabling custom story formats.

## Type

```typescript
// Config key is `experimental_indexers`
type experimental_indexers = (existingIndexers: Indexer[]) => Promise<Indexer[]>

type Indexer = {
  test: RegExp;
  createIndex: (fileName: string, options: IndexerOptions) => Promise<IndexInput[]>;
}

type IndexerOptions = {
  makeTitle: (userTitle?: string) => string;
}

type IndexInput = {
  exportName: string;          // required
  type: 'story';               // required
  importPath?: string;         // default: fileName
  subtype?: 'story' | 'test'; // default: 'story'
  rawComponentPath?: string;
  metaId?: string;
  metaTags?: string[];     // default: the `tags` of the first entry of the file
  name?: string;
  tags?: string[];
  title?: string;
  __id?: string;
}
```

## Usage

```typescript
// .storybook/main.ts
import type { StorybookConfig, Indexer } from '@storybook/your-framework';

const customIndexer: Indexer = {
  test: /\.custom-stories\.[tj]sx?$/,
  createIndex: async (fileName, { makeTitle }) => {
    return [{
      type: 'story',
      title: makeTitle('MyComponent'),
      importPath: fileName,
      exportName: 'Default',
    }];
  },
};

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.stories.*', '../src/**/*.custom-stories.*'],
  experimental_indexers: async (existingIndexers) => [
    ...existingIndexers,
    customIndexer,
  ],
};

export default config;
```

## Notes

- **Experimental**: use the `experimental_indexers` key (not `indexers`) in config
- Files matching your indexer's pattern must also be included in the `stories` array
- Always use `makeTitle()` for consistent sidebar title formatting
- Custom `importPath` values are only supported in Vite; Webpack requires direct CSF transpilation
- `metaTags` is the tags of the meta (or default export) alone, before any story adds or removes tags. It is optional only for backward compatibility with existing indexers; set it (a future major version will require it). The docs entries of a file (the autodocs page and MDX pages attached to it) take their tags from it, so set it to the same value on every entry of a file. If your indexer changes the `tags` of the inputs it gets from `loadCsf`, change `metaTags` the same way when the change applies to the whole file
- For a story entry, `tags` are the tags of the meta followed by the tags of the story (Storybook adds the project tags itself). Put the meta tags first, so that a story can remove a meta tag with `!`
- If `metaId` is specified, the meta (or default export) in the CSF file must have a corresponding `id` property
- For Svelte template syntax, see the Svelte CSF indexer built into the Svelte frameworks (Storybook 11) rather than `@storybook/addon-svelte-csf`; the `addon-svelte-csf-to-core` automigration replaces the addon with imports from your Svelte framework
- Custom source formats typically need builder-level transpilation (Vite/Webpack plugin) to convert to CSF
- Source: https://storybook.js.org/docs/api/main-config/main-config-indexers (Storybook v11.0.3, retrieved 2026-12-10)

## Related

- [stories.md](./stories.md)
