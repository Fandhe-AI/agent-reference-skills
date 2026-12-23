---
source: https://v2.tauri.app/develop/tests/mocking/
---

# Mock Tauri APIs

When writing frontend tests, a fake Tauri environment simulates windows or intercepts IPC calls. The `@tauri-apps/api/mocks` module provides `mockIPC`, `mockWindows` and `clearMocks`.

## Signature / Usage

With Vitest and `jsdom` installed, save this example as `src/tauri.test.ts` in your frontend project and run `npx vitest run src/tauri.test.ts`. The environment comment sets up a browser-like `window` for this test file. The test calls `invoke` and checks the mock's result without starting Tauri or compiling the Rust backend.

```typescript
// @vitest-environment jsdom
import { afterEach, beforeAll, expect, test } from 'vitest';
import { randomFillSync } from 'crypto';

import { clearMocks, mockIPC } from '@tauri-apps/api/mocks';
import { invoke } from '@tauri-apps/api/core';

// jsdom doesn't come with a WebCrypto implementation
beforeAll(() => {
  Object.defineProperty(window, 'crypto', {
    value: {
      // @ts-ignore
      getRandomValues: (buffer) => {
        return randomFillSync(buffer);
      },
    },
  });
});

afterEach(() => clearMocks());

test('invoke returns the result of a mocked command', async () => {
  mockIPC((cmd, args) => {
    if (cmd === 'add') {
      const { a, b } = args as { a: number; b: number };
      return a + b;
    }
  });

  await expect(invoke<number>('add', { a: 12, b: 15 })).resolves.toBe(27);
});
```

### IPC requests

`mockIPC` intercepts IPC requests, to ensure the correct backend calls are made and to simulate different results from backend functions. The examples use Vitest, but any frontend testing library such as jest works.

To track how many times a command was invoked, combine `mockIPC()` with spying tools:

```typescript
import { beforeAll, expect, test, vi } from 'vitest';
import { randomFillSync } from 'crypto';

import { mockIPC } from '@tauri-apps/api/mocks';
import { invoke } from '@tauri-apps/api/core';

// jsdom doesn't come with a WebCrypto implementation
beforeAll(() => {
  Object.defineProperty(window, 'crypto', {
    value: {
      // @ts-ignore
      getRandomValues: (buffer) => {
        return randomFillSync(buffer);
      },
    },
  });
});

test('invoke', async () => {
  mockIPC((cmd, args) => {
    // simulated rust command called "add" that just adds two numbers
    if (cmd === 'add') {
      const { a, b } = args as { a: number; b: number };
      return a + b;
    }
  });

  // we can use the spying tools provided by vitest to track the mocked function
  const spy = vi.spyOn(window.__TAURI_INTERNALS__, 'invoke');

  expect(invoke('add', { a: 12, b: 15 })).resolves.toBe(27);
  expect(spy).toHaveBeenCalled();
});
```

To mock a sidecar or shell command, handle the commands the shell plugin invokes: `execute()` resolves with the process output, while `spawn()` receives a channel you can use to send the events the backend would emit:

Corrected: the comment above the `'Terminated'` event now says that it emits `close`; the official comment says that it resolves the promise (see Notes).

```typescript
import { mockIPC } from '@tauri-apps/api/mocks';
import type { Channel } from '@tauri-apps/api/core';

mockIPC(async (cmd, args) => {
  if (cmd === 'plugin:shell|execute') {
    return {
      code: 0,
      signal: null,
      stdout: 'some data sent from the process',
      stderr: '',
    };
  }

  if (cmd === 'plugin:shell|spawn') {
    const { onEvent } = args as { onEvent: Channel<unknown> };

    // 'Stdout' event can be called multiple times
    onEvent.onmessage({
      event: 'Stdout',
      payload: 'some data sent from the process',
    });

    // 'Terminated' event makes the Command emit 'close'; send it last
    onEvent.onmessage({
      event: 'Terminated',
      payload: {
        code: 0,
        signal: null,
      },
    });

    // the process id
    return 1;
  }
});
```

