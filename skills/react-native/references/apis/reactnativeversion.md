---
source: https://reactnative.dev/docs/0.89/reactnativeversion
---

# ReactNativeVersion

Exposes the version of the resolved `react-native` package on the JS side. Apps and libraries can use it to check compatibility or enable version-specific behavior.

## Signature / Usage

Adapted (not in the official docs): the version values in the comments are updated to 0.89.1.

```tsx
import {ReactNativeVersion} from 'react-native';

const version = ReactNativeVersion.getVersionString(); // 0.89.1
const {major, minor, patch, prerelease} = ReactNativeVersion;
major; // 0
minor; // 89
patch; // 1
prerelease; // null
```

### Properties and Methods

| Name | Signature | Description |
| --- | --- | --- |
| `major` | `static major: number;` | Major version number of the resolved `react-native` package. |
| `minor` | `static minor: number;` | Minor version number. |
| `patch` | `static patch: number;` | Patch version number. |
| `prerelease` | `static prerelease: string \| null;` | Prerelease tag, or `null` for stable releases. |
| `getVersionString()` | `static getVersionString(): string;` | Full version string, `major.minor.patch` or `major.minor.patch-prerelease`. |

## Notes

- The official 0.89 docs example shows `// 0.88.1` and `patch; // 1`; the version comments here are updated to 0.89.1.
- `Platform.constants.reactNativeVersion` also exists, but is the per-platform native-reported React Native version.
- Source: https://reactnative.dev/docs/0.89/reactnativeversion (react-native-website commit e1b10c3, retrieved 2026-12-23)

## Related

- [Platform](./platform.md)
