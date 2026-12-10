# ArgTypes

Specify arg behavior, constrain acceptable values, and configure the Controls panel and documentation.

## Overview

ArgTypes can be defined at three levels: **story**, **component** (meta), or **project** (preview.ts). Storybook automatically infers argTypes from the component using framework-specific tools (server-side docgen for React, Vue, Angular (Vite), and others; compodoc for Angular (Webpack); custom-element.json for Web Components; YUI doc for Ember). Manually specified values override inferred ones.

## Signature / Usage

```typescript
const meta = {
  component: Button,
  argTypes: {
    variant: {
      control: 'select',
      options: ['primary', 'secondary', 'danger'],
      description: 'Visual style of the button',
      table: { category: 'Appearance' },
    },
    onClick: { action: 'clicked' },
    disabled: { control: 'boolean' },
  },
} satisfies Meta<typeof Button>;
```

## Properties

### `control`

Configures the Controls panel UI. Can be a string shorthand or an object.

| Value | Renders |
|-------|---------|
| `'boolean'` | Toggle |
| `'number'` | Number input |
| `'range'` | Slider |
| `'text'` | Text input |
| `'color'` | Color picker |
| `'date'` | Date picker |
| `'select'` | Select dropdown |
| `'multi-select'` | Multi-select |
| `'radio'` | Radio buttons |
| `'inline-radio'` | Inline radio buttons |
| `'check'` | Checkboxes |
| `'inline-check'` | Inline checkboxes |
| `'object'` | JSON editor |
| `'file'` | File upload |
| `false` | Disable control |

Object form options: `type`, `accept` (MIME types), `labels`, `min`, `max`, `step`, `presetColors`

### `description`

`string` — Describes the arg's purpose in the docs panel.

### `if`

Conditionally renders the control based on another arg or global value.

```typescript
argTypes: {
  secondaryLabel: {
    if: { arg: 'variant', eq: 'secondary' },
  },
}
```

| Sub-field | Type | Description |
|-----------|------|-------------|
| `arg` | string | Watch this arg name |
| `global` | string | Watch this global name |
| `eq` | any | Show when value equals |
| `neq` | any | Show when value does not equal |
| `exists` | boolean | Show when arg exists (or not) |
| `truthy` | boolean | Show when arg is truthy (or falsy) |

### `mapping`

Maps string option keys to actual values (useful for non-primitive types like JSX elements).

```typescript
argTypes: {
  icon: {
    options: ['home', 'settings'],
    mapping: { home: <HomeIcon />, settings: <SettingsIcon /> },
  },
}
```

### `name`

`string` — Overrides the displayed argType name. Use cautiously to avoid confusion with actual prop names.

### `options`

`any[]` — Array of allowed values. Used with `control` to determine the appropriate UI widget.

### `table`

Documentation metadata for the Args table.

| Sub-field | Type | Description |
|-----------|------|-------------|
| `category` | string | Group label |
| `subcategory` | string | Nested group label |
| `defaultValue` | `{ summary, detail }` | Documented default value |
| `disable` | boolean | Hide from tables |
| `type` | `{ summary, detail }` | Documented type information |
| `readonly` | boolean | Mark as read-only |

### `type`

Semantic type using `SBType` structure.

- Scalars: `'boolean' | 'string' | 'number' | 'function' | 'symbol'`
- Collections: `array`, `object`, `enum`, `union`, `intersection`

## Notes

- Top-level `argTypes.<name>.defaultValue` is removed in Storybook 11 (documented as deprecated in 10.x); define defaults in `args`. The `argtypes-default-value` automigration deletes it (it has not set an arg's value since Storybook 7). `table.defaultValue` (documentation only) is unchanged
- Story-level argTypes override component-level which override project-level
- If an arg has no `type`, no control is inferred. For `function` and `symbol` types, no control is inferred unless the arg's name matches `parameters.controls.matchers.date`
- Static analysis tool per framework (Storybook 11): React reads your TypeScript sources on the Storybook server with React Component Meta, or `react-docgen` / `react-docgen-typescript` if you turn the server off; Vue uses `vue-component-meta` on the server, or the configured builder-based parser if you turn the server off; Angular (Vite) reads your TypeScript sources on the server, or Compodoc if you turn that off; Angular (Webpack) uses Compodoc; Web Components use `custom-element.json`; Ember uses YUI doc
- Server-side docgen is the [`docgenServer`](./main-config/features.md) feature, on by default in Storybook 11 and replacing React's `typescript.reactDocgen` and Vue's `framework.options.docgen` (see the Storybook 11 migration guide). Builder docgen is deprecated and will be removed in Storybook 12
- Angular: on `@storybook/angular-vite` component members are read on the Storybook server from your TypeScript sources. The framework option `propsTable` (`'all' | 'api' | 'inputs'`, default `'api'`) controls which members the props table renders. The Webpack-based `@storybook/angular` always uses Compodoc
- Source: https://storybook.js.org/docs/api/arg-types (Storybook v11.0.3, retrieved 2026-12-10) and https://storybook.js.org/docs/releases/migration-guide

## Related

- [CSF](../writing-stories/csf.md)
- [Parameters](./parameters.md)
