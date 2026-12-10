# Snapshot Testing

Capture a component's rendered DOM/HTML and compare it against a previous snapshot to detect unintended changes.

## Overview

Snapshot testing renders a component in a given state, takes a snapshot of the rendered DOM or HTML, and compares it against the previous snapshot. For UI components, **visual tests or interaction tests are typically better choices** due to easier review and maintenance.

The recommended approach uses the **Portable Stories API** (`composeStories`). The deprecated Storyshots addon is no longer recommended.

## Usage

### Vitest (recommended)

```javascript
import { composeStories } from '@storybook/your-framework';
import * as stories from '../stories/Button.stories';

const { Primary } = composeStories(stories);

test('Button snapshot', async () => {
  await Primary.run();
  expect(document.body.firstChild).toMatchSnapshot();
});
```

Replace `your-framework` with your actual framework (e.g., `react-vite`, `nextjs`).

### Verifying error handling

```javascript
test('Button throws error', async () => {
  await expect(ThrowError.run()).rejects.toThrowError('Expected message');
});
```

## Notes

- Prefer visual tests or interaction tests over snapshot tests for UI components
- The Storyshots addon is deprecated — use the Portable Stories API instead
- Portable Stories API works with Jest and Vitest (Playwright CT integration removed in 10.6.0)
- 11.0: the "Snapshot testing with the test-runner" section was removed from the docs along with the test-runner
- Source: https://storybook.js.org/docs/writing-tests/snapshot-testing (Storybook v11.0.3, fetched 2026-12-10).

## Related

- [Portable Stories / Stories in Unit Tests](./portable-stories.md)
- [Visual Testing](./visual-testing.md)
- [Interaction Testing](./interaction-testing.md)
