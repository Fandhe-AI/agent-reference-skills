---
source: https://docs.slack.dev/tools/bolt-js/concepts/logging
---

# Logging

Bolt logs to the console at a configurable level and accepts a custom logger.

## Signature / Usage

```javascript
// Import LogLevel from the package
import { App, LogLevel } from '@slack/bolt';

// Log level is one of the options you can set in the constructor
const app = new App({
  token,
  signingSecret,
  logLevel: LogLevel.DEBUG,
});
```

```javascript
import { App } from '@slack/bolt';
import { createWriteStream } from 'node:fs';
const logWritable = createWriteStream('/var/my_log_file'); // Not shown: close this stream

const app = new App({
  token,
  signingSecret,
  // Creating a logger as a literal object. It's more likely that you'd create a class.
  logger: {
    debug: (...msgs) => {
      logWritable.write('debug: ' + JSON.stringify(msgs));
    },
    info: (...msgs) => {
      logWritable.write('info: ' + JSON.stringify(msgs));
    },
    warn: (...msgs) => {
      logWritable.write('warn: ' + JSON.stringify(msgs));
    },
    error: (...msgs) => {
      logWritable.write('error: ' + JSON.stringify(msgs));
    },
    setLevel: (level) => {},
    getLevel: () => {},
    setName: (name) => {},
  },
});
```

## Options / Props

| Logger method | Parameters | Returns |
| --- | --- | --- |
| `setLevel()` | `level: LogLevel` | `void` |
| `getLevel()` | none | `error`, `warn`, `info` or `debug` |
| `setName()` | `name: string` | `void` |
| `debug()` / `info()` / `warn()` / `error()` | `...msgs: any[]` | `void` |

## Notes

- Levels from most to least verbose: `DEBUG`, `INFO`, `WARN`, `ERROR`.
- `app.logger` and the listener argument `logger` are the same logger.

## Related

- [Initialization options](./api-app.md)
