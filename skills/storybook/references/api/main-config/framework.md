# framework

Required. Configures Storybook based on your UI framework, determining the rendering engine and build tooling.

## Type

```typescript
type FrameworkConfig = FrameworkName | {
  name: FrameworkName;
  options?: FrameworkOptions;
}

// FrameworkName: string (e.g. '@storybook/react-vite', '@storybook/nextjs')
// FrameworkOptions: Record<string, any>
```

## Usage

```typescript
// .storybook/main.ts
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  framework: {
    name: '@storybook/your-framework',
    options: {},
  },
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
});
```

## Options

| Name | Type | Description |
|------|------|-------------|
| `name` | `string` | Framework package identifier (e.g. `'@storybook/react-vite'`) |
| `options` | `Record<string, any>` | Framework-specific configuration parameters |
| `options.builder` | `Record<string, any>` | Configures the underlying build tool (Vite or Webpack) |

## Notes

- This field is **required** in every `.storybook/main.ts`
- Available options vary significantly by framework; consult framework-specific docs
- The Storybook 10.x example used `options: { legacyRootApi: true }`; that React option is removed in Storybook 11 (the upgrade stops until you delete `framework.options.legacyRootApi`, per the migration guide)
- Source: https://storybook.js.org/docs/api/main-config/main-config-framework (Storybook v11.0.3, retrieved 2026-12-10)
- `framework.options.builder` is preferred over the legacy `core.builder.options`

## Related

- [core.md](./core.md)
- [vite-final.md](./vite-final.md)
- [webpack-final.md](./webpack-final.md)
