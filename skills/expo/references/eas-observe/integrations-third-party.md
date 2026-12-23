---
source: https://docs.expo.dev/eas/observe/integrations/third-party/
---

# Expo Observe: Third-party package integrations

Packages report actionable problems through `expo-observe-interface` (SDK 59 and later). The integration starts only when the app installs `expo-observe` and enables it with `Observe.configure()`.

## Signature / Usage

### SDK 59 and later: `registerObserveIntegration()`

Add `expo-observe-interface` to `dependencies` (not `expo-observe`), then declare the configuration type:

```ts observe.types.ts
export type YourPackageIntegrationConfig = {
  thresholdMs?: number;
};

declare module 'expo-observe-interface' {
  interface ObserveIntegrationsConfig {
    'your-package'?: boolean | YourPackageIntegrationConfig;
  }
}
```

```ts observe.ts
import { registerObserveIntegration } from 'expo-observe-interface';

import type { YourPackageIntegrationConfig } from './observe.types';

registerObserveIntegration<YourPackageIntegrationConfig>({
  name: 'your-package',
  setup({ config, observe }) {
    const thresholdMs = config.thresholdMs ?? 1000;
    const subscription = addOperationListener(operation => {
      if (operation.durationMs > thresholdMs) {
        observe.logEvent({
          name: 'your-package.expensive-operation',
          severity: 'warn',
          body: 'Reduce the work performed by this operation or increase the configured threshold.',
          attributes: { durationMs: operation.durationMs, thresholdMs },
        });
      }
    });
    return () => subscription.remove();
  },
});
```

### SDK 57 and 58: `Observe.registerIntegration()`

Packages that support SDK 57 / 58 can't use `expo-observe-interface`. Add `expo-observe` as an optional peer dependency and load it in `try` / `catch`:

```json package.json
{
  "peerDependencies": {
    "expo-observe": ">=57.0.0"
  },
  "peerDependenciesMeta": {
    "expo-observe": {
      "optional": true
    }
  },
  "devDependencies": {
    "expo-observe": "^57.0.0"
  }
}
```

```ts observe.ts
let observeModule: typeof import('expo-observe') | undefined;

try {
  observeModule = require('expo-observe') as typeof import('expo-observe');
} catch {
  // The integration remains disabled when expo-observe is not installed.
}
```

Use declaration merging to add the key of your integration to `expo-observe`, not to `expo-observe-interface`:

```ts observe.types.ts
export type YourPackageIntegrationConfig = {
  thresholdMs?: number;
};

declare module 'expo-observe' {
  interface ObserveIntegrationsConfig {
    'your-package'?: boolean | YourPackageIntegrationConfig;
  }
}
```

```ts observe.ts
export function initObserveIntegration() {
  // The `typeof window` check skips initialization during server-side rendering on web.
  if (typeof window !== 'undefined' && observeModule) {
    const { Observe } = observeModule;

    Observe.registerIntegration('your-package', config => {
      if (config) {
        enableObserveIntegration(config === true ? {} : config);
      }
    });
  }
}
```

## Options / Props

| Client function | Records |
| --- | --- |
| `observe.reportError()` | Non-fatal error |
| `observe.reportWarning()` | Event with `warn` severity |
| `observe.logEvent()` | Event |

## Notes

- `setup` runs when the integration is enabled and consent is granted; its returned function runs on revoke, configuration change, or when turned off.
- The client drops reports with a `code` in `ignoredCodes`, without consent, and after teardown. It doesn't rate-limit, so deduplicate.
- Configuration is passed as JSON; use lists of codes rather than callbacks. Name events and error types with the package name first, separated by periods.
- `Observe.registerIntegration()` calls its callback once and can't turn the integration off.
- Native integrations implement `ObserveIntegration` (`expo.modules.observeinterface` on Android, `ExpoObserveInterface` on iOS) and register with `ObserveIntegrationRegistry.shared.register(...)` as early as possible.
- Source: https://docs.expo.dev/eas/observe/integrations/third-party/ (docs/pages/eas/observe/integrations/third-party.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Libraries integrations](./integrations-libraries.md)
- [Events](./events.md)
