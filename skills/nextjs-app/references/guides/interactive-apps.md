# Interactive Apps

Build responsive interactions in Next.js with `<Suspense>` streaming, `useOptimistic`/`useTransition` for instant feedback, `useActionState` for form lifecycle, and cached reads with `updateTag` for repeat-navigation performance.

## Signature / Usage

```tsx filename="features/task/components/task-card.tsx"
'use client'
import { useOptimistic, useTransition } from 'react'

export function TaskCard({ id, priority }) {
  const [optimisticPriority, setOptimisticPriority] = useOptimistic(priority)
  const [, startTransition] = useTransition()

  function handlePriority() {
    startTransition(async () => {
      setOptimisticPriority(next(optimisticPriority))
      await cyclePriority(id)
    })
  }

  return <button onClick={handlePriority}>{optimisticPriority}</button>
}
```

```tsx filename="features/task/components/create-task-modal.tsx"
'use client'

import { useActionState, startTransition, useState } from 'react'
import { toast } from 'sonner'
import { createTask } from '@/features/task/task-actions'

export function CreateTaskModal() {
  const [isOpen, setIsOpen] = useState(false)

  function taskCreatedAction() {
    setIsOpen(false)
    toast.success('Task created')
  }

  return (
    <Dialog open={isOpen} onOpenChange={setIsOpen}>
      <CreateTaskForm successAction={taskCreatedAction} />
    </Dialog>
  )
}

function CreateTaskForm({ successAction }) {
  const [state, formAction, isPending] = useActionState(
    async (_prev, formData) => {
      const result = await createTask(formData)
      if (!result.success) return result

      startTransition(successAction)
      return null
    },
    null
  )
  const titleError = state?.errors.title?.[0]

  return (
    <form action={formAction}>
      <input
        name="title"
        placeholder="Task title..."
        defaultValue={state?.values.title}
        aria-required="true"
        aria-invalid={titleError ? true : undefined}
      />
      {titleError && <p role="alert">{titleError}</p>}
      <input
        name="description"
        placeholder="Describe the task..."
        defaultValue={state?.values.description}
      />
      <button type="submit" disabled={isPending}>
        {isPending ? 'Creating...' : 'Create Task'}
      </button>
    </form>
  )
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `<Suspense fallback={...}>` | React API | Streams slow reads in without blocking the rest of the page |
| `useOptimistic(initial, reducer?)` | React hook | Renders a value in place of a stale prop while a transition is pending; reverts to fresh server data once resolved |
| `useTransition()` | React hook | Runs a Server Function as a transition, providing `isPending` and forwarding thrown errors to the nearest error boundary |
| `useActionState(action, initialState)` | React hook | Manages a form's pending state and returned state (field values, errors) together |
| `data-pending` attribute | convention | Exposes a component's pending state via CSS so ancestors can style (e.g. Tailwind `has-data-pending:`) without lifting state |
| `refresh()` (`next/cache`) | function | Reruns dynamic work after a mutation without touching cached entries |
| `updateTag(tag)` (`next/cache`) | function | Invalidates cached reads tagged with `cacheTag()`, replacing `refresh()` for cacheable data |

## Notes

- `useState` setters are deferred inside a transition; use `useOptimistic` setters or direct DOM calls (e.g. `formRef.current?.reset()`) for updates that must apply on the current frame.
- Post-`await` state updates inside a Server Function call are not automatically part of the transition — wrap them in `startTransition` (documented React limitation, e.g. closing a dialog in sync with a board update).
- `group-has-data-pending:`/`has-data-pending:` compile to CSS `:has()`, which is cheap for low-frequency toggles but should be avoided as a broad anchor on high-frequency interactions like dragging.
- Prefetching the destination: under Partial Prefetching (Next.js 16.3 and later) `<Link>` prefetches the destination's App Shell, which excludes URL data (`params`, `searchParams`); opt a link into per-link prefetching with `prefetch={true}` to resolve that URL data ahead of the click (see the Optimizing prefetching guide, `optimizing-prefetching.md`). Cached reads make the prefetched output reusable and tag-invalidatable in the Client Cache; dynamic reads can also resolve before the click, but each prefetch can do real server work.
- For direct browser fetching, providing initial data from a Server Component and client cache coordination, see the Client-side data fetching guide (`client-side-data-fetching.md`); for a shared-reducer `useOptimistic` example see the Single-page applications guide (`single-page-applications.md`).
- Step 8 (caching reusable reads + `prefetch={true}` per-link prefetching) requires Cache Components (`cacheComponents: true`), introduced in Next.js 16; without it, see Caching without Cache Components.
- These patterns improve Core Web Vitals: streaming lowers FCP/LCP, optimistic UI/transitions lower INP, and prefetching makes destination-page metrics near-instant — but don't replace shipping less client JS.
- Form lifecycle (v16.5.3 guide; replaces the earlier `key`-based reset): validate in the Server Function and return `{ success: false, values, errors }`; each input reads `state.values` through `defaultValue` because React resets uncontrolled fields after the action completes. Render the form in its own component inside the dialog so that closing the dialog discards the action state, and pass a `successAction` prop that runs inside `startTransition` (close the dialog, show the toast).
- The example above expects a `Dialog` component with `open` / `onOpenChange` that unmounts its content on close, a `createTask` Server Function that returns the shape above, and the `sonner` package for `toast` (install it, or substitute your own notification).
- Source: https://nextjs.org/docs/app/guides/interactive-apps (v16.5.3)

## Related

- [Streaming](./streaming.md)
- [Optimizing prefetching](./optimizing-prefetching.md) (the former Runtime Prefetching guide is [runtime-prefetching.md](./runtime-prefetching.md))
- [View Transitions](./view-transitions.md)
