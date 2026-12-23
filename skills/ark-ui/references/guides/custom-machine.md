# Custom Machines

Build your own Zag.js machine and use it like any Ark UI component. Wrap it with the same helpers Ark uses (the `ark` factory, `createContext` and `mergeProps`); the result supports `asChild`, styling through data attributes and composition with other Ark components. The official guide builds a counter that responds to the arrow keys, with decrement and increment buttons that stop at a min and max.

## Signature / Usage

### Installation

```bash
npm install @zag-js/core @zag-js/anatomy @zag-js/types @zag-js/react
```

Replace `@zag-js/react` with `@zag-js/solid`, `@zag-js/vue` or `@zag-js/svelte` for other frameworks.

### Create the machine

The machine holds the state and logic, and `connect` turns it into props for each part. It does not depend on a framework, so this file (`counter.machine.ts`) is the same for React, Solid, Vue and Svelte.

```ts
import { createAnatomy } from '@zag-js/anatomy'
import { createMachine, type EventObject, type Service } from '@zag-js/core'
import type { NormalizeProps, PropTypes, RequiredBy } from '@zag-js/types'

export const anatomy = createAnatomy('counter').parts('root', 'decrement', 'value', 'increment')
const parts = anatomy.build()

export interface CounterProps {
  id: string
  defaultValue?: number | undefined
  min?: number | undefined
  max?: number | undefined
  onValueChange?: ((details: { value: number }) => void) | undefined
}

interface CounterSchema {
  props: RequiredBy<CounterProps, 'defaultValue' | 'min' | 'max'>
  context: { value: number }
  state: 'idle' | 'focused'
  event: EventObject
  action: 'increment' | 'decrement'
  guard: 'canIncrement' | 'canDecrement'
}

export const machine = createMachine<CounterSchema>({
  props: ({ props }) => ({ defaultValue: 0, min: 0, max: 10, ...props }),
  initialState: () => 'idle',
  context: ({ prop, bindable }) => ({
    value: bindable(() => ({
      defaultValue: prop('defaultValue'),
      onChange: (value) => prop('onValueChange')?.({ value }),
    })),
  }),
  on: {
    INCREMENT: { guard: 'canIncrement', actions: ['increment'] },
    DECREMENT: { guard: 'canDecrement', actions: ['decrement'] },
  },
  states: {
    idle: { on: { FOCUS: { target: 'focused' } } },
    focused: { on: { BLUR: { target: 'idle' } } },
  },
  implementations: {
    guards: {
      canIncrement: ({ context, prop }) => context.get('value') < prop('max'),
      canDecrement: ({ context, prop }) => context.get('value') > prop('min'),
    },
    actions: {
      increment: ({ context }) => context.set('value', (value) => value + 1),
      decrement: ({ context }) => context.set('value', (value) => value - 1),
    },
  },
})

export function connect<T extends PropTypes>(service: Service<CounterSchema>, normalize: NormalizeProps<T>) {
  const { state, context, prop, send } = service
  const value = context.get('value')

  return {
    value,
    focused: state.matches('focused'),
    increment: () => send({ type: 'INCREMENT' }),
    decrement: () => send({ type: 'DECREMENT' }),
    getRootProps() {
      return normalize.element({ ...parts.root.attrs, role: 'group' })
    },
    getDecrementProps() {
      return normalize.button({
        ...parts.decrement.attrs,
        type: 'button',
        tabIndex: -1,
        'aria-label': 'Decrease',
        disabled: value <= prop('min'),
        onClick: () => send({ type: 'DECREMENT' }),
      })
    },
    getValueProps() {
      return normalize.element({
        ...parts.value.attrs,
        role: 'spinbutton',
        tabIndex: 0,
        'aria-valuenow': value,
        'aria-valuemin': prop('min'),
        'aria-valuemax': prop('max'),
        'data-focus': state.matches('focused') ? '' : undefined,
        onFocus: () => send({ type: 'FOCUS' }),
        onBlur: () => send({ type: 'BLUR' }),
        onKeyDown(event) {
          if (event.key === 'ArrowUp') send({ type: 'INCREMENT' })
          else if (event.key === 'ArrowDown') send({ type: 'DECREMENT' })
          else return
          event.preventDefault()
        },
      })
    },
    getIncrementProps() {
      return normalize.button({
        ...parts.increment.attrs,
        type: 'button',
        tabIndex: -1,
        'aria-label': 'Increase',
        disabled: value >= prop('max'),
        onClick: () => send({ type: 'INCREMENT' }),
      })
    },
  }
}

export type CounterApi = ReturnType<typeof connect>
```

