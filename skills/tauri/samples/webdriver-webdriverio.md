---
source: https://v2.tauri.app/develop/tests/webdriver/example/webdriverio/
---

# WebDriver Example: WebdriverIO

Run end-to-end tests against a Tauri app through `tauri-driver` with the WebdriverIO test runner and Mocha.

`e2e-tests/package.json`

```json
{
  "name": "webdriverio",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "test": "wdio run wdio.conf.js"
  },
  "dependencies": {
    "@wdio/cli": "^10.2.0",
    "@wdio/local-runner": "^10.2.0",
    "@wdio/mocha-framework": "^10.2.0",
    "@wdio/spec-reporter": "^10.2.0"
  }
}
```

`e2e-tests/wdio.conf.js`

Adapted (not in the official docs): `specs` is `./test/specs/**/*.js` (the official config has `./tests/specs/**/*.js`) and the `spawnSync` result of the build step is checked.

```javascript
import os from 'os';
import path from 'path';
import { spawn, spawnSync } from 'child_process';
import { fileURLToPath } from 'url';

const __dirname = fileURLToPath(new URL('.', import.meta.url));

// keep track of the `tauri-driver` child process
let tauriDriver;
let exit = false;

export const config = {
  host: '127.0.0.1',
  port: 4444,
  specs: ['./test/specs/**/*.js'],
  maxInstances: 1,
  capabilities: [
    {
      maxInstances: 1,
      'tauri:options': {
        application: '../src-tauri/target/debug/tauri-app',
      },
    },
  ],
  reporters: ['spec'],
  framework: 'mocha',
  mochaOpts: {
    ui: 'bdd',
    timeout: 60000,
  },

  // ensure the rust project is built since we expect this binary to exist for the webdriver sessions
  onPrepare: () => {
    // Remove the extra `--` if you're not using npm!
    const result = spawnSync(
      'npm',
      ['run', 'tauri', 'build', '--', '--debug', '--no-bundle'],
      {
        cwd: path.resolve(__dirname, '..'),
        stdio: 'inherit',
        shell: true,
      }
    );
    if (result.error) throw result.error;
    if (result.status !== 0) {
      throw new Error(`tauri build failed with exit code ${result.status}`);
    }
  },

  // ensure we are running `tauri-driver` before the session starts so that we can proxy the webdriver requests
  beforeSession: () => {
    tauriDriver = spawn(
      path.resolve(os.homedir(), '.cargo', 'bin', 'tauri-driver'),
      [],
      { stdio: [null, process.stdout, process.stderr] }
    );

    tauriDriver.on('error', (error) => {
      console.error('tauri-driver error:', error);
      process.exit(1);
    });
    tauriDriver.on('exit', (code) => {
      if (!exit) {
        console.error('tauri-driver exited with code:', code);
        process.exit(1);
      }
    });
  },

  // clean up the `tauri-driver` process we spawned at the start of the session
  // note that afterSession might not run if the session fails to start, so we also run the cleanup on shutdown
  afterSession: () => {
    closeTauriDriver();
  },
};

function closeTauriDriver() {
  exit = true;
  tauriDriver?.kill();
}

function onShutdown(fn) {
  const cleanup = () => {
    try {
      fn();
    } finally {
      process.exit();
    }
  };

  process.on('exit', cleanup);
  process.on('SIGINT', cleanup);
  process.on('SIGTERM', cleanup);
  process.on('SIGHUP', cleanup);
  process.on('SIGBREAK', cleanup);
}

// ensure tauri-driver is closed when our test process exits
onShutdown(() => {
  closeTauriDriver();
});
```

`e2e-tests/test/specs/example.e2e.js`

```javascript
// calculates the luma from a hex color `#abcdef`
function luma(hex) {
  if (hex.startsWith('#')) {
    hex = hex.substring(1);
  }

  const rgb = parseInt(hex, 16);
  const r = (rgb >> 16) & 0xff;
  const g = (rgb >> 8) & 0xff;
  const b = (rgb >> 0) & 0xff;
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

describe('Hello Tauri', () => {
  it('should be cordial', async () => {
    const header = await $('body h1');
    const text = await header.getText();
    expect(text).toMatch('Tauri');
  });

  it('should be easy on the eyes', async () => {
    const body = await $('body');
    const backgroundColor = await body.getCSSProperty('background-color');
    expect(luma(backgroundColor.parsed.hex)).toBeLessThan(100);
  });
});
```

Run

```sh
npm test
```

## Notes

- Tauri apps are tested through `tauri-driver` (WebDriver server), not through Playwright; see the playwright skill for Playwright.
- The official page says most projects should use `@wdio/tauri-service` instead, which automates this wiring and supports macOS; this sample wires WebdriverIO to `tauri-driver` by hand.
- The official config sets `specs` to `./tests/specs/**/*.js` while the spec file is placed at `test/specs/example.e2e.js`; `./test/specs/**/*.js` is used here so the spec is found.
- `@wdio/cli` 10.2.0 requires Node.js `>=22.23.4 <23 || >=24.22.1 <25 || >=26.12.1` (`engines` in the npm package metadata).
- Full example: https://github.com/tauri-apps/webdriver-example/tree/main/v2/webdriver/webdriverio
- Unlike the official snippet, the build step's spawnSync result is checked so a failed build aborts the run instead of testing a stale binary.
- Remove the extra `--` in `onPrepare` if you do not use npm.
- Source: https://github.com/tauri-apps/tauri-docs/blob/6856fac941d56366b3f6dc72436674b9427b05fb/src/content/docs/develop/Tests/WebDriver/Example/webdriverio.mdx (fetched 2026-12-23)