#### Mocking events (since 2.7.0)

Partial support of the Event System to simulate events emitted by Rust code, via the `shouldMockEvents` option:

```javascript
import { mockIPC, clearMocks } from '@tauri-apps/api/mocks';
import { emit, listen } from '@tauri-apps/api/event';
import { afterEach, expect, test, vi } from 'vitest';

test('mocked event', () => {
  mockIPC(() => {}, { shouldMockEvents: true }); // enable event mocking

  const eventHandler = vi.fn();
  listen('test-event', eventHandler);

  emit('test-event', { foo: 'bar' });
  expect(eventHandler).toHaveBeenCalledWith({
    event: 'test-event',
    payload: { foo: 'bar' },
  });
});
```

`emitTo` and `emit_filter` are not supported yet.

### Windows

For window-specific code (e.g. a splash screen), `mockWindows()` creates fake window labels. The first string identifies the "current" window (the window your JavaScript believes itself in); all other strings are additional windows.

```javascript
import { beforeAll, expect, test } from 'vitest';
import { randomFillSync } from 'crypto';

import { mockIPC, mockWindows } from '@tauri-apps/api/mocks';

// jsdom doesn't come with a WebCrypto implementation
beforeAll(() => {
  Object.defineProperty(window, 'crypto', {
    value: {
      // @ts-ignore
      getRandomValues: (buffer) => {
        return randomFillSync(buffer);
      },
    },
  });
});

test('invoke', async () => {
  mockWindows('main', 'second', 'third');
  // `getAllWebviewWindows()` asks the backend for the window list
  mockIPC((cmd) => {
    if (cmd === 'plugin:window|get_all_windows') {
      return ['main', 'second', 'third'];
    }
  });

  const { getCurrentWebviewWindow, getAllWebviewWindows } =
    await import('@tauri-apps/api/webviewWindow');

  expect(getCurrentWebviewWindow()).toHaveProperty('label', 'main');
  expect((await getAllWebviewWindows()).map((w) => w.label)).toEqual([
    'main',
    'second',
    'third',
  ]);
});
```

## Notes

- In 2.12.4 `mockWindows()` ignores the additional labels and only sets current-window metadata; `getAllWebviewWindows()` invokes `plugin:window|get_all_windows`, so the example mocks it with `mockIPC()`.
- Corrected from the official docs: the official comment in the `spawn` mock says that `'Terminated'` resolves the promise. In the shell plugin 2.6.0, `Command.spawn()` resolves with the value the mock returns (the process id). `'Terminated'` makes the `Command` emit its `close` event, so send it when the code under test waits for `close`.
- Remember to clear mocks after each test run to undo mock state changes between runs; see `clearMocks()` in the JS API reference.
- `mockWindows()` only fakes the existence of windows, not window properties. To simulate window properties, intercept the corresponding calls with `mockIPC()`.
- `mockIPC` fakes `invoke` under the mock runtime; no real webview or Rust backend runs. To mock the same commands in end-to-end tests, `@wdio/tauri-service` provides an equivalent `browser.tauri.mock()` (see WebDriver).
- Source: https://github.com/tauri-apps/tauri-docs/blob/6856fac941d56366b3f6dc72436674b9427b05fb/src/content/docs/develop/Tests/mocking.mdx — tauri-apps/tauri-docs@6856fac (fetched 2026-12-23)
- Source: https://github.com/tauri-apps/plugins-workspace/blob/shell-v2.6.0/plugins/shell/guest-js/index.ts (`Command.spawn()`, tag shell-v2.6.0, fetched 2026-12-24)

## Related

- [Tests](./tests-overview.md)
- [WebDriver](./webdriver-overview.md)
- [JS API: mocks](../js-api/mocks.md)
- [Calling the Frontend from Rust](./calling-frontend.md)
