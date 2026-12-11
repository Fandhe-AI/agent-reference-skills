# Preserving UI State

With Cache Components enabled, Next.js hides pages on navigation using React's `<Activity>` component instead of unmounting them, preserving both React state and DOM state (form drafts, scroll position, video playback) across up to 3 routes.

## Signature / Usage

```tsx
'use client'
import { useState, useLayoutEffect } from 'react'

function SettingsDropdown() {
  const [isOpen, setIsOpen] = useState(false)

  // Reset transient state when Activity hides this component
  useLayoutEffect(() => {
    return () => setIsOpen(false)
  }, [])

  return <button onClick={() => setIsOpen((o) => !o)}>Options</button>
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `<Activity mode="visible" \| "hidden">` | React component | Hides content with `display: none` while keeping it mounted; used directly for tabs, expandable panels, etc. |
| `useRouter().bfcacheId` | `string` | Migration-only React `key` value that resets an entire subtree on push/replace while still restoring state on browser back/forward |

## Notes

- Requires `cacheComponents: true` in `next.config`.
- Beyond 3 preserved routes, the oldest is evicted and re-renders fresh.
- Use `useLayoutEffect` cleanup (runs synchronously before hiding) to reset transient state like open dropdowns or stale status messages. Whether to preserve or reset a piece of state depends on how people use the UI.
- Native popovers keep open state in the DOM: call `hidePopover()` in a `useLayoutEffect` cleanup (capture `popoverRef.current` first). Hidden pages stay in the DOM, so a hard-coded ID reused across pages can attach a button to the wrong popover; use `useId` for popover IDs, label / `aria-describedby` / `form` attribute IDs, and give radio groups without separate forms per-instance group names.
- Dialogs: Activity preserves open/closed state, and when it shows the component again React re-runs its Effects (including init logic such as focusing an input). To reset on hide use a `useLayoutEffect` cleanup (for controlled dialogs, including portals, reset the state in the owning component); for native dialogs opened with `showModal()` call `dialog?.close()` in the cleanup.
- To open a dialog from a URL, derive its state from a search parameter (e.g. `?edit=true`). Keep the trigger button outside the `<Suspense fallback={null}>` boundary that wraps the component calling `useSearchParams()` so it can prerender; omit the boundary if a parent already provides one. Returning through a link without `?edit=true` closes the dialog; browser back/forward restores the URL for that history entry, so a `?edit=true` entry opens it again.
- To reset uncontrolled form fields on hide, use a stable (module-level) callback ref that returns `() => form?.reset()`; `form.reset()` does not reset React state, so reset controlled inputs' state instead.
- State updated while hidden: in development Strict Mode can run Effect cleanup again when a hidden page becomes visible, so an unconditional reset in cleanup can discard updates received while hidden (e.g. a new notification). Clear it from a `<Link onNavigate>` handler instead; to cover browser controls and other links, observe route changes (`usePathname`) in a shared layout and clear for the page being left.
- To reset a form when the user changes without a full reload, key the form component by user ID (`<DraftForm key={userId} />`); React creates a new form for each identity, including sign in/out.
- Hidden content rendered with a promise passed from a Server Component renders at lower priority; on reveal the data appears immediately if ready, otherwise Suspense shows the fallback until the request completes.
- If an Effect cleanup removes or changes a DOM property (e.g. releasing a `<video>` source with `removeAttribute('src')` + `load()`), restore it in the Effect setup; releasing the source also resets playback position, so use `pause()` alone to preserve it.
- Media elements (`<video>`, `<audio>`) keep playing under `display: none` — pause them explicitly in a `useLayoutEffect` cleanup.
- Local component state (`useState`) persists across auth changes since props changing does not reset existing state; use `window.location.href` for logout to force a full reload, or key components by user ID.
- Hidden Activity content remains in the DOM for e2e tests — use visibility-aware selectors. Playwright `getByRole` excludes hidden elements by default, whereas `getByLabel`, `getByPlaceholder` and `.locator()` can match hidden elements, so add `.filter({ visible: true })`; a query matching both a visible and a hidden element is a strict mode violation in Playwright. Which locators match hidden elements varies by tool and version (Cypress: `.should('be.visible')`).
- Prefer `data-*` attributes over broad `:has()` selectors to avoid leaking global styles from hidden pages into visible ones.
- Effects re-run on every hide-to-visible transition, not just first mount — a ref can record whether an Effect has run before.
- Source: https://nextjs.org/docs/app/guides/preserving-ui-state (v16.5.1)

## Related

- [Rendering Philosophy](./rendering-philosophy.md)
