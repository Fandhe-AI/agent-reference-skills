# Next.js DevTools

Inspect errors, route information, and loading states while running `next dev`, and move or hide the development indicator.

## Signature / Usage

```ts filename="tests/navigation.spec.ts"
const collapse = page.getByRole('button', { name: 'Collapse badge' })
if (await collapse.isVisible()) {
  await collapse.click()
}
```

## Options / Props

| Entry | Description |
|-------|-------------|
| Bundler | Shows the bundler running your app, such as Turbopack |
| Cache Components | Confirms that Cache Components is enabled |
| Navigation Inspector | Pauses page loads and navigations so you can inspect loading states (App Router; requires Cache Components) |
| Route Info | Shows the current route's layouts and page; open files in your editor, or preview existing loading, error, and not-found boundaries (App Router); clear the preview to return to normal rendering |
| Preferences | Appearance, indicator visibility, and dev server settings |
| Diagnostics (conditional) | At the top; red Issue and amber Insight counts. Opens Issues when there are errors, otherwise Insights |
| Route (conditional) | Above Bundler; shows Static or Dynamic when Cache Components is off |
| Request Insights (conditional) | Below Navigation Inspector; request timelines, server fetches, and cache activity when `experimental.requestInsights` is enabled (App Router); agents can read this data using the MCP runtime tools |
| Cache (conditional) | Above Route Info; explains a Disabled (load bypassed caches, e.g. after a hard reload) or Cold (load filled empty caches; reload to see the loading sequence with warm caches) state |

| Preference | Description |
|------------|-------------|
| Theme | System, Light, or Dark for DevTools |
| Position | One of the four corners for the badge; dragging the badge updates the same setting; `devIndicators.position` sets the starting corner |
| Size | Small, Medium, or Large |
| Show indicator | Hides the idle badge and dismisses the current diagnostics; new errors and Insights still appear and build errors remain available |
| Shortcut | Record a key combination to show or hide the indicator |
| Restart dev server | Restarts the server from the browser; keeps the bundler cache |
| Reset bundler cache | Clears the bundler's filesystem cache and restarts the dev server (bundlers with a persistent cache) |

## Notes

- Source: https://nextjs.org/docs/app/guides/devtools (v16.5.1)
- The DevTools button (a circular N logo) appears in the bottom-left corner when you start `next dev`; click it to open the menu, or drag the badge to another corner if it covers a control. Status text appears beside it while Next.js compiles or renders.
- Without Cache Components, Route shows Static for a prerendered route or Dynamic for a route rendered at request time; run `next build --debug` to check build output. With Cache Components the Static/Dynamic entry is hidden because a route can combine prerendered and request-time content; use Navigation Inspector instead.
- Issues show errors; Insights show guidance (for example, uncached data blocking a navigation with Cache Components). Next.js validates navigations in the background, so an Insight can appear after the page is visible; when testing for an expected Insight, wait for the Insights badge or its message in the browser console (the `next dev` terminal also logs it).
- Diagnostics panel: arrows or the left/right arrow keys move between reports; Copy Error Info copies the message with any stack trace and code snippet; the Node.js icon attaches the inspector to debug the server in Chrome; Open in Editor jumps to the source line; the Call Stack can include ignore-listed dependency frames and shows `cause` chains under "Caused by". Runtime Issues are listed in the order received, so the first may be a symptom (e.g. a hydration mismatch followed by an inline `<script>` warning).
- Fix cards ("Ways to fix this") appear for Navigation Insights: Stream (wrap in or move into `<Suspense>`) and Cache (`use cache`); Copy prompt copies instructions and diagnostic details for a coding agent.
- Collapsing the badge shows a count that includes both Issues and Insights. When the idle indicator is hidden, an x replaces the chevron and dismisses the diagnostic badge until a new diagnostic appears.
- Hiding the indicator through Show indicator lasts until the dev server restarts or one day passes; Undo in the temporary confirmation restores it. To hide the idle indicator via config use `devIndicators: false` (see the Development Environment reference page). The recorded shortcut is saved by the browser per app; re-record it after upgrading Next.js if it stops working.
- For browser automation, collapse or move an obstructing badge instead of setting `instant = false`, which disables Instant Navigation validation for the route.
- For Pages Router apps without Cache Components: pages using `getServerSideProps` or `getInitialProps` are dynamic.

## Related

- [Development Environment](./local-development.md)
- [Ensuring Instant Navigations](./instant-navigation.md)
- [Debugging](./debugging.md)