### Wrap it in Ark (React)

The `Root` runs the machine and shares the API through context. Each part reads the API and spreads its props onto an `ark` element with `mergeProps`, so user props and handlers merge with the machine's instead of replacing them. `counter.tsx`:

```tsx
import { type Optional, createContext, mergeProps } from '@ark-ui/react'
import { type HTMLProps, type PolymorphicProps, ark } from '@ark-ui/react/factory'
import { normalizeProps, useMachine } from '@zag-js/react'
import { forwardRef, useId } from 'react'
import * as counter from './counter.machine'

const [CounterProvider, useCounterContext] = createContext<counter.CounterApi>({ name: 'CounterContext' })

export interface RootProps
  extends Omit<HTMLProps<'div'>, 'defaultValue' | 'id'>, PolymorphicProps, Optional<counter.CounterProps, 'id'> {}

export const Root = forwardRef<HTMLDivElement, RootProps>((props, ref) => {
  const { id, defaultValue, min, max, onValueChange, ...rest } = props
  const generatedId = useId()
  const service = useMachine(counter.machine, { defaultValue, min, max, onValueChange, id: id ?? generatedId })
  const api = counter.connect(service, normalizeProps)

  return (
    <CounterProvider value={api}>
      <ark.div {...mergeProps(api.getRootProps(), rest)} ref={ref} />
    </CounterProvider>
  )
})

export const Decrement = forwardRef<HTMLButtonElement, HTMLProps<'button'> & PolymorphicProps>((props, ref) => {
  const api = useCounterContext()
  return <ark.button {...mergeProps(api.getDecrementProps(), props)} ref={ref} />
})

export const Increment = forwardRef<HTMLButtonElement, HTMLProps<'button'> & PolymorphicProps>((props, ref) => {
  const api = useCounterContext()
  return <ark.button {...mergeProps(api.getIncrementProps(), props)} ref={ref} />
})

export const Value = forwardRef<HTMLSpanElement, HTMLProps<'span'> & PolymorphicProps>((props, ref) => {
  const api = useCounterContext()
  return (
    <ark.span {...mergeProps(api.getValueProps(), props)} ref={ref}>
      {props.children ?? api.value}
    </ark.span>
  )
})

export { useCounterContext }
```

### Demo

`demo.tsx`:

```tsx
import * as Counter from './counter'

export const Demo = () => (
  <Counter.Root defaultValue={2} min={1} max={5} onValueChange={(details) => console.log(details.value)}>
    <Counter.Decrement>-</Counter.Decrement>
    <Counter.Value aria-label="Quantity" />
    <Counter.Increment>+</Counter.Increment>
  </Counter.Root>
)
```

## Notes

- Use the same version for the `@zag-js/*` packages as the `@zag-js/*` dependencies of your Ark UI package so only one copy ships (1.49.2 for 5.40.3).
- The counter value has no visible label, so the example passes `aria-label`.
- Solid: the adapter is `@zag-js/solid` (which also provides `mergeProps`), and the context holds an `Accessor` of the API created with `createMemo`.
- Vue: the adapter is `@zag-js/vue`; a `use-counter.ts` composable creates the API and context, and each part is a `.vue` file. Declare props, including `asChild`, in the component file, since `defineProps` cannot always resolve types extended from other packages.
- Svelte: the adapter is `@zag-js/svelte`; the root uses `$props.id()` for the generated id and the context holds a function that returns the API. Full Solid / Vue / Svelte code is on the official page.
- Learning to write a machine: [Building Machines](https://zagjs.com/guides/building-machines). Pitfalls for any wrapped machine (generated ids, `RequiredBy` defaults, framework quirks): [Common Pitfalls](https://zagjs.com/guides/building-machines#common-pitfalls).
- Source: https://ark-ui.com/docs/guides/custom-machine (Ark UI @ark-ui/react 5.40.3, fetched 2026-12-23)

## Related

- [Composition](./composition.md)
- [Component State](./component-state.md)
- [Styling](./styling.md)
